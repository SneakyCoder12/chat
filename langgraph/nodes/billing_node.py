import json, os
from pathlib import Path
DB = Path(__file__).parent.parent / "db" / "billing.json"
def get_billing_for_user(user_id):
    data = json.loads(DB.read_text())
    recs = [r for r in data if r.get("user_id")==str(user_id)]
    return recs  # list; answer_node will format
