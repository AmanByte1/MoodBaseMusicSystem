"""
Music Player Module
Handles music selection and playback based on mood
"""

import os
import random
import platform
import subprocess
from pathlib import Path


class MusicPlayer:
    """Handles music selection and playback"""
    
    def __init__(self, music_folder="music"):
        """
        Initialize music player
        
        Args:
            music_folder: Path to folder containing music files
        """
        self.music_folder = Path(music_folder)
        self.music_folder.mkdir(exist_ok=True)
        
        self.current_track = None
        self.current_process = None
        
        # Mood to music mapping
        self.mood_music_map = {
            'happy': ['upbeat', 'pop', 'dance', 'electronic'],
            'sad': ['ballad', 'acoustic', 'indie', 'ambient'],
            'angry': ['rock', 'metal', 'punk', 'hardcore'],
            'neutral': ['ambient', 'instrumental', 'lo-fi', 'chill'],
            'surprised': ['varied', 'mixed', 'dynamic'],
            'fear': ['atmospheric', 'dark', 'ambient', 'cinematic'],
            'disgust': ['alternative', 'indie', 'experimental']
        }
    
    def get_music_files(self):
        """Get all music files from the music folder"""
        music_extensions = ['.mp3', '.wav', '.ogg', '.m4a', '.flac']
        music_files = []
        
        if self.music_folder.exists():
            for ext in music_extensions:
                music_files.extend(list(self.music_folder.glob(f'*{ext}')))
        
        return music_files
    
    def select_music_by_mood(self, mood):
        """
        Select music file based on mood
        
        Args:
            mood: Detected mood
            
        Returns:
            Path: Path to selected music file
        """
        music_files = self.get_music_files()
        
        if not music_files:
            print(f"\n[!] No music files found in '{self.music_folder}' folder!")
            print("Please add some music files (.mp3, .wav, .ogg) to the music folder.")
            return None
        
        # Try to match mood with file names or tags
        mood_keywords = self.mood_music_map.get(mood, ['mixed'])
        
        # Filter files that might match the mood (by filename)
        matching_files = []
        for file in music_files:
            filename_lower = file.name.lower()
            for keyword in mood_keywords:
                if keyword.lower() in filename_lower:
                    matching_files.append(file)
                    break
        
        # If no matches found, use all files
        if not matching_files:
            matching_files = music_files
        
        # Select random file from matching files
        selected = random.choice(matching_files)
        return selected
    
    def play_music(self, file_path):
        """
        Play music file using system default player
        
        Args:
            file_path: Path to music file
        """
        if file_path is None:
            return False
        
        try:
            # Stop any currently playing music
            self.stop_music()
            
            file_path_str = str(file_path.absolute())
            system = platform.system()
            
            # Use system default media player
            if system == "Windows":
                # Windows: use start command to open with default player
                self.current_process = subprocess.Popen(
                    ["start", "", file_path_str],
                    shell=True
                )
            elif system == "Darwin":  # macOS
                self.current_process = subprocess.Popen(
                    ["open", file_path_str]
                )
            else:  # Linux
                self.current_process = subprocess.Popen(
                    ["xdg-open", file_path_str]
                )
            
            self.current_track = file_path
            
            print(f"\n[>] Opening: {file_path.name}")
            print("Music will play in your default media player")
            print("You can control playback from the media player")
            
            return True
            
        except Exception as e:
            print(f"Error playing music: {e}")
            return False
    
    def stop_music(self):
        """Stop currently playing music"""
        if self.current_process:
            try:
                self.current_process.terminate()
            except:
                pass
            self.current_process = None
        self.current_track = None
    
    def wait_for_playback(self):
        """Wait for music process (non-blocking for system players)"""
        # System players run independently, so we just wait a moment
        # User can control playback from their media player
        try:
            if self.current_process:
                print("\n[*] Tip: Control playback from your media player")
                print("Press Enter to continue...")
                input()
        except KeyboardInterrupt:
            self.stop_music()
            print("\n[!] Stopped")

