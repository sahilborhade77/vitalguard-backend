from fastapi import FastAPI, BackgroundTasks, status
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
import app.firebase_client # Forces structural database configuration evaluations

app = FastAPI(
    title=settings.PROJECT_NAME,
    version="2.0.0",
    description="Asynchronous cloud-to-cloud ingestion engine tracking high-resolution wearables data."
)

# Enable cross-origin routing flags to support Vercel UI connections
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Restrict this to your specific Vercel URL domain in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", tags=["Health Check Gateway"])
async def runtime_health_check():
    return {
        "status": "operational",
        "service": settings.PROJECT_NAME,
        "environment": settings.ENV
    }

@app.post("/api/webhook", status_code=status.HTTP_200_OK, tags=["Data Ingestion Core"])
async def ingest_wearable_telemetry(payload: dict, background_tasks: BackgroundTasks):
    """
    Captures raw event-driven telemetry packets from webhook channels.
    Dispatches long-form processing payloads directly to background worker queues.
    """
    # Instantly yield HTTP 200 OK back to the calling gateway to eliminate handshake lock drops
    background_tasks.add_task(async_worker_inference_loop, payload)
    return {"status": "queued", "message": "Payload routed to background task queue."}

def async_worker_inference_loop(payload: dict):
    # This acts as the anchor point for your upcoming scikit-learn & TensorFlow multi-feature execution frameworks
    print(f"Async Task Thread picked up incoming payload packet processing request: {payload}")