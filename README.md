# Daksha - Automated Attendance System 🎓

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Face Recognition](https://img.shields.io/badge/Face%20Recognition-Enabled-brightgreen.svg)](https://github.com/ageitgey/face_recognition)

An intelligent, automated attendance tracking system using facial recognition technology. Daksha eliminates manual attendance marking, prevents proxy attendance, and provides real-time attendance management through Firebase integration.

## 🌟 Features

- **Real-time Face Recognition**: Accurate face detection and recognition using state-of-the-art algorithms
- **Automated Attendance Marking**: No manual intervention required
- **Firebase Integration**: Cloud-based attendance data storage and management
- **Email Notifications**: Automated attendance summary reports via email
- **Voice Announcements**: Audio feedback when attendance is marked (Text-to-Speech)
- **CSV Export**: Local attendance records in CSV format
- **Modern Architecture**: Production-ready code structure with modular design
- **Configuration Management**: Environment-based configuration using `.env` files
- **Comprehensive Logging**: Detailed logging for debugging and monitoring

## 📋 Table of Contents

- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Features in Detail](#features-in-detail)
- [Web Dashboard](#web-dashboard)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)
- [Acknowledgments](#acknowledgments)

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- Webcam (for face recognition)
- CMake (for dlib installation)
- Visual Studio Build Tools (Windows) or build-essential (Linux)

### Step 1: Clone the Repository

```bash
git clone https://github.com/vishwaskv362/ProjectDaksha.git
cd ProjectDaksha
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: Installing `dlib` may take some time. If you encounter issues, refer to the [Troubleshooting](#troubleshooting) section.

### Step 4: Setup Face Dataset

1. Create face images for each person you want to recognize
2. Save images in `data/faces/` directory
3. Name format: `PersonName.jpg` (e.g., `JohnDoe.jpg`, `JaneSmith.jpg`)
4. Use clear, front-facing photos for best results

### Step 5: Configure Environment

```bash
# Copy example environment file
cp config/.env.example config/.env

# Edit config/.env with your credentials
```

## ⚙️ Configuration

Edit `config/.env` with your settings:

```env
# Firebase Configuration
FIREBASE_URL=https://your-project.firebaseio.com/

# Email Configuration
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=465
SENDER_EMAIL=your-email@gmail.com
SENDER_PASSWORD=your-app-password
RECIPIENT_EMAILS=recipient1@gmail.com,recipient2@gmail.com

# Text-to-Speech Configuration
TTS_ENABLED=true
TTS_VOICE_ID=1
TTS_VOLUME=0.5

# Logging Configuration
LOG_LEVEL=INFO
```

### Gmail App Password Setup

For Gmail SMTP:
1. Enable 2-Factor Authentication on your Google account
2. Go to [App Passwords](https://myaccount.google.com/apppasswords)
3. Generate an app password for "Mail"
4. Use this password in the `.env` file

## 📖 Usage

### Running the Application

```bash
# From project root directory
python src/main.py
```

### Controls

- **Q**: Quit application and send attendance summary email
- **ESC**: Emergency stop (no email sent)

### Workflow

1. **Startup**: Application loads known faces from `data/faces/`
2. **Recognition**: Camera captures faces and recognizes individuals
3. **Attendance**: First recognition marks attendance for that person
4. **Notification**: Voice announcement confirms attendance
5. **Firebase**: Attendance posted to cloud database (if enabled)
6. **Shutdown**: Press 'Q' to quit and receive email summary

## 📁 Project Structure

```
ProjectDaksha/
├── src/
│   ├── core/
│   │   ├── face_recognition_engine.py  # Face recognition logic
│   │   └── attendance_manager.py       # Attendance tracking
│   ├── services/
│   │   ├── firebase_service.py         # Firebase integration
│   │   ├── email_service.py            # Email notifications
│   │   └── tts_service.py              # Text-to-speech
│   ├── utils/
│   │   ├── config.py                   # Configuration management
│   │   └── logger.py                   # Logging setup
│   └── main.py                         # Application entry point
├── data/
│   ├── faces/                          # Face images dataset
│   ├── models/                         # ML models (Haar Cascade)
│   └── attendance/                     # CSV attendance records
├── frontend/
│   ├── index.html                      # Web dashboard
│   └── assets/
│       ├── css/                        # Stylesheets
│       └── js/                         # JavaScript files
├── config/
│   └── .env.example                    # Environment template
├── logs/                               # Application logs
├── docs/                               # Documentation
├── tests/                              # Unit tests
├── requirements.txt                    # Python dependencies
├── setup.py                            # Package setup
├── .gitignore                          # Git ignore rules
└── README.md                           # This file
```

## 🔍 Features in Detail

### Face Recognition Engine

- Uses `face_recognition` library (built on dlib)
- Real-time face detection and encoding
- Configurable recognition tolerance
- Optimized for performance with frame scaling

### Attendance Management

- Prevents duplicate attendance marking
- CSV-based local storage
- Date-wise attendance files
- Timestamp recording (entry time)
- Export functionality for reports

### Firebase Integration

- Real-time database updates
- Hierarchical data structure: `/PresentList/{Date}/{Hour}`
- Optional feature (works without Firebase)
- Automatic retry mechanism

### Email Notifications

- SMTP-based email delivery
- Attendance summary with date and names
- Multiple recipients support
- Configurable SMTP settings

### Voice Feedback

- Text-to-speech announcements
- Customizable voice and volume
- Welcome message on attendance marking
- Can be disabled via configuration

## 🌐 Web Dashboard

Access the web interface by opening `frontend/index.html` in a browser.

**Features:**
- View project information
- Access Firebase console
- Team member details
- Contact information
- Testimonials from users

## 🐛 Troubleshooting

### dlib Installation Issues

**Windows:**
```bash
# Install Visual Studio Build Tools first
# Then install CMake
pip install cmake
pip install dlib
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install build-essential cmake
sudo apt-get install libopenblas-dev liblapack-dev
pip install dlib
```

**Mac:**
```bash
brew install cmake
pip install dlib
```

### Camera Not Opening

- Check if camera is being used by another application
- Try different `CAMERA_INDEX` values (0, 1, 2, etc.)
- Verify camera permissions in system settings

### Face Not Recognized

- Ensure good lighting conditions
- Use clear, front-facing photos in dataset
- Adjust `FACE_RECOGNITION_TOLERANCE` (lower = stricter)
- Add multiple photos per person for better accuracy

### Import Errors

```bash
# Reinstall dependencies
pip uninstall -r requirements.txt -y
pip install -r requirements.txt
```

### Firebase Connection Issues

- Verify Firebase URL in `.env`
- Check internet connection
- Ensure Firebase project is active
- Validate Firebase database rules

## 🤝 Contributing

We welcome contributions! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Setup

```bash
# Install development dependencies
pip install -r requirements.txt
pip install -e ".[dev]"

# Run tests
pytest tests/

# Format code
black src/

# Lint code
flake8 src/
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Global Academy of Technology** - For project support and guidance
- **Prof. Dheeraj D** - Project guide and mentor
- **Prof. Manasa C & Prof. Krupa K S** - Feedback and requirements
- **[face_recognition](https://github.com/ageitgey/face_recognition)** - Face recognition library
- **OpenCV** - Computer vision functionality
- **Firebase** - Cloud database services

## 👥 Team

- **Abhishek Vasudev** - Developer ([abhishektatachar@gmail.com](mailto:abhishektatachar@gmail.com))
- **Vishwas K V** - Developer ([vishwas.kv362@gmail.com](mailto:vishwas.kv362@gmail.com))

## 📞 Contact

For questions, feedback, or support:

- Email: abhishektatachar@gmail.com, vishwas.kv362@gmail.com
- Location: Bangalore, Karnataka, India
- Institution: Global Academy of Technology

## 🗺️ Roadmap

- [ ] Mobile application (Android/iOS)
- [ ] Admin dashboard for attendance reports
- [ ] Multiple camera support
- [ ] Student/teacher portal
- [ ] Attendance analytics and insights
- [ ] Integration with learning management systems
- [ ] Anti-spoofing (liveness detection)
- [ ] REST API for third-party integrations

## 📊 System Requirements

- **CPU**: Dual-core processor or better
- **RAM**: 4GB minimum, 8GB recommended
- **Camera**: 720p or better
- **OS**: Windows 10/11, Ubuntu 18.04+, macOS 10.14+
- **Python**: 3.8 or higher
- **Internet**: Required for Firebase and email features

## 🔒 Security Considerations

- Store credentials in `.env` file (never commit to Git)
- Use app-specific passwords for email
- Secure Firebase with proper database rules
- Consider encrypting attendance data
- Implement access controls for web dashboard

## 📈 Performance Optimization

- Adjust `FACE_RECOGNITION_SCALE` for speed vs accuracy trade-off
- Use GPU acceleration if available (CUDA)
- Optimize camera resolution settings
- Consider using face detection before recognition
- Batch process images for encoding

---

**Made with ❤️ by Team Daksha - Global Academy of Technology**

*"An investment in knowledge pays the best interest." - Benjamin Franklin*
