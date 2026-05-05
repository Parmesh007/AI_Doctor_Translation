import { Card } from '@/components/ui/card';
import { Pill, Clock, Calendar, AlertOctagon, Utensils } from 'lucide-react';

export default function MedicineCard({ med, index, speaking }) {
    return (
        <Card
            className={
                'rounded-2xl p-4 sm:p-5 transition-colors duration-150 ' +
                (speaking ? 'speaking-highlight' : '')
            }
            data-testid={`medicine-card-${index}`}
            data-state={speaking ? 'speaking' : undefined}
        >
            <div className="flex items-start justify-between gap-3">
                <div className="min-w-0">
                    <div className="flex items-center gap-2">
                        <Pill className="h-4 w-4 text-primary shrink-0" />
                        <h4
                            className="text-base sm:text-lg font-semibold leading-snug truncate"
                            data-testid={`medicine-name-${index}`}
                        >
                            {med.name || 'Medicine'}
                        </h4>
                    </div>
                    {med.purpose_simple && (
                        <p
                            className="mt-1 text-sm text-muted-foreground"
                            data-testid={`medicine-purpose-${index}`}
                        >
                            {med.purpose_simple}
                        </p>
                    )}
                </div>
                <div className="flex flex-col items-end gap-1">
                    {med.dose && (
                        <span className="shrink-0 rounded-full bg-secondary px-3 py-1 text-xs sm:text-sm font-medium">
                            {med.dose}
                        </span>
                    )}
                    {med.form && (
                        <span className="shrink-0 rounded-full bg-card border px-2.5 py-0.5 text-[11px] text-muted-foreground">
                            {med.form}
                        </span>
                    )}
                </div>
            </div>

            <div className="my-3 h-px bg-border" />

            <Section
                icon={<Clock className="h-4 w-4" />}
                label="How to take"
                text={
                    med.instruction_simple ||
                    [med.frequency, med.timing].filter(Boolean).join(', ')
                }
                testid={`medicine-instruction-${index}`}
            />
            {med.duration && (
                <Section
                    icon={<Calendar className="h-4 w-4" />}
                    label="Duration"
                    text={med.duration}
                    testid={`medicine-duration-${index}`}
                />
            )}
            {med.skip_consequence_simple && (
                <Section
                    icon={<AlertOctagon className="h-4 w-4" />}
                    label="If skipped"
                    text={med.skip_consequence_simple}
                    testid={`medicine-skip-${index}`}
                />
            )}
            {med.food_interaction_simple && (
                <Section
                    icon={<Utensils className="h-4 w-4" />}
                    label="Food / drink"
                    text={med.food_interaction_simple}
                    testid={`medicine-food-${index}`}
                />
            )}
        </Card>
    );
}

function Section({ icon, label, text, testid }) {
    if (!text) return null;
    return (
        <div className="mt-2.5">
            <div className="flex items-center gap-1.5 text-[11px] uppercase tracking-wide text-muted-foreground">
                {icon}
                {label}
            </div>
            <p
                className="mt-0.5 text-sm sm:text-base leading-relaxed"
                data-testid={testid}
            >
                {text}
            </p>
        </div>
    );
}
