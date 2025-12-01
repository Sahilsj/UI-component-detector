# app.py
import os
import json
import logging
from io import BytesIO
from typing import Optional, List, Dict

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image

# Optional: use python-dotenv locally to load .env vars (not required)
try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

logger = logging.getLogger("ui-detector")
logging.basicConfig(level=logging.INFO)

app = FastAPI(title="UI Component Detector")

# Allow CORS if your frontend is served from a different origin (optional)
# Configure origins as needed
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # change to specific domain(s) in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# === LLM config (optional) ===
USE_OLLAMA = os.getenv("USE_OLLAMA", "false").lower() in ("1", "true", "yes")
OLLAMA_BASE = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "mistral")

llm_client = None
if USE_OLLAMA:
    try:
        # Lazy import so app still starts if langchain_ollama is not installed
        from langchain_core.prompts import PromptTemplate
        from langchain_ollama import OllamaLLM

        llm_client = OllamaLLM(model=OLLAMA_MODEL, base_url=OLLAMA_BASE)
        # build a prompt template for reuse
        prompt_template = PromptTemplate(
            input_variables=["component_type", "image_dimensions"],
            template=(
                "Given a UI component of type '{component_type}' in an image of size {image_dimensions}, "
                "provide a brief (<= 30 words) description of this component."
            ),
        )
        # Some langchain wrappers use chaining; we will call the LLM directly in helper below.
        logger.info("OLLAMA LLM initialized.")
    except Exception as e:
        logger.warning(f"Could not initialize Ollama LLM: {e}")
        llm_client = None
        USE_OLLAMA = False


def get_component_description(component_type: str, dimensions: str) -> Optional[str]:
    """
    Optional LLM-enhanced description. If Ollama/LLM is not available, return None.
    Keep short and safe.
    """
    if not USE_OLLAMA or llm_client is None:
        return None

    try:
        prompt_text = (
            f"Given a UI component of type '{component_type}' in an image of size {dimensions}, "
            "provide a brief (<=30 words) description of this component."
        )

        # The exact call depends on the Ollama wrapper API. Different langchain_ollama versions may differ.
        # Here we attempt a generic call — adapt if your langchain_ollama uses a different method.
        out = llm_client(prompt_text)

        # out could be a string or an object depending on version
        if isinstance(out, str):
            return out.strip()[:200]
        if isinstance(out, dict) and "text" in out:
            return str(out["text"]).strip()[:200]
        return str(out).strip()[:200]
    except Exception as e:
        logger.warning(f"LLM description failed: {e}")
        return None


def detect_ui_components(image_data: bytes) -> Dict:
    """
    Heuristic detector for UI components using fixed positional rules.
    Returns a JSON-serializable dict with an 'elements' key.
    """
    try:
        img = Image.open(BytesIO(image_data))
        width, height = img.size
        logger.info(f"Received image {width}x{height}")

        if img.mode != "RGB":
            img = img.convert("RGB")

        dimensions = f"{width}x{height}"
        elements: List[Dict] = []

        # Heuristics: (type, confidence, x, y, w, h)
        components = [
            ("header", 0.90, 0, 0, width, int(height * 0.12)),
            ("content", 0.85, 0, int(height * 0.12), width, int(height * 0.68)),
            ("button", 0.88, int(width * 0.02), int(height * 0.18), int(width * 0.20), int(height * 0.06)),
            ("button", 0.87, int(width * 0.60), int(height * 0.18), int(width * 0.20), int(height * 0.06)),
            ("card", 0.86, int(width * 0.02), int(height * 0.38), int(width * 0.45), int(height * 0.30)),
            ("card", 0.85, int(width * 0.53), int(height * 0.38), int(width * 0.45), int(height * 0.30)),
            ("footer", 0.82, 0, int(height * 0.86), width, int(height * 0.14)),
            ("text_input", 0.80, int(width * 0.02), int(height * 0.72), int(width * 0.45), int(height * 0.06)),
        ]

        for comp_type, confidence, x, y, w, h in components:
            # Ask LLM for enhancement if available
            ai_desc = get_component_description(comp_type, dimensions)
            description = ai_desc or f"{comp_type.title()} component"

            elements.append(
                {
                    "type": comp_type,
                    "confidence": round(float(confidence), 2),
                    "description": description,
                    "bounds": {"x": int(x), "y": int(y), "w": int(w), "h": int(h)},
                }
            )

        logger.info(f"Detected {len(elements)} elements (heuristic + optional LLM)")
        return {"elements": elements, "width": width, "height": height}

    except Exception as e:
        logger.exception("Error while detecting UI components")
        # return a safe default JSON structure
        return {
            "elements": [
                {
                    "type": "image",
                    "confidence": 0.5,
                    "description": "Unable to fully analyze image",
                    "bounds": {"x": 0, "y": 0, "w": 0, "h": 0},
                }
            ]
        }


@app.post("/detect-ui-elements")
async def detect_ui_elements(image: UploadFile = File(...)):
    """
    Expects an uploaded file (form multipart). Returns JSON with `elements`.
    """
    try:
        contents = await image.read()
        logger.info(f"Uploaded file: {image.filename}, size: {len(contents)} bytes")

        result = detect_ui_components(contents)
        return JSONResponse(result)

    except Exception as e:
        logger.exception("Unhandled error in endpoint")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/")
async def root():
    # Serve index.html if present (frontend)
    index_path = "index.html"
    if os.path.exists(index_path):
        return FileResponse(index_path)
    return {"message": "UI Component Detector API. POST /detect-ui-elements with multipart file upload."}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=int(os.getenv("PORT", 8000)))
