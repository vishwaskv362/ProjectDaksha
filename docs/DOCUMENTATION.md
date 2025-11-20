# Documentation

## Table of Contents

1. [Architecture Overview](#architecture-overview)
2. [Module Documentation](#module-documentation)
3. [API Reference](#api-reference)
4. [Configuration Guide](#configuration-guide)
5. [Deployment Guide](#deployment-guide)

## Architecture Overview

Daksha follows a modular architecture with clear separation of concerns:

```
┌─────────────────────────────────────────────────┐
│                   Main Application               │
│                   (src/main.py)                  │
└─────────────┬───────────────────────────────────┘
              │
       ┌──────┴──────┐
       │             │
       ▼             ▼
┌─────────────┐  ┌──────────────┐
│   Core      │  │  Services    │
│  Modules    │  │              │
├─────────────┤  ├──────────────┤
│ Face Engine │  │  Firebase    │
│ Attendance  │  │  Email       │
│   Manager   │  │  TTS         │
└─────────────┘  └──────────────┘
       │
       ▼
┌─────────────┐
│   Utils     │
├─────────────┤
│  Config     │
│  Logger     │
└─────────────┘
```

## Module Documentation

### Core Modules

#### Face Recognition Engine (`src/core/face_recognition_engine.py`)

Handles all face recognition operations:
- Loading known faces from dataset
- Real-time face detection
- Face encoding and matching
- Drawing recognition results

**Key Methods:**
- `_load_known_faces()`: Loads and encodes faces from dataset
- `recognize_faces(frame, scale)`: Recognizes faces in a frame
- `draw_recognition_results(frame, faces)`: Annotates frame with results

#### Attendance Manager (`src/core/attendance_manager.py`)

Manages attendance records:
- CSV-based storage
- Duplicate prevention
- Date-wise tracking
- Export functionality

**Key Methods:**
- `mark_attendance(name)`: Marks attendance for a person
- `is_marked_today(name)`: Checks if already marked
- `get_today_attendance()`: Returns today's records
- `export_summary()`: Exports formatted summary

### Services

#### Firebase Service (`src/services/firebase_service.py`)

Integrates with Firebase Realtime Database:
- Connection management
- Data posting
- Error handling

#### Email Service (`src/services/email_service.py`)

Handles email notifications:
- SMTP configuration
- Summary email composition
- Multi-recipient support

#### TTS Service (`src/services/tts_service.py`)

Provides voice announcements:
- Text-to-speech initialization
- Voice configuration
- Announcement methods

### Utilities

#### Config (`src/utils/config.py`)

Centralized configuration management:
- Environment variable loading
- Path management
- Default values
- Validation

#### Logger (`src/utils/logger.py`)

Logging setup and configuration:
- File and console logging
- Log level management
- Formatted output

## API Reference

### FaceRecognitionEngine

```python
engine = FaceRecognitionEngine(
    dataset_path="/path/to/faces",
    cascade_path="/path/to/cascade.xml"  # Optional
)

# Recognize faces in frame
faces = engine.recognize_faces(frame, scale=0.25)
# Returns: [(name, (x1, y1, x2, y2)), ...]

# Draw results
annotated_frame = engine.draw_recognition_results(frame, faces)
```

### AttendanceManager

```python
manager = AttendanceManager(attendance_dir="/path/to/attendance")

# Mark attendance
success = manager.mark_attendance("John Doe")

# Check if marked
is_present = manager.is_marked_today("John Doe")

# Get records
records = manager.get_today_attendance()

# Export summary
summary = manager.export_summary()
```

## Configuration Guide

### Environment Variables

Create `config/.env` file:

```env
# Firebase
FIREBASE_URL=https://your-project.firebaseio.com/

# Email
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=465
SENDER_EMAIL=your-email@gmail.com
SENDER_PASSWORD=your-app-password
RECIPIENT_EMAILS=email1@gmail.com,email2@gmail.com

# TTS
TTS_ENABLED=true
TTS_VOICE_ID=1
TTS_VOLUME=0.5

# Logging
LOG_LEVEL=INFO

# Camera
CAMERA_INDEX=0
CAMERA_WIDTH=640
CAMERA_HEIGHT=480
```

### Face Dataset Setup

1. Create `data/faces/` directory
2. Add face images:
   - Format: `Name.jpg` or `Name.png`
   - Requirements:
     - Clear, front-facing photos
     - Good lighting
     - Single face per image
     - Minimum 500x500 pixels recommended

## Deployment Guide

### Local Deployment

```bash
# 1. Clone repository
git clone https://github.com/vishwaskv362/ProjectDaksha.git
cd ProjectDaksha

# 2. Setup environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 3. Configure
cp config/.env.example config/.env
# Edit config/.env

# 4. Add face dataset
# Copy images to data/faces/

# 5. Run
python src/main.py
```

### Production Deployment

#### Using systemd (Linux)

Create `/etc/systemd/system/daksha.service`:

```ini
[Unit]
Description=Daksha Attendance System
After=network.target

[Service]
Type=simple
User=your-user
WorkingDirectory=/path/to/ProjectDaksha
Environment="PATH=/path/to/ProjectDaksha/venv/bin"
ExecStart=/path/to/ProjectDaksha/venv/bin/python src/main.py
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable daksha
sudo systemctl start daksha
sudo systemctl status daksha
```

#### Docker Deployment (Coming Soon)

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
CMD ["python", "src/main.py"]
```

### Performance Tuning

1. **Frame Scaling**: Adjust `FACE_RECOGNITION_SCALE` (0.25 = 4x faster)
2. **Camera Resolution**: Lower resolution = faster processing
3. **Recognition Tolerance**: Higher tolerance = faster but less accurate
4. **GPU Acceleration**: Install dlib with CUDA support

### Security Best Practices

1. Never commit `.env` file
2. Use app-specific passwords for Gmail
3. Secure Firebase with database rules
4. Implement rate limiting for API endpoints
5. Regular security updates
6. Monitor logs for suspicious activity

### Monitoring

Check logs:
```bash
tail -f logs/daksha.log
```

Monitor attendance:
```bash
cat data/attendance/attendance_YYYY_MM_DD.csv
```

### Backup

Backup important data:
```bash
# Backup attendance records
tar -czf backup_attendance_$(date +%Y%m%d).tar.gz data/attendance/

# Backup face dataset
tar -czf backup_faces_$(date +%Y%m%d).tar.gz data/faces/
```

### Troubleshooting

See main README.md for common issues and solutions.

For advanced support:
- GitHub Issues: https://github.com/vishwaskv362/ProjectDaksha/issues
- Email: abhishektatachar@gmail.com, vishwas.kv362@gmail.com
