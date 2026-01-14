 # Traceability logging
# utils/log_trace.py
import json
from datetime import datetime

LOG_FILE = "traceability.log"

def log_request(order):
    entry = {
        "timestamp": datetime.now().isoformat(),
        "order_id": order.order_id,
        "customer_id": order.customer_id,
        "amount": order.amount,
        "role": order.role,
        "source_api": order.source_api_version,
        "internal_format": order.__dict__
    }
    
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")