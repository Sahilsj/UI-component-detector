# UI Component Detection System

An intelligent system that analyzes UI screenshots and identifies UI components (buttons, cards, headers, footers, etc.) with AI-enhanced descriptions using LangChain and local LLM.

## Features

- 🎯 Detects 8+ UI component types
- 📊 Returns confidence scores (0-1)
- 📍 Provides bounding box coordinates
- 🤖 AI-enhanced descriptions via LangChain
- 💻 Interactive web dashboard
- 📦 REST API endpoint
- 🔄 Real-time visualization
- 🚀 Works completely offline

## Architecture

**Backend:** FastAPI + LangChain + Ollama (Local LLM)

**Stack:**
- FastAPI: REST API framework
- Uvicorn: ASGI server
- LangChain: LLM orchestration & prompt management
- Ollama: Local LLM inference (Mistral)
- PIL: Image processing
- Frontend: HTML5 + Vanilla JavaScript

**Why this approach:**
- ✅ LangChain for structured LLM interactions
- ✅ Ollama for local, offline LLM
- ✅ No API keys or costs
- ✅ Fast response times
- ✅ Heuristic detection + AI descriptions

## How It Works

1. User uploads screenshot via web dashboard
2. Image processed with PIL
3. Heuristic algorithm detects component positions
4. LangChain + Ollama generates AI descriptions
5. Returns JSON with component details
6. Canvas visualizes bounding boxes

## Prerequisites

- Python 3.10+
- uv package manager
- Ollama (for local LLM)

## Installation

### 1. Install Ollama

Download and install from: https://ollama.ai

Then pull the Mistral model:
```bash
ollama pull mistral
```

Start Ollama server:
```bash
ollama serve
```

This runs on `http://localhost:11434`

### 2. Clone & Setup Project

```bash
# Clone repository
git clone https://github.com/Sahilsj/UI-component-detector.git
cd UI-component-detector

# Create virtual environment with uv
uv venv

# Activate venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Install dependencies
uv pip install -e .
```

### 3. Run Server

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
      "type": "header",
      "confidence": 0.90,
      "description": "Navigation bar with logo and menu items",
      "bounds": {"x": 0, "y": 0, "w": 800, "h": 120}
    },
    {
      "type": "button",
      "confidence": 0.88,
      "description": "Primary action button for user interaction",
      "bounds": {"x": 20, "y": 150, "w": 200, "h": 60}
    },
    {
      "type": "card",
      "confidence": 0.86,
      "description": "Content card displaying information",
      "bounds": {"x": 20, "y": 250, "w": 360, "h": 240}
    }
  ]
}
```

## Web Dashboard

Visit `http://localhost:8000` to:
- Upload screenshots (drag-drop or file picker)
- View real-time component detection
- See bounding boxes on canvas
- View AI-generated descriptions
- View confidence scores
- Clear and upload new images

## Detected Components

- **header** - Top navigation/header area
- **content** - Main content area
- **button** - Action buttons
- **card** - Content cards/panels
- **footer** - Footer area
- **text_input** - Text input fields

## LangChain Integration

**Components Used:**
- `PromptTemplate` - Structured prompt management
- `OllamaLLM` - Local LLM provider
- `chain.invoke()` - Execute LLM pipeline

**Benefits:**
- Centralized prompt management
- Easy to extend with more tools
- Structured LLM interactions
- Built-in error handling

## Project Structure

```
UI-component-detector/
├── main.py                 # Backend API with LangChain
├── index.html              # Frontend UI
├── pyproject.toml          # Dependencies
├── README.md               # This file
├── CHECKLIST.md            # Requirements verification
├── .gitignore              # Git config
├── generate_samples.py     # Sample image generator
└── samples/
    ├── input-1.png         # Test image 1
    ├── input-2.png         # Test image 2
    ├── input-3.png         # Test image 3
    ├── output-1.json       # Output 1
    ├── output-2.json       # Output 2
    └── output-3.json       # Output 3
```

## Trade-offs & Limitations

**Pros:**
- ✅ Works completely offline
- ✅ No API costs
- ✅ Fast response times
- ✅ LangChain extensibility
- ✅ AI-enhanced descriptions
- ✅ Local LLM (Ollama)

**Cons:**
- ⚠️ Requires Ollama installation
- ⚠️ Heuristic-based positioning
- ⚠️ Works best with standard layouts
- ⚠️ LLM response time varies

## Future Improvements

- Add more component types
- Implement component classification
- Add OCR for text extraction
- Deploy to Railway/Render
- Add batch processing
- Implement response caching
- Support multiple LLM models

## Technologies Used

- Python 3.10+
- FastAPI 0.104
- Uvicorn 0.24
- LangChain 0.1+
- Ollama (Mistral model)
- PIL/Pillow 10.0
- HTML5 + JavaScript

## Troubleshooting

**Ollama not connecting:**
- Ensure Ollama is running: `ollama serve`
- Check connection: `http://localhost:11434`

**LLM descriptions not working:**
- Verify Mistral model is installed: `ollama list`
- Check logs for errors

**Slow response:**
- First request loads model (slower)
- Subsequent requests are faster

## License

MIT License - feel free to use for any purpose

## Author

Sahil - [GitHub](https://github.com/Sahilsj)

## Support

For issues or questions, open an issue on GitHub.

# UI Component Detector

Simple FastAPI backend that detects common UI components in screenshots and returns JSON with:
- `type` (button, card, header, footer, text_input, etc.)
- `confidence` (0.0–1.0)
- `description` (optional — can be enhanced by an LLM)
- `bounds` (x,y,w,h in pixels)

## Quick start (local)
1. Create virtualenv and install:
