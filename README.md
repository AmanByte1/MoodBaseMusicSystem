# 🎵 Mood-Based Music System

A Python-based music recommendation system that selects songs based on your mood using two different methods:
1. **Questionnaire-based**: Answer questions to determine your mood
2. **Camera-based**: Uses facial expression recognition to detect your mood

## Features

- 📝 **Questionnaire Mode**: Interactive questions to assess your mood
- 📷 **Camera Mode**: Real-time facial expression analysis using DeepFace
- 🎵 **Smart Music Selection**: Automatically selects music based on detected mood
- 🎮 **Music Playback**: Built-in music player using pygame

## Requirements

- Python 3.7-3.12 (Python 3.14 may have compatibility issues with TensorFlow/DeepFace)
- Webcam (for camera-based detection)
- Music files in supported formats (.mp3, .wav, .ogg, .m4a, .flac)

**Note**: For full camera-based emotion detection, TensorFlow and DeepFace are required. However, TensorFlow may not be available for Python 3.14. If you're using Python 3.14, the questionnaire-based mode will work perfectly, but camera-based detection will have limited functionality.

## Installation

1. **Clone or download this repository**

2. **Install required packages:**
```bash
pip install -r requirements.txt
```

3. **Create a music folder and add your music files:**
```bash
mkdir music
# Add your music files (.mp3, .wav, etc.) to the music folder
```

**Note**: For better mood-based selection, name your music files with mood keywords like:
- `happy_upbeat_song.mp3`
- `sad_ballad_track.mp3`
- `energetic_rock.mp3`
- etc.

## Usage

### Option 1: Web Application (Recommended - FSD-1 Full Stack)

Run the Flask web server:

```bash
python app.py
```

Then open your browser and navigate to: `http://localhost:5000`

**Features:**
- Beautiful web interface with Bootstrap
- Interactive questionnaire mode
- Camera-based mood detection
- HTML5 audio player
- Responsive design for all devices

### Option 2: Command Line Application

Run the CLI application:

```bash
python main.py
```

### Using Questionnaire Mode

1. Select option `1` from the main menu
2. Answer 4 questions about your current mood
3. The system will detect your mood and play appropriate music

### Using Camera Mode

1. Select option `2` from the main menu
2. Look at your camera for the specified duration (default: 5 seconds)
3. The system will analyze your facial expression and play matching music
4. Press `Q` during capture to skip early

## Mood Categories

The system recognizes the following moods:
- **Happy**: Upbeat, energetic, joyful music
- **Sad**: Melancholic, calm, emotional music
- **Angry**: Intense, aggressive, powerful music
- **Neutral**: Ambient, calm, balanced music
- **Surprised**: Dynamic, energetic, varied music
- **Fear**: Atmospheric, tense, dramatic music
- **Disgust**: Dark, intense, alternative music

## Project Structure

```
MoodBaseMusicSystem/
├── main.py              # Main application entry point
├── mood_detector.py     # Mood detection logic (questionnaire & camera)
├── music_player.py      # Music selection and playback
├── requirements.txt     # Python dependencies
├── README.md           # This file
└── music/              # Your music files folder (create this)
```

## Technologies Used

### Backend
- **Flask**: Web framework and API server
- **OpenCV**: Camera access and image processing
- **DeepFace**: Facial expression recognition and emotion detection
- **NumPy**: Numerical operations
- **Pandas**: Data handling

### Frontend (FSD-1 Full Stack Development)
- **HTML5**: Structure and semantic markup
- **CSS3**: Custom styling and animations
- **Bootstrap 5**: Responsive UI framework
- **JavaScript (ES6+)**: Frontend interactivity and API communication

## Troubleshooting

### Camera not working
- Make sure your webcam is connected and not being used by another application
- Check camera permissions on your system

### No music playing
- Ensure you have music files in the `music/` folder
- Check that the music files are in supported formats (.mp3, .wav, .ogg, etc.)

### DeepFace installation issues
- DeepFace requires TensorFlow. If you encounter issues:
  - **Python 3.14 users**: TensorFlow is not yet available for Python 3.14. Consider using Python 3.11 or 3.12 for full camera-based emotion detection.
  - **Python 3.11/3.12 users**: Install TensorFlow first:
    ```bash
    pip install tensorflow
    pip install deepface
    ```
  - The questionnaire-based mode works without DeepFace/TensorFlow!

## Future Enhancements

- Integration with Spotify/YouTube Music APIs
- Machine learning model training for better mood detection
- Playlist creation and management
- Mood history tracking
- GUI interface using tkinter or PyQt

## License

This project is open source and available for educational purposes.

## Contributing

Feel free to fork this project and submit pull requests with improvements!

---

**Enjoy your mood-based music experience! 🎶**

