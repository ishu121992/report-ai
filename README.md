# 🤖 AI Chat Assistant - Flask ChatGPT Clone

A full-featured ChatGPT-like web application built with Flask, featuring real-time streaming responses, user authentication, chat history, document processing, and a modern professional UI.

![Flask](https://img.shields.io/badge/Flask-2.3.3-blue)
![Python](https://img.shields.io/badge/Python-3.8+-green)
![License](https://img.shields.io/badge/License-MIT-yellow)
![OpenAI](https://img.shields.io/badge/OpenAI-API-orange)

## ✨ Features

### 🚀 **Core Chat Features**
- **Real-time Streaming**: Token-by-token AI responses with WebSocket communication
- **Multiple AI Models**: Support for GPT-3.5, GPT-4, GPT-4o, and latest GPT-5 series (GPT-5, GPT-5-Mini, GPT-5-Nano)
- **Smart Conversations**: Context-aware conversations with memory persistence
- **Demo Mode**: Works without API key using intelligent echo responses

### 👤 **User Management**
- **Secure Authentication**: Registration, login with password hashing
- **User Preferences**: Customizable settings (theme, model, temperature, token limits)
- **Admin Dashboard**: Basic user management and system monitoring
- **Session Management**: Persistent login with Flask-Login

### 💬 **Chat Management**
- **Multiple Chats**: Create, rename, delete, and organize conversations
- **Chat History**: Persistent sidebar with recent conversations
- **Search Functionality**: Find specific chats quickly
- **Export Feature**: Download chat conversations in various formats
- **Auto-save**: Automatic conversation saving

### 🎨 **Modern UI/UX**
- **Professional Design**: Clean, modern interface with TailwindCSS
- **Dark/Light Mode**: Toggle with user preference persistence
- **Responsive Design**: Works seamlessly on desktop and mobile
- **Real-time Indicators**: Typing animations, connection status
- **Copy to Clipboard**: Universal copy functionality with fallback support

### 📎 **Advanced Document Processing**
- **Multi-format Support**: PDF, Word, Excel, PowerPoint, images, text files
- **Intelligent Extraction**: Smart text extraction based on file type
- **OCR Capabilities**: Extract text from images using Tesseract
- **Large File Support**: Up to 10MB file processing
- **Attachment Memory**: Documents stay in conversation context

### 📝 **Rich Content Rendering**
- **Full Markdown Support**: GitHub Flavored Markdown with tables, lists, code blocks
- **Syntax Highlighting**: Code syntax highlighting with Highlight.js
- **Professional Typography**: Enhanced readability with proper spacing and formatting
- **Interactive Elements**: Collapsible sections, tooltips, and rich formatting

## 🛠️ Tech Stack

### Backend
- **Framework**: Flask 2.3.3 with Blueprint architecture
- **Database**: SQLite (development) / PostgreSQL (production) with SQLAlchemy ORM
- **Real-time**: Flask-SocketIO with WebSocket support
- **Authentication**: Flask-Login with Werkzeug password hashing
- **Migrations**: Flask-Migrate for database version control

### Frontend
- **Templates**: Jinja2 with component-based structure
- **Styling**: TailwindCSS for utility-first styling
- **JavaScript**: Vanilla JS with Socket.IO client
- **Markdown**: Marked.js with syntax highlighting
- **Icons**: SVG icons with dark mode support

### Document Processing
- **PDF**: PyPDF2 for text extraction
- **Office**: python-docx, python-pptx, openpyxl for Microsoft Office formats
- **Images**: Pillow + pytesseract for OCR text extraction
- **Text**: Native support for various text formats

### AI Integration
- **OpenAI API**: Latest client library with streaming support
- **Model Support**: GPT-3.5, GPT-4, GPT-4o, GPT-5 series
- **Parameter Handling**: Smart parameter management for different models
- **Error Handling**: Graceful fallbacks and demo mode

## 🚀 Quick Start

### 1. **Installation**

```bash
# Clone the repository
git clone <repository-url>
cd report-ai

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. **Environment Setup**

Create a `.env` file in the root directory:

```env
# Security
SECRET_KEY=your-super-secret-key-here-change-in-production

# OpenAI Configuration
OPENAI_API_KEY=your-openai-api-key-here
DEFAULT_MODEL=gpt-5

# Database
DATABASE_URL=sqlite:///chatapp.db

# Flask Configuration
FLASK_ENV=development
```

**🔒 Security Note**: The application only uses API keys from the `.env` file, never from system environment variables.

### 3. **Database Setup**

```bash
# Initialize database migrations
flask db init

# Create initial migration
flask db migrate -m "Initial migration"

# Apply migrations
flask db upgrade
```

### 4. **Optional: OCR Setup**

For image text extraction, install Tesseract OCR:

**Windows:**
1. Download from [Tesseract GitHub](https://github.com/tesseract-ocr/tesseract)
2. Install and add to PATH

**Linux/macOS:**
```bash
# Ubuntu/Debian
sudo apt-get install tesseract-ocr

# macOS
brew install tesseract
```

### 5. **Run the Application**

```bash
python run.py
```

Open your browser and navigate to: **http://localhost:5000**

## 📖 Usage Guide

### Getting Started
1. **Sign Up**: Create a new account at `/auth/signup`
2. **Login**: Sign in at `/auth/login`
3. **Start Chatting**: Begin a conversation by typing a message
4. **Upload Documents**: Click the 📎 icon to attach files for analysis

### Advanced Features
- **Model Selection**: Choose from various AI models in the dropdown
- **Settings**: Access advanced settings via the gear icon
- **Chat Management**: Use sidebar to organize and search conversations
- **Theme Toggle**: Click 🌓 to switch between light/dark modes
- **Export Chats**: Download conversations for backup or sharing

### File Upload Support

#### 📄 **Supported Document Types**
- **PDF Files** (`.pdf`) - Full text extraction with page separation
- **Microsoft Word** (`.docx`) - Text, paragraphs, and tables
- **PowerPoint** (`.pptx`) - Slide-by-slide content extraction
- **Excel** (`.xlsx`, `.xls`) - Spreadsheet data with formatting
- **Text Files** (`.txt`, `.md`, `.csv`, `.json`) - Direct content reading
- **Images** (`.jpg`, `.png`, `.tiff`, `.bmp`, `.webp`) - OCR text extraction

#### 💡 **File Processing Features**
- **Intelligent Detection**: Automatic file type recognition
- **Context Preservation**: Uploaded content stays in conversation memory
- **Clean UI**: Compact attachment display with detailed tooltips
- **Error Handling**: Graceful fallbacks for unsupported formats

## 🏗️ Project Structure

```
report-ai/
├── app/
│   ├── __init__.py              # Application factory
│   ├── models.py                # Database models (User, Chat, Message)
│   ├── auth/                    # Authentication blueprint
│   │   ├── routes.py            # Login, signup, logout routes
│   │   └── templates/           # Auth templates
│   ├── chat/                    # Chat functionality
│   │   ├── routes.py            # Chat interface routes
│   │   ├── socketio_events.py   # WebSocket event handlers
│   │   └── templates/           # Chat interface templates
│   ├── api/                     # API endpoints
│   │   └── routes.py            # REST API for settings, file upload
│   ├── admin/                   # Admin dashboard
│   │   ├── routes.py            # Admin interface
│   │   └── templates/           # Admin templates
│   ├── services/                # Business logic
│   │   ├── llm_service.py       # OpenAI integration
│   │   └── file_processor.py    # Document processing
│   └── templates/               # Base templates and layouts
├── migrations/                  # Database migrations
├── static/                      # Static assets
├── config.py                    # Configuration management
├── requirements.txt             # Python dependencies
├── run.py                       # Application entry point
├── .env                         # Environment variables
├── .gitignore                   # Git ignore rules
└── README.md                    # This file
```

## 🔧 Configuration

### OpenAI Models Configuration

The application supports multiple AI models with intelligent parameter handling:

| Model | Temperature | Max Tokens | Best For |
|-------|------------|------------|----------|
| `gpt-5` | Fixed (1.0) | max_completion_tokens | Complex reasoning, broad knowledge |
| `gpt-5-mini` | Fixed (1.0) | max_completion_tokens | Cost-optimized reasoning |
| `gpt-5-nano` | Fixed (1.0) | max_completion_tokens | High-throughput simple tasks |
| `gpt-4o` | Configurable | max_tokens | Advanced reasoning |
| `gpt-4-turbo` | Configurable | max_tokens | Fast, capable responses |
| `gpt-3.5-turbo` | Configurable | max_tokens | General purpose, cost-effective |

### User Settings

Users can customize:
- **Default Model**: Choose preferred AI model
- **Temperature**: Control response creativity (0-2, model dependent)
- **Max Tokens**: Set response length limits (0 = unlimited)
- **Theme**: Light/dark mode preference
- **Auto-save**: Automatic conversation saving

### Database Configuration

**Development (SQLite):**
```env
DATABASE_URL=sqlite:///chatapp.db
```

**Production (PostgreSQL):**
```env
DATABASE_URL=postgresql://user:password@localhost/chatapp
```

## 🔌 API Reference

### Authentication Endpoints
- `POST /auth/login` - User login
- `POST /auth/signup` - User registration
- `GET /auth/logout` - User logout

### Chat Interface
- `GET /` - Main chat interface
- `GET /chat/<id>` - View specific chat

### REST API
- `GET/POST /api/user/settings` - User preferences
- `POST /api/user/theme` - Update theme
- `POST /api/chat/<id>/rename` - Rename chat
- `DELETE /api/chat/<id>` - Delete chat
- `POST /api/file/upload` - File upload and processing

### WebSocket Events
- `send_message` - Send chat message with attachments
- `message_received` - Receive user message
- `message_chunk` - Receive AI response chunk (streaming)
- `message_complete` - AI response complete
- `chat_created` - New chat created notification

### Admin Dashboard
- `GET /admin/dashboard` - Admin interface (requires admin privileges)

## 🚀 Deployment

### Development
```bash
export FLASK_ENV=development  # Windows: set FLASK_ENV=development
python run.py
```

### Production Setup

1. **Environment Configuration**
```env
FLASK_ENV=production
SECRET_KEY=your-production-secret-key
DATABASE_URL=postgresql://user:password@localhost/chatapp
```

2. **WSGI Server (Gunicorn)**
```bash
pip install gunicorn eventlet
gunicorn --worker-class eventlet -w 1 --bind 0.0.0.0:5000 run:app
```

3. **Docker Deployment**
```dockerfile
FROM python:3.10-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 5000

CMD ["gunicorn", "--worker-class", "eventlet", "-w", "1", "--bind", "0.0.0.0:5000", "run:app"]
```

4. **Nginx Configuration**
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /socket.io/ {
        proxy_pass http://localhost:5000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }
}
```

## 🔒 Security Features

- **Password Security**: Werkzeug password hashing with salt
- **Session Management**: Secure session handling with Flask-Login
- **Input Validation**: Comprehensive input sanitization
- **File Security**: File type validation and size limits
- **Environment Isolation**: Secure configuration management
- **SQL Injection Protection**: SQLAlchemy ORM with parameterized queries
- **XSS Prevention**: Template auto-escaping and content sanitization

## 🧪 Testing

### Manual Testing Checklist

#### Authentication
- [ ] User registration with validation
- [ ] User login and logout
- [ ] Session persistence across browser restarts

#### Chat Functionality
- [ ] Create new conversations
- [ ] Send messages and receive AI responses
- [ ] Real-time streaming responses
- [ ] Chat history and persistence

#### File Upload
- [ ] PDF document processing
- [ ] Microsoft Office files (Word, Excel, PowerPoint)
- [ ] Image OCR text extraction
- [ ] Error handling for unsupported files

#### UI/UX
- [ ] Theme switching (light/dark)
- [ ] Responsive design on mobile/desktop
- [ ] Copy-to-clipboard functionality
- [ ] Markdown rendering with syntax highlighting

#### Settings & Admin
- [ ] User preferences saving
- [ ] Model selection and parameter changes
- [ ] Admin dashboard access (for admin users)

### Test Files to Try
1. **PDF Document** - Any text-based PDF
2. **Word Document** - .docx file with tables and formatting
3. **Excel Spreadsheet** - .xlsx with multiple sheets
4. **Image with Text** - Screenshot or photo with text
5. **PowerPoint** - .pptx presentation

## 🐛 Troubleshooting

### Common Issues

**Import/Dependency Errors**
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

**Database Issues**
```bash
# Reset database if needed
rm chatapp.db
flask db upgrade
```

**WebSocket Connection Problems**
- Check browser developer tools for errors
- Ensure Flask-SocketIO is properly installed
- Verify port 5000 is not blocked

**OpenAI API Issues**
- Verify API key in `.env` file
- Check API quota and billing status
- Monitor rate limits in OpenAI dashboard

**File Upload Problems**
- Ensure file size is under 10MB
- Check file format is supported
- Install Tesseract for OCR functionality

**OCR Not Working**
```bash
# Install Tesseract OCR
# Windows: Download from GitHub releases
# Linux: sudo apt-get install tesseract-ocr
# macOS: brew install tesseract
```

### Debugging Tips

1. **Enable Debug Mode**
```env
FLASK_ENV=development
```

2. **Check Browser Console**
- Open Developer Tools (F12)
- Look for JavaScript errors in Console tab
- Monitor Network tab for failed requests

3. **Server Logs**
- Check terminal output for Flask errors
- Enable detailed logging in production

4. **Database Inspection**
```bash
# Connect to SQLite database
sqlite3 chatapp.db
.tables
.schema users
```

## 🤝 Contributing

1. **Fork the Repository**
2. **Create Feature Branch**
```bash
git checkout -b feature/amazing-feature
```
3. **Make Changes**
4. **Add Tests** (if applicable)
5. **Commit Changes**
```bash
git commit -m "Add amazing feature"
```
6. **Push to Branch**
```bash
git push origin feature/amazing-feature
```
7. **Open Pull Request**

### Development Guidelines
- Follow PEP 8 style guidelines
- Add docstrings to new functions
- Update README for new features
- Test thoroughly before submitting

## 📋 Roadmap

### Upcoming Features
- [ ] **Video Processing**: Audio transcription for video files
- [ ] **Advanced OCR**: Multi-language support and layout detection
- [ ] **Cloud Integration**: Google Drive, Dropbox file access
- [ ] **Batch Processing**: Multiple file uploads
- [ ] **API Rate Limiting**: Prevent abuse and manage costs
- [ ] **Chat Sharing**: Public/private chat sharing links
- [ ] **Plugin System**: Extensible functionality framework

### Performance Improvements
- [ ] **Caching Layer**: Redis for session and response caching
- [ ] **Background Processing**: Celery for long-running tasks
- [ ] **Database Optimization**: Query optimization and indexing
- [ ] **CDN Integration**: Static asset optimization

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **OpenAI** for providing the GPT API
- **Flask** community for the excellent framework
- **TailwindCSS** for the utility-first CSS framework
- **Socket.IO** for real-time communication
- **Tesseract OCR** for optical character recognition

## 📞 Support

### Getting Help
1. **Check Documentation**: Review this README thoroughly
2. **Search Issues**: Look for similar problems in GitHub issues
3. **Create Issue**: Open a new issue with detailed description
4. **Community**: Join discussions in GitHub Discussions

### Contact
- **GitHub Issues**: For bug reports and feature requests
- **Documentation**: This README and inline code comments
- **Community**: GitHub Discussions for general questions

---

**🚀 Ready to build amazing AI-powered conversations with document intelligence!**

*Built with ❤️ using Flask, OpenAI, and modern web technologies.*