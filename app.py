  # Main Flask app (contains v1 and v2 endpoints)
# app.py

from flask import Flask, request, jsonify
from interop_api import InteropAdapter, BusinessRuleException

app = Flask(__name__)

# Simulated token-based role extraction (in reality, use JWT or auth header)
def get_role_from_token(token: str) -> str:
    # This is a mock: assume token format "client_xxx" or "admin_xxx"
    return "admin" if token.startswith("admin") else "client"

# ------------------ API v1 ------------------
@app.route('/api/v1/order', methods=['POST'])
def api_v1_order():
    token = request.headers.get('Authorization')
    if not token:
        return jsonify({"error": "Missing token"}), 401
    
    role = get_role_from_token(token)
    v1_data = request.get_json()
    
    try:
        # Convert to internal format
        internal_order = InteropAdapter.from_v1_format(v1_data, role)
        # Apply business rules
        result = InteropAdapter.apply_business_rules(internal_order)
        return jsonify(result), 200
    except BusinessRuleException as e:
        return jsonify({"status": "rejected", "reason": str(e)}), 403
    except Exception as e:
        return jsonify({"error": f"Processing failed: {str(e)}"}), 500

# ------------------ API v2 ------------------
@app.route('/api/v2/order', methods=['POST'])
def api_v2_order():
    token = request.headers.get('Authorization')
    if not token:
        return jsonify({"error": "Missing token"}), 401
    
    role = get_role_from_token(token)
    v2_data = request.get_json()
    
    try:
        internal_order = InteropAdapter.from_v2_format(v2_data, role)
        result = InteropAdapter.apply_business_rules(internal_order)
        return jsonify(result), 200
    except BusinessRuleException as e:
        return jsonify({"status": "rejected", "reason": str(e)}), 403
    except Exception as e:
        return jsonify({"error": f"Processing failed: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)