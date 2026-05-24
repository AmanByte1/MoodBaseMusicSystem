"""
Mood-Based Music System
Main application entry point
"""

import sys
from mood_detector import MoodDetector
from music_player import MusicPlayer


def print_banner():
    """Print welcome banner"""
    banner = """
    ===========================================================
            MOOD-BASED MUSIC SYSTEM
    ===========================================================
    
        Select music based on your mood!
    ===========================================================
    """
    print(banner)


def main():
    """Main application function"""
    print_banner()
    
    detector = MoodDetector()
    player = MusicPlayer()
    
    while True:
        print("\n" + "="*55)
        print("Choose your mood detection method:")
        print("="*55)
        print("1. Questionnaire-based (Answer questions)")
        print("2. Camera-based (Facial expression detection)")
        print("3. Exit")
        print("="*55)
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            # Questionnaire method
            print("\n" + "="*55)
            mood = detector.questionnaire_mood_detection()
            print(f"\n[+] Detected Mood: {mood.upper()}")
            
            music_file = player.select_music_by_mood(mood)
            if music_file:
                player.play_music(music_file)
                player.wait_for_playback()
            
        elif choice == '2':
            # Camera method
            print("\n" + "="*55)
            print("Camera-based Mood Detection")
            print("="*55)
            
            duration = input("How many seconds to capture? (default: 5): ").strip()
            try:
                duration = int(duration) if duration else 5
            except ValueError:
                duration = 5
            
            mood = detector.capture_and_detect(duration=duration)
            
            if mood:
                print(f"\n[+] Detected Mood: {mood.upper()}")
                music_file = player.select_music_by_mood(mood)
                if music_file:
                    player.play_music(music_file)
                    player.wait_for_playback()
            else:
                print("\n[-] Could not detect mood. Please try again.")
        
        elif choice == '3':
            print("\nThanks for using Mood-Based Music System!")
            player.stop_music()
            sys.exit(0)
        
        else:
            print("\n[-] Invalid choice. Please enter 1, 2, or 3.")
        
        # Ask if user wants to continue
        continue_choice = input("\nDo you want to select another song? (y/n): ").strip().lower()
        if continue_choice != 'y':
            print("\nThanks for using Mood-Based Music System!")
            player.stop_music()
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted. Goodbye!")
        sys.exit(0)

