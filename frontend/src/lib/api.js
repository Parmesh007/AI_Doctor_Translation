import axios from 'axios';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
export const API = `${BACKEND_URL}/api`;

export const api = axios.create({
    baseURL: API,
    headers: { 'Content-Type': 'application/json' },
});

export async function getLanguages() {
    const r = await api.get('/languages');
    return r.data.languages;
}
export async function getSamples() {
    const r = await api.get('/samples');
    return r.data.items;
}
export async function listPrescriptions(includeSamples = false) {
    const r = await api.get('/prescriptions', {
        params: { include_samples: includeSamples },
    });
    return r.data.items;
}
export async function getPrescription(id) {
    const r = await api.get(`/prescriptions/${id}`);
    return r.data;
}
export async function analyzePrescription({
    image_base64,
    text,
    language,
    title,
}) {
    const r = await api.post('/prescriptions/analyze', {
        image_base64,
        text,
        language,
        title,
    });
    return r.data;
}
export async function translatePrescription(id, language) {
    const r = await api.post(`/prescriptions/${id}/translate`, { language });
    return r.data;
}
export async function chatPrescription(id, question, language) {
    const r = await api.post(`/prescriptions/${id}/chat`, {
        question,
        language,
    });
    return r.data;
}
export async function deletePrescription(id) {
    const r = await api.delete(`/prescriptions/${id}`);
    return r.data;
}
