"""
Mood Detection Module
Handles both questionnaire-based and camera-based mood detection
"""

import cv2
import numpy as np
import os
import base64
from pathlib import Path

# Try to import DeepFace, but make it optional
try:
    from deepface import DeepFace
    DEEPFACE_AVAILABLE = True
except ImportError:
    DEEPFACE_AVAILABLE = False
    print("DeepFace not available - using OpenCV-based detection")


class MoodDetector:
    """Main class for mood detection using different methods"""
    
    # Mood categories and their characteristics
    MOODS = {
        'happy': ['upbeat', 'energetic', 'joyful', 'cheerful'],
        'sad': ['melancholic', 'calm', 'slow', 'emotional'],
        'angry': ['intense', 'aggressive', 'powerful', 'energetic'],
        'neutral': ['ambient', 'calm', 'moderate', 'balanced'],
        'surprised': ['dynamic', 'energetic', 'varied', 'exciting'],
        'fear': ['atmospheric', 'tense', 'dramatic', 'intense'],
        'disgust': ['dark', 'intense', 'alternative', 'edgy']
    }
    
    def __init__(self):
        self.camera = None
        # Load face detection cascade (for fallback when DeepFace unavailable)
        try:
            cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
            self.face_cascade = cv2.CascadeClassifier(cascade_path)
            if self.face_cascade.empty():
                print("Warning: Could not load face cascade")
                self.face_cascade = None
        except Exception as e:
            print(f"Warning: Could not initialize face cascade: {e}")
            self.face_cascade = None
        
    def detect_mood_from_face(self, image_path=None, frame=None):
        """
        Detect mood from facial expression using camera or image
        
        Args:
            image_path: Path to image file (optional)
            frame: Video frame (optional)
            
        Returns:
            str: Detected mood
        """
        if not DEEPFACE_AVAILABLE:
            print("DeepFace not available - using OpenCV-based emotion estimation")
            # Use OpenCV-based detection as fallback
            return self._detect_mood_opencv(frame)
        
        try:
            if image_path:
                result = DeepFace.analyze(
                    img_path=image_path,
                    actions=['emotion'],
                    enforce_detection=False
                )
            elif frame is not None:
                # Save frame temporarily for analysis
                temp_path = "temp_frame.jpg"
                cv2.imwrite(temp_path, frame)
                result = DeepFace.analyze(
                    img_path=temp_path,
                    actions=['emotion'],
                    enforce_detection=False
                )
                os.remove(temp_path)
            else:
                return None
                
            # Get dominant emotion
            if isinstance(result, list):
                result = result[0]
                
            emotions = result.get('emotion', {})
            if emotions:
                dominant_emotion = max(emotions, key=emotions.get)
                return dominant_emotion.lower()
            
            return 'neutral'
            
        except Exception as e:
            print(f"Error in DeepFace detection: {e}")
            # Fallback to OpenCV-based detection
            if frame is not None:
                return self._detect_mood_opencv(frame)
            return 'neutral'
    
    def _detect_mood_opencv(self, frame):
        """
        Basic mood detection using OpenCV face detection and image analysis
        This is a fallback when DeepFace is not available
        
        Args:
            frame: Video frame (numpy array)
            
        Returns:
            str: Detected mood
        """
        if frame is None:
            return 'neutral'
        
        try:
            # Convert to grayscale for face detection
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            
            # Detect faces
            if self.face_cascade is not None:
                faces = self.face_cascade.detectMultiScale(
                    gray, 
                    scaleFactor=1.1, 
                    minNeighbors=5, 
                    minSize=(30, 30)
                )
            else:
                # If cascade not available, use DNN face detector
                faces = self._detect_faces_dnn(frame)
            
            if len(faces) == 0:
                print("No face detected in image")
                return 'neutral'
            
            # Get the largest face (most likely the main subject)
            largest_face = max(faces, key=lambda rect: rect[2] * rect[3])
            x, y, w, h = largest_face
            
            # Extract face region
            face_roi = gray[y:y+h, x:x+w]
            
            # Analyze face region for basic emotion indicators
            mood = self._analyze_face_features(face_roi, frame[y:y+h, x:x+w])
            
            return mood
            
        except Exception as e:
            print(f"Error in OpenCV mood detection: {e}")
            return 'neutral'
    
    def _detect_faces_dnn(self, frame):
        """Detect faces using DNN if cascade not available"""
        try:
            # Simple fallback - return a default region if DNN not available
            h, w = frame.shape[:2]
            # Return center region as face estimate
            return [(int(w*0.25), int(h*0.25), int(w*0.5), int(h*0.5))]
        except:
            return []
    
    def _analyze_face_features(self, face_gray, face_color):
        """
        Analyze facial features to estimate mood using facial geometry and image properties
        This is a simplified emotion detection based on image analysis
        
        Args:
            face_gray: Grayscale face region
            face_color: Color face region
            
        Returns:
            str: Estimated mood
        """
        try:
            # Calculate image statistics
            brightness = np.mean(face_gray)
            contrast = np.std(face_gray)
            
            # Analyze facial regions (mouth, eyes, eyebrows area)
            h, w = face_gray.shape
            upper_face = face_gray[0:int(h*0.4), :]  # Eyebrows/forehead area
            middle_face = face_gray[int(h*0.3):int(h*0.7), :]  # Eyes area
            lower_face = face_gray[int(h*0.6):, :]  # Mouth/chin area
            
            # Calculate regional statistics
            upper_brightness = np.mean(upper_face)
            middle_brightness = np.mean(middle_face)
            lower_brightness = np.mean(lower_face)
            
            # Analyze facial symmetry and expression patterns
            left_half = face_gray[:, 0:w//2]
            right_half = face_gray[:, w//2:]
            symmetry_diff = abs(np.mean(left_half) - np.mean(right_half))
            
            # Edge detection for expression analysis
            edges = cv2.Canny(face_gray, 50, 150)
            edge_density = np.sum(edges > 0) / (h * w)
            
            # Color analysis
            if len(face_color.shape) == 3:
                hsv = cv2.cvtColor(face_color, cv2.COLOR_BGR2HSV)
                avg_hue = np.mean(hsv[:, :, 0])
                avg_sat = np.mean(hsv[:, :, 1])
                avg_val = np.mean(hsv[:, :, 2])
            else:
                avg_hue = 0
                avg_sat = 0
                avg_val = brightness
            
            # More sophisticated mood detection based on multiple factors
            print(f"Face analysis - Brightness: {brightness:.1f}, Contrast: {contrast:.1f}, Edge density: {edge_density:.3f}, Symmetry: {symmetry_diff:.1f}")
            
            # Priority order: Check more specific conditions first, then general ones
            
            # SAD: Very low brightness, very low contrast, low edge density (less expressive, downcast)
            if brightness < 65 and contrast < 22 and edge_density < 0.04:
                print("Detected: SAD (very low brightness, very low contrast, low expression)")
                return 'sad'
            
            # SURPRISED: Very high contrast, very high edge density, bright (wide eyes, open mouth)
            elif contrast > 55 and edge_density > 0.12 and brightness > 115:
                print("Detected: SURPRISED (very high contrast, very high edge density, bright)")
                return 'surprised'
            
            # FEAR: Low brightness, high contrast, high edge density, asymmetric (tense, worried)
            elif brightness < 85 and contrast > 42 and edge_density > 0.08 and symmetry_diff > 12:
                print("Detected: FEAR (low brightness, high contrast, asymmetric)")
                return 'fear'
            
            # ANGRY: High contrast, high edge density, medium-high brightness, but NOT too bright (tense, frowning)
            # More strict conditions to avoid false positives
            elif contrast > 48 and edge_density > 0.09 and 85 < brightness < 125 and symmetry_diff < 20:
                # Additional check: upper face should be darker (frowning)
                if upper_brightness < middle_brightness - 5:
                    print("Detected: ANGRY (high contrast, frowning pattern)")
                    return 'angry'
            
            # HAPPY: Medium-high brightness, medium contrast, lower face brighter (smile), warm colors
            elif brightness > 105 and 28 < contrast < 42:
                # Check for smile indicators (lower face brighter than upper)
                if lower_brightness > upper_brightness + 8:
                    print("Detected: HAPPY (bright, smile pattern, balanced contrast)")
                    return 'happy'
                elif avg_hue < 25 or avg_hue > 155:  # Warm colors
                    if edge_density < 0.07:  # Not too tense
                        print("Detected: HAPPY (warm colors, relaxed)")
                        return 'happy'
            
            # DISGUST: Medium brightness, high contrast, very asymmetric (contorted expression)
            elif 80 < brightness < 110 and contrast > 43 and symmetry_diff > 18:
                print("Detected: DISGUST (asymmetric, high contrast)")
                return 'disgust'
            
            # NEUTRAL: Balanced values (default - most common case)
            else:
                print("Detected: NEUTRAL (balanced values)")
                return 'neutral'
                
        except Exception as e:
            print(f"Error analyzing face features: {e}")
            return 'neutral'
    
    def capture_and_detect(self, duration=5):
        """
        Capture video from camera and detect mood
        
        Args:
            duration: Duration in seconds to capture
            
        Returns:
            str: Detected mood
        """
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("Error: Could not open camera")
            return None
        
        print(f"Capturing for {duration} seconds... Look at the camera!")
        frames = []
        frame_count = 0
        fps = 30
        
        while frame_count < duration * fps:
            ret, frame = cap.read()
            if not ret:
                break
            
            frames.append(frame)
            frame_count += 1
            
            # Show preview
            cv2.imshow('Mood Detection - Press Q to skip', frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        cap.release()
        cv2.destroyAllWindows()
        
        if not frames:
            return None
        
        # Analyze middle frame (most stable)
        mid_frame = frames[len(frames) // 2]
        mood = self.detect_mood_from_face(frame=mid_frame)
        
        return mood
    
    def questionnaire_mood_detection(self):
        """
        Ask user questions to determine mood
        
        Returns:
            str: Detected mood based on answers
        """
        print("\n=== Mood Questionnaire ===\n")
        print("Answer the following questions to help us understand your mood:\n")
        
        questions = [
            {
                'question': 'How are you feeling right now?',
                'options': {
                    '1': ('Happy', 2),
                    '2': ('Sad', -2),
                    '3': ('Energetic', 1),
                    '4': ('Calm', 0),
                    '5': ('Stressed', -1)
                }
            },
            {
                'question': 'What energy level are you at?',
                'options': {
                    '1': ('Very High', 2),
                    '2': ('High', 1),
                    '3': ('Medium', 0),
                    '4': ('Low', -1),
                    '5': ('Very Low', -2)
                }
            },
            {
                'question': 'What kind of music do you want to listen to?',
                'options': {
                    '1': ('Upbeat and Energetic', 2),
                    '2': ('Calm and Relaxing', -1),
                    '3': ('Emotional and Deep', -1),
                    '4': ('Intense and Powerful', 1),
                    '5': ('Something Balanced', 0)
                }
            },
            {
                'question': 'How would you describe your current emotional state?',
                'options': {
                    '1': ('Joyful', 2),
                    '2': ('Melancholic', -2),
                    '3': ('Neutral', 0),
                    '4': ('Excited', 1),
                    '5': ('Anxious', -1)
                }
            }
        ]
        
        total_score = 0
        
        for i, q_data in enumerate(questions, 1):
            print(f"Q{i}: {q_data['question']}")
            for key, (option, score) in q_data['options'].items():
                print(f"  {key}. {option}")
            
            while True:
                answer = input("\nYour choice (1-5): ").strip()
                if answer in q_data['options']:
                    _, score = q_data['options'][answer]
                    total_score += score
                    break
                else:
                    print("Invalid choice. Please enter 1-5.")
            print()
        
        # Determine mood based on score
        if total_score >= 4:
            return 'happy'
        elif total_score >= 2:
            return 'surprised'
        elif total_score >= 0:
            return 'neutral'
        elif total_score >= -2:
            return 'sad'
        else:
            return 'sad'
    
    def get_mood_music_tags(self, mood):
        """
        Get music characteristics for a given mood
        
        Args:
            mood: Detected mood
            
        Returns:
            list: Music tags/characteristics
        """
        return self.MOODS.get(mood, self.MOODS['neutral'])

