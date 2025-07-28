# 🪞 Through the Looking Glass

[![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-Latest-green.svg)](https://fastapi.tiangolo.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Ollama](https://img.shields.io/badge/Ollama-Powered-orange.svg)](https://ollama.ai)

> _"Who in the world am I? Ah, that's the great puzzle."_ — Alice in Wonderland

![Example](assets/example.png)

**Through the Looking Glass** is an experiment in generative UI that transforms natural language input into dynamic, interactive web experiences. Watch as the entire page streams and morphs in real-time using locally-hosted Ollama models for ultra-fast AI-powered HTML generation.

## ✨ Features

- **🎨 Interface Designer**: Design any web interface through natural language - dashboards, games, apps, tools
- **⚡ Ultra-Fast Streaming**: Token-level streaming with Server-Sent Events delivers instant visual feedback as the UI generates
- **🚀 Ollama-Powered**: Leverages locally-hosted Ollama models for lightning-fast inference and complete privacy
- **🔄 Self-Healing**: Automatic error recovery and HTML repair to maintain unbroken design sessions
- **🖥️ Terminal-Style Interface**: Clean, minimal terminal aesthetic with centered input for distraction-free design
- **📱 Responsive Output**: Generated interfaces work seamlessly across desktop and mobile devices

## 🎯 How It Works

1. **Start**: Visit the application and see a clean terminal-style interface with a centered input prompt
2. **Design**: Type your interface description (e.g., "pac-man game", "todo app", "data dashboard", "calculator")
3. **Stream**: Watch as Ollama streams the HTML generation token-by-token, building your interface in real-time
4. **Interact**: Use generated buttons, forms, and controls to further modify and refine the interface
5. **Iterate**: The AI maintains context across modifications for coherent, evolving interface design sessions

## 🚀 Quick Start

### Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) package manager
- [Ollama](https://ollama.ai) with a compatible model

### Installation

1. **Clone the repository**:

   ```bash
   git clone <repository-url>
   cd looking-glass
   ```

2. **Install dependencies**:

   ```bash
   uv sync
   ```

3. **Install in development mode**:

   ```bash
   uv pip install -e .
   ```

4. **Set up Ollama** (if not already installed):

   ```bash
   # Install Ollama
   curl -fsSL https://ollama.ai/install.sh | sh

   # Pull a recommended model
   ollama pull phi3:mini  # Fast, lightweight (2.4GB)
   # or
   ollama pull gemma2:2b  # Even smaller
   # or
   ollama pull llama3:8b  # More capable
   ```

### Running the Application

```bash
uv run looking-glass
```

The application will start on `http://127.0.0.1:8000` with hot reload enabled.

## 🛠️ Development

### Development Commands

```bash
# Install development dependencies
uv sync --group dev

# Run linting
uv run ruff check .

# Run formatting
uv run ruff format .

# Run type checking
uv run mypy .
```

### Environment Setup

The application uses these key technologies:

- **FastAPI**: Modern, fast web framework for Python
- **Ollama**: Local LLM inference server
- **Server-Sent Events**: Real-time streaming to the browser
- **Jinja2**: Template rendering
- **Uvicorn**: ASGI server with hot reload

## 🎨 Example Interface Designs

Try these inputs to experience the streaming interface generation:

- `"pac-man game"` → Interactive Pac-Man game with controls
- `"calculator"` → Working calculator interface with buttons
- `"todo app with dark theme"` → Functional todo list application
- `"data dashboard with charts"` → Interactive data visualization dashboard
- `"photo gallery with filters"` → Image gallery with sorting and filtering
- `"music player interface"` → Audio player with playlist and controls

## 🔧 Configuration

### Ollama Model Selection

Edit `app/llm.py` to change the model:

```python
# For speed (recommended)
model = "phi3:mini"

# For minimal memory usage
model = "gemma2:2b"

# For better reasoning
model = "llama3:8b"
```

### Server Configuration

Edit `app/cli.py` to change host/port:

```python
uvicorn.run("app.main:app", host="0.0.0.0", port=8080, reload=True)
```

## 🐛 Troubleshooting

### Common Issues

1. **"Failed to spawn: looking-glass"**

   - Run `uv pip install -e .` to install the package in development mode

2. **Ollama connection errors**

   - Ensure Ollama is running: `ollama serve`
   - Check if your model is available: `ollama list`

3. **Static files not loading**
   - Verify the `app/static/` directory structure
   - Check FastAPI static file mounting in `main.py`

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes
4. Run tests and linting: `uv run ruff check .`
5. Commit your changes: `git commit -am 'Add feature'`
6. Push to the branch: `git push origin feature-name`
7. Submit a pull request
