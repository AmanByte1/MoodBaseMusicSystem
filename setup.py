"""
Setup script for Mood-Based Music System
Helps initialize the project structure
"""

import os
from pathlib import Path


def create_music_folder():
    """Create music folder if it doesn't exist"""
    music_folder = Path("music")
    music_folder.mkdir(exist_ok=True)
    
    # Create a README in music folder
    readme_path = music_folder / "README.txt"
    if not readme_path.exists():
        readme_content = """MUSIC FOLDER

Place your music files here (.mp3, .wav, .ogg, .m4a, .flac)

For better mood-based selection, name your files with mood keywords:
- happy_upbeat_song.mp3
- sad_ballad_track.mp3
- energetic_rock.mp3
- calm_ambient.mp3
- etc.

The system will automatically match files based on mood keywords in filenames.
"""
        readme_path.write_text(readme_content)
        print("✅ Created music folder with instructions")
    else:
        print("✅ Music folder already exists")


def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'cv2',
        'numpy',
        'deepface',
        'pygame',
        'pandas',
        'PIL'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            if package == 'cv2':
                __import__('cv2')
            elif package == 'PIL':
                __import__('PIL')
            else:
                __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("\n⚠️  Missing packages:")
        for pkg in missing_packages:
            print(f"   - {pkg}")
        print("\nPlease install them using:")
        print("   pip install -r requirements.txt")
        return False
    else:
        print("✅ All required packages are installed")
        return True


def main():
    """Main setup function"""
    print("="*55)
    print("  Mood-Based Music System - Setup")
    print("="*55)
    print()
    
    create_music_folder()
    print()
    
    deps_ok = check_dependencies()
    print()
    
    if deps_ok:
        print("="*55)
        print("✅ Setup complete! You can now run:")
        print("   python main.py")
        print("="*55)
    else:
        print("="*55)
        print("⚠️  Please install missing packages first")
        print("="*55)


if __name__ == "__main__":
    main()


