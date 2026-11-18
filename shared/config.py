import os
from pathlib import Path
from dotenv import load_dotenv

def load_environment():
    # Only try to load .env if we are NOT in production
    # GCP sets 'K_SERVICE' automatically in Cloud Run/Functions
    if not os.environ.get('K_SERVICE'):
        base_dir = Path(__file__).resolve().parent.parent
        env_path = base_dir / '.env'
        
        if env_path.exists():
            load_dotenv(dotenv_path=env_path)
            print(f"🏠 Local .env loaded")
    else:
        print(f"☁️ Running in GCP Production Mode")

# Execute
load_environment()

