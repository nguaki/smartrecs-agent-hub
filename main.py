import functions_framework
import time
from google.cloud import firestore

# SHARED HUB IMPORTS
from functions.lead_hospitality.main import send_welcome_email, send_mini_model_email

# Initialize Firestore
db = firestore.Client(project="recommendation-machine-f393e")

@functions_framework.cloud_event
def handle_new_lead(cloud_event):
    """
    APEX STABILITY VERSION: No Proto Imports.
    Triggered by: Firestore 'leads' collection creation.
    """
    # 1. The cloud_event.data is already a dictionary in 2nd Gen Python functions
    payload = cloud_event.data
    
    # 2. Extract Document ID from the event metadata
    # source: "projects/recommendation-machine-f393e/databases/(default)/documents/leads/XYZ"
    resource_path = cloud_event["source"]
    doc_id = resource_path.split("/")[-1]

    # 3. Safely parse fields (Handling Google's Value-Typed Map)
    fields = payload.get("value", {}).get("fields", {})
    
    # Extraction Helpers (Handling the .string_value logic manually for stability)
    def get_val(f_name):
        field = fields.get(f_name, {})
        return field.get("stringValue")

    user_email = get_val("userEmail")
    industry = get_val("industry") or "Retail"

    # Parse raw_items list
    raw_items_proto = fields.get('raw_items', {}).get('arrayValue', {}).get('values', [])
    raw_items = []
    for item in raw_items_proto:
        # Each item is a map with keys name, brand, description
        m_fields = item.get('mapValue', {}).get('fields', {})
        raw_items.append({
            "name": m_fields.get('name', {}).get('stringValue', ''),
            "brand": m_fields.get('brand', {}).get('stringValue', ''),
            "description": m_fields.get('description', {}).get('stringValue', ''),
        })

    if not user_email:
        print("⚠️ [ABORT] Event received but userEmail is missing.")
        return

    print(f"🚀 [SENTINEL AGENT] Logic Triggered for {user_email}.")

    # --- STAGE 1: HOSPITALITY ---
    if send_welcome_email(user_email, industry):
        db.collection("leads").document(doc_id).update({
            "hospitality_notified": True,
            "hospitality_notified_time": firestore.SERVER_TIMESTAMP
        })
        print(f"✅ [SUCCESS] Hospitality dispatched to {user_email}")

        # COOLDOWN for SMTP Deliverability
        time.sleep(5)

        # --- STAGE 2: THE BRAIN ---
        if send_mini_model_email(user_email, industry, raw_items):
            db.collection("leads").document(doc_id).update({
                "mini_model_notified": True,
                "mini_model_notified_time": firestore.SERVER_TIMESTAMP
            })
            print(f"🏁 [SUCCESS] Intelligence Matrix delivered to {user_email}")