# UI Component Detection System

## Architecture

**Backend:** FastAPI + LangChain + Hugging Face Mistral-7B

**Stack:**
- FastAPI: REST API framework
- LangChain: LLM orchestration & prompt management
- Hugging Face: Free LLM inference
- PIL: Image processing

**Why this approach:**
- LangChain provides structured LLM interactions
- Hugging Face free tier (no API costs)
- Mistral-7B: Fast, accurate text generation
- Easy to extend with more tools/chains

## How It Works

1. User uploads screenshot
2. Image dimensions extracted
3. LangChain creates structured prompt
4. Mistral-7B LLM analyzes image info
5. Response parsed to JSON
6. UI components returned with confidence scores

## Setup

### Prerequisites
- Python 3.10+
- Hugging Face API key

### Installation

```bash
# Create venv with uv
uv venv

# Activate venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Install dependencies
uv pip install -e .
```

### Environment Variables

Create `.env` file:
```
HF_API_KEY=your-huggingface-api-key
```

Get your key from: https://huggingface.co/settings/tokens

### Run Server

```bash
python main.py
```

Server runs on `http://localhost:8000`

## API Usage

### Endpoint: POST /detect-ui-elements

**Request:**
```bash
curl -X POST "http://localhost:8000/detect-ui-elements" \
  -F "image=@screenshot.png"
```

**Response:**
```json
{
  "elements": [
    {
      "type": "button",
      "confidence": 0.95,
      "description": "Primary CTA button in top-left",
      "bounds": {"x": 100, "y": 50, "w": 120, "h": 40}
    },
    {
      "type": "text",
      "confidence": 0.98,
      "description": "Header text 'Welcome'",
      "bounds": {"x": 150, "y": 20, "w": 200, "h": 30}
    }
  ]
}
```

## LangChain Integration

**Components:**
- `HuggingFaceEndpoint`: LLM provider
- `PromptTemplate`: Structured prompt management
- `LLMChain`: Orchestrates LLM calls

**Benefits:**
- Centralized prompt management
- Easy to add caching/logging
- Extensible for multi-step workflows
- Built-in error handling

## Trade-offs & Limitations

**Pros:**
- Free (Hugging Face tier)
- No API costs
- Works locally
- LangChain extensibility

**Cons:**
- Slower than commercial APIs
- Rate limits on free tier
- Requires internet connection
- Fallback to basic detection if LLM fails

## Future Improvements

- Add LangChain caching for repeated images
- Implement LangGraph for multi-step workflows
- Add memory for conversation history
- Local model option (Ollama)
- Deployment to Railway/Render
- Batch processing with LangChain
