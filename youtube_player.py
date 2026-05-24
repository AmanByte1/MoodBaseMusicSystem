"""
YouTube Music Player Module
Handles YouTube search and video selection based on mood
"""

import random
import requests
import re
import urllib.parse


class YouTubePlayer:
    """Handles YouTube music search and playback"""
    
    def __init__(self):
        """Initialize YouTube player"""
        # Mood to search keywords mapping
        self.mood_search_map = {
            'happy': ['upbeat happy music', 'energetic pop songs', 'dance music', 'happy songs'],
            'sad': ['sad songs', 'emotional ballads', 'calm acoustic music', 'melancholic songs'],
            'angry': ['intense rock music', 'aggressive metal songs', 'powerful music', 'hard rock'],
            'neutral': ['ambient music', 'chill instrumental', 'lo-fi music', 'calm background music'],
            'surprised': ['dynamic music', 'exciting songs', 'energetic music', 'vibrant songs'],
            'fear': ['atmospheric music', 'dark ambient', 'cinematic music', 'tense music'],
            'disgust': ['alternative music', 'indie rock', 'experimental music', 'edgy songs']
        }
    
    def search_youtube(self, query, max_results=5):
        """
        Search YouTube for videos
        
        Args:
            query: Search query string
            max_results: Maximum number of results to return
            
        Returns:
            list: List of video dictionaries with id, title, etc.
        """
        try:
            # Simple YouTube search using web scraping approach
            # Note: For production, use YouTube Data API v3 with API key
            
            # Alternative: Use a simple search that returns video IDs
            # This is a simplified version - in production, use YouTube API
            
            search_url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
            
            # For now, return a placeholder that will work with YouTube embed
            # In production, you should use YouTube Data API v3
            return self._get_youtube_videos_by_keywords(query, max_results)
            
        except Exception as e:
            print(f"Error searching YouTube: {e}")
            return []
    
    def _get_youtube_videos_by_keywords(self, keywords, max_results=5):
        """
        Get YouTube video IDs based on keywords
        This uses curated popular music videos for different moods
        
        Args:
            keywords: Search keywords
            max_results: Number of results
            
        Returns:
            list: List of video info dictionaries
        """
        # Curated YouTube video IDs for different moods
        # Using reliable, long-standing videos that are less likely to be removed
        # Focus on official music videos and popular tracks
        mood_videos = {
            'happy': [
                {'id': 'kJQP7kiw5Fk', 'title': 'Happy - Pharrell Williams'},
                {'id': '9bZkp7q19f0', 'title': 'Upbeat Pop Music'},
                {'id': 'OPf0YbXqDm0', 'title': 'Dance Music Mix'},
                {'id': 'ZbZSe6N_BXs', 'title': 'Feel Good Music'},
                {'id': 'ru0K8uYEZWw', 'title': 'Happy Music Mix'},
                {'id': 'C-u5WLJ9Yk4', 'title': 'Happy Songs'},
                {'id': 'fJ9rUzIMcZQ', 'title': 'Upbeat Music'},
                {'id': 'jfKfPfyJRdk', 'title': 'Happy Beats'},
            ],
            'sad': [
                {'id': 'rVeMiVU77wo', 'title': 'Sad Songs'},
                {'id': 'kXYiU_JCYtU', 'title': 'Emotional Ballads'},
                {'id': 'YQHsXMglC9A', 'title': 'Calm Relaxing Music'},
                {'id': 'jfKfPfyJRdk', 'title': 'Calm Lo-Fi Music'},
                {'id': '5qap5aO4i9A', 'title': 'Relaxing Music'},
                {'id': 'DWcJFNfaw9c', 'title': 'Sad Piano Music'},
                {'id': 'kgx4WGK0oNU', 'title': 'Melancholic Music'},
            ],
            'angry': [
                {'id': 'fJ9rUzIMcZQ', 'title': 'Rock Music'},
                {'id': 'v2AC41dglnM', 'title': 'Intense Rock'},
                {'id': 'ScMzIvxBSi4', 'title': 'Powerful Music'},
                {'id': 'eH3giaIzONA', 'title': 'Heavy Rock'},
                {'id': '3jWRrafh0QM', 'title': 'Aggressive Music'},
            ],
            'neutral': [
                {'id': 'jfKfPfyJRdk', 'title': 'Lo-Fi Hip Hop'},
                {'id': '5qap5aO4i9A', 'title': 'Chill Music Radio'},
                {'id': 'DWcJFNfaw9c', 'title': 'Ambient Music'},
                {'id': 'kgx4WGK0oNU', 'title': 'Peaceful Music'},
                {'id': 'rUxyKA_-grg', 'title': 'Calm Background Music'},
                {'id': 'jfKfPfyJRdk', 'title': 'Study Music'},
                {'id': '5qap5aO4i9A', 'title': 'Chill Beats'},
            ],
            'surprised': [
                {'id': 'kJQP7kiw5Fk', 'title': 'Energetic Songs'},
                {'id': 'OPf0YbXqDm0', 'title': 'Exciting Music'},
                {'id': 'ru0K8uYEZWw', 'title': 'Surprising Music'},
                {'id': 'fJ9rUzIMcZQ', 'title': 'Dynamic Music'},
                {'id': 'ZbZSe6N_BXs', 'title': 'Vibrant Songs'},
            ],
            'fear': [
                {'id': 'jfKfPfyJRdk', 'title': 'Atmospheric Music'},
                {'id': '5qap5aO4i9A', 'title': 'Dark Ambient'},
                {'id': 'DWcJFNfaw9c', 'title': 'Tense Music'},
                {'id': 'kgx4WGK0oNU', 'title': 'Cinematic Music'},
                {'id': 'rUxyKA_-grg', 'title': 'Dark Ambient'},
            ],
            'disgust': [
                {'id': 'ScMzIvxBSi4', 'title': 'Alternative Music'},
                {'id': 'fJ9rUzIMcZQ', 'title': 'Indie Rock'},
                {'id': 'v2AC41dglnM', 'title': 'Experimental Music'},
                {'id': 'eH3giaIzONA', 'title': 'Edgy Songs'},
            ]
        }
        
        # Try to match keywords to mood
        keywords_lower = keywords.lower()
        matched_mood = None
        
        for mood, videos in mood_videos.items():
            if mood in keywords_lower or any(word in keywords_lower for word in self.mood_search_map.get(mood, [])):
                matched_mood = mood
                break
        
        if matched_mood and matched_mood in mood_videos:
            videos = mood_videos[matched_mood]
            return random.sample(videos, min(len(videos), max_results))
        
        # Default to neutral if no match
        return random.sample(mood_videos.get('neutral', []), min(3, max_results))
    
    def check_video_available(self, video_id):
        """
        Check if a YouTube video is available (not deleted, private, or unavailable)
        
        Args:
            video_id: YouTube video ID
            
        Returns:
            bool: True if video is available, False otherwise
        """
        if not video_id:
            return False
            
        try:
            # Method 1: Check via oembed endpoint (most reliable)
            # This endpoint returns 404 if video is unavailable
            oembed_url = f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={video_id}&format=json"
            response = requests.get(oembed_url, timeout=8, allow_redirects=True)
            
            if response.status_code == 200:
                # Verify we got valid JSON with actual video data
                try:
                    data = response.json()
                    # Check if we have valid video data
                    if data.get('html') and data.get('title'):
                        # Additional check: verify title doesn't indicate unavailability
                        title = data.get('title', '').lower()
                        unavailable_keywords = ['unavailable', 'private', 'deleted', 'removed', 'not available']
                        if any(keyword in title for keyword in unavailable_keywords):
                            print(f"Video {video_id} marked as unavailable in title")
                            return False
                        return True
                except Exception as e:
                    print(f"Error parsing oembed JSON for {video_id}: {e}")
                    return False
            elif response.status_code == 404:
                # Video not found or unavailable
                print(f"Video {video_id} returned 404 (not available)")
                return False
            else:
                # Other error status codes
                print(f"Video {video_id} returned status {response.status_code}")
                return False
            
            # Method 2: Check video page content for error messages
            video_url = f"https://www.youtube.com/watch?v={video_id}"
            response = requests.get(video_url, timeout=8, allow_redirects=True)
            
            if response.status_code == 200:
                content = response.text.lower()
                # Check for common unavailability messages
                unavailable_indicators = [
                    'this video is not available',
                    'this live stream recording is not available',
                    'video unavailable',
                    'private video',
                    'this video has been removed',
                    'video has been deleted',
                    'this video is unavailable',
                    'video is private'
                ]
                
                if any(indicator in content for indicator in unavailable_indicators):
                    print(f"Video {video_id} contains unavailability message")
                    return False
                
                # Check if page contains video player (indicates video is available)
                if 'ytplayer' in content or 'videoDetails' in content:
                    return True
                else:
                    print(f"Video {video_id} page doesn't contain player elements")
                    return False
            else:
                return False
                
        except requests.exceptions.Timeout:
            print(f"Timeout checking video {video_id} - assuming unavailable")
            return False
        except requests.exceptions.RequestException as e:
            print(f"Error checking video availability for {video_id}: {e}")
            return False
        except Exception as e:
            print(f"Unexpected error checking video {video_id}: {e}")
            return False
    
    def get_available_video(self, videos, max_attempts=10):
        """
        Get an available video from a list of videos
        
        Args:
            videos: List of video dictionaries
            max_attempts: Maximum number of videos to check
            
        Returns:
            dict: Available video information or None
        """
        if not videos:
            return None
        
        # Shuffle videos for random selection
        attempts = min(len(videos), max_attempts)
        shuffled_videos = random.sample(videos, attempts)
        
        print(f"Checking availability of {attempts} videos...")
        
        available_videos = []
        for i, video in enumerate(shuffled_videos, 1):
            video_id = video.get('id', '')
            if video_id:
                print(f"Checking video {i}/{attempts}: {video.get('title', video_id)}")
                if self.check_video_available(video_id):
                    print(f"✓ Video available: {video.get('title', video_id)}")
                    available_videos.append(video)
                    # Return first available video found
                    return video
                else:
                    print(f"✗ Video not available: {video.get('title', video_id)}")
        
        # If no video is available after checking all, try checking remaining videos
        if not available_videos and len(videos) > attempts:
            remaining_videos = [v for v in videos if v not in shuffled_videos]
            print(f"Checking {len(remaining_videos)} additional videos...")
            for video in remaining_videos[:5]:  # Check up to 5 more
                video_id = video.get('id', '')
                if video_id and self.check_video_available(video_id):
                    print(f"✓ Found available video: {video.get('title', video_id)}")
                    return video
        
        # Last resort: return None to indicate no available videos found
        print("Error: No available videos found after checking all options")
        return None
    
    def search_by_mood(self, mood):
        """
        Search YouTube for music based on mood
        
        Args:
            mood: Detected mood
            
        Returns:
            dict: Video information with id, title, and embed URL
        """
        # Get search keywords for the mood
        search_keywords = self.mood_search_map.get(mood, ['music'])
        query = random.choice(search_keywords)
        
        # Use mood-based video selection (curated videos)
        # For production with YouTube API, replace this with actual API calls
        videos = self._get_youtube_videos_by_keywords(query, max_results=10)
        
        if videos:
            # Get an available video (checks availability before returning)
            print(f"Searching for available video for mood: {mood}")
            selected = self.get_available_video(videos, max_attempts=15)
            
            if selected:
                video_id = selected.get('id', '')
                # Final verification
                is_available = self.check_video_available(video_id)
                
                if is_available:
                    return {
                        'video_id': video_id,
                        'title': selected.get('title', 'Music'),
                        'embed_url': f"https://www.youtube.com/embed/{video_id}?autoplay=1&rel=0",
                        'watch_url': f"https://www.youtube.com/watch?v={video_id}",
                        'mood': mood,
                        'query': query,
                        'available': True
                    }
                else:
                    print(f"Final check failed for {video_id}, trying again...")
                    # Try one more time with different videos
                    return self.search_by_mood(mood)
        
        print(f"Error: No available videos found for mood: {mood}")
        return None
    
    def get_video_info(self, video_id):
        """
        Get information about a YouTube video
        
        Args:
            video_id: YouTube video ID
            
        Returns:
            dict: Video information
        """
        return {
            'video_id': video_id,
            'embed_url': f"https://www.youtube.com/embed/{video_id}",
            'watch_url': f"https://www.youtube.com/watch?v={video_id}"
        }

