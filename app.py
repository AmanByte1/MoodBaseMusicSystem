"""
Flask Backend API for Mood-Based Music System
FSD-1 Full Stack Development Implementation
"""

from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
import os
import base64
import cv2
import numpy as np
from collections import Counter
from mood_detector import MoodDetector
from music_player import MusicPlayer
from youtube_player import YouTubePlayer
from pathlib import Path
import json

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend-backend communication

# Initialize components
detector = MoodDetector()
player = MusicPlayer()
youtube_player = YouTubePlayer()

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Create uploads directory
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/')
def index():
    """Serve the main HTML page"""
    return render_template('index.html')


@app.route('/api/questions', methods=['GET'])
def get_questions():
    """Get questionnaire questions"""
    questions = [
        {
            'id': 1,
            'question': 'How are you feeling right now?',
            'options': [
                {'value': 'happy', 'label': 'Happy', 'score': 2},
                {'value': 'sad', 'label': 'Sad', 'score': -2},
                {'value': 'energetic', 'label': 'Energetic', 'score': 1},
                {'value': 'calm', 'label': 'Calm', 'score': 0},
                {'value': 'stressed', 'label': 'Stressed', 'score': -1}
            ]
        },
        {
            'id': 2,
            'question': 'What energy level are you at?',
            'options': [
                {'value': 'very_high', 'label': 'Very High', 'score': 2},
                {'value': 'high', 'label': 'High', 'score': 1},
                {'value': 'medium', 'label': 'Medium', 'score': 0},
                {'value': 'low', 'label': 'Low', 'score': -1},
                {'value': 'very_low', 'label': 'Very Low', 'score': -2}
            ]
        },
        {
            'id': 3,
            'question': 'What kind of music do you want to listen to?',
            'options': [
                {'value': 'upbeat', 'label': 'Upbeat and Energetic', 'score': 2},
                {'value': 'calm', 'label': 'Calm and Relaxing', 'score': -1},
                {'value': 'emotional', 'label': 'Emotional and Deep', 'score': -1},
                {'value': 'intense', 'label': 'Intense and Powerful', 'score': 1},
                {'value': 'balanced', 'label': 'Something Balanced', 'score': 0}
            ]
        },
        {
            'id': 4,
            'question': 'How would you describe your current emotional state?',
            'options': [
                {'value': 'joyful', 'label': 'Joyful', 'score': 2},
                {'value': 'melancholic', 'label': 'Melancholic', 'score': -2},
                {'value': 'neutral', 'label': 'Neutral', 'score': 0},
                {'value': 'excited', 'label': 'Excited', 'score': 1},
                {'value': 'anxious', 'label': 'Anxious', 'score': -1}
            ]
        }
    ]
    return jsonify({'questions': questions})


@app.route('/api/detect-mood-questionnaire', methods=['POST'])
def detect_mood_questionnaire():
    """Detect mood from questionnaire answers"""
    try:
        data = request.json
        answers = data.get('answers', [])
        
        # Calculate total score
        total_score = sum(answer.get('score', 0) for answer in answers)
        
        # Determine mood based on score
        if total_score >= 4:
            mood = 'happy'
        elif total_score >= 2:
            mood = 'surprised'
        elif total_score >= 0:
            mood = 'neutral'
        elif total_score >= -2:
            mood = 'sad'
        else:
            mood = 'sad'
        
        return jsonify({
            'success': True,
            'mood': mood,
            'score': total_score
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400


@app.route('/api/detect-mood-camera', methods=['POST'])
def detect_mood_camera():
    """Detect mood from camera image"""
    try:
        data = request.json
        image_data = data.get('image')
        
        if not image_data:
            return jsonify({
                'success': False,
                'error': 'No image data provided'
            }), 400
        
        # Decode base64 image
        try:
            header, encoded = image_data.split(',', 1)
            image_bytes = base64.b64decode(encoded)
        except Exception as e:
            return jsonify({
                'success': False,
                'error': f'Invalid image data: {str(e)}'
            }), 400
        
        # Convert to numpy array
        nparr = np.frombuffer(image_bytes, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if img is None:
            return jsonify({
                'success': False,
                'error': 'Could not decode image. Please ensure camera is working properly.'
            }), 400
        
        # Preprocess image for better detection
        # Resize if too large (improves processing speed)
        height, width = img.shape[:2]
        if width > 800:
            scale = 800 / width
            new_width = 800
            new_height = int(height * scale)
            img = cv2.resize(img, (new_width, new_height), interpolation=cv2.INTER_AREA)
        
        # Enhance image quality
        # Convert to LAB color space and apply CLAHE (Contrast Limited Adaptive Histogram Equalization)
        lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
        l = clahe.apply(l)
        enhanced = cv2.merge([l, a, b])
        img = cv2.cvtColor(enhanced, cv2.COLOR_LAB2BGR)
        
        print(f"Processing image: {img.shape[1]}x{img.shape[0]} pixels")
        
        # Detect mood - single attempt (multiple attempts were causing bias)
        mood = detector.detect_mood_from_face(frame=img)
        
        if not mood:
            mood = 'neutral'
        
        print(f"Final detected mood: {mood}")
        
        return jsonify({
            'success': True,
            'mood': mood,
            'message': 'Mood detected successfully'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400


@app.route('/api/select-music', methods=['POST'])
def select_music():
    """Select music from YouTube based on mood"""
    try:
        data = request.json
        mood = data.get('mood')
        use_youtube = data.get('use_youtube', True)  # Default to YouTube
        
        if not mood:
            return jsonify({
                'success': False,
                'error': 'No mood provided'
            }), 400
        
        # Use YouTube search
        if use_youtube:
            video_info = youtube_player.search_by_mood(mood)
            
            if not video_info:
                return jsonify({
                    'success': False,
                    'error': 'Could not find available music on YouTube'
                }), 404
            
            # Verify video is available before returning
            if not video_info.get('available', True):
                # Try to find another video
                video_info = youtube_player.search_by_mood(mood)
                if not video_info:
                    return jsonify({
                        'success': False,
                        'error': 'No available videos found for this mood'
                    }), 404
            
            return jsonify({
                'success': True,
                'music_source': 'youtube',
                'video_id': video_info['video_id'],
                'title': video_info['title'],
                'embed_url': video_info['embed_url'],
                'watch_url': video_info['watch_url'],
                'mood': mood,
                'query': video_info.get('query', ''),
                'available': video_info.get('available', True)
            })
        else:
            # Fallback to local files if YouTube fails
            music_file = player.select_music_by_mood(mood)
            
            if not music_file:
                return jsonify({
                    'success': False,
                    'error': 'No music files found'
                }), 404
            
            return jsonify({
                'success': True,
                'music_source': 'local',
                'music_file': {
                    'name': music_file.name,
                    'path': f'/api/music/{music_file.name}'
                },
                'mood': mood
            })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400


@app.route('/api/music/<filename>')
def serve_music(filename):
    """Serve music files"""
    try:
        music_path = Path('music') / filename
        if music_path.exists() and music_path.is_file():
            return send_file(str(music_path))
        else:
            return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/music-list', methods=['GET'])
def get_music_list():
    """Get list of available music files"""
    try:
        music_files = player.get_music_files()
        files = [{'name': f.name, 'path': f'/api/music/{f.name}'} for f in music_files]
        return jsonify({
            'success': True,
            'files': files,
            'count': len(files)
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    print("="*60)
    print("Mood-Based Music System - Web Server")
    print("="*60)
    print("Server starting on http://localhost:5000")
    print("Open your browser and navigate to the URL above")
    print("="*60)
    app.run(debug=True, host='0.0.0.0', port=5000)

