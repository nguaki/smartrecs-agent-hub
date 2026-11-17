'''
import time
from shared.database import get_db
from functions.lead_hospitality.main import send_welcome_email

def watch_for_leads():
    db = get_db()
    print("🔭 [DEBUG] Database Connection Established.")
    print("🔭 [DEBUG] Local Lead Watcher Active. Scanning 'leads' collection...")

    while True:
        try:
            # CHANGE: We fetch the latest 5 documents regardless of status 
            # to see if we can even "see" the collection.
            leads_ref = db.collection("leads").order_by("createdAt", direction="DESCENDING").limit(5)
            leads = leads_ref.stream()

            found_any = False
            for lead in leads:
                found_any = True
                data = lead.to_dict()
                
                # Check if this specific document has been processed
                if data.get("hospitality_notified") is True:
                    continue 

                email = data.get("userEmail")
                industry = data.get("industry")
                
                print(f"🎯 [DEBUG] Found New Lead: {email} from {industry}")
                
                # Trigger the Hospitality response
                success = send_welcome_email(email, industry)
                
                if success:
                    # Mark as hospitality_notified
                    db.collection("leads").document(lead.id).update({"hospitality_notified": True})
                    print(f"✅ [SUCCESS] Processed {email}")

            if not found_any:
                print("📭 [DEBUG] Collection 'leads' appears empty or unreachable.")

        except Exception as e:
            print(f"❌ [CRITICAL ERROR] {str(e)}")

        time.sleep(10) # Wait 10 seconds before next scan

if __name__ == "__main__":
    watch_for_leads()
'''
'''
# local_test_trigger.py
import time
from shared.database import get_db
from functions.lead_hospitality.main import send_welcome_email

def watch_for_leads():
    db = get_db()
    # SECONDARY GATE: Keep track of IDs processed in this session
    processed_ids = set() 
    
    print("🔭 [DEBUG] Local Lead Watcher Active. Standing by...")

    while True:
        try:
            # 1. STRICT QUERY: Only grab leads where notified is explicitly False
            leads_ref = db.collection("leads").where("notified", "==", False).limit(10)
            leads = leads_ref.stream()

            for lead in leads:
                if lead.id in processed_ids:
                    continue  # Already handled this session
                
                data = lead.to_dict()
                email = data.get("userEmail")
                industry = data.get("industry")
                
                print(f"🎯 [DEBUG] Processing Lead: {email}")
                
                # 2. Trigger the Email
                success = send_welcome_email(email, industry)
                
                if success:
                    # 3. IMMEDIATE UPDATE
                    db.collection("leads").document(lead.id).update({"notified": True})
                    processed_ids.add(lead.id) # Lock it in memory
                    print(f"✅ [SUCCESS] Notified {email}")

        except Exception as e:
            print(f"❌ [ERROR] {str(e)}")

        time.sleep(10) # 10-second breather for database propagation

if __name__ == "__main__":
    watch_for_leads()

'''
import time
from shared.database import get_db
from functions.lead_hospitality.main import send_welcome_email, send_mini_model_email
from google.cloud import firestore # Import to get server timestamp
from google.cloud.firestore_v1.base_query import FieldFilter, Or


def watch_for_leads():
    db = get_db()
    processed_ids = set() 

    while True:
        try:
            # TARGET: Only those who haven't received the hospitality welcome yet
            #leads_ref = db.collection("leads").where("hospitality_notified", "==", False).limit(10)

            # --- THE APEX FIX: COMPOSITE OR QUERY ---
            # This finds leads where EITHER stage is still False
            unfinished_filter = Or([
                FieldFilter("hospitality_notified", "==", False),
                FieldFilter("mini_model_notified", "==", False)
            ])
            
            leads_ref = db.collection("leads").where(filter=unfinished_filter).limit(10)
            leads = leads_ref.stream()

            '''
            for lead in leads:
                if lead.id in processed_ids: continue
                
                data = lead.to_dict()
                email = data.get("userEmail")
                
                # EXECUTE: Send hospitality email
                success = send_welcome_email(email, data.get("industry"))
                
                if success:
                    # UPDATE: Mark as notified and set the Apex Timestamp
                    db.collection("leads").document(lead.id).update({
                        "hospitality_notified": True,
                        "hospitality_notified_time": firestore.SERVER_TIMESTAMP # Atomic Google Time
                    })
                    processed_ids.add(lead.id)
                    print(f"✅ [HOSPITALITY] Sent to {email} and timestamped.")

                # STAGE 2: THE BRAIN (The 10x10 Model)
                if data.get("hospitality_notified") is True and data.get("mini_model_notified") is False:
                    # Pass the raw_items we captured from the form
                    success = send_mini_model_email(data['userEmail'], data['industry'], data.get('raw_items', []))
                    if success :
                        db.collection("leads").document(doc_id).update({
                            "mini_model_notified": True,
                            "mini_model_notified_time": firestore.SERVER_TIMESTAMP
                        })
                        print(f"🧠 [MODEL DELIVERED] {data['userEmail']}")

        except Exception as e:
            print(f"❌ [ERROR] {str(e)}")
        
        time.sleep(10)
        '''
            # ... inside the leads loop ...
            for lead in leads:
                if lead.id in processed_ids:
                    # Check if it still needs Stage 2 before skipping
                    # (This handles cases where the script restarted)
                    temp_data = lead.to_dict()
                    if temp_data.get("mini_model_notified") is True:
                        continue
                
                data = lead.to_dict()
                doc_id = lead.id
                
                print(f"🕵️ [DEBUG] Evaluating Lead: {data.get('userEmail')}")
                print(f"   - Stage 1 (Hospitality) Status: {data.get('hospitality_notified')}")
                print(f"   - Stage 2 (Mini-Model) Status: {data.get('mini_model_notified')}")

                # --- STAGE 1: HOSPITALITY (THE GREETING) ---
                if data.get("hospitality_notified") is False:
                    print(f"📣 [STAGE 1] Sending hospitality to {data['userEmail']}...")
                    if send_welcome_email(data['userEmail'], data['industry']):
                        db.collection("leads").document(doc_id).update({
                            "hospitality_notified": True,
                            "hospitality_notified_time": firestore.SERVER_TIMESTAMP
                        })
                        # IMPORTANT: Update local data so Stage 2 knows Stage 1 is done!
                        data["hospitality_notified"] = True 
                        print(f"✅ [DEBUG] Stage 1 Complete. Local state updated.")

                        # Give the mail server a 3-second breather before the heavy matrix email
                        time.sleep(3) 
                    else:
                        print(f"❌ [DEBUG] Stage 1 Failed. Skipping Stage 2 for now.")

                # --- STAGE 2: THE BRAIN (THE 10x10 MODEL) ---
                # Now this will trigger because data["hospitality_notified"] was just set to True
                if data.get("hospitality_notified") is True and data.get("mini_model_notified") is False:
                    print(f"🧠 [STAGE 2] Generating Mini-Model for {data['userEmail']}...")
                    
                    # Pass the raw_items we captured from the form
                    success = send_mini_model_email(data['userEmail'], data['industry'], data.get('raw_items', []))
                    
                    if success:
                        db.collection("leads").document(doc_id).update({
                            "mini_model_notified": True,
                            "mini_model_notified_time": firestore.SERVER_TIMESTAMP
                        })
                        print(f"🏁 [STAGE 2] Success. Model delivered to {data['userEmail']}")
                        
                        # ONLY add to processed_ids once ALL stages are finished
                        processed_ids.add(doc_id) 
                    else:
                        print(f"❌ [DEBUG] Stage 2 Failed. Will retry in next loop.")



        except Exception as e:
            print(f"❌ [CRITICAL ERROR] {str(e)}")

        time.sleep(10)

if __name__ == "__main__":
    watch_for_leads()