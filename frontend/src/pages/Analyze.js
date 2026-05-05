import { useEffect, useMemo, useRef, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { toast } from 'sonner';
import { analyzePrescription } from '@/lib/api';
import { SUPPORTED_LANGUAGES } from '@/lib/languages';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Textarea } from '@/components/ui/textarea';
import { Progress } from '@/components/ui/progress';
import {
    Camera,
    ClipboardPaste,
    Sparkles,
    Languages as LangIcon,
    UploadCloud,
    XCircle,
    Loader2,
    Wand2,
} from 'lucide-react';

const SAMPLE_TEXT = `Patient: Anita Rao, F/34, Wt 62kg
Dx: Acute upper respiratory tract infection, viral fever
Rx:
1) Tab. PARACETAMOL 650 mg - 1 tab every 6 hours x 3 days (for fever/pain)
2) Tab. CETIRIZINE 10 mg - 0-0-1 at night x 5 days (for runny nose, sneezing)
3) Syp. AMBROXOL 10 ml - 1-1-1 after meals x 5 days (for cough)
4) Cap. AZITHROMYCIN 500 mg - 1-0-0 x 3 days (antibiotic, take 1 hour before food)
Advice: Drink warm fluids, rest, steam inhalation 2x a day. Avoid cold drinks.`;

async function fileToBase64(file) {
    return new Promise((resolve, reject) => {
        const reader = new FileReader();
        reader.onload = () => resolve(reader.result);
        reader.onerror = reject;
        reader.readAsDataURL(file);
    });
}

// Downscale image to keep payload small
async function shrinkImage(dataUrl, maxDim = 1400) {
    return new Promise((resolve) => {
        const img = new Image();
        img.onload = () => {
            let { width, height } = img;
            if (width > maxDim || height > maxDim) {
                if (width >= height) {
                    height = Math.round((height / width) * maxDim);
                    width = maxDim;
                } else {
                    width = Math.round((width / height) * maxDim);
                    height = maxDim;
                }
            }
            const canvas = document.createElement('canvas');
            canvas.width = width;
            canvas.height = height;
            const ctx = canvas.getContext('2d');
            ctx.drawImage(img, 0, 0, width, height);
            resolve(canvas.toDataURL('image/jpeg', 0.85));
        };
        img.onerror = () => resolve(dataUrl);
        img.src = dataUrl;
    });
}

export default function Analyze() {
    const navigate = useNavigate();
    const fileRef = useRef(null);
    const [tab, setTab] = useState('photo');
    const [language, setLanguage] = useState('en');
    const [text, setText] = useState('');
    const [imageDataUrl, setImageDataUrl] = useState('');
    const [imageName, setImageName] = useState('');
    const [submitting, setSubmitting] = useState(false);
    const [progress, setProgress] = useState(0);
    const [stepLabel, setStepLabel] = useState('');

    useEffect(() => {
        if (!submitting) {
            setProgress(0);
            setStepLabel('');
            return;
        }
        const steps = [
            'Reading the prescription…',
            'Understanding medicines & doses…',
            'Checking for risks…',
            'Translating to plain language…',
        ];
        let i = 0;
        setStepLabel(steps[i]);
        setProgress(10);
        const id = setInterval(() => {
            i = (i + 1) % steps.length;
            setStepLabel(steps[i]);
            setProgress((p) => Math.min(p + Math.random() * 14 + 6, 92));
        }, 1400);
        return () => clearInterval(id);
    }, [submitting]);

    const isValid = useMemo(() => {
        if (tab === 'photo') return Boolean(imageDataUrl);
        return Boolean(text.trim().length > 5);
    }, [tab, imageDataUrl, text]);

    async function handleFile(file) {
        if (!file) return;
        if (!/^image\/(png|jpe?g|webp)$/i.test(file.type)) {
            toast.error('Please upload a JPG, PNG or WEBP image.');
            return;
        }
        const raw = await fileToBase64(file);
        const small = await shrinkImage(raw);
        setImageDataUrl(small);
        setImageName(file.name || 'prescription');
    }

    async function onSubmit() {
        if (!isValid) return;
        try {
            setSubmitting(true);
            const payload =
                tab === 'photo'
                    ? { image_base64: imageDataUrl, language }
                    : { text, language };
            const rx = await analyzePrescription(payload);
            setProgress(100);
            toast.success('Prescription analyzed!', {
                description: `${(rx.analysis.medicines || []).length} medicines understood.`,
            });
            navigate(`/prescription/${rx.id}`, { state: { lang: language } });
        } catch (e) {
            const msg =
                e?.response?.data?.detail || e.message || 'Analysis failed';
            toast.error('Could not analyze', {
                description:
                    typeof msg === 'string'
                        ? msg
                        : 'Try a sample prescription, or try again later.',
            });
            setSubmitting(false);
        }
    }

    return (
        <div
            className="mx-auto max-w-5xl px-4 sm:px-6 lg:px-8 py-8 sm:py-12"
            data-testid="page-analyze"
        >
            <div className="mb-6">
                <div className="inline-flex items-center gap-2 rounded-full bg-primary/10 px-3 py-1 text-xs font-medium text-primary">
                    <Sparkles className="h-3.5 w-3.5" /> Analyze a
                    prescription
                </div>
                <h1 className="mt-3 font-display text-3xl sm:text-4xl font-semibold tracking-tight">
                    Turn that prescription into clear instructions
                </h1>
                <p className="mt-2 max-w-2xl text-muted-foreground">
                    Upload a photo or paste typed text. Pick a language. We'll
                    do the rest in seconds.
                </p>
            </div>

            <Card className="rounded-2xl p-5 sm:p-6">
                <Tabs
                    value={tab}
                    onValueChange={setTab}
                    data-testid="rx-input-tabs"
                >
                    <TabsList
                        className="grid w-full max-w-md grid-cols-2"
                        data-testid="rx-input-tablist"
                    >
                        <TabsTrigger
                            value="photo"
                            data-testid="rx-input-tab-photo"
                        >
                            <Camera className="mr-2 h-4 w-4" />
                            Photo
                        </TabsTrigger>
                        <TabsTrigger
                            value="text"
                            data-testid="rx-input-tab-text"
                        >
                            <ClipboardPaste className="mr-2 h-4 w-4" />
                            Paste text
                        </TabsTrigger>
                    </TabsList>

                    <TabsContent
                        value="photo"
                        className="mt-4"
                        data-testid="rx-input-photo-content"
                    >
                        {!imageDataUrl ? (
                            <button
                                type="button"
                                onClick={() => fileRef.current?.click()}
                                onDragOver={(e) => {
                                    e.preventDefault();
                                }}
                                onDrop={(e) => {
                                    e.preventDefault();
                                    const f = e.dataTransfer?.files?.[0];
                                    if (f) handleFile(f);
                                }}
                                className="flex w-full flex-col items-center justify-center rounded-2xl border-2 border-dashed border-border bg-card p-8 sm:p-10 text-center hover:bg-secondary/60 focus-visible:ring-2 focus-visible:ring-ring focus-visible:outline-none"
                                data-testid="rx-photo-dropzone"
                            >
                                <UploadCloud className="h-10 w-10 text-primary" />
                                <div className="mt-3 text-base font-semibold">
                                    Tap to upload or drop a photo
                                </div>
                                <div className="mt-1 text-sm text-muted-foreground">
                                    JPG, PNG or WEBP — your phone camera works
                                    great
                                </div>
                            </button>
                        ) : (
                            <div
                                className="flex flex-col gap-3 sm:flex-row sm:items-start"
                                data-testid="rx-photo-preview"
                            >
                                <img
                                    src={imageDataUrl}
                                    alt={imageName}
                                    className="max-h-72 w-full rounded-2xl border bg-card object-contain sm:max-w-md"
                                />
                                <div className="flex-1">
                                    <div
                                        className="text-sm font-medium"
                                        data-testid="rx-photo-filename"
                                    >
                                        {imageName}
                                    </div>
                                    <p className="text-xs text-muted-foreground">
                                        Make sure all medicines are visible.
                                        Glare or fold? Try again.
                                    </p>
                                    <Button
                                        variant="ghost"
                                        size="sm"
                                        className="mt-2"
                                        onClick={() => {
                                            setImageDataUrl('');
                                            setImageName('');
                                        }}
                                        data-testid="rx-photo-remove"
                                    >
                                        <XCircle className="mr-1 h-4 w-4" />{' '}
                                        Remove
                                    </Button>
                                </div>
                            </div>
                        )}
                        <input
                            ref={fileRef}
                            type="file"
                            accept="image/*"
                            capture="environment"
                            onChange={(e) => handleFile(e.target.files?.[0])}
                            className="hidden"
                            data-testid="rx-photo-file-input"
                        />
                    </TabsContent>

                    <TabsContent
                        value="text"
                        className="mt-4"
                        data-testid="rx-input-text-content"
                    >
                        <Textarea
                            value={text}
                            onChange={(e) => setText(e.target.value)}
                            placeholder={"Paste prescription text here...\nE.g. Tab. METFORMIN 500mg 1-0-1 after meals x 30 days"}
                            rows={10}
                            className="min-h-[180px] resize-y rounded-2xl text-sm sm:text-base font-mono"
                            data-testid="rx-text-textarea"
                        />
                        <div className="mt-2 flex flex-wrap items-center gap-2">
                            <Button
                                variant="secondary"
                                size="sm"
                                onClick={() => setText(SAMPLE_TEXT)}
                                data-testid="rx-text-prefill"
                            >
                                <Wand2 className="mr-1 h-4 w-4" />
                                Use a sample text
                            </Button>
                            <span className="text-xs text-muted-foreground">
                                {text.length} chars
                            </span>
                        </div>
                    </TabsContent>
                </Tabs>

                {/* Language */}
                <div
                    className="mt-6"
                    data-testid="language-picker"
                >
                    <div className="mb-2 flex items-center gap-2 text-sm font-semibold">
                        <LangIcon className="h-4 w-4 text-primary" />
                        Choose your language
                    </div>
                    <div className="flex flex-wrap gap-2">
                        {SUPPORTED_LANGUAGES.map((l) => {
                            const active = language === l.code;
                            return (
                                <button
                                    key={l.code}
                                    type="button"
                                    lang={l.code}
                                    onClick={() => setLanguage(l.code)}
                                    className={
                                        'h-11 px-4 rounded-full text-sm sm:text-base border transition-colors duration-150 ' +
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
                                    <span className="ml-1 text-xs opacity-70">
                                        {l.code !== 'en' ? l.name : ''}
                                    </span>
                                </button>
                            );
                        })}
                    </div>
                </div>

                {/* Submit */}
                <div className="mt-6 flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
                    <p className="text-xs text-muted-foreground">
                        Your prescription is processed by AI and stored
                        securely for this demo.
                    </p>
                    <Button
                        size="lg"
                        onClick={onSubmit}
                        disabled={!isValid || submitting}
                        className="h-12 sm:h-14 rounded-2xl px-6 text-base sm:text-lg font-semibold"
                        data-testid="analyze-button"
                    >
                        {submitting ? (
                            <>
                                <Loader2 className="mr-2 h-5 w-5 animate-spin" />
                                Analyzing…
                            </>
                        ) : (
                            <>
                                <Sparkles className="mr-2 h-5 w-5" />
                                Translate to plain language
                            </>
                        )}
                    </Button>
                </div>

                {submitting && (
                    <div
                        className="mt-5 rounded-xl border bg-secondary/40 p-4"
                        data-testid="processing-panel"
                    >
                        <div className="flex items-center justify-between text-sm font-medium">
                            <span>{stepLabel}</span>
                            <span className="text-muted-foreground">
                                {Math.round(progress)}%
                            </span>
                        </div>
                        <Progress
                            value={progress}
                            className="mt-2"
                            data-testid="processing-progress"
                        />
                    </div>
                )}
            </Card>
        </div>
    );
}
