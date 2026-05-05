import { useState } from 'react';
import { Card } from '@/components/ui/card';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { FileText, Sparkles } from 'lucide-react';

export default function BeforeAfterStrip({ rx, language }) {
    const [tab, setTab] = useState('before');
    const before =
        rx?.original_text ||
        "(image input — we couldn't keep the photo for storage reasons)";
    return (
        <Card
            className="rounded-2xl p-4"
            data-testid="before-after-strip"
        >
            <Tabs value={tab} onValueChange={setTab} data-testid="before-after">
                <TabsList className="grid w-full grid-cols-2">
                    <TabsTrigger
                        value="before"
                        data-testid="ba-tab-before"
                    >
                        <FileText className="mr-2 h-3.5 w-3.5" />
                        Before
                    </TabsTrigger>
                    <TabsTrigger
                        value="after"
                        data-testid="ba-tab-after"
                    >
                        <Sparkles className="mr-2 h-3.5 w-3.5" />
                        After
                    </TabsTrigger>
                </TabsList>
                <TabsContent
                    value="before"
                    className="mt-3"
                    data-testid="before-panel"
                >
                    {rx?.image_b64_thumb ? (
                        <img
                            src={
                                rx.image_b64_thumb.startsWith('data:')
                                    ? rx.image_b64_thumb
                                    : `data:image/jpeg;base64,${rx.image_b64_thumb}`
                            }
                            alt="Original prescription"
                            className="max-h-72 w-full rounded-xl border object-contain bg-card"
                        />
                    ) : (
                        <div className="paper-surface rounded-xl border p-3 text-xs leading-snug whitespace-pre-wrap min-h-32 text-foreground/80">
                            {before}
                        </div>
                    )}
                </TabsContent>
                <TabsContent
                    value="after"
                    className="mt-3"
                    data-testid="after-panel"
                >
                    <div
                        className="rounded-xl border bg-card p-3 text-sm leading-relaxed"
                        lang={language}
                    >
                        {rx?.translations?.[language]
                            ?.overall_summary_simple ||
                            rx?.analysis?.overall_summary_simple ||
                            'No summary.'}
                    </div>
                </TabsContent>
            </Tabs>
        </Card>
    );
}
