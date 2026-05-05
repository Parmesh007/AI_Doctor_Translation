from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional
import uuid

from pydantic import BaseModel, Field, ConfigDict


def _now() -> datetime:
    return datetime.now(timezone.utc)


class AnalyzeRequest(BaseModel):
    image_base64: Optional[str] = None
    text: Optional[str] = None
    language: str = Field(default="en", description="Output language code (en, hi, ta, te, bn, mr, kn, gu, ml, pa)")
    title: Optional[str] = None  # User-friendly label


class TranslateRequest(BaseModel):
    language: str


class ChatRequest(BaseModel):
    question: str
    language: str = "en"


class MedicineDetail(BaseModel):
    model_config = ConfigDict(extra="allow")
    name: str
    brand_or_generic: Optional[str] = None
    dose: Optional[str] = None
    form: Optional[str] = None
    frequency: Optional[str] = None
    timing: Optional[str] = None
    duration: Optional[str] = None
    purpose_simple: Optional[str] = None
    instruction_simple: Optional[str] = None
    skip_consequence_simple: Optional[str] = None
    food_interaction_simple: Optional[str] = None


class RiskItem(BaseModel):
    model_config = ConfigDict(extra="allow")
    level: str
    title: str
    explanation_simple: str


class Analysis(BaseModel):
    model_config = ConfigDict(extra="allow")
    patient: Optional[Dict[str, Any]] = None
    doctor: Optional[Dict[str, Any]] = None
    diagnosis: List[str] = Field(default_factory=list)
    medicines: List[Dict[str, Any]] = Field(default_factory=list)
    overall_summary_simple: Optional[str] = None
    risks: List[Dict[str, Any]] = Field(default_factory=list)
    general_advice_simple: List[str] = Field(default_factory=list)
    unreadable: bool = False
    notes: Optional[str] = None


class Prescription(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: Optional[str] = None
    user_id: Optional[str] = None  # null = anonymous (Phase 2)
    raw_input_type: str = "text"  # "image" | "text"
    original_text: Optional[str] = None
    image_b64_thumb: Optional[str] = None  # downscaled preview
    base_language: str = "en"  # language the analysis was first stored in
    analysis: Dict[str, Any] = Field(default_factory=dict)
    translations: Dict[str, Dict[str, Any]] = Field(default_factory=dict)  # lang_code -> Analysis dict
    chat_history: List[Dict[str, Any]] = Field(default_factory=list)  # {role, content, language, ts}
    is_sample: bool = False
    created_at: datetime = Field(default_factory=_now)
    updated_at: datetime = Field(default_factory=_now)


class PrescriptionSummary(BaseModel):
    id: str
    title: Optional[str]
    base_language: str
    raw_input_type: str
    medicine_count: int
    risk_count: int
    is_sample: bool
    created_at: datetime
