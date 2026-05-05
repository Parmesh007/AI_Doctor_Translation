import { Link } from 'react-router-dom';
import { useEffect, useState } from 'react';
import { getSamples } from '@/lib/api';
import { Button } from '@/components/ui/button';
import { Card } from '@/components/ui/card';
import {
    Sparkles,
    ScanText,
    Volume2,
    ShieldAlert,
    MessageCircle,
    ArrowRight,
    FileText,
    Languages,
    Camera,
} from 'lucide-react';

const LANG_PREVIEW = [
    { code: 'hi', native: 'हिन्दी' },
    { code: 'ta', native: 'தமிழ்' },
    { code: 'te', native: 'తెలుగు' },
    { code: 'bn', native: 'বাংলা' },
    { code: 'mr', native: 'मराठी' },
    { code: 'kn', native: 'ಕನ್ನಡ' },
    { code: 'gu', native: 'ગુજરાતી' },
    { code: 'ml', native: 'മലയാളം' },
    { code: 'pa', native: 'ਪੰਜਾਬੀ' },
    { code: 'en', native: 'English' },
];

export default function Landing() {
    const [samples, setSamples] = useState([]);

    useEffect(() => {
        getSamples()
            .then(setSamples)
            .catch(() => setSamples([]));
    }, []);

    return (
        <div data-testid="page-landing">
            {/* HERO */}
            <section className="relative overflow-hidden">
                <div
                    className="absolute inset-x-0 top-0 -z-10 h-[80%] bg-gradient-to-b from-[hsl(174_45%_92%)] via-[hsl(36_50%_94%)] to-background"
                    aria-hidden
                />
                <div className="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8 pt-12 pb-12 sm:pt-20 sm:pb-16">
                    <div className="grid items-center gap-10 lg:grid-cols-12">
                        <div className="lg:col-span-7">
                            <div
                                className="inline-flex items-center gap-2 rounded-full border bg-card px-3 py-1 text-xs font-medium text-muted-foreground"
                                data-testid="hero-eyebrow"
                            >
                                <Sparkles className="h-3.5 w-3.5 text-accent" />
                                For 1.4 billion Indians who deserve to
                                understand their prescriptions
                            </div>
                            <h1
                                className="mt-5 font-display text-4xl sm:text-5xl lg:text-6xl font-semibold tracking-tight text-foreground"
                                data-testid="hero-title"
                            >
                                Doctor's handwriting →{' '}
                                <span className="text-primary">
                                    your language, in seconds
                                </span>
                            </h1>
                            <p
                                className="mt-5 max-w-xl text-base sm:text-lg text-muted-foreground leading-relaxed"
                                data-testid="hero-sub"
                            >
                                Upload a photo or paste your prescription.
                                Get clear, plain-language instructions, risk
                                warnings, and voice narration in 10 Indian
                                languages. Ask follow-up questions like a real
                                conversation.
                            </p>
                            <div className="mt-7 flex flex-wrap gap-3">
                                <Link to="/analyze">
                                    <Button
                                        size="lg"
                                        className="h-12 sm:h-14 px-5 sm:px-6 rounded-2xl text-base sm:text-lg font-semibold"
                                        data-testid="hero-cta-analyze"
                                    >
                                        Analyze a prescription
                                        <ArrowRight className="ml-1 h-5 w-5" />
                                    </Button>
                                </Link>
                                <Link
                                    to={`/prescription/${samples[0]?.id || 'sample-diabetes-bp'}`}
                                >
                                    <Button
                                        size="lg"
                                        variant="secondary"
                                        className="h-12 sm:h-14 px-5 sm:px-6 rounded-2xl text-base sm:text-lg font-semibold"
                                        data-testid="hero-cta-sample"
                                    >
                                        See a live example
                                    </Button>
                                </Link>
                            </div>

                            <div
                                className="mt-7 flex flex-wrap items-center gap-2"
                                data-testid="hero-lang-strip"
                            >
                                <span className="text-xs text-muted-foreground mr-1">
                                    Speaks:
                                </span>
                                {LANG_PREVIEW.map((l) => (
                                    <span
                                        key={l.code}
                                        lang={l.code}
                                        className="rounded-full border bg-card px-3 py-1 text-sm"
                                        data-testid={`hero-lang-${l.code}`}
                                    >
                                        {l.native}
                                    </span>
                                ))}
                            </div>
                        </div>

                        <div className="lg:col-span-5">
                            <BeforeAfterPreview />
                        </div>
                    </div>
                </div>
            </section>

            {/* HOW IT WORKS */}
            <section
                className="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8 py-12"
                data-testid="how-it-works"
            >
                <h2 className="font-display text-2xl sm:text-3xl font-semibold tracking-tight">
                    How it works
                </h2>
                <p className="mt-1 text-muted-foreground">
                    Three simple steps from confusion to clarity.
                </p>
                <div className="mt-6 grid gap-4 sm:grid-cols-3">
                    <Step
                        n={1}
                        icon={<Camera className="h-5 w-5" />}
                        title="Upload or paste"
                        body="Snap a photo of the doctor's note or paste typed prescription text. Works on any phone."
                    />
                    <Step
                        n={2}
                        icon={<Languages className="h-5 w-5" />}
                        title="Pick your language"
                        body="Choose from 10 Indian languages. Native scripts are rendered beautifully."
                    />
                    <Step
                        n={3}
                        icon={<Volume2 className="h-5 w-5" />}
                        title="Listen & ask"
                        body="Hear easy, 5th-grade-level instructions. Ask follow-up questions like 'Can I take with food?'"
                    />
                </div>
            </section>

            {/* TRUST STRIP */}
            <section
                className="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8 py-6"
                data-testid="trust-strip"
            >
                <Card className="rounded-2xl p-5">
                    <div className="grid gap-4 sm:grid-cols-4">
                        <Trust
                            icon={<ShieldAlert className="h-5 w-5 text-accent" />}
                            t="Risk checks"
                            s="Dangerous combinations & food cautions"
                        />
                        <Trust
                            icon={<Languages className="h-5 w-5 text-accent" />}
                            t="10 Indian languages"
                            s="Native script rendering"
                        />
                        <Trust
                            icon={<Volume2 className="h-5 w-5 text-accent" />}
                            t="Voice narration"
                            s="For low-literacy & elderly users"
                        />
                        <Trust
                            icon={<MessageCircle className="h-5 w-5 text-accent" />}
                            t="Conversational"
                            s="Ask any follow-up question"
                        />
                    </div>
                </Card>
            </section>

            {/* SAMPLE GALLERY */}
            <section
                className="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8 py-12"
                data-testid="sample-gallery"
            >
                <div className="flex items-end justify-between gap-4">
                    <div>
                        <h2 className="font-display text-2xl sm:text-3xl font-semibold tracking-tight">
                            Try a real example
                        </h2>
                        <p className="mt-1 text-muted-foreground">
                            One-tap demos that work even without an internet
                            doctor — pre-analyzed for instant clarity.
                        </p>
                    </div>
                </div>
                <div className="mt-6 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
                    {samples.map((s, i) => (
                        <Link
                            key={s.id}
                            to={`/prescription/${s.id}`}
                            data-testid={`sample-gallery-item-${i}`}
                        >
                            <Card className="group h-full rounded-2xl p-5 hover:-translate-y-0.5 hover:shadow-lg transition-[box-shadow,transform] duration-200">
                                <div className="flex items-center gap-2 text-xs uppercase tracking-wide text-muted-foreground">
                                    <FileText className="h-3.5 w-3.5" />
                                    Sample
                                </div>
                                <h3 className="mt-2 text-lg font-semibold leading-snug">
                                    {s.title}
                                </h3>
                                <div className="mt-3 flex flex-wrap gap-2 text-xs">
                                    <span className="rounded-full bg-secondary px-2.5 py-1">
                                        {s.medicine_count} medicines
                                    </span>
                                    <span className="rounded-full bg-secondary px-2.5 py-1">
                                        {s.risk_count} risks flagged
                                    </span>
                                </div>
                                <div className="mt-4 inline-flex items-center gap-1 text-sm text-primary group-hover:underline">
                                    Open analysis
                                    <ArrowRight className="h-4 w-4" />
                                </div>
                            </Card>
                        </Link>
                    ))}
                </div>
            </section>
        </div>
    );
}

function Step({ n, icon, title, body }) {
    return (
        <Card
            className="relative rounded-2xl p-5"
            data-testid={`how-step-${n}`}
        >
            <div className="flex items-center gap-3">
                <span className="flex h-9 w-9 items-center justify-center rounded-xl bg-primary/10 text-primary">
                    {icon}
                </span>
                <span className="text-xs uppercase tracking-wider text-muted-foreground">
                    Step {n}
                </span>
            </div>
            <h3 className="mt-3 text-lg font-semibold">{title}</h3>
            <p className="mt-1 text-sm text-muted-foreground leading-relaxed">
                {body}
            </p>
        </Card>
    );
}

function Trust({ icon, t, s }) {
    return (
        <div className="flex items-start gap-3">
            <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-accent/15">
                {icon}
            </div>
            <div>
                <div className="text-sm font-semibold">{t}</div>
                <div className="text-xs text-muted-foreground">{s}</div>
            </div>
        </div>
    );
}

function BeforeAfterPreview() {
    return (
        <div
            className="grid grid-cols-2 gap-3 rounded-2xl border bg-card p-3 shadow-sm"
            data-testid="hero-preview"
        >
            <div className="paper-surface rounded-xl border p-3 sm:p-4">
                <div className="text-[10px] uppercase tracking-wider text-muted-foreground">
                    Before
                </div>
                <div className="mt-2 space-y-1.5 font-mono text-[11px] leading-tight text-foreground/80">
                    <div>Tab. METFORMIN 500mg 1-0-1 x 30d</div>
                    <div>Tab. TELMI 40mg 1-0-0 BBF x 30d</div>
                    <div>Tab. AMLOD 5mg 0-0-1 HS x 30d</div>
                    <div>Cap. PANTO 40mg 1-0-0 ES x 14d</div>
                    <div>Tab. ATORV 10mg 0-0-1 HS x 30d</div>
                    <div>Syp. DIGENE 10ml SOS</div>
                    <div className="text-[10px] text-muted-foreground">
                        Avoid grapefruit. Low salt diet.
                    </div>
                </div>
            </div>
            <div className="rounded-xl border bg-card p-3 sm:p-4">
                <div className="text-[10px] uppercase tracking-wider text-primary">
                    After
                </div>
                <div className="mt-2 space-y-2.5 text-[11px] leading-snug">
                    <div className="rounded-lg border bg-secondary/40 p-2">
                        <div className="text-xs font-semibold">
                            Metformin 500mg
                        </div>
                        <div className="text-[11px] text-muted-foreground">
                            1 in morning, 1 at night, after food. Controls
                            blood sugar.
                        </div>
                    </div>
                    <div className="rounded-lg border bg-secondary/40 p-2">
                        <div className="text-xs font-semibold">
                            Atorvastatin 10mg
                        </div>
                        <div className="text-[11px] text-muted-foreground">
                            1 at bedtime. Lowers cholesterol. Avoid grapefruit
                            juice.
                        </div>
                    </div>
                    <div className="rounded-lg border bg-[#FCE8E6] text-[#7A1F1A] p-2">
                        <div className="text-[11px] font-semibold">
                            ⚠ Grapefruit + Atorvastatin
                        </div>
                        <div className="text-[10px]">
                            Can cause muscle damage. Avoid completely.
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
}
