import { useEffect, useMemo, useRef, useState } from 'react';
import { useParams, useLocation, Link } from 'react-router-dom';
import { toast } from 'sonner';
import {
    getPrescription,
    translatePrescription,
    chatPrescription,
    deletePrescription,
} from '@/lib/api';
import { SUPPORTED_LANGUAGES, getLang } from '@/lib/languages';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Skeleton } from '@/components/ui/skeleton';
import {
    ArrowLeft,
    Trash2,
    Languages as LangIcon,
    Sparkles,
} from 'lucide-react';
import MedicineCard from '@/components/MedicineCard';
import RiskPanel from '@/components/RiskPanel';
import VoicePlayer from '@/components/VoicePlayer';
import ChatPanel from '@/components/ChatPanel';
import BeforeAfterStrip from '@/components/BeforeAfterStrip';

export default function Detail() {
    const { id } = useParams();
    const location = useLocation();
    const [rx, setRx] = useState(null);
    const [loading, setLoading] = useState(true);
    const [language, setLanguage] = useState(
        location.state?.lang || 'en',
    );
    const [translating, setTranslating] = useState(false);
    const [speakingId, setSpeakingId] = useState(null);
    const [chatHistory, setChatHistory] = useState([]);
    const [chatBusy, setChatBusy] = useState(false);
    const cacheRef = useRef({});

    useEffect(() => {
        let mounted = true;
        setLoading(true);
        getPrescription(id)
            .then((d) => {
                if (!mounted) return;
                setRx(d);
                setChatHistory(d.chat_history || []);
                cacheRef.current = d.translations || {};
                if (d && !cacheRef.current[language]) {
                    if (cacheRef.current['en']) setLanguage('en');
                }
            })
            .catch(() => {
                toast.error('Could not load prescription');
            })
            .finally(() => mounted && setLoading(false));
        return () => {
            mounted = false;
        };
        // eslint-disable-next-line react-hooks/exhaustive-deps
    }, [id]);

    const langInfo = getLang(language);
    const analysisInLang = useMemo(() => {
        if (!rx) return null;
        return (
            cacheRef.current[language] ||
            (rx.translations && rx.translations[language]) ||
            rx.analysis
        );
    }, [rx, language]);

    async function changeLanguage(code) {
        if (code === language) return;
        setLanguage(code);
        if (cacheRef.current[code]) return; // already cached
        try {
            setTranslating(true);
            const r = await translatePrescription(id, code);
            cacheRef.current = { ...cacheRef.current, [code]: r.analysis };
            // also reflect into rx.translations for visual stability
            setRx((prev) =>
                prev
                    ? {
                          ...prev,
                          translations: {
                              ...(prev.translations || {}),
                              [code]: r.analysis,
                          },
                      }
                    : prev,
            );
            toast.success(`Translated to ${getLang(code).name}`);
        } catch (e) {
            const msg =
                e?.response?.data?.detail || e.message || 'Translation failed';
            toast.error('Translation failed', {
                description:
                    typeof msg === 'string'
                        ? msg
                        : 'Please try again later.',
            });
            // revert
            setLanguage((l) => (cacheRef.current[l] ? l : 'en'));
        } finally {
            setTranslating(false);
        }
    }

    async function askQuestion(q) {
        if (!q.trim()) return;
        try {
            setChatBusy(true);
            // Optimistic: append user turn
            const optimistic = [
                ...chatHistory,
                {
                    role: 'user',
                    content: q,
                    language,
                    ts: new Date().toISOString(),
                },
            ];
            setChatHistory(optimistic);
            const r = await chatPrescription(id, q, language);
            setChatHistory(r.history);
        } catch (e) {
            const msg =
                e?.response?.data?.detail || e.message || 'Chat failed';
            toast.error('Could not answer right now', {
                description:
                    typeof msg === 'string'
                        ? msg
                        : 'Please try again later.',
            });
        } finally {
            setChatBusy(false);
        }
    }

    async function onDelete() {
        if (!rx || rx.is_sample) return;
        if (!window.confirm('Delete this prescription?')) return;
        try {
            await deletePrescription(id);
            toast.success('Deleted');
            window.history.back();
        } catch {
            toast.error('Could not delete');
        }
    }

    if (loading)
        return (
            <div className="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8 py-10 space-y-4">
                <Skeleton className="h-8 w-72" />
                <Skeleton className="h-40 w-full" />
                <div className="grid gap-4 sm:grid-cols-2">
                    <Skeleton className="h-44" />
                    <Skeleton className="h-44" />
                </div>
            </div>
        );

    if (!rx)
        return (
            <div className="mx-auto max-w-3xl px-4 py-16 text-center">
                <p className="text-muted-foreground">
                    Prescription not found.
                </p>
                <Link to="/analyze" className="text-primary underline">
                    Analyze a new prescription
                </Link>
            </div>
        );

    const meds = analysisInLang?.medicines || [];
    const risks = analysisInLang?.risks || [];
    const advice = analysisInLang?.general_advice_simple || [];
    const summary = analysisInLang?.overall_summary_simple || '';

    return (
        <div
            className="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8 py-6 sm:py-10"
            data-testid="page-detail"
        >
            {/* Top bar */}
            <div className="mb-5 flex flex-wrap items-center justify-between gap-3">
                <div className="flex items-center gap-2">
                    <Button
                        size="sm"
                        variant="ghost"
                        onClick={() => window.history.back()}
                        data-testid="detail-back"
                    >
                        <ArrowLeft className="mr-1 h-4 w-4" /> Back
                    </Button>
                </div>
                {!rx.is_sample && (
                    <Button
                        size="sm"
                        variant="ghost"
                        className="text-destructive"
                        onClick={onDelete}
                        data-testid="detail-delete"
                    >
                        <Trash2 className="mr-1 h-4 w-4" />
                        Delete
                    </Button>
                )}
            </div>

            {/* Title */}
            <div className="mb-4">
                <div className="inline-flex items-center gap-2 rounded-full bg-primary/10 px-3 py-1 text-xs font-medium text-primary">
                    <Sparkles className="h-3.5 w-3.5" />
                    {rx.is_sample ? 'Sample prescription' : 'Your prescription'}
                </div>
                <h1
                    className="mt-2 font-display text-2xl sm:text-3xl font-semibold tracking-tight"
                    data-testid="detail-title"
                >
                    {rx.title || 'Prescription'}
                </h1>
                <p
                    className="mt-1 text-muted-foreground"
                    lang={language}
                    data-testid="detail-summary"
                >
                    {summary}
                </p>
            </div>

            {/* Language picker */}
            <Card
                className="mb-5 rounded-2xl p-4"
                data-testid="language-picker"
            >
                <div className="mb-2 flex items-center justify-between gap-3">
                    <div className="flex items-center gap-2 text-sm font-semibold">
                        <LangIcon className="h-4 w-4 text-primary" />
                        Language
                        {translating && (
                            <span className="ml-2 text-xs text-muted-foreground">
                                Translating…
                            </span>
                        )}
                    </div>
                </div>
                <div className="flex flex-wrap gap-2">
                    {SUPPORTED_LANGUAGES.map((l) => {
                        const active = language === l.code;
                        return (
                            <button
                                key={l.code}
                                type="button"
                                lang={l.code}
                                onClick={() => changeLanguage(l.code)}
                                disabled={translating}
                                className={
                                    'h-10 px-4 rounded-full text-sm border transition-colors duration-150 ' +
                                    (active
                                        ? 'bg-primary text-primary-foreground border-primary'
                                        : 'bg-card hover:bg-secondary border-border')
                                }
                                data-testid={`language-chip-${l.code}`}
                                aria-pressed={active}
                            >
                                <span className="font-semibold">
                                    {l.native}
                                </span>
                            </button>
                        );
                    })}
                </div>
            </Card>

            {/* Mobile-first layout: input/output stack on mobile, side-by-side on lg */}
            <div className="grid gap-5 lg:grid-cols-12">
                <div className="lg:col-span-4 space-y-5">
                    <BeforeAfterStrip rx={rx} language={language} />
                    <RiskPanel risks={risks} language={language} />
                    <VoicePlayer
                        analysis={analysisInLang}
                        language={language}
                        speech={langInfo.speech}
                        speakingId={speakingId}
                        onSpeakingIdChange={setSpeakingId}
                    />
                </div>
                <div className="lg:col-span-8 space-y-5">
                    {/* Tabs: Medicines | Advice | Chat */}
                    <Tabs
                        defaultValue="medicines"
                        data-testid="detail-tabs"
                    >
                        <TabsList className="grid w-full grid-cols-3">
                            <TabsTrigger
                                value="medicines"
                                data-testid="detail-tab-medicines"
                            >
                                Medicines ({meds.length})
                            </TabsTrigger>
                            <TabsTrigger
                                value="advice"
                                data-testid="detail-tab-advice"
                            >
                                General advice
                            </TabsTrigger>
                            <TabsTrigger
                                value="chat"
                                data-testid="detail-tab-chat"
                            >
                                Ask
                            </TabsTrigger>
                        </TabsList>
                        <TabsContent value="medicines" className="mt-4">
                            {meds.length === 0 ? (
                                <Card className="p-6 text-sm text-muted-foreground">
                                    No medicines were extracted.
                                </Card>
                            ) : (
                                <div
                                    className="grid grid-cols-1 sm:grid-cols-2 gap-4"
                                    lang={language}
                                >
                                    {meds.map((m, i) => (
                                        <MedicineCard
                                            key={i}
                                            index={i}
                                            med={m}
                                            speaking={
                                                speakingId === `medicine-${i}`
                                            }
                                        />
                                    ))}
                                </div>
                            )}
                        </TabsContent>
                        <TabsContent value="advice" className="mt-4">
                            <Card
                                className="rounded-2xl p-5"
                                data-testid="general-advice"
                            >
                                <h3 className="mb-3 text-base font-semibold">
                                    General advice from your doctor
                                </h3>
                                {advice.length === 0 ? (
                                    <p className="text-sm text-muted-foreground">
                                        No general advice noted.
                                    </p>
                                ) : (
                                    <ul
                                        className="space-y-2"
                                        lang={language}
                                    >
                                        {advice.map((a, i) => (
                                            <li
                                                key={i}
                                                className="flex gap-2 text-sm sm:text-base leading-relaxed"
                                                data-testid={`advice-item-${i}`}
                                            >
                                                <span className="mt-1.5 inline-block h-1.5 w-1.5 shrink-0 rounded-full bg-primary" />
                                                <span>{a}</span>
                                            </li>
                                        ))}
                                    </ul>
                                )}
                            </Card>
                        </TabsContent>
                        <TabsContent value="chat" className="mt-4">
                            <ChatPanel
                                history={chatHistory}
                                onAsk={askQuestion}
                                language={language}
                                busy={chatBusy}
                            />
                        </TabsContent>
                    </Tabs>
                </div>
            </div>
        </div>
    );
}
