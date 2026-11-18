'''
from shared.database import get_db

def send_welcome_email(user_email, industry):
    """
    Step 2: The Hospitality Nerve
    In a real agentic setup, Gemini would draft this. 
    For today's test, we send a high-fidelity template.
    """
    db = get_db()
    
    print(f"✉️ Composing hospitality email for {user_email}...")
    
    # This is where your hospitality shines:
    subject = f"SmartRecs Hub: We are analyzing your {industry} model"
    body = f"""
    Hello,
    
    Thank you for your meticulous effort in submitting your 10 items.
    
    Our 'Sentinel Agent' has received your data and is currently 
    calculating the semantic correlations for your {industry} inventory.
    
    As the Lead Architect, I have prioritized your request. You will 
    receive your 10x10 heuristic model preview shortly.
    
    Best regards,
    The Lead Architect
    SmartRecs Hub
    """
    
    # FOR LOCAL TEST: Just print to console to verify the logic flows.
    # In Step 3, we will plug in the actual mailer.
    print(f"--- EMAIL SENT ---\nTo: {user_email}\nSubject: {subject}\n{body}\n------------------")
    return True
'''

'''
import smtplib
from email.mime.text import MIMEText

def send_welcome_email(user_email, industry):
    print(f"✉️ [DEBUG] Attempting to send email to {user_email}...")
    
    # 1. Email Configuration (Use App Password for Google)
    sender_email = "growth@smartrecshub.com"
    # NOTE: You must generate an 'App Password' in your Google Account Security settings
    sender_password = "YOUR_GOOGLE_APP_PASSWORD" 

    subject = f"SmartRecs Hub: We are analyzing your {industry} model"
    body = f"Hello,\n\nWe have received your request for {industry}..."

    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = user_email

    try:
        # Use Google's SMTP server
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, user_email, msg.as_string())
        print(f"📧 [DEBUG] Real Email dispatched to {user_email}")
        return True
    except Exception as e:
        print(f"❌ [DEBUG] Email failed: {str(e)}")
        # If it fails, we return True for now just to see the DB update work
        return False
'''    
'''
import os
from dotenv import load_dotenv # 1. Import the loader
import smtplib
from email.mime.text import MIMEText

# 2. Point to the specific path of your .env file
# Since you have it in the same directory as main.py:
env_path = os.path.join(os.path.dirname(__file__), '.env')
print(f"🔐 [DEBUG] Loading environment variables from: {env_path}")
load_dotenv(dotenv_path=env_path)
'''


import os
import smtplib
from email.mime.text import MIMEText
from shared.config import load_environment # Triggers the central load
from shared.brain import generate_mini_model
from email.message import EmailMessage
import markdown # Add this import

def send_welcome_email(user_email, industry):
    # Now this will work because shared.config already populated os.environ
    sender_password = os.environ.get("GOOGLE_BIZ_EMAIL_PASS")
    sender_email = "growth@smartrecshub.com"

    if not sender_password:
        print("❌ [ERROR] GOOGLE_BIZ_EMAIL_PASS not found in root .env file.")
        return False

    # ... (rest of the SMTP code remains the same)
    subject = f"SmartRecs Hub: We are analyzing your {industry} model"
    #body = f"Hello,\n\nWe have received your request for {industry}..."

    body = f"""
    Hello,
    
    Thank you for your meticulous effort in submitting your 10 items.
    
    Our 'Sentinel Agent' has received your data and is currently 
    calculating the semantic correlations for your {industry} inventory.
    
    As the Growth Architect, I have prioritized your request. You will 
    receive your 10x10 heuristic model preview shortly.
    
    Best regards,
    The Growth Architect
    SmartRecs Hub
    """
    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = user_email

    try:
        # Use Google's SMTP server
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, user_email, msg.as_string())
        print(f"📧 [DEBUG] Real Email dispatched to {user_email}")
        return True
    except Exception as e:
        print(f"❌ [DEBUG] Email failed: {str(e)}")
        # If it fails, we return True for now just to see the DB update work
        return False

'''
def send_mini_model_email(user_email, industry, raw_items):
    print(f"🧠 [AGENT] Generating 10x10 Matrix for {user_email}...")
    
    # 1. The Brain reasons and creates the model
    model_report = generate_mini_model(raw_items, industry)

    # 2. Compose the Email
    subject = f"Your Custom 10x10 Model: {industry.capitalize()} Growth Strategy"
    
    header = (
        "Hello,\n\nAs promised, our Sentinel Agent has completed "
        "the semantic analysis of your items.\n\n"
    )
    
    #cta = f"\n\n--- NEXT STEP ---\nReady to see this logic applied to your full inventory? 
    #\nCreate your official account at www.smartrecshub.com to activate the 80/20 Production Model."


    cta = (
            "\n\n--- NEXT STEP ---\nReady to see this logic applied to your full inventory? " 
            "\nCreate your official account at www.smartrecshub.com to activate the 80/20 Production Model."
    )   

    full_body = header + model_report + cta

    print(f"🧠 [AGENT] Email composed for {user_email}. Sending now...{full_body}")
    # 3. Send via SMTP (Same logic as before)
    msg = MIMEText(full_body)
    msg['Subject'] = subject
    msg['From'] = "growth@smartrecshub.com"
    msg['To'] = user_email

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
            server.login("growth@smartrecshub.com", os.environ.get("GOOGLE_BIZ_EMAIL_PASS"))
            server.sendmail("growth@smartrecshub.com", user_email, msg.as_string())
        return True
    except Exception as e:
        print(f"❌ [ERROR] Model Email failed: {e}")
        return False
'''
'''
def send_mini_model_email(user_email, industry, raw_items):
    print(f"🛰️ [AGENT DEBUG] Beginning Stage 2 for {user_email}")
    
    try:
        # 1. Generation
        model_report = generate_mini_model(raw_items, industry)
        
        if "Error" in model_report:
            print(f"⚠️ [AGENT DEBUG] Generation failed, skipping email dispatch.")
            return False

        print(f"📧 [AGENT DEBUG] Preparing to dispatch model email to {user_email}...")

        # ... (Your SMTP logic) ...
        # 2. Compose the Email
        subject = f"Your Custom 10x10 Model: {industry.capitalize()} Growth Strategy"
        
        header = (
            "Hello,\n\nAs promised, our Sentinel Agent has completed "
            "the semantic analysis of your items.\n\n"
        )
        
        #cta = f"\n\n--- NEXT STEP ---\nReady to see this logic applied to your full inventory? 
        #\nCreate your official account at www.smartrecshub.com to activate the 80/20 Production Model."


        cta = (
                "\n\n--- NEXT STEP ---\nReady to see this logic applied to your full inventory? " 
                "\nCreate your official account at www.smartrecshub.com to activate the 80/20 Production Model."
        )   

        full_body = header + model_report + cta

        print(f"🧠 [AGENT] Email composed for {user_email}. Sending now...{full_body}")
        # 3. Send via SMTP (Same logic as before)
        msg = MIMEText(full_body)
        msg['Subject'] = subject
        msg['From'] = "growth@smartrecshub.com"
        msg['To'] = user_email

        try:
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
                server.login("growth@smartrecshub.com", os.environ.get("GOOGLE_BIZ_EMAIL_PASS"))
                server.sendmail("growth@smartrecshub.com", user_email, msg.as_string())
            print(f"🏁 [AGENT DEBUG] SMTP send complete for {user_email}")
            return True
        except Exception as e:
            print(f"❌ [ERROR] Model Email failed: {e}")
            return False


    except Exception as e:
        print(f"❌ [AGENT CRITICAL] Unexpected error in Stage 2: {str(e)}")
        return False

'''
'''

def send_mini_model_email(user_email, industry, model_report):
    msg = EmailMessage()
    msg['Subject'] = f"Technical Strategy: {industry.capitalize()} Correlation Matrix"
    msg['From'] = "growth@smartrecshub.com"
    msg['To'] = user_email
    
    # We explicitly set the content and encoding
    msg.set_content(model_report)

    try:
        print(f"📡 [SMTP DEBUG] Connecting to Google SMTP...")
        # Use a timeout to prevent hanging
        with smtplib.SMTP('smtp.gmail.com', 587, timeout=30) as server:
            server.set_debuglevel(1) # This is your best friend right now
            server.starttls()
            server.login("growth@smartrecshub.com", os.environ.get("GOOGLE_BIZ_EMAIL_PASS"))
            
            print(f"📤 [SMTP DEBUG] Dispatching data packet for {user_email}...")
            server.send_message(msg)
            
            # The .quit() is handled automatically by the 'with' block
        return True
    except Exception as e:
        print(f"❌ [SMTP CRITICAL] Transaction failed: {e}")
        return False
'''


'''
def send_mini_model_email(user_email, industry, raw_items):
    print(f"🧠 [AGENT] Stage 2: Generating intelligence for {user_email}...")
    
    # 1. Ask the Scientist to turn the List into a Report String
    model_report = generate_mini_model(raw_items, industry)
    
    if "Error" in model_report:
        print("⚠️ [AGENT] Brain failed. Aborting dispatch.")
        return False

    # 2. Prepare the Courier (EmailMessage)
    msg = EmailMessage()
    msg['Subject'] = f"Intelligence Report: {industry.capitalize()} Item Correlations"
    msg['From'] = "growth@smartrecshub.com"
    msg['To'] = user_email
    
    header = "Hello,\n\nOur 'Sentinel Agent' has completed the semantic analysis of your items.\n\n"
    cta = "\n\n--- NEXT STEP ---\nReady to see this logic applied to your full inventory?\nCreate your official account at www.smartrecshub.com to activate the 80/20 Production Model.\n\nBest regards,\nThe Growth Architect"
    
    # Combine everything into one clean string
    msg.set_content(header + model_report + cta)

    try:
        print(f"📡 [SMTP] Dispatching 10x10 matrix to {user_email} via Port 587...")
        # Use Port 587 (STARTTLS) for 2026-era security standards
        with smtplib.SMTP('smtp.gmail.com', 587, timeout=30) as server:
            server.starttls() 
            server.login("growth@smartrecshub.com", os.environ.get("GOOGLE_BIZ_EMAIL_PASS"))
            server.send_message(msg)
            # server.quit() is automatic with the 'with' block
        
        print(f"🏁 [SMTP] Success! Model is in the 'Sent' folder.")
        return True
    except Exception as e:
        print(f"❌ [SMTP ERROR] Transaction failed: {e}")
        return False

'''

'''
def send_mini_model_email(user_email, industry, raw_items):
    print(f"🧠 [AGENT] Stage 2: Generating HTML report for {user_email}...")
    
    # 1. Get the raw text from Gemini
    model_report_text = generate_mini_model(raw_items, industry)
    
    # 2. Build the full Markdown string
    header = "## SmartRecs Intelligence Report\n\n"
    cta = "\n\n### Next Step\nReady to scale? [Visit the Hub](https://www.smartrecshub.com) to activate your model."
    full_markdown = header + model_report_text + cta

    # 3. CONVERT MARKDOWN TO HTML (The Apex Move)
    # This turns | --- | into <table><tr>...
    html_content = markdown.markdown(full_markdown, extensions=['tables'])

    # 4. Prepare the Email
    msg = EmailMessage()
    msg['Subject'] = f"Growth Strategy: {industry.capitalize()} Analysis"
    msg['From'] = "growth@smartrecshub.com"
    msg['To'] = user_email
    
    # Set the plain text fallback
    msg.set_content(full_markdown)
    
    # ADD THE HTML VERSION (This is what Yahoo will render)
    msg.add_alternative(f"""
    <html>
      <body style="font-family: sans-serif; color: #001529; line-height: 1.6;">
        <div style="max-width: 600px; margin: auto; padding: 20px; border: 1px solid #e1e8ed; rounded: 20px;">
            {html_content}
            <br>
            <hr>
            <p style="font-size: 10px; color: #999;">Architected for Resilience and Growth</p>
        </div>
      </body>
    </html>
    """, subtype='html')

    try:
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login("growth@smartrecshub.com", os.environ.get("GOOGLE_BIZ_EMAIL_PASS"))
            server.send_message(msg)
        return True
    except Exception as e:
        print(f"❌ [SMTP ERROR] {e}")
        return False

'''

import markdown
import os
import smtplib
from email.message import EmailMessage
import datetime


'''
def send_mini_model_email(user_email, industry, raw_items):
    # ... (AI Generation Logic) ...
    model_report_text = generate_mini_model(raw_items, industry)
    
    if "Error" in model_report_text:
        return False

    # 1. Create the Email Container
    msg = EmailMessage()
    msg['Subject'] = f"Strategic Growth Analysis: {industry.capitalize()} Portfolio"
    msg['From'] = "growth@smartrecshub.com"
    msg['To'] = user_email
    
    # 2. Convert Markdown to HTML
    # We add a basic CSS style for the table to make it look 'Apex'
    html_table_content = markdown.markdown(model_report_text, extensions=['tables'])
    
    html_body = f"""
    <html>
      <body style="font-family: sans-serif; color: #001529;">
        <div style="max-width: 600px; margin: auto; padding: 20px; border: 1px solid #eee; border-radius: 15px;">
          <h2 style="color: #2563eb;">SmartRecs Intelligence Report</h2>
          {html_table_content}
          <br>
          <div style="background: #f8fafc; padding: 15px; border-radius: 10px; border: 1px solid #e2e8f0;">
             <strong>Next Step:</strong> Ready to scale? 
             <a href="https://www.smartrecshub.com" style="color: #2563eb; font-weight: bold;">Visit the Hub</a> 
             to activate your full 80/20 production model.
          </div>
          <p style="font-size: 10px; color: #94a3b8; margin-top: 20px;">Architected for Resilience and Growth</p>
        </div>
      </body>
    </html>
    """

    # 3. SET CONTENT: Plain text first, then HTML as alternative
    msg.set_content(model_report_text) # Plain text fallback
    msg.add_alternative(html_body, subtype='html')

    try:
        print(f"📡 [SMTP] Sending High-Fidelity Report to {user_email}...")
        with smtplib.SMTP('smtp.gmail.com', 587, timeout=30) as server:
            server.starttls()
            server.login("growth@smartrecshub.com", os.environ.get("GOOGLE_BIZ_EMAIL_PASS"))
            server.send_message(msg)
        
        print(f"🏁 [SMTP SUCCESS] Data accepted by Google for {user_email}. Check 'Sent' folder.")
        return True
    except Exception as e:
        print(f"❌ [SMTP ERROR] {e}")
        return False
'''
'''
def send_mini_model_email(user_email, industry, raw_items):
    model_report_text = generate_mini_model(raw_items, industry)
    
    if "Error" in model_report_text:
        return False

    msg = EmailMessage()
    msg['Subject'] = f"Growth Strategy: {industry.capitalize()} Item Analysis"
    msg['From'] = "growth@smartrecshub.com"
    msg['To'] = user_email
    
    # Convert Markdown to HTML
    html_table = markdown.markdown(model_report_text, extensions=['tables'])
    
    # Simple, high-deliverability HTML
    html_content = f"""
    <html>
      <body style="font-family: sans-serif; padding: 20px;">
        <h2 style="color: #001529;">SmartRecs Intelligence Report</h2>
        {html_table}
        <p>---</p>
        <p><strong>Next Step:</strong> Visit <a href="https://www.smartrecshub.com">SmartRecs Hub</a> to activate your model.</p>
        <p style="font-size: 10px; color: #666;">The Growth Architect</p>
      </body>
    </html>
    """
    
    msg.set_content(html_content, subtype='html')

    try:
        # We turn on full debug to see the 'Sent' folder handshake
        with smtplib.SMTP('smtp.gmail.com', 587, timeout=30) as server:
            server.set_debuglevel(1) 
            server.starttls()
            server.login("growth@smartrecshub.com", os.environ.get("GOOGLE_BIZ_EMAIL_PASS"))
            server.send_message(msg)
        return True
    except Exception as e:
        print(f"❌ [SMTP ERROR] {e}")
        return False
'''


'''
def send_mini_model_email(user_email, industry, raw_items):
    # 1. Generate Report from AI
    model_report_text = generate_mini_model(raw_items, industry)
    if "Error" in model_report_text: return False

    # 2. Convert Markdown to HTML with specific table formatting
    # This turns | into <table> and handles the arrow symbol
    html_table = markdown.markdown(model_report_text, extensions=['tables'])

    # 3. Create a clean, high-deliverability HTML Wrapper
    # We use inline CSS because email clients ignore <style> blocks
    full_html = f"""
    <html>
      <body style="font-family: Arial, sans-serif; color: #001529; line-height: 1.6; max-width: 700px;">
        <h2 style="color: #2563eb; border-bottom: 2px solid #eee; padding-bottom: 10px;">
            SmartRecs Intelligence Report
        </h2>
        <div style="background-color: #ffffff;">
            {html_table.replace('<table>', '<table border="1" cellpadding="8" style="border-collapse: collapse; width: 100%; border: 1px solid #ddd; font-size: 12px;">')}
        </div>
        <div style="margin-top: 30px; padding: 20px; background-color: #f8fafc; border-radius: 12px; border: 1px solid #e2e8f0;">
          <p><strong>Next Step:</strong> Visit the <a href="https://www.smartrecshub.com" style="color: #2563eb; font-weight: bold; text-decoration: none;">SmartRecs Hub</a> to activate your full 80/20 production model.</p>
        </div>
        <p style="font-size: 10px; color: #94a3b8; margin-top: 20px;">
            Architected for Resilience and Growth | The Growth Architect
        </p>
      </body>
    </html>
    """

    # 4. Standard SMTP Transaction
    msg = EmailMessage()
    msg['Subject'] = f"Strategy Preview: {industry.capitalize()} Item Affinity"
    msg['From'] = "growth@smartrecshub.com"
    msg['To'] = user_email
    msg.set_content(model_report_text) # Plain text fallback
    msg.add_alternative(full_html, subtype='html')

    try:
        with smtplib.SMTP('smtp.gmail.com', 587, timeout=30) as server:
            server.starttls()
            server.login("growth@smartrecshub.com", os.environ.get("GOOGLE_BIZ_EMAIL_PASS"))
            server.send_message(msg)
        print(f"🏁 [APEX SUCCESS] Model delivered to {user_email}")
        return True
    except Exception as e:
        print(f"❌ [SMTP ERROR] {e}")
        return False
'''

# Inside functions/lead_hospitality/main.py
'''
def send_mini_model_email(user_email, industry, raw_items):
    model_report_text = generate_mini_model(raw_items, industry)
    if "Error" in model_report_text: return False

    # Convert Markdown to HTML
    html_body = markdown.markdown(model_report_text, extensions=['tables'])

    # Apex Styling: Make the table and action list look like a premium report
    styled_html = f"""
    <html>
      <body style="font-family: 'Segoe UI', Arial, sans-serif; color: #001529; line-height: 1.6; background-color: #f4f7f9; padding: 20px;">
        <div style="max-width: 800px; margin: auto; background: white; padding: 40px; border-radius: 24px; shadow: 0 10px 25px rgba(0,0,0,0.1); border: 1px solid #e1e8ed;">
          <div style="text-align: center; border-bottom: 2px solid #3b82f6; padding-bottom: 20px; margin-bottom: 30px;">
            <h1 style="margin: 0; color: #001529; font-size: 24px; letter-spacing: 1px;">SmartRecs Intelligence Report</h1>
            <p style="color: #64748b; font-size: 14px; margin-top: 5px; text-transform: uppercase; letter-spacing: 2px;">Custom {industry} Analysis</p>
          </div>
          
          <div style="font-size: 15px;">
            {html_body.replace('<table>', '<table border="0" cellpadding="10" style="width: 100%; border-collapse: collapse; margin: 20px 0; font-size: 12px; background: #fff; border: 1px solid #f1f5f9;">')}
          </div>

          <div style="margin-top: 40px; padding: 30px; background: #001529; border-radius: 20px; text-align: center; color: white;">
            <h3 style="margin-top: 0;">Ready to scale this logic?</h3>
            <p style="opacity: 0.8; font-size: 14px;">Connect your full transaction history to activate the 80/20 Production Model.</p>
            <a href="https://www.smartrecshub.com" style="display: inline-block; background: #3b82f6; color: white; padding: 15px 30px; border-radius: 12px; text-decoration: none; font-weight: bold; margin-top: 10px;">Enter the SmartRecs Hub</a>
          </div>
          
          <p style="text-align: center; font-size: 11px; color: #94a3b8; margin-top: 30px;">
            Confidential Strategic Analysis | © {datetime.datetime.now().year} SmartRecs Hub

          </p>
        </div>
      </body>
    </html>
    """
    # ... rest of SMTP logic ...
        # 4. Standard SMTP Transaction
    msg = EmailMessage()
    msg['Subject'] = f"Strategy Preview: {industry.capitalize()} Item Affinity"
    msg['From'] = "growth@smartrecshub.com"
    msg['To'] = user_email
    msg.set_content(model_report_text) # Plain text fallback
    msg.add_alternative(styled_html, subtype='html')

    try:
        with smtplib.SMTP('smtp.gmail.com', 587, timeout=30) as server:
            server.starttls()
            server.login("growth@smartrecshub.com", os.environ.get("GOOGLE_BIZ_EMAIL_PASS"))
            server.send_message(msg)
        print(f"🏁 [APEX SUCCESS] Model delivered to {user_email}")
        return True
    except Exception as e:
        print(f"❌ [SMTP ERROR] {e}")
        return False

'''

# Inside functions/lead_hospitality/main.py
'''
def send_mini_model_email(user_email, industry, raw_items):
    model_report_text = generate_mini_model(raw_items, industry)
    if "Error" in model_report_text: return False

    # Convert Markdown to HTML
    html_body = markdown.markdown(model_report_text, extensions=['tables'])

    # Apex Styling: Make the table and action list look like a premium report
    
    styled_html = f"""
    <html>
      <body style="font-family: 'Segoe UI', Arial, sans-serif; color: #001529; line-height: 1.6; background-color: #f4f7f9; padding: 20px;">
        <div style="max-width: 800px; margin: auto; background: white; padding: 40px; border-radius: 24px; shadow: 0 10px 25px rgba(0,0,0,0.1); border: 1px solid #e1e8ed;">
          <div style="text-align: center; border-bottom: 2px solid #3b82f6; padding-bottom: 20px; margin-bottom: 30px;">
            <h1 style="margin: 0; color: #001529; font-size: 24px; letter-spacing: 1px;">SmartRecs Intelligence Report</h1>
            <p style="color: #64748b; font-size: 14px; margin-top: 5px; text-transform: uppercase; letter-spacing: 2px;">Custom {industry} Analysis</p>
          </div>
          
          <div style="font-size: 15px;">
            {html_body.replace('<table>', '<table border="0" cellpadding="10" style="width: 100%; border-collapse: collapse; margin: 20px 0; font-size: 12px; background: #fff; border: 1px solid #f1f5f9;">')}
          </div>

          <div style="margin-top: 40px; padding: 30px; background: #001529; border-radius: 20px; text-align: center; color: white;">
            <h3 style="margin-top: 0;">Ready to scale this logic?</h3>
            <p style="opacity: 0.8; font-size: 14px;">Connect your full transaction history to activate the 80/20 Production Model.</p>
            <a href="https://www.smartrecshub.com" style="display: inline-block; background: #3b82f6; color: white; padding: 15px 30px; border-radius: 12px; text-decoration: none; font-weight: bold; margin-top: 10px;">Enter the SmartRecs Hub</a>
          </div>
          
          <p style="text-align: center; font-size: 11px; color: #94a3b8; margin-top: 30px;">
            Confidential Strategic Analysis | © {datetime.datetime.now().year} SmartRecs Hub

          </p>
        </div>
      </body>
    </html>
    """
    

    roi_cta_html = f"""
<div style="margin-top: 40px; background-color: #001529; border-radius: 24px; padding: 40px; text-align: center; color: white; border: 1px solid #1e293b;">
    <h3 style="margin: 0; font-size: 22px; color: #60a5fa;">A Shared Interest in Your Growth</h3>
    <p style="font-size: 16px; line-height: 1.6; opacity: 0.9; margin: 20px 0;">
        At SmartRecs Hub, we operate on a simple 10x ROI principle: <br>
        <strong>For every $1 you invest in our engine, our goal is to return $10 to your bottom line.</strong>
    </p>
    
    <div style="background: rgba(255,255,255,0.05); padding: 20px; border-radius: 16px; margin-bottom: 30px; border: 1px dashed rgba(255,255,255,0.2);">
        <p style="margin: 0; font-size: 14px;">
            <strong>Immediate Partner Benefit:</strong><br>
            Full-Catalog Affinity Mapping + 30 Days of 0.1ms API Access
        </p>
    </div>

    <a href="https://www.smartrecshub.com" style="display: inline-block; background-color: #3b82f6; color: white; padding: 18px 40px; border-radius: 12px; text-decoration: none; font-weight: bold; font-size: 18px; box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3);">
        Start Your 10x Journey
    </a>
    
    <p style="margin-top: 20px; font-size: 12px; opacity: 0.5;">
        Automated Growth. Zero-Touch Maintenance. Universal Scale.
    </p>
</div>
"""
    # ... rest of SMTP logic ...
    # 4. Standard SMTP Transaction
    msg = EmailMessage()
    msg['Subject'] = f"Strategy Preview: {industry.capitalize()} Item Affinity"
    msg['From'] = "growth@smartrecshub.com"
    msg['To'] = user_email
    msg.set_content(model_report_text) # Plain text fallback
    msg.add_alternative(roi_cta_html, subtype='html')

    try:
        with smtplib.SMTP('smtp.gmail.com', 587, timeout=30) as server:
            server.starttls()
            server.login("growth@smartrecshub.com", os.environ.get("GOOGLE_BIZ_EMAIL_PASS"))
            server.send_message(msg)
        print(f"🏁 [APEX SUCCESS] Model delivered to {user_email}")
        return True
    except Exception as e:
        print(f"❌ [SMTP ERROR] {e}")
        return False
'''

import markdown
import smtplib
import os
import datetime # Added for the year logic
from email.message import EmailMessage

def send_mini_model_email(user_email, industry, raw_items):
    # 1. Generate Report from AI
    model_report_text = generate_mini_model(raw_items, industry)
    if "Error" in model_report_text: return False

    # 2. Convert Markdown to HTML
    html_body = markdown.markdown(model_report_text, extensions=['tables'])
    
    # 3. Style the Table
    styled_table_html = html_body.replace(
        '<table>', 
        '<table border="0" cellpadding="10" style="width: 100%; border-collapse: collapse; margin: 25px 0; font-size: 13px; background: #ffffff; border: 1px solid #f1f5f9; border-radius: 12px; overflow: hidden;">'
    ).replace(
        '<th>', 
        '<th style="background-color: #f8fafc; color: #64748b; text-align: left; font-weight: bold; border-bottom: 2px solid #edf2f7;">'
    ).replace(
        '<td>', 
        '<td style="border-bottom: 1px solid #f1f5f9; color: #334155;">'
    )

    # Get current year for the footer
    current_year = datetime.datetime.now().year


    # Change the link and the button text inside the Apex CTA Card
    # 1. Fetch the Hub Base URL from the environment
    # Default to production if the variable is missing (Safety move)
    hub_base = os.environ.get("HUB_BASE_URL", "https://www.smartrecshub.com")

    registration_url = f"{hub_base}/?mode=signup"


    # 4. Construct the Full Apex Document
    # Note: I removed the {/* comments */} which caused the error
    full_html = f"""
    <html>
      <body style="font-family: Arial, sans-serif; color: #001529; line-height: 1.6; background-color: #f4f7f9; padding: 20px; margin: 0;">
        <div style="max-width: 750px; margin: auto; background: #ffffff; padding: 40px; border-radius: 32px; border: 1px solid #e1e8ed;">
          
          <!-- HEADER -->
          <div style="text-align: center; border-bottom: 2px solid #3b82f6; padding-bottom: 25px; margin-bottom: 30px;">
            <h1 style="margin: 0; color: #001529; font-size: 26px; font-weight: 900; letter-spacing: -0.5px;">SmartRecs Intelligence Report</h1>
            <p style="color: #64748b; font-size: 14px; margin-top: 8px; text-transform: uppercase; letter-spacing: 2.5px; font-weight: bold;">Custom {industry.capitalize()} Analysis</p>
          </div>

          <!-- THE REPORT CONTENT -->
          <div style="color: #334155; font-size: 16px;">
            {styled_table_html}
          </div>

          <!-- THE APEX CTA CARD -->
          <div style="margin-top: 50px; background-color: #001529; border-radius: 28px; padding: 45px; text-align: center; color: white; border: 1px solid #1e293b;">
              <h3 style="margin: 0; font-size: 24px; color: #60a5fa; font-weight: 800;">A Shared Interest in Your Growth</h3>
              <p style="font-size: 16px; line-height: 1.6; opacity: 0.9; margin: 24px 0;">
                  At SmartRecs Hub, we operate on a simple 10x ROI principle: <br>
                  <span style="color: #93c5fd; font-weight: bold;">For every $1 you invest in our engine, our goal is to return $10 to your bottom line.</span>
              </p>
              
              <div style="background: rgba(255,255,255,0.05); padding: 25px; border-radius: 20px; margin-bottom: 35px; border: 1px dashed rgba(255,255,255,0.2);">
                  <p style="margin: 0; font-size: 15px; color: #bfdbfe;">
                      <strong>Immediate Partner Benefit:</strong><br>
                      Full-Catalog Affinity Mapping + 30 Days of 0.1ms API Access
                  </p>
              </div>

              <a href="{registration_url}" style="display: inline-block; background-color: #3b82f6; color: white; padding: 20px 45px; border-radius: 16px; text-decoration: none; font-weight: 900; font-size: 18px;">
                Step 3: Create Your Hub Account & Start Your Growth Journey
              </a>
             <!--
              <a href="https://www.smartrecshub.com" style="display: inline-block; background-color: #3b82f6; color: white; padding: 20px 45px; border-radius: 16px; text-decoration: none; font-weight: 900; font-size: 18px;">
                  Start Your 10x Journey
              </a>
                -->
              <p style="margin-top: 25px; font-size: 11px; opacity: 0.5; letter-spacing: 1px; font-weight: bold;">
                  AUTOMATED GROWTH • ZERO-TOUCH MAINTENANCE • UNIVERSAL SCALE
              </p>
          </div>
          
          <p style="text-align: center; font-size: 11px; color: #94a3b8; margin-top: 40px; font-family: monospace;">
            © {current_year} SmartRecs Hub | Architected for Resilience
          </p>
        </div>
      </body>
    </html>
    """

    # 5. Standard SMTP Transaction
    msg = EmailMessage()
    msg['Subject'] = f"Intelligence Report: {industry.capitalize()} Strategy"
    msg['From'] = "growth@smartrecshub.com"
    msg['To'] = user_email
    msg.set_content(model_report_text) # Fallback
    msg.add_alternative(full_html, subtype='html')

    try:
        with smtplib.SMTP('smtp.gmail.com', 587, timeout=30) as server:
            server.starttls()
            server.login("growth@smartrecshub.com", os.environ.get("GOOGLE_BIZ_EMAIL_PASS"))
            server.send_message(msg)
        print(f"🏁 [APEX SUCCESS] Model delivered to {user_email}")
        return True
    except Exception as e:
        print(f"❌ [SMTP ERROR] {e}")
        return False