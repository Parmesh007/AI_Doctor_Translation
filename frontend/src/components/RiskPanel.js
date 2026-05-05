import { Card } from '@/components/ui/card';
import { ShieldAlert, AlertTriangle, Info } from 'lucide-react';

const LEVEL_STYLES = {
    danger: {
        wrap: 'bg-[#FCE8E6] text-[#7A1F1A] border-[#F6B8B3]',
        icon: <ShieldAlert className="h-4 w-4" />,
        label: 'Danger',
    },
    caution: {
        wrap: 'bg-[#FFF4D6] text-[#6B4A12] border-[#F2D08A]',
        icon: <AlertTriangle className="h-4 w-4" />,
        label: 'Caution',
    },
    info: {
        wrap: 'bg-[#E8F1FF] text-[#163E73] border-[#B9D3FF]',
        icon: <Info className="h-4 w-4" />,
        label: 'Note',
    },
};

export default function RiskPanel({ risks = [], language }) {
    if (!risks.length) {
        return (
            <Card
                className="rounded-2xl p-5"
                data-testid="risk-panel"
            >
                <h3 className="mb-1 text-base font-semibold">
                    Safety check
                </h3>
                <p className="text-sm text-muted-foreground">
                    No notable risks were flagged.
                </p>
            </Card>
        );
    }
    return (
        <Card
            className="rounded-2xl p-5"
            data-testid="risk-panel"
        >
            <h3 className="mb-3 text-base font-semibold">Safety check</h3>
            <div className="space-y-2" lang={language}>
                {risks.map((r, i) => {
                    const style =
                        LEVEL_STYLES[r.level] || LEVEL_STYLES.info;
                    return (
                        <div
                            key={i}
                            className={
                                'rounded-xl border p-3 ' + style.wrap
                            }
                            data-testid={`risk-chip-${r.level || 'info'}-${i}`}
                        >
                            <div className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wide">
                                {style.icon}
                                {style.label}
                            </div>
                            <div className="mt-1 text-sm sm:text-base font-medium">
                                {r.title}
                            </div>
                            {r.explanation_simple && (
                                <p className="mt-1 text-xs sm:text-sm leading-relaxed">
                                    {r.explanation_simple}
                                </p>
                            )}
                        </div>
                    );
                })}
            </div>
        </Card>
    );
}
