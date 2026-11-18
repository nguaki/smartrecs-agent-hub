# fire_event.py
import requests
import json
from shared.database import get_db

def fire_local_trigger():
    db = get_db()
    # Find the absolute latest lead
    latest = db.collection("leads").order_by("createdAt", direction="DESCENDING").limit(1).get()
    
    if not latest:
        print("📭 No leads found in database.")
        return

    doc = latest[0]
    data = doc.to_dict()
    
    print(f"🔥 Simulating Event for Lead: {data.get('userEmail')}")

    # Build the exact JSON payload that GCP sends
    event_payload = {
        "value": {
            "fields": {
                "userEmail": {"stringValue": data.get('userEmail')},
                "industry": {"stringValue": data.get('industry', 'Retail')},
                "raw_items": {
                    "arrayValue": {
                        "values": [
                            {"mapValue": {"fields": {
                                "name": {"stringValue": i['name']},
                                "brand": {"stringValue": i['brand']},
                                "description": {"stringValue": i['description']}
                            }}} for i in data.get('raw_items', [])
                        ]
                    }
                }
            }
        }
    }
    '''
    # Custom Headers that mimic a Cloud Event
    headers = {
        "Content-Type": "application/json",
        "ce-id": "12345",
        "ce-specversion": "1.0",
        "ce-type": "google.cloud.firestore.document.v1.created",
        "ce-source": f"projects/recommendation-machine-f393e/databases/(default)/documents/leads/{doc.id}"
    }
    '''
    # Custom Headers that mimic a Cloud Event correctly
    headers = {
        "Content-Type": "application/json",
        "ce-id": "12345",
        "ce-specversion": "1.0",
        "ce-type": "google.cloud.firestore.document.v1.created",
        # 'source' is the database
        "ce-source": "projects/recommendation-machine-f393e/databases/(default)", 
        # 'subject' is the document (This is what our new code looks for)
        "ce-subject": f"documents/leads/{doc.id}" 
    }

    # Send the signal to the local worker
    response = requests.post("http://localhost:8080", json=event_payload, headers=headers)
    print(f"📡 Worker Response: {response.status_code}")

if __name__ == "__main__":
    fire_local_trigger()