import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { listPrescriptions, getSamples } from '@/lib/api';
import { Card } from '@/components/ui/card';
import { Skeleton } from '@/components/ui/skeleton';
import { Button } from '@/components/ui/button';
import { ArrowRight, FileText, Sparkles } from 'lucide-react';

export default function Saved() {
    const [user, setUser] = useState([]);
    const [samples, setSamples] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        Promise.all([
            listPrescriptions(false).catch(() => []),
            getSamples().catch(() => []),
        ])
            .then(([u, s]) => {
                setUser(u);
                setSamples(s);
            })
            .finally(() => setLoading(false));
    }, []);

    return (
        <div
            className="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8 py-8 sm:py-12"
            data-testid="page-saved"
        >
            <div className="mb-6">
                <h1 className="font-display text-3xl sm:text-4xl font-semibold tracking-tight">
                    Saved prescriptions
                </h1>
                <p className="mt-1 text-muted-foreground">
                    Recently analyzed and built-in samples — all stored
                    locally to this demo.
                </p>
            </div>

            <section
                className="mb-10"
                data-testid="saved-user-section"
            >
                <div className="mb-3 flex items-center justify-between">
                    <h2 className="font-display text-xl font-semibold">
                        Your prescriptions
                    </h2>
                    <Link to="/analyze">
                        <Button size="sm" data-testid="saved-new-btn">
                            <Sparkles className="mr-1 h-4 w-4" />
                            Analyze a new one
                        </Button>
                    </Link>
                </div>
                {loading ? (
                    <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
                        {[0, 1, 2].map((i) => (
                            <Skeleton key={i} className="h-28 rounded-2xl" />
                        ))}
                    </div>
                ) : user.length === 0 ? (
                    <Card className="rounded-2xl p-6 text-sm text-muted-foreground">
                        Nothing analyzed yet. Try{' '}
                        <Link
                            to="/analyze"
                            className="text-primary underline"
                        >
                            analyzing a prescription
                        </Link>
                        .
                    </Card>
                ) : (
                    <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
                        {user.map((p, i) => (
                            <RxCard
                                key={p.id}
                                p={p}
                                index={i}
                                testidPrefix="saved-user-item"
                            />
                        ))}
                    </div>
                )}
            </section>

            <section data-testid="saved-samples-section">
                <h2 className="mb-3 font-display text-xl font-semibold">
                    Sample prescriptions
                </h2>
                <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
                    {samples.map((p, i) => (
                        <RxCard
                            key={p.id}
                            p={p}
                            index={i}
                            testidPrefix="saved-sample-item"
                        />
                    ))}
                </div>
            </section>
        </div>
    );
}

function RxCard({ p, index, testidPrefix }) {
    return (
        <Link
            to={`/prescription/${p.id}`}
            data-testid={`${testidPrefix}-${index}`}
        >
            <Card className="group h-full rounded-2xl p-5 hover:-translate-y-0.5 hover:shadow-lg transition-[box-shadow,transform] duration-200">
                <div className="flex items-center gap-2 text-xs uppercase tracking-wide text-muted-foreground">
                    <FileText className="h-3.5 w-3.5" />
                    {p.is_sample ? 'Sample' : 'Yours'} • {p.raw_input_type}
                </div>
                <h3 className="mt-2 text-lg font-semibold leading-snug">
                    {p.title || 'Prescription'}
                </h3>
                <div className="mt-3 flex flex-wrap gap-2 text-xs">
                    <span className="rounded-full bg-secondary px-2.5 py-1">
                        {p.medicine_count} medicines
                    </span>
                    <span className="rounded-full bg-secondary px-2.5 py-1">
                        {p.risk_count} risks
                    </span>
                </div>
                <div className="mt-4 inline-flex items-center gap-1 text-sm text-primary group-hover:underline">
                    Open
                    <ArrowRight className="h-4 w-4" />
                </div>
            </Card>
        </Link>
    );
}
