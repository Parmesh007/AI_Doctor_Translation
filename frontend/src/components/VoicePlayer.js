import { useEffect, useMemo, useState } from 'react';
import { Card } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Slider } from '@/components/ui/slider';
import {
    Play,
    Pause,
    StopCircle,
    RotateCcw,
    Volume2,
    VolumeX,
} from 'lucide-react';
import {
    speakSequence,
    stopSpeaking,
    pauseSpeaking,
    resumeSpeaking,
    isSpeechSupported,
    buildNarrationChunks,
    listVoices,
} from '@/lib/voice';
import { toast } from 'sonner';

const SPEEDS = [0.75, 1, 1.25];

export default function VoicePlayer({
    analysis,
    language,
    speech,
    speakingId,
    onSpeakingIdChange,
}) {
    const [rate, setRate] = useState(1);
    const [playing, setPlaying] = useState(false);
    const [paused, setPaused] = useState(false);
    const [voiceCount, setVoiceCount] = useState(0);
    const supported = isSpeechSupported();

    useEffect(() => {
        if (!supported) return;
        const update = () => setVoiceCount(listVoices().length);
        update();
        window.speechSynthesis.onvoiceschanged = update;
        return () => {
            stopSpeaking();
            onSpeakingIdChange && onSpeakingIdChange(null);
            setPlaying(false);
        };
        // eslint-disable-next-line react-hooks/exhaustive-deps
    }, []);

    const chunks = useMemo(
        () => buildNarrationChunks(analysis),
        [analysis],
    );

    function play() {
        if (!supported) {
            toast.error('Your browser does not support speech.');
            return;
        }
        if (!chunks.length) return;
        setPlaying(true);
        setPaused(false);
        speakSequence(chunks, {
            lang: speech || 'en-IN',
            rate,
            onIndex: (id) => onSpeakingIdChange && onSpeakingIdChange(id),
            onEnd: () => {
                setPlaying(false);
                setPaused(false);
                onSpeakingIdChange && onSpeakingIdChange(null);
            },
            onError: (e) => {
                setPlaying(false);
                setPaused(false);
                onSpeakingIdChange && onSpeakingIdChange(null);
                if (e?.error !== 'interrupted')
                    toast.error('Voice error', {
                        description: e?.error || String(e),
                    });
            },
        });
    }

    function togglePause() {
        if (!playing) return;
        if (paused) {
            resumeSpeaking();
            setPaused(false);
        } else {
            pauseSpeaking();
            setPaused(true);
        }
    }
    function stop() {
        stopSpeaking();
        setPlaying(false);
        setPaused(false);
        onSpeakingIdChange && onSpeakingIdChange(null);
    }
    function restart() {
        stop();
        setTimeout(play, 100);
    }

    return (
        <Card className="rounded-2xl p-5" data-testid="voice-player">
            <div className="flex items-center justify-between gap-2">
                <div className="flex items-center gap-2">
                    {supported ? (
                        <Volume2 className="h-4 w-4 text-primary" />
                    ) : (
                        <VolumeX className="h-4 w-4 text-muted-foreground" />
                    )}
                    <h3 className="text-base font-semibold">Listen</h3>
                </div>
                <span className="text-xs text-muted-foreground">
                    {chunks.length} sections
                </span>
            </div>
            {!supported ? (
                <p className="mt-2 text-sm text-muted-foreground">
                    Voice playback is not supported in this browser.
                </p>
            ) : (
                <>
                    {!playing ? (
                        <Button
                            onClick={play}
                            disabled={!chunks.length}
                            className="mt-3 h-12 sm:h-14 w-full rounded-2xl text-base sm:text-lg font-semibold"
                            data-testid="voice-play-button"
                        >
                            <Play className="mr-2 h-5 w-5" />
                            Play in {language?.toUpperCase()}
                        </Button>
                    ) : (
                        <div className="mt-3 grid grid-cols-2 gap-3">
                            <Button
                                variant="secondary"
                                className="h-11 rounded-xl"
                                onClick={togglePause}
                                data-testid="voice-pause-button"
                            >
                                {paused ? (
                                    <>
                                        <Play className="mr-2 h-4 w-4" />
                                        Resume
                                    </>
                                ) : (
                                    <>
                                        <Pause className="mr-2 h-4 w-4" />
                                        Pause
                                    </>
                                )}
                            </Button>
                            <Button
                                variant="secondary"
                                className="h-11 rounded-xl"
                                onClick={stop}
                                data-testid="voice-stop-button"
                            >
                                <StopCircle className="mr-2 h-4 w-4" />
                                Stop
                            </Button>
                        </div>
                    )}
                    <div className="mt-3 flex items-center justify-between gap-3">
                        <Button
                            variant="ghost"
                            size="sm"
                            onClick={restart}
                            data-testid="voice-restart-button"
                        >
                            <RotateCcw className="mr-1 h-4 w-4" />
                            Restart
                        </Button>
                        <div className="flex items-center gap-2">
                            {SPEEDS.map((s) => (
                                <button
                                    key={s}
                                    onClick={() => setRate(s)}
                                    className={
                                        'h-8 rounded-full px-3 text-xs font-medium border transition-colors ' +
                                        (rate === s
                                            ? 'bg-primary text-primary-foreground border-primary'
                                            : 'bg-card border-border hover:bg-secondary')
                                    }
                                    data-testid={`voice-speed-${s}`}
                                >
                                    {s}x
                                </button>
                            ))}
                        </div>
                    </div>
                    <div className="mt-2 text-[11px] text-muted-foreground">
                        {voiceCount > 0
                            ? `${voiceCount} voices available in your browser`
                            : 'Loading voices…'}
                    </div>
                </>
            )}
        </Card>
    );
}
