# Data models (internal format, validation)
# models.py

from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class InternalOrder:
    """Standard internal format for interoperability."""
    order_id: str
    customer_id: str
    amount: float
    currency: str
    order_date: str
    role: str  # "client" or "admin"
    source_api_version: str  # "v1" or "v2"
    raw_input: dict  # Keep original for traceability