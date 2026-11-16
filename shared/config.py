# shared/config.py
import os
from pathlib import Path
from dotenv import load_dotenv

def load_environment():
    """
    Finds the .env at the project root and loads it into system memory.
    Using pathlib ensures it works on both Windows and WSL/Linux.
    """
    # Climb up one level from the shared/ folder to the root
    base_dir = Path(__file__).resolve().parent.parent
    env_path = base_dir / '.env'
    
    if env_path.exists():
        load_dotenv(dotenv_path=env_path)
        # print(f"✅ [DEBUG] Global configuration loaded from {env_path}")
    else:
        print(f"⚠️ [WARNING] No .env file found at {env_path}")

# Run the loader immediately when this module is imported
load_environment()