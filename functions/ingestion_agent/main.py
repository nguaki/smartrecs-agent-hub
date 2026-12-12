import functions_framework
import resend
import os

# Resend API Key stored in GCP Secret Manager or Env Var
resend.api_key = os.environ.get("RESEND_API_KEY")

@functions_framework.cloud_event
def sentinel_ingestion_handler(cloud_event):
    data = cloud_event.data
    bucket = data["bucket"]
    name = data["name"] # Format: [UID]/ingestion/i_2024-12-07...csv (or .txt)
    
    # Logic: We only alert on Inventory files (the heartbeat of the store)
    # This prevents duplicate emails for non-essential files
    file_basename = name.split('/')[-1]
    if not file_basename.startswith('i_'):
        return "Not an inventory file. Ignoring.", 200

    # Extract Metadata (The Golden Thread)
    metadata = data.get("metadata", {})
    client_email = metadata.get("userEmail", "Unknown Merchant")
    uid = metadata.get("uid", "N/A")
    is_notepad = name.endswith('.txt')

    # 1. NOTIFY MISSION CONTROL (James)
    # The 'Red Alert' if it's a Notepad file (White Flag Protocol)
    subject_james = f"{'🏳️ White Flag' if is_notepad else '💎 CSV Ingest'}: {client_email}"
    
    resend.Emails.send({
        "from": "SmartRecs Sentinel <system@smartrecshub.com>",
        "to": "james@yourverifieddomain.com", # Update to your verified Resend email
        "subject": f"🛡️ {subject_james}",
        "html": f"""
            <h3>Architect James,</h3>
            <p>DF0097 has intercepted new merchant data.</p>
            <ul>
                <li><b>Merchant:</b> {client_email}</li>
                <li><b>Format:</b> {'Notepad (.txt) - Manual Action Required' if is_notepad else 'Standard CSV'}</li>
                <li><b>UID:</b> {uid}</li>
                <li><b>Cloud Path:</b> gs://{bucket}/{name}</li>
            </ul>
            <p><i>The $1M Era Pulse is strong.</i></p>
        """
    })

    # 2. COURTESY EMAIL TO CLIENT (Agent DF0097 Voice)
    # We use a calm, reassuring tone to confirm receipt and mention the 'Mapping' phase.
    resend.Emails.send({
        "from": "SmartRecs Hub <support@smartrecshub.com>",
        "to": client_email,
        "subject": "We have received your inventory",
        "html": f"""
            <div style="font-family: sans-serif; color: #001529; line-height: 1.6;">
                <h2 style="color: #14b8a6;">Hello from the Hub.</h2>
                <p>I am <b>Agent DF0097</b>. I have successfully intercepted your file: <code>{file_basename}</code>.</p>
                <p>Our mapping engine is now analyzing your product logic. We are ensuring your recommendations are as high-quality as your business.</p>
                <p><b>Next Step:</b> Once our analysis is complete, I will notify you the moment your API is live and ready to empower your shop.</p>
                <hr style="border: none; border-top: 1px solid #e2e8f0; margin: 20px 0;" />
                <p style="font-size: 11px; color: #64748b;">
                    No merchant left behind. If you uploaded a Notepad file, our specialists are now manually bridging your data.
                </p>
            </div>
        """
    })

    return "Sentinel Pulse Success", 200