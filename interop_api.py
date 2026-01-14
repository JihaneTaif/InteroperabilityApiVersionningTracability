# Central adapter & business rules
# interop_api.py
from datetime import datetime  # <-- ADD THIS IMPORT
from models import InternalOrder
from utils.log_trace import log_request

class BusinessRuleException(Exception):
    pass

class InteropAdapter:
    """Central adapter: converts v1/v2 to internal format & applies business rules."""
    
    @staticmethod
    def from_v1_format(v1_data: dict, role: str) -> InternalOrder:
        """Convert v1 format to internal."""
        # Example v1 format: {"customer": "123", "order_amount": 100, "currency": "EUR"}
        return InternalOrder(
            order_id=v1_data.get("order_id", ""),
            customer_id=v1_data["customer"],
            amount=v1_data["order_amount"],
            currency=v1_data.get("currency", "EUR"),
            order_date=datetime.now().isoformat(),  # <-- datetime.now() needs import
            role=role,
            source_api_version="v1",
            raw_input=v1_data
        )
    
    @staticmethod
    def from_v2_format(v2_data: dict, role: str) -> InternalOrder:
        """Convert v2 format to internal."""
        # Example v2 format: {"client_id": "456", "total": 200, "devise": "USD"}
        return InternalOrder(
            order_id=v2_data.get("order_id", ""),
            customer_id=v2_data["client_id"],
            amount=v2_data["total"],
            currency=v2_data.get("devise", "EUR"),
            order_date=datetime.now().isoformat(),  # <-- datetime.now() needs import
            role=role,
            source_api_version="v2",
            raw_input=v2_data
        )
    
    @staticmethod
    def apply_business_rules(order: InternalOrder) -> dict:
        """
        Business rule:
        - client → max 5000
        - admin → unlimited
        """
        if order.role == "client" and order.amount > 5000:
            raise BusinessRuleException(f"Client cannot order more than 5000 {order.currency}")
        
        # Log for traceability
        log_request(order)
        
        return {
            "status": "accepted",
            "internal_order_id": order.order_id or f"INT-{datetime.now().timestamp()}",  # <-- Also here
            "message": f"Order from {order.source_api_version} processed for {order.role}"
        }