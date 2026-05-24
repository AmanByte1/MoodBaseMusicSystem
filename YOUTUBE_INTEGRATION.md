# YouTube Music Integration

The Mood-Based Music System now searches and plays music from YouTube instead of local files!

## How It Works

1. **Mood Detection**: The system detects your mood (happy, sad, angry, etc.)
2. **YouTube Search**: Based on your mood, it searches for appropriate music on YouTube
3. **Video Playback**: The selected YouTube video is embedded and plays automatically in the web interface

## Features

- ✅ Automatic YouTube video selection based on mood
- ✅ Embedded YouTube player in the web interface
- ✅ No need to download or store music files
- ✅ Access to millions of songs on YouTube
- ✅ Automatic playback when mood is detected

## Mood to Music Mapping

- **Happy**: Upbeat pop, dance, and energetic music
- **Sad**: Emotional ballads, calm acoustic, melancholic songs
- **Angry**: Intense rock, metal, powerful music
- **Neutral**: Ambient, lo-fi, chill instrumental music
- **Surprised**: Dynamic, energetic, vibrant songs
- **Fear**: Atmospheric, dark ambient, cinematic music
- **Disgust**: Alternative, indie rock, experimental music

## Usage

1. Start the Flask server:
   ```bash
   python app.py
   ```

2. Open your browser to `http://localhost:5000`

3. Choose Questionnaire or Camera mode

4. After mood detection, a YouTube video will automatically play!

## Technical Details

### Current Implementation
- Uses curated YouTube video IDs for reliable playback
- Videos are selected randomly from mood-matched playlists
- Embedded using YouTube iframe API

### Future Enhancements (Optional)
For production use, you can integrate YouTube Data API v3:
1. Get API key from Google Cloud Console
2. Enable YouTube Data API v3
3. Update `youtube_player.py` to use API calls instead of curated videos

### API Integration (Optional)
To use YouTube Data API v3:
```python
# In youtube_player.py, replace search method with:
from googleapiclient.discovery import build

youtube = build('youtube', 'v3', developerKey=YOUR_API_KEY)
request = youtube.search().list(
    q=query,
    part='snippet',
    type='video',
    maxResults=5
)
response = request.execute()
```

## Notes

- Videos play in an embedded YouTube player
- Users can control playback (play, pause, volume) from the player
- "Open on YouTube" button available to view on YouTube website
- No local music files needed!

---

**Enjoy your mood-based YouTube music experience!** 🎵


