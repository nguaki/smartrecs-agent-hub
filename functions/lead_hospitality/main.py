import smtplib
import os
from email.message import EmailMessage
import markdown
import datetime
from email.mime.text import MIMEText
from shared.config import load_environment # Triggers the central load
from shared.brain import generate_mini_model
import ssl # Added for explicit security context
import resend

# Initialize Resend
resend.api_key = os.environ.get("RESEND_API_KEY")

'''
def robust_send(recipient, subject, body):
    """
    APEX MAILING ENGINE: Using HTTPS (Port 443) 
    Bypasses ISP blocking and guarantees deliverability.
    """
    try:
        print(f"📡 [API SEND] Dispatching via Resend to {recipient}...")
        
        # In a real business, we use the HTML version, but let's 
        # test the flow with a simple text-based call first.
        params = {
            "from": "SmartRecs Hub <growth@smartrecshub.com>",
            "to": [recipient],
            "subject": subject,
            "text": body,
        }

        resend.Emails.send(params)
        return True
        
    except Exception as e:
        print(f"❌ [API ERROR] Transmission failed: {e}")
        return False
'''
def robust_send(recipient, subject, text_body, html_body=None):
    """
    APEX MAILING ENGINE (API Version)
    Handles both Plain Text and High-Fidelity HTML.
    """
    try:
        print(f"📡 [API SEND] Dispatching to {recipient}...")
        
        params = {
            "from": "SmartRecs Hub <growth@smartrecshub.com>",
            "to": [recipient],
            "subject": subject,
            "text": text_body, # Fallback for security-strict inboxes
        }

        # If we have HTML (like the model matrix), we add it to the payload
        if html_body:
            params["html"] = html_body

        resend.Emails.send(params)
        return True
        
    except Exception as e:
        print(f"❌ [API ERROR] Transmission failed: {e}")
        return False


def send_welcome_email(user_email, industry):
    """Stage 1: The Hospitality Welcome"""
    print(f"✉️ [AGENT] Drafting hospitality for {user_email}")
    
    subject = f"SmartRecs Hub: Initializing {industry.capitalize()} Strategy"
    body = f"""Hello,

Thank you for your meticulous effort in submitting your 10 items.

Our 'Sentinel Agent' has received your data and is currently 
calculating the semantic correlations for your {industry} inventory.

As the Growth Architect, I have prioritized your request. You will 
receive your 10x10 heuristic model preview shortly.

Best regards,
The Growth Architect
SmartRecs Hub"""

    return robust_send(user_email, subject, body)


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

    subject = f"Intelligence Report: {industry.capitalize()} Strategy"

    # return robust_send(user_email, subject, body)
    # Transformation Happens Here: 
    # Recipient, Subject, Text (Fallback), HTML (Fidelity)
    return robust_send(user_email, subject, model_report_text, full_html)