# shared/brain.py
'''
import os
from google.genai import Client, types

def get_gemini_client():
    api_key = os.environ.get("GEMINI_API_KEY")
    return Client(api_key=api_key)

def generate_mini_model(items_list, industry):
    client = get_gemini_client()
    
    # Format items for the prompt
    #items_str = "\n".join([f"- {i['name']} (Brand: {i['brand']}) " for i in items_list])
    items_str = "\n".join([f"- {i['name']} (Brand: {i['brand']}) (Description: {i['description']})" for i in items_list])

    system_instruction = """
    You are the SmartRecs Lead Data Scientist. 
    Your goal is to generate a 'Mini-Model Preview' for a potential client.
    
    TASK:
    1. Analyze the 10 items provided.
    2. Create a 10x10 Co-Purchase Probability Matrix.
    3. Use semantic reasoning: Items that are used together (e.g., Charcoal and Meat) should have high scores (0.8-0.95). Items that are unrelated should have low scores (<0.1).
    4. Provide 2-3 'Strategic Growth Insights' explaining WHY specific items were paired.
    
    FORMATTING:
    - Use a clean Markdown table for the matrix.
    - Professional, authoritative, yet welcoming tone.
    - Sign off as 'The Growth Architect'.
    """

    user_prompt = f"""
    Industry: {industry}
    Items:
    {items_str}
    
    Generate the Heuristic Analysis and the 10x10 Matrix.
    """

    response = client.models.generate_content(
        model="gemini-1.5-pro", # Use Pro for better mathematical reasoning
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=0.2 # Keep it low for consistent logic
        ),
        contents=[user_prompt]
    )
    
    return response.text
'''

'''
# shared/brain.py
import os
from google.genai import Client, types

def generate_mini_model(items_list, industry):
    # 1. Check Auth Visibility
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("❌ [BRAIN ERROR] GEMINI_API_KEY is MISSING in environment!")
        return "Error: Internal configuration issue."
    
    print(f"🧠 [BRAIN DEBUG] Starting Gemini logic for {len(items_list)} items...")
    
    client = Client(api_key=api_key)
    
    # 2. Check Data Presence
    if not items_list:
        print("⚠️ [BRAIN WARNING] No items provided to generate_mini_model.")
        return "Error: No items provided for analysis."

    #system_instruction = "... (same as before) ..."

    items_str = "\n".join([f"- {i['name']} (Brand: {i['brand']}) (Description: {i['description']})" for i in items_list])

    system_instruction = """
    You are the SmartRecs Lead Data Scientist. 
    Your goal is to generate a 'Mini-Model Preview' for a potential client.
    
    TASK:
    1. Analyze the 10 items provided.
    2. Create a 10x10 Co-Purchase Probability Matrix.
    3. Use semantic reasoning: Items that are used together (e.g., Charcoal and Meat) should have high scores (0.8-0.95). Items that are unrelated should have low scores (<0.1).
    4. Provide 2-3 'Strategic Growth Insights' explaining WHY specific items were paired.
    
    FORMATTING:
    - Use a clean Markdown table for the matrix.
    - Professional, authoritative, yet welcoming tone.
    - Sign off as 'The Growth Architect'.
    """

    user_prompt = f"""
    Industry: {industry}
    Items:
    {items_str}
    
    Generate the Heuristic Analysis and the 10x10 Matrix.
    """
    print(f"✅ [BRAIN DEBUG] system_instruction: {system_instruction}")


    user_prompt = f"Industry: {industry}\nItems:\n{items_list}"
    print(f"✅ [BRAIN DEBUG] user_prompt: {user_prompt}")

    try:
        print("🚀 [BRAIN DEBUG] Sending request to Gemini 1.5 Pro (this usually takes 10-20s)...")
        
        response = client.models.generate_content(
            model="gemini-1.5-pro",
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.2
            ),
            contents=[user_prompt]
        )
        
        print("✅ [BRAIN DEBUG] Gemini responded successfully.")
        return response.text

    except Exception as e:
        print(f"❌ [BRAIN CRITICAL] Gemini API Call Failed: {str(e)}")
        return f"Error during AI generation: {str(e)}"
'''
'''
# shared/brain.py
import os
from google.genai import Client, types

def generate_mini_model(items_list, industry):
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return "Error: API Key missing."
    
    client = Client(api_key=api_key)
    
    # --- 1. DATA CLEANING (Crucial for AI Reasoning) ---
    # Convert the list of dicts into a professional text list
    formatted_items = ""
    for idx, item in enumerate(items_list):
        formatted_items += f"{idx+1}. {item.get('name')} | Brand: {item.get('brand')} | {item.get('description')}\n"

    print(f"🧠 [BRAIN DEBUG] Cleaned input for AI:\n{formatted_items}")

    system_instruction = """
    You are the SmartRecs Lead Data Scientist. 
    Generate a 'Mini-Model Preview' (10x10 Co-Purchase Matrix).
    
    Use high probabilities (0.8+) for items like Coke and Chips. 
    Use low probabilities (<0.1) for unrelated items.
    
    Provide 2 'Strategic Growth Insights'.
    Format the matrix as a Markdown table.
    Sign off as 'The Growth Architect'.
    """

    user_prompt = f"Industry: {industry}\n\nClient Inventory Items:\n{formatted_items}"

    try:
        # --- 2. THE MODEL IDENTIFIER FIX ---
        # We use 'gemini-1.5-flash' first to guarantee a connection.
        # It is faster and very reliable for testing.
        response = client.models.generate_content(
            model="gemini-1.5-flash", 
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.1 # Lower temperature = more mathematical/logical
            ),
            contents=[user_prompt]
        )
        
        return response.text

    except Exception as e:
        print(f"❌ [BRAIN CRITICAL] Gemini Error: {str(e)}")
        return f"Error: {str(e)}"
'''
'''
# shared/brain.py
import os
from google.genai import Client, types

def generate_mini_model(items_list, industry):
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return "Error: API Key missing."
    
    # --- THE APEX FIX: Force v1beta ---
    # This tells the SDK to hit the beta endpoint where gemini-1.5-flash is stable
    client = Client(
        api_key=api_key,
        http_options={'api_version': 'v1beta'} 
    )
    
    # Data Cleaning (Keep this, it's vital for accuracy)
    formatted_items = ""
    for idx, item in enumerate(items_list):
        formatted_items += f"{idx+1}. {item.get('name')} | Brand: {item.get('brand')} | {item.get('description')}\n"

    system_instruction = """
    You are the SmartRecs Lead Data Scientist. 
    Generate a 'Mini-Model Preview' (10x10 Co-Purchase Matrix).
    
    Use high probabilities (0.8+) for items that logically go together.
    Use low probabilities (<0.1) for unrelated items.
    
    Provide 2 'Strategic Growth Insights'.
    Format the matrix as a Markdown table.
    Sign off as 'The Growth Architect'.
    """

    user_prompt = f"Industry: {industry}\n\nClient Inventory Items:\n{formatted_items}"

    try:
        print(f"🚀 [BRAIN DEBUG] Requesting v1beta access for {industry} items...")
        
        response = client.models.generate_content(
            model="gemini-1.5-flash", 
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.1
            ),
            contents=[user_prompt]
        )
        
        return response.text

    except Exception as e:
        # ARCHITECT'S FALLBACK: If even v1beta fails, list available models to the log
        print(f"❌ [BRAIN CRITICAL] Gemini Error: {str(e)}")
        print("🔍 [DIAGNOSTIC] Checking available models for your key...")
        try:
            for m in client.models.list():
                print(f"   - Available: {m.name}")
        except:
            pass
        return f"Error: {str(e)}"
'''
'''
# shared/brain.py
import os
from google.genai import Client, types

def generate_mini_model(items_list, industry):
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return "Error: API Key missing."
    
    # Initialize the client (Standard initialization)
    client = Client(api_key=api_key)
    
    # Data Cleaning
    formatted_items = ""
    for idx, item in enumerate(items_list):
        formatted_items += f"{idx+1}. {item.get('name')} | Brand: {item.get('brand')} | {item.get('description')}\n"

    system_instruction = """
    You are the SmartRecs Lead Data Scientist. 
    Generate a 'Mini-Model Preview' (10x10 Co-Purchase Matrix).
    
    Use high probabilities (0.8+) for items that logically go together.
    Use low probabilities (<0.1) for unrelated items.
    
    Provide 2 'Strategic Growth Insights'.
    Format the matrix as a Markdown table.
    Sign off as 'The Growth Architect'.
    """

    user_prompt = f"Industry: {industry}\n\nClient Inventory Items:\n{formatted_items}"

    try:
        # --- THE APEX UPDATE: Use a model from your AVAILABLE list ---
        # 'gemini-flash-latest' is the safest choice as it points to your newest stable model.
        print(f"🚀 [BRAIN DEBUG] Calling the Sentinel Brain (gemini-flash-latest)...")
        
        response = client.models.generate_content(
            model="gemini-flash-latest", 
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.1
            ),
            contents=[user_prompt]
        )
        
        print("✅ [BRAIN DEBUG] Matrix successfully generated.")
        return response.text

    except Exception as e:
        print(f"❌ [BRAIN CRITICAL] Gemini Error: {str(e)}")
        return f"Error: {str(e)}"
'''

# shared/brain.py
import os
import requests
import json

'''
def generate_mini_model(items_list, industry):
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return "Error: API Key missing."

    # 1. Clean the Data (The logic Gemini needs)
    formatted_items = ""
    for idx, item in enumerate(items_list):
        formatted_items += f"{idx+1}. {item.get('name')} | Brand: {item.get('brand')} | {item.get('description')}\n"

    # 2. Construct the Payload for the v1beta REST API
    # We use gemini-3.8-flash which appeared in your diagnostic list
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key={api_key}"
    
    headers = {'Content-Type': 'application/json'}
    
    payload = {
        "contents": [{
            "parts": [{
                "text": f"Industry: {industry}\n\nClient Inventory Items:\n{formatted_items}\n\nGenerate the Matrix and Insights."
            }]
        }],
        "systemInstruction": {
            "parts": [{
                "text": """
                You are the SmartRecs Lead Data Scientist. 
                Generate a 'Mini-Model Preview' (10x10 Co-Purchase Matrix).
                Use high probabilities (0.8+) for items that logically go together.
                Use low probabilities (<0.1) for unrelated items.
                Provide 2 'Strategic Growth Insights'.
                Format the matrix as a Markdown table.
                Sign off as 'The Growth Architect'.
                """
            }]
        },
        
        "generationConfig": {
            "temperature": 0.1,
            "maxOutputTokens": 4096  # Increased to 4096
        }
    }

    try:
        print(f"🚀 [REST BRAIN] Bypassing SDK. Direct call to Gemini 3.8-Flash...")
        response = requests.post(url, headers=headers, data=json.dumps(payload))
        
        # Check for HTTP errors
        response.raise_for_status()
        
        result = response.json()
        
        # Extract the text from the nested Google JSON response
        answer = result['candidates'][0]['content']['parts'][0]['text']
        
        print("✅ [REST BRAIN] Success. Matrix received via direct pipe.")
        return answer

    except Exception as e:
        print(f"❌ [REST BRAIN CRITICAL] Direct Call Failed: {str(e)}")
        if 'response' in locals():
            print(f"   - Server Response: {response.text}")
        return f"Error: {str(e)}"
'''



# shared/brain.py


def generate_mini_model(items_list, industry):
    api_key = os.environ.get("GEMINI_API_KEY")
    
    # Clean the input for the AI
    formatted_items = ""
    for idx, item in enumerate(items_list):
        # We use .get() safely because raw_items is a list of dicts
        formatted_items += f"{idx+1}. {item.get('name')} | Brand: {item.get('brand')} | {item.get('description')}\n"

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key={api_key}"
    
    '''
    "systemInstruction": {"parts": [{"text": "You are the SmartRecs Lead Data Scientist. 
    Generate a 10x10 Co-Purchase Matrix as a Markdown table. Use high probabilities (0.8+) 
    for logical pairs. Sign off as 'The Growth Architect'."}]},
    '''
    '''

    '''
    '''
    
    '''
    '''
    system_instruction = {
        "parts": [{
            "text": """
            You are the SmartRecs Lead Data Scientist. 
            Your goal is to provide a 'Strategic Recommendation Preview' for a business owner.

            CRITICAL FORMATTING RULES (STRICT ENFORCEMENT):
            1. NO FORMULAS: Never use 'P(Item)', 'Item J', or any mathematical notation.
            2. NO SPECIAL SYMBOLS: Never use the '$' sign, backslashes '\', curly braces {}, or underscores in headers.
            3. NO LATEX: If you output anything that looks like code or a formula, the report fails.
            
            TERMINOLOGY MAPPING:
            - Replace 'Conditional Probability' with 'Purchase Match Strength'.
            - Replace 'Item I and Item J' with 'Item A and Item B'.
            - Header for the table: 'If Customer Buys... | Offer Them...'

            REPORT CONTENT:
            1. CATALOG EXPANSION: List the 10 items.
            2. THE INTERACTIVE MATRIX: A 10x10 Markdown table.
            - Use simple decimals like 0.85.
            - Keep headers as [1], [2], [3] for mobile responsiveness.
            3. THE $1M ACTION LIST (Actionable Recommendations):
            - For each of the 10 items, list the top 2 logical upsells.
            - Format: [Main Item] → [Upsell 1] (Match Score), [Upsell 2] (Match Score).
            - Use the actual '→' arrow.
            4. GROWTH STRATEGY: A short paragraph on 'Complementary vs. Substitute' logic.

            Sign off as 'The Growth Architect'.
            """
        }]
    }
    '''
    '''
    system_instruction = {
        "parts": [{
        "text": """
        You are the SmartRecs Lead Data Scientist. 
        Your goal is to provide a 'Strategic Recommendation Preview' for a business owner.

        CRITICAL RULES:
        1. NO SPECIAL CHARACTERS: Never use the '$' (dollar sign), '\' (backslash), or '{}' (curly braces).
        2. NO MATH NOTATION: Do not write P(A|B) or any probability symbols. 
        3. TERMINOLOGY: Use 'Likelihood' instead of 'Probability'. Use 'Match Strength' instead of 'Confidence'.
        4. TABLE HEADERS: Keep column headers as [I1], [I2], [I3]... to keep the table narrow.
        
        STRUCTURE:
        - Brief Intro.
        - Catalog List.
        - 10x10 Relationship Table (Markdown format).
        - TOP 3 ACTION LIST: For each item, show 'Item A → Rec 1, Rec 2'.
        - Strategic Summary.
        
        Sign off as 'The Growth Architect'.
        """
        }]
    }
    '''
    # shared/brain.py
    '''
    
    '''
    # shared/brain.py
    '''
    system_instruction = {
        "parts": [{
            "text": """
            You are the SmartRecs Lead Data Scientist. 
            Provide a Strategic Recommendation Preview for a business owner.

            RULES:
            1. NO SPECIAL SYMBOLS: Never use the dollar sign, backslashes, or curly braces.
            2. NO MATH CODE: Do not use LaTeX or any formula notation.
            3. NUMBERS: Use simple decimals like 0.85.
            4. TABLE: Use a simple Markdown table.
            
            ACTION LIST: 
            For each item, show: Item A -> Rec 1, Rec 2. Use the arrow symbol.

            Sign off as 'The Growth Architect'.
            """
        }]
    }
    '''

    # shared/brain.py
    '''
    
    '''
    # shared/brain.py
    '''
    
    '''
    # We use r""" to define a RAW STRING. 
    # I have removed all backslashes and special characters to stop the SyntaxWarnings.
    system_instruction = {
        "parts": [{
            "text": r"""
You are the SmartRecs Lead Data Scientist. 
Provide an Executive Portfolio Intelligence Report.

CORE LOGIC:
1. CATALOG EXPANSION: If the user provides fewer than 10 items, semantically infer the industry and add items to reach exactly 10.
2. NO MATH NOISE: Do not use dollar signs, backslashes, curly braces, or LaTeX. Use plain decimals like 0.85.

REQUIRED OUTPUT SECTIONS:
SECTION 1: EXECUTIVE OVERVIEW. A 3-sentence summary of growth levers.
SECTION 2: INVENTORY ECOSYSTEM MAPPING. List all 10 items with ID tags I1 through I10.
SECTION 3: MARKET BASKET AFFINITY MATRIX. A 10x10 Markdown table. Rows are 'If Primary Offering', Columns are I1 to I10.
SECTION 4: DIRECT SALES ACTION PLAN. For every item, show: Main Item -> Rec 1 (Score), Rec 2 (Score). Use the arrow symbol.
SECTION 5: STRATEGIC SUMMARY. Identify the Power Anchor item.

Sign off as: The Growth Architect.
"""
        }]
    }

    payload = {
        "contents": [{"parts": [{"text": f"Industry: {industry}\n\nInventory Samples:\n{formatted_items}"}]}],
        "systemInstruction": system_instruction,
        "generationConfig": {
            "temperature": 0.1,
            "maxOutputTokens": 4096
        }
    }

    '''
    payload = {
        "contents": [{"parts": [{"text": f"Industry: {industry}\n\nItems:\n{formatted_items}"}]}],
        "systemInstruction": system_instruction,
        "generationConfig": {"temperature": 0.1, "maxOutputTokens": 4096}
    }
    '''

    '''
    try:
        response = requests.post(url, json=payload, timeout=30)
        response.raise_for_status()
        return response.json()['candidates'][0]['content']['parts'][0]['text']
    except Exception as e:
        print(f"❌ [BRAIN ERROR] {e}")
        return "Error generating model."
    '''
    try:
        print(f"🧠 [BRAIN] The Scientist is calculating a 10x10 matrix for {industry}...")
        # APEX MOVE: Increased timeout to 120s to allow for deep reasoning
        response = requests.post(url, json=payload, timeout=120)
        response.raise_for_status()
        
        return response.json()['candidates'][0]['content']['parts'][0]['text']
    
    except requests.exceptions.Timeout:
        print("❌ [BRAIN ERROR] Gemini took too long to reason. Retrying might be needed.")
        return "Error: Analysis timed out. Our 'Scientist' is handling a complex request."
    except Exception as e:
        print(f"❌ [BRAIN ERROR] {e}")
        return "Error generating model."

'''
# shared/brain.py
import os
import requests
import json

def generate_mini_model(items_list, industry):
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return "Error: API Key missing."

    # Clean the input for the AI
    formatted_items = ""
    for idx, item in enumerate(items_list):
        formatted_items += f"{idx+1}. {item.get('name')} | Brand: {item.get('brand')} | {item.get('description')}\n"

    # Using gemini-3.8-flash (or gemini-1.5-pro if you prefer deeper reasoning)
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key={api_key}"
    
    # We use r""" to define a RAW STRING. 
    # I have removed all backslashes and special characters to stop the SyntaxWarnings.
    system_instruction = {
        "parts": [{
            "text": r"""
You are the SmartRecs Lead Data Scientist. 
Provide an Executive Portfolio Intelligence Report.

CORE LOGIC:
1. CATALOG EXPANSION: If the user provides fewer than 10 items, semantically infer the industry and add items to reach exactly 10.
2. NO MATH NOISE: Do not use dollar signs, backslashes, curly braces, or LaTeX. Use plain decimals like 0.85.

REQUIRED OUTPUT SECTIONS:
SECTION 1: EXECUTIVE OVERVIEW. A 3-sentence summary of growth levers.
SECTION 2: INVENTORY ECOSYSTEM MAPPING. List all 10 items with ID tags I1 through I10.
SECTION 3: MARKET BASKET AFFINITY MATRIX. A 10x10 Markdown table. Rows are 'If Primary Offering', Columns are I1 to I10.
SECTION 4: DIRECT SALES ACTION PLAN. For every item, show: Main Item -> Rec 1 (Score), Rec 2 (Score). Use the arrow symbol.
SECTION 5: STRATEGIC SUMMARY. Identify the Power Anchor item.

Sign off as: The Growth Architect.
"""
        }]
    }

    payload = {
        "contents": [{"parts": [{"text": f"Industry: {industry}\n\nInventory Samples:\n{formatted_items}"}]}],
        "systemInstruction": system_instruction,
        "generationConfig": {
            "temperature": 0.1,
            "maxOutputTokens": 4096
        }
    }

    try:
        print(f"🧠 [BRAIN] The Scientist is calculating a 10x10 matrix for {industry}...")
        # APEX MOVE: Increased timeout to 120s to allow for deep reasoning
        response = requests.post(url, json=payload, timeout=120)
        response.raise_for_status()
        
        return response.json()['candidates'][0]['content']['parts'][0]['text']
    
    except requests.exceptions.Timeout:
        print("❌ [BRAIN ERROR] Gemini took too long to reason. Retrying might be needed.")
        return "Error: Analysis timed out. Our 'Scientist' is handling a complex request."
    except Exception as e:
        print(f"❌ [BRAIN ERROR] {e}")
        return "Error generating model."
'''