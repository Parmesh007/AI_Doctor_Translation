from __future__ import annotations

from datetime import datetime
from typing import Any, Dict


def serialize_for_mongo(doc: Dict[str, Any]) -> Dict[str, Any]:
    """Recursively convert datetime to ISO strings for safe Mongo storage."""
    if isinstance(doc, dict):
        return {k: serialize_for_mongo(v) for k, v in doc.items()}
    if isinstance(doc, list):
        return [serialize_for_mongo(v) for v in doc]
    if isinstance(doc, datetime):
        return doc.isoformat()
    return doc


def deserialize_from_mongo(doc: Dict[str, Any]) -> Dict[str, Any]:
    """Convert ISO datetime strings back to datetime where applicable."""
    if not isinstance(doc, dict):
        return doc
    out: Dict[str, Any] = {}
    for k, v in doc.items():
        if k in ("created_at", "updated_at", "ts") and isinstance(v, str):
            try:
                out[k] = datetime.fromisoformat(v)
                continue
            except Exception:
                pass
        if isinstance(v, list):
            out[k] = [deserialize_from_mongo(x) if isinstance(x, dict) else x for x in v]
        elif isinstance(v, dict):
            out[k] = deserialize_from_mongo(v)
        else:
            out[k] = v
    return out
