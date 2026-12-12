import functions_framework
import time
from google.cloud import firestore
from functions.lead_hospitality.main import send_welcome_email, send_mini_model_email

# Initialize DB globally
db = firestore.Client(project="recommendation-machine-f393e")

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