import { useState, useRef, useEffect } from 'react';
import { Card } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Send, Loader2 } from 'lucide-react';

const PRESETS = [
    { en: 'What if I skip this medicine?', icon: '⚠' },
    { en: 'Can I take with food?', icon: '🍽' },
    { en: 'Any side effects?', icon: '❓' },
    { en: 'How long do I take this?', icon: '⏳' },
    { en: 'Can I drink alcohol?', icon: '🍷' },
];

export default function ChatPanel({ history = [], onAsk, language, busy }) {
    const [q, setQ] = useState('');
    const endRef = useRef(null);

    useEffect(() => {
        endRef.current?.scrollIntoView({ behavior: 'smooth' });
    }, [history.length, busy]);

    function submit(text) {
        const v = (text ?? q).trim();
        if (!v || busy) return;
        onAsk(v);
        setQ('');
    }

    return (
        <Card className="rounded-2xl p-5" data-testid="chat-panel">
            <h3 className="text-base font-semibold">
                Ask about your prescription
            </h3>
            <p className="mt-1 text-xs text-muted-foreground">
                Answers come only from what your doctor wrote. Nothing
                invented.
            </p>
            <div
                className="mt-3 flex gap-2 overflow-x-auto pb-1 scrollbar-thin"
                data-testid="chat-presets"
            >
                {PRESETS.map((p, i) => (
                    <button
                        key={i}
                        type="button"
                        onClick={() => submit(p.en)}
                        disabled={busy}
                        className="shrink-0 h-10 rounded-full px-4 text-sm bg-secondary text-secondary-foreground hover:bg-secondary/70 border"
                        data-testid={`chat-preset-question-${i}`}
                    >
                        <span className="mr-1">{p.icon}</span>
                        {p.en}
                    </button>
                ))}
            </div>

            <div
                className="mt-3 max-h-[420px] space-y-3 overflow-y-auto"
                data-testid="chat-messages"
            >
                {history.length === 0 ? (
                    <p className="text-sm text-muted-foreground">
                        Ask anything about your prescription — in any of the
                        10 languages.
                    </p>
                ) : (
                    history.map((m, i) => (
                        <div
                            key={i}
                            className={
                                m.role === 'user'
                                    ? 'ml-auto max-w-[85%] rounded-2xl bg-primary text-primary-foreground px-4 py-2.5 text-sm'
                                    : 'mr-auto max-w-[85%] rounded-2xl bg-secondary text-secondary-foreground px-4 py-2.5 text-sm'
                            }
                            lang={m.language || language}
                            data-testid={`chat-message-${i}`}
                        >
                            {m.content}
                        </div>
                    ))
                )}
                {busy && (
                    <div className="mr-auto max-w-[85%] rounded-2xl bg-secondary text-secondary-foreground px-4 py-2.5 text-sm inline-flex items-center gap-2">
                        <Loader2 className="h-4 w-4 animate-spin" />
                        Thinking…
                    </div>
                )}
                <div ref={endRef} />
            </div>

            <form
                className="mt-3 flex gap-2"
                onSubmit={(e) => {
                    e.preventDefault();
                    submit();
                }}
            >
                <Input
                    value={q}
                    onChange={(e) => setQ(e.target.value)}
                    placeholder="Type a question…"
                    className="h-11 rounded-xl"
                    data-testid="chat-input"
                    disabled={busy}
                />
                <Button
                    type="submit"
                    className="h-11 rounded-xl px-4"
                    disabled={busy || !q.trim()}
                    data-testid="chat-send-button"
                >
                    {busy ? (
                        <Loader2 className="h-4 w-4 animate-spin" />
                    ) : (
                        <Send className="h-4 w-4" />
                    )}
                </Button>
            </form>
        </Card>
    );
}
