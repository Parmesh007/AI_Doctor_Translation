// Web Speech API wrapper for multilingual narration with speed + queue + highlight.

let currentUtterance = null;
let currentQueue = [];
let currentIndex = 0;
let onIndexChange = null;
let onEnd = null;
let currentLang = 'en-IN';
let currentRate = 1;

export function isSpeechSupported() {
    return (
        typeof window !== 'undefined' &&
        'speechSynthesis' in window &&
        typeof window.SpeechSynthesisUtterance !== 'undefined'
    );
}

export function listVoices() {
    if (!isSpeechSupported()) return [];
    return window.speechSynthesis.getVoices() || [];
}

export function pickVoiceFor(langCode) {
    const voices = listVoices();
    if (!voices.length) return null;
    // Prefer exact lang (e.g. hi-IN). Fall back to language family (hi).
    const exact = voices.find((v) => v.lang === langCode);
    if (exact) return exact;
    const base = langCode.split('-')[0];
    const family = voices.find((v) => v.lang && v.lang.startsWith(base));
    return family || null;
}

function speakChunk(text, lang, rate, onChunkDone, onError) {
    if (!isSpeechSupported()) {
        onError && onError(new Error('Browser does not support speech synthesis'));
        return null;
    }
    const utt = new window.SpeechSynthesisUtterance(text);
    utt.lang = lang;
    utt.rate = rate;
    const voice = pickVoiceFor(lang);
    if (voice) utt.voice = voice;
    utt.onend = () => onChunkDone && onChunkDone();
    utt.onerror = (e) => onError && onError(e);
    window.speechSynthesis.speak(utt);
    return utt;
}

export function stopSpeaking() {
    if (!isSpeechSupported()) return;
    window.speechSynthesis.cancel();
    currentQueue = [];
    currentIndex = 0;
    currentUtterance = null;
    onIndexChange = null;
    onEnd = null;
}

export function pauseSpeaking() {
    if (!isSpeechSupported()) return;
    window.speechSynthesis.pause();
}
export function resumeSpeaking() {
    if (!isSpeechSupported()) return;
    window.speechSynthesis.resume();
}
export function isPaused() {
    if (!isSpeechSupported()) return false;
    return window.speechSynthesis.paused;
}
export function isSpeaking() {
    if (!isSpeechSupported()) return false;
    return (
        window.speechSynthesis.speaking || window.speechSynthesis.pending
    );
}

/**
 * speakSequence(chunks, opts)
 *  chunks: [{ id, text }]  - id is something the UI can highlight (e.g. medicine index)
 *  opts.lang, opts.rate, opts.onIndex(id), opts.onEnd()
 */
export function speakSequence(chunks, opts = {}) {
    if (!isSpeechSupported()) {
        opts.onError && opts.onError(new Error('Speech not supported'));
        return;
    }
    stopSpeaking();
    currentQueue = chunks.filter((c) => c && c.text && c.text.trim());
    currentIndex = 0;
    onIndexChange = opts.onIndex;
    onEnd = opts.onEnd;
    currentLang = opts.lang || 'en-IN';
    currentRate = opts.rate || 1;

    const next = () => {
        if (currentIndex >= currentQueue.length) {
            const cb = onEnd;
            stopSpeaking();
            cb && cb();
            return;
        }
        const c = currentQueue[currentIndex];
        onIndexChange && onIndexChange(c.id);
        currentUtterance = speakChunk(
            c.text,
            currentLang,
            currentRate,
            () => {
                currentIndex += 1;
                next();
            },
            (e) => {
                opts.onError && opts.onError(e);
            },
        );
    };
    next();
}

/** Build narration chunks from analysis JSON for sequential reading */
export function buildNarrationChunks(analysis) {
    if (!analysis) return [];
    const out = [];
    if (analysis.overall_summary_simple) {
        out.push({
            id: 'summary',
            label: 'Summary',
            text: analysis.overall_summary_simple,
        });
    }
    (analysis.medicines || []).forEach((m, i) => {
        const parts = [];
        if (m.name) parts.push(m.name);
        if (m.dose) parts.push(m.dose);
        if (m.purpose_simple) parts.push('. ' + m.purpose_simple);
        if (m.instruction_simple) parts.push(' ' + m.instruction_simple);
        if (m.food_interaction_simple)
            parts.push(' ' + m.food_interaction_simple);
        if (m.skip_consequence_simple)
            parts.push(' ' + m.skip_consequence_simple);
        out.push({
            id: `medicine-${i}`,
            label: m.name,
            text: parts.join(' '),
        });
    });
    (analysis.risks || []).forEach((r, i) => {
        out.push({
            id: `risk-${i}`,
            label: r.title,
            text: `${r.level === 'danger' ? 'Important warning. ' : r.level === 'caution' ? 'Caution. ' : 'Note. '}${r.title}. ${r.explanation_simple || ''}`,
        });
    });
    return out;
}
