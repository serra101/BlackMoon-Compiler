# 🚀 BlackMoon Compiler - Advanced Online Code Editor & Compiler

A feature-rich, AI-powered online compiler and code editor with multi-language support, file management, and intelligent code explanations.

## ✨ Features (Phase 1)

### 🗂️ File Management System
- ✅ **Project-based Organization** - Create and manage multiple projects
- ✅ **File Tree Sidebar** - Visual file browser with intuitive navigation
- ✅ **File Operations** - Create, read, save, delete, and rename files
- ✅ **Multi-file Editing** - Work with multiple files using tabs
- ✅ **Auto-save Support** - Keyboard shortcuts (Ctrl+S) for quick saving

### 🔧 Enhanced Code Editor
- ✅ **Syntax Highlighting** - CodeMirror-powered highlighting for all languages
- ✅ **Multiple Language Support** - Python, C, C++, Java, JavaScript, Go, Rust
- ✅ **Code Folding** - Collapse/expand code blocks
- ✅ **Bracket Matching** - Highlight matching brackets
- ✅ **Line Numbers** - Clear line numbering
- ✅ **Keyboard Shortcuts** - Professional IDE-like shortcuts
- ✅ **Dark Theme** - Eye-friendly twilight theme

### 🤖 AI-Powered Learning Features
- ✅ **AI Code Explainer** - Google Gemini-powered code analysis
- ✅ **Multiple Explanation Types**:
  - Comprehensive overview
  - Line-by-line breakdown
  - Concept-focused explanations
  - Code optimization suggestions (coming soon)
  - Bug detection (coming soon)
- ✅ **Fallback Mode** - Template-based explanations when AI is not configured
- ✅ **API Key Management** - Easy configuration through settings modal

### 🎨 UI/UX Enhancements
- ✅ **Modern Dark Theme** - Professional VS Code-inspired design
- ✅ **Responsive Layout** - Works on desktop and tablets
- ✅ **Modal Dialogs** - Clean modal interactions
- ✅ **Real-time Terminal** - WebSocket-based terminal output
- ✅ **Notifications** - Toast-style success/error messages
- ✅ **File Tabs** - Multi-file tab management

### 🎯 Compiler Features
- ✅ **Multi-language Execution** - Run code in 7+ languages
- ✅ **Real-time Output** - Live terminal output via WebSocket
- ✅ **Interactive Input** - Terminal input support
- ✅ **Error Handling** - Clear error messages and feedback
- ✅ **Security** - JWT-based authentication and authorization

## 🛠️ Installation

### Prerequisites
- **Python 3.8+** and `pip`
- **Docker** (required for sandboxed code execution in the terminal; pulls `python:3.11-slim`, `gcc:latest`, `openjdk:17-slim`, `node:18-alpine`, `golang:1.21-alpine`, and `rust:1.75-alpine` on demand)

### Quick Setup

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd <repo-folder>
```

2. **Create and activate virtual environment**
```bash
# Windows (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
```bash
# Windows (PowerShell)
Copy-Item .env.example .env

# Linux/Mac
cp .env.example .env
```
Edit `.env` and set:
- `SECRET_KEY` to a secure random string
- `GEMINI_API_KEY` (optional, for AI Code Explainer & AI Chat; users can also set a personal key in the Settings modal)

5. **Run the application**
```bash
python main.py
```

6. **Access the application**
Open your browser and navigate to:
```
http://localhost:8081
```
*(If `HOST=0.0.0.0` is used, connect via `http://localhost:8081` or your machine's local IP.)*

## 🔑 Getting a Gemini API Key (Free!)

To enable AI-powered code explanations:

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy your API key
5. In BlackMoon Compiler:
   - Click the Settings icon (⚙️) in the top right
   - Paste your API key
   - Click "Save API Key"

**Note:** Gemini API has a generous free tier perfect for learning and development!

## 📖 Usage Guide

### Creating Your First Project

1. **Sign Up / Login**
   - Create an account or login with existing credentials
   - Your projects are user-specific and secure

2. **Create a New Project**
   - Click the "+ New Project" button
   - Enter a project name (e.g., "My Python Project")
   - Click "Create Project"

3. **Create Files**
   - Select your project from the dropdown
   - Click the "+" icon in the file sidebar
   - Enter a filename (e.g., `main.py`, `hello.c`)
   - Start coding!

4. **Write and Run Code**
   - Write your code in the editor
   - Select the appropriate language from the dropdown
   - Click "▶ Run" to execute
   - View output in the terminal panel

5. **AI Code Explanation**
   - Write or paste some code
   - Click "🤖 AI Explain"
   - Choose explanation type (Comprehensive, Line-by-line, Concepts)
   - Learn from AI-generated insights!

### Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+S` | Save current file |
| `F5` or `Ctrl+Enter` | Run code |
| `Ctrl+/` | Toggle comment |
| `Ctrl+D` | Select next occurrence |
| `Ctrl+Shift+D` | Delete line |
| `Ctrl+Alt+L` | Format code |

## 🏗️ Project Structure

```
blackmoon-compiler/
├── main.py                 # FastAPI application entry point & API routes
├── config.py               # Environment configuration and execution limits
├── auth.py                 # JWT authentication, user store, and share links
├── file_manager.py         # Per-user project and file management
├── ai_explainer.py         # Google Gemini AI code explainer & fallback mode
├── terminal_handler.py     # WebSocket Docker-backed code execution handler
├── backend.py              # Aggregator module for terminal components
├── backend_handler.py      # Extracted terminal handler module
├── backend_ws.py           # Extracted WebSocket endpoint helper
├── linter.py               # Multi-language code linting
├── formatter.py            # Multi-language code formatting
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variables template
├── .gitignore              # Git ignore rules
└── static/                 # Frontend files
    ├── index.html          # Main IDE HTML
    ├── login.html          # Login page
    ├── signup.html         # Signup page
    ├── share_view.html     # Shared file viewer page
    ├── script.js           # Frontend JavaScript logic
    ├── styles.css          # CSS styling
    └── blackmoon.ico       # Application icon
```
*(At runtime, `users.json` and `user_projects/` are created automatically and are excluded from Git via `.gitignore`.)*

## 🔒 Security Features

- **JWT Authentication** - Secure token-based auth
- **Password Hashing** - bcrypt encryption for passwords
- **User Isolation** - Projects are user-specific
- **CORS Protection** - Configurable CORS settings
- **Input Validation** - Pydantic models for request validation
- **Code Execution Limits** - Timeout and size restrictions

## 🐛 Troubleshooting

### Common Issues

**1. Port Already in Use**
```bash
# Change port in .env or config.py
PORT=8082
```

**2. Module Import Errors**
```bash
# Ensure virtual environment is activated
pip install -r requirements.txt
```

**3. WebSocket Connection Failed**
```bash
# Check firewall settings
# Ensure no proxy is blocking WebSocket connections
```

**4. AI Features Not Working**
```bash
# Install google-generativeai
pip install google-generativeai

# Configure API key in Settings modal
```

**5. File Save Errors**
```bash
# Check user_projects/ directory permissions
# Ensure write access to the directory
```

## 📦 Dependencies

### Backend
- **FastAPI** - Modern web framework
- **Uvicorn** - ASGI server
- **WebSockets** - Real-time communication
- **PassLib** - Password hashing
- **Python-Jose** - JWT tokens
- **PyJWT** - JWT implementation
- **Google-GenerativeAI** - Gemini API client

### Frontend
- **CodeMirror** - Code editor component
- **Font Awesome** - Icons
- **Vanilla JavaScript** - No framework dependencies

## 🚀 Future Enhancements (Planned)

### Phase 2
- [ ] Code snippets library
- [ ] Interactive tutorials
- [ ] Performance profiling
- [ ] Theme customization
- [ ] File templates
- [ ] Import/Export projects as ZIP

### Phase 3
- [ ] Real-time collaborative coding
- [ ] Advanced AI features (optimization, refactoring)
- [ ] Analytics dashboard
- [ ] Mobile optimization
- [ ] Git integration
- [ ] Cloud sync

## 📝 API Documentation

Once the server is running, visit:
```
http://localhost:8081/docs
```

This provides interactive Swagger API documentation.

## 🤝 Contributing

Contributions are welcome! This is an educational project perfect for learning full-stack development.

## 📄 License

This project is for educational purposes.

## 👨‍💻 Developer

Built with ❤️ for learning and teaching programming.

## 🙏 Acknowledgments

- Google Gemini for AI capabilities
- CodeMirror for the excellent editor
- FastAPI for the amazing Python framework
- Font Awesome for icons
- The open-source community

---

**Happy Coding! 🎉**

For issues or questions, please create an issue in the repository.
