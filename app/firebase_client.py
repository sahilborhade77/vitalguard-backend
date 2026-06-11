import firebase_admin
from firebase_admin import credentials
from app.config import settings

def initialize_firebase():
    """
    Initializes the Firebase Admin SDK using operational flags.
    Falls back to default application paths if optional parameters are missing.
    """
    if not firebase_admin._apps:
        if settings.FIREBASE_PRIVATE_KEY and settings.FIREBASE_CLIENT_EMAIL and settings.FIREBASE_PROJECT_ID:
            # Handle escaped newline flags common inside cloud configuration consoles
            clean_private_key = settings.FIREBASE_PRIVATE_KEY.replace("\\n", "\n")
            
            cred_structure = {
                "type": "service_account",
                "project_id": settings.FIREBASE_PROJECT_ID,
                "private_key": clean_private_key,
                "client_email": settings.FIREBASE_CLIENT_EMAIL,
                "token_uri": "https://oauth2.googleapis.com/token",
            }
            
            cred = credentials.Certificate(cred_structure)
            firebase_admin.initialize_app(cred, {
                'databaseURL': settings.FIREBASE_DATABASE_URL
            })
            print("🚀 Secure Firebase Admin SDK Environment Initialized Successfully.")
        else:
            # Fallback wrapper enabling structural connection initialization
            try:
                firebase_admin.initialize_app(options={
                    'databaseURL': settings.FIREBASE_DATABASE_URL
                })
                print("⚠️ Firebase initialized via default application credentials fallback wrapper.")
            except Exception as e:
                print(f"❌ Critical: Firebase Admin Ingress Initialization Failure: {e}")

# Run initialization immediately on package import
initialize_firebase()