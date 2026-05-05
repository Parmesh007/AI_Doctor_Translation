export const SUPPORTED_LANGUAGES = [
    { code: 'en', name: 'English',   native: 'English',     speech: 'en-IN' },
    { code: 'hi', name: 'Hindi',     native: 'हिन्दी',       speech: 'hi-IN' },
    { code: 'ta', name: 'Tamil',     native: 'தமிழ்',        speech: 'ta-IN' },
    { code: 'te', name: 'Telugu',    native: 'తెలుగు',       speech: 'te-IN' },
    { code: 'bn', name: 'Bengali',   native: 'বাংলা',         speech: 'bn-IN' },
    { code: 'mr', name: 'Marathi',   native: 'मराठी',         speech: 'mr-IN' },
    { code: 'kn', name: 'Kannada',   native: 'ಕನ್ನಡ',          speech: 'kn-IN' },
    { code: 'gu', name: 'Gujarati',  native: 'ગુજરાતી',      speech: 'gu-IN' },
    { code: 'ml', name: 'Malayalam', native: 'മലയാളം',       speech: 'ml-IN' },
    { code: 'pa', name: 'Punjabi',   native: 'ਪੰਜਾਬੀ',        speech: 'pa-IN' },
];
export const LANG_BY_CODE = Object.fromEntries(
    SUPPORTED_LANGUAGES.map((l) => [l.code, l]),
);
export function getLang(code) {
    return LANG_BY_CODE[code] || LANG_BY_CODE.en;
}
