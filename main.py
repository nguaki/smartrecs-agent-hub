'''
'''
'''
# main.py
import functions_framework
import time
import json
from google.cloud import firestore
from functions.lead_hospitality.main import send_welcome_email, send_mini_model_email

# Database connection remains global for performance (Warm Start)
db = firestore.Client(project="recommendation-machine-f393e")


@functions_framework.cloud_event
def handle_new_lead(cloud_event):
    """
    APEX EVENT HANDLER:
    Used in Development (Functions-Framework) and Production (GCP).
    """
    # 1. Parse Event Envelope
    # The framework handles the 'bytes vs dict' distinction for us locally
    payload = cloud_event.data
    
    # 2. Extract Document Metadata
    # Cloud Run/Functions source format: "projects/.../documents/leads/XYZ"
    resource_path = cloud_event.get("source", "")
    doc_id = resource_path.split("/")[-1] if resource_path else "unknown_id"

    # 3. Safe Parsing logic for Firestore Values
    fields = payload.get("value", {}).get("fields", {})
    
    def get_val(f_name):
        return fields.get(f_name, {}).get("stringValue")

    user_email = get_val("userEmail")
    industry = get_val("industry") or "Retail"

    # 4. Parse the 10-Item List
    raw_items_proto = fields.get('raw_items', {}).get('arrayValue', {}).get('values', [])
    raw_items = []
    for item in raw_items_proto:
        m_fields = item.get('mapValue', {}).get('fields', {})
        raw_items.append({
            "name": m_fields.get('name', {}).get('stringValue', ''),
            "brand": m_fields.get('brand', {}).get('stringValue', ''),
            "description": m_fields.get('description', {}).get('stringValue', ''),
        })

    if not user_email:
        print(f"⚠️ [ABORT] Lead {doc_id} processed, but userEmail was missing.")
        return

    print(f"🚀 [AGENT] Executing 2-Stage Analysis for: {user_email}")

    # --- STAGE 1: HOSPITALITY ---
    if send_welcome_email(user_email, industry):
        db.collection("leads").document(doc_id).update({
            "hospitality_notified": True,
            "hospitality_notified_time": firestore.SERVER_TIMESTAMP
        })
        print(f"✅ Stage 1 Complete: {user_email}")

        # Breather for SMTP
        time.sleep(3)

        # --- STAGE 2: MINI MODEL ---
        if send_mini_model_email(user_email, industry, raw_items):
            db.collection("leads").document(doc_id).update({
                "mini_model_notified": True,
                "mini_model_notified_time": firestore.SERVER_TIMESTAMP
            })
            print(f"🏁 Stage 2 Complete: {user_email}")
'''
'''
@functions_framework.cloud_event
def handle_new_lead(cloud_event):
    # --- 1. THE DATA SANITIZATION (The fix for your error) ---
    raw_data = cloud_event.data

    # If the data is bytes (Production), we must decode it into a dict
    if isinstance(raw_data, (bytes, str)):
        payload = json.loads(raw_data)
    else:
        payload = raw_data

    # Now 'payload' is guaranteed to be a dictionary, and .get() will work
    print(f"🚀 [AGENT] Received event. Data type is now: {type(payload)}")

    # --- 2. EXTRACT METADATA ---
    # In some Cloud Events, the source is in the 'source' field
    resource_path = cloud_event.get("source", "")
    doc_id = resource_path.split("/")[-1] if resource_path else "unknown_id"

    # --- 3. PARSE FIELDS (Your line 172) ---
    # This will now succeed!
    fields = payload.get("value", {}).get("fields", {})
    
    # helper for string extraction
    def get_val(f_name):
        f = fields.get(f_name, {})
        return f.get("stringValue")

    user_email = get_val("userEmail")
    industry = get_val("industry") or "Retail"

    # ... rest of your logic follows exactly as before ...
    # 4. Parse the 10-Item List
    raw_items_proto = fields.get('raw_items', {}).get('arrayValue', {}).get('values', [])
    raw_items = []
    for item in raw_items_proto:
        m_fields = item.get('mapValue', {}).get('fields', {})
        raw_items.append({
            "name": m_fields.get('name', {}).get('stringValue', ''),
            "brand": m_fields.get('brand', {}).get('stringValue', ''),
            "description": m_fields.get('description', {}).get('stringValue', ''),
        })

    if not user_email:
        print(f"⚠️ [ABORT] Lead {doc_id} processed, but userEmail was missing.")
        return

    print(f"🚀 [AGENT] Executing 2-Stage Analysis for: {user_email}")

    # --- STAGE 1: HOSPITALITY ---
    if send_welcome_email(user_email, industry):
        db.collection("leads").document(doc_id).update({
            "hospitality_notified": True,
            "hospitality_notified_time": firestore.SERVER_TIMESTAMP
        })
        print(f"✅ Stage 1 Complete: {user_email}")

        # Breather for SMTP
        time.sleep(3)

        # --- STAGE 2: MINI MODEL ---
        if send_mini_model_email(user_email, industry, raw_items):
            db.collection("leads").document(doc_id).update({
                "mini_model_notified": True,
                "mini_model_notified_time": firestore.SERVER_TIMESTAMP
            })
            print(f"🏁 Stage 2 Complete: {user_email}")

'''

import functions_framework
import time
from google.cloud import firestore
from functions.lead_hospitality.main import send_welcome_email, send_mini_model_email

# Initialize DB globally
db = firestore.Client(project="recommendation-machine-f393e")

'''
@functions_framework.cloud_event
def handle_new_lead(cloud_event):
    """
    STABLE CLOUD-NATIVE LOGIC:
    We ignore the binary 'data' payload and fetch the document 
    directly using the ID provided in the event metadata.
    """
    
    # 1. GET THE METADATA (This is always a stable string)
    # Example source: projects/.../databases/(default)/documents/leads/XYZ
    try:
        resource_path = cloud_event.get("source", "")
        doc_id = resource_path.split("/")[-1]
        print(f"🔔 Trigger received for Document ID: {doc_id}")
    except Exception as e:
        print(f"❌ [ABORT] Could not parse Document ID from metadata: {e}")
        return

    # 2. FETCH THE SOURCE OF TRUTH (The "Identity" Move)
    # We use the standard Firestore SDK to get the clean data
    doc_ref = db.collection("leads").document(doc_id)
    doc = doc_ref.get() # Synchronous call is fine in Cloud Functions

    if not doc.exists:
        print(f"⚠️ [ABORT] Document {doc_id} not found. Event might be a deletion.")
        return

    data = doc.to_dict()
    user_email = data.get("userEmail")
    industry = data.get("industry") or "Retail"
    raw_items = data.get("raw_items", [])

    if not user_email:
        print(f"⚠️ [ABORT] Lead {doc_id} found but 'userEmail' is missing.")
        return

    print(f"🚀 [SENTINEL AGENT] Beginning 2-Stage Automation for: {user_email}")

    # --- STAGE 1: HOSPITALITY ---
    if send_welcome_email(user_email, industry):
        # Atomic update in the database
        doc_ref.update({
            "hospitality_notified": True,
            "hospitality_notified_time": firestore.SERVER_TIMESTAMP
        })
        print(f"✅ Stage 1 Complete: {user_email}")

        # COOLDOWN for SMTP and Google Network sync
        time.sleep(5)

        # --- STAGE 2: THE MINI-MODEL BRAIN ---
        if send_mini_model_email(user_email, industry, raw_items):
            doc_ref.update({
                "mini_model_notified": True,
                "mini_model_notified_time": firestore.SERVER_TIMESTAMP
            })
            print(f"🏁 Stage 2 Complete: {user_email}")
        else:
            print(f"❌ Stage 2 Failed for: {user_email}")

'''

@functions_framework.cloud_event
def handle_new_lead(cloud_event):
    # 1. GET THE METADATA
    # In Eventarc, 'subject' contains the path to the specific document
    # Example subject: "documents/leads/ABC123XYZ"
    try:
        resource_subject = cloud_event.get("subject", "")
        
        if resource_subject:
            # Split the path and take the last element (the Doc ID)
            doc_id = resource_subject.split("/")[-1]
        else:
            # Fallback for local testing if subject is empty
            resource_source = cloud_event.get("source", "")
            doc_id = resource_source.split("/")[-1]
            
        print(f"🔔 Corrected Trigger for Document ID: {doc_id}")
    except Exception as e:
        print(f"❌ [ABORT] Could not parse metadata: {e}")
        return

    # 2. FETCH THE SOURCE OF TRUTH (Leads)
    doc_ref = db.collection("leads").document(doc_id)
    doc = doc_ref.get()

    if not doc.exists:
        # This print will now show the REAL ID if it fails
        print(f"⚠️ [ABORT] Document '{doc_id}' not found in 'leads' collection.")
        return

    # ... rest of your Stage 1 and Stage 2 logic ...
    data = doc.to_dict()
    user_email = data.get("userEmail")
    industry = data.get("industry") or "Retail"
    raw_items = data.get("raw_items", [])


    # --- STAGE 1: HOSPITALITY ---
    if send_welcome_email(user_email, industry):
        # Atomic update in the database
        doc_ref.update({
            "hospitality_notified": True,
            "hospitality_notified_time": firestore.SERVER_TIMESTAMP
        })
        print(f"✅ Stage 1 Complete: {user_email}")

        # COOLDOWN for SMTP and Google Network sync
        time.sleep(5)

        # --- STAGE 2: THE MINI-MODEL BRAIN ---
        if send_mini_model_email(user_email, industry, raw_items):
            doc_ref.update({
                "mini_model_notified": True,
                "mini_model_notified_time": firestore.SERVER_TIMESTAMP
            })
            print(f"🏁 Stage 2 Complete: {user_email}")
        else:
            print(f"❌ Stage 2 Failed for: {user_email}")