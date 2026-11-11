import functions_framework
from google.cloudevents.data.firestore import DocumentEventData
from google.events.cloud.firestore.v1 import DocumentCreatedEvent

@functions_framework.cloud_event
def on_lead_created(cloud_event):
    """
    Step 1: The 24/7 Automatic Trigger
    This function wakes up instantly when a new lead is added to Firestore.
    """
    
    # 1. Parse the event data
    firestore_payload = DocumentCreatedEvent.decode(cloud_event.data)
    
    # 2. Extract the data from the new document
    # Note: Values in the event payload are wrapped in 'value' types
    new_doc_fields = firestore_payload.value.fields
    
    user_email = new_doc_fields.get('userEmail').string_value
    industry = new_doc_fields.get('industry').string_value
    
    # Logic for extracting your 'raw_items' list
    # We will expand this in Step 2 to call the LLM
    print(f"🔔 Event Triggered! New Lead from {user_email} in the {industry} industry.")
    print(f"Document ID: {cloud_event['source'].split('/')[-1]}")

    # TODO: Step 2: Generate 10x10 Matrix
    # TODO: Step 3: Send Email