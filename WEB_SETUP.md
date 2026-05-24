# Web Application Setup Guide
## FSD-1 Full Stack Development Implementation

This guide will help you set up and run the web-based Mood-Based Music System.

## Project Structure

```
MoodBaseMusicSystem/
├── app.py                 # Flask backend server
├── templates/
│   └── index.html         # Main HTML page
├── static/
│   ├── css/
│   │   └── style.css      # Custom CSS styles
│   └── js/
│       └── app.js         # Frontend JavaScript
├── mood_detector.py       # Mood detection logic
├── music_player.py        # Music selection logic
└── music/                # Your music files folder
```

## Technologies Used

### Backend (Python)
- **Flask**: Web framework for API endpoints
- **Flask-CORS**: Enable cross-origin requests
- **OpenCV**: Camera/image processing
- **DeepFace**: Facial expression recognition (optional)

### Frontend (Web)
- **HTML5**: Structure and semantic markup
- **CSS3**: Custom styling and animations
- **Bootstrap 5**: Responsive UI framework
- **JavaScript (ES6+)**: Frontend interactivity
- **Web APIs**: Camera access, Fetch API

## Installation Steps

### 1. Install Dependencies

```bash
pip install flask flask-cors
```

Or install all requirements:
```bash
pip install -r requirements.txt
```

### 2. Add Music Files

Place your music files (.mp3, .wav, .ogg, etc.) in the `music/` folder.

### 3. Run the Server

```bash
python app.py
```

The server will start on `http://localhost:5000`

### 4. Open in Browser

Navigate to: `http://localhost:5000`

## Features

### 1. Questionnaire Mode
- Interactive questions to assess mood
- Real-time answer selection
- Score-based mood detection
- Automatic music selection

### 2. Camera Mode
- Webcam access for facial expression detection
- Real-time video preview
- Image capture and analysis
- Mood-based music recommendation

### 3. Music Player
- HTML5 audio player
- Automatic playback
- Music file management

## API Endpoints

### GET `/api/questions`
Get questionnaire questions

### POST `/api/detect-mood-questionnaire`
Detect mood from questionnaire answers
```json
{
  "answers": [
    {"questionId": 1, "value": "happy", "score": 2},
    ...
  ]
}
```

### POST `/api/detect-mood-camera`
Detect mood from camera image
```json
{
  "image": "data:image/jpeg;base64,..."
}
```

### POST `/api/select-music`
Select music based on mood
```json
{
  "mood": "happy"
}
```

### GET `/api/music/<filename>`
Serve music files

### GET `/api/music-list`
Get list of available music files

## Browser Compatibility

- Chrome/Edge: Full support (recommended)
- Firefox: Full support
- Safari: Full support
- Opera: Full support

**Note**: Camera access requires HTTPS in production (or localhost for development)

## Troubleshooting

### Camera Not Working
- Check browser permissions for camera access
- Ensure you're using HTTPS or localhost
- Try a different browser

### Music Not Playing
- Check that music files are in the `music/` folder
- Verify file formats are supported (.mp3, .wav, .ogg)
- Check browser console for errors

### API Errors
- Ensure Flask server is running
- Check that all dependencies are installed
- Verify Python version (3.7+)

## Development Notes

### Running in Debug Mode
The Flask app runs in debug mode by default. For production, set:
```python
app.run(debug=False)
```

### CORS Configuration
CORS is enabled for all origins. For production, configure specific origins:
```python
CORS(app, resources={r"/api/*": {"origins": "https://yourdomain.com"}})
```

## Next Steps

1. Add user authentication
2. Implement playlist management
3. Add music streaming capabilities
4. Integrate with Spotify/YouTube APIs
5. Add mood history tracking
6. Implement machine learning improvements

---

**Enjoy your Mood-Based Music System!** 🎵


