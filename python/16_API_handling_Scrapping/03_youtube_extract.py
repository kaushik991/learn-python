from googleapiclient.discovery import build

# 🗝️ Replace this with your actual API key
API_KEY = 'AIzaSyD1Eb2tcWz9nTRax3N3EE7_whLXRrWDj4A'

# 🧠 Video ID (last part of a YouTube video URL)
video_id = 'OdxSbc0ap-s'  # Example: https://www.youtube.com/watch?v=dQw4w9WgXcQ

# 🔨 Build the YouTube API client
youtube = build('youtube', 'v3', developerKey=API_KEY)

# 📦 Get video details using videos().list
response = youtube.videos().list(
    part='snippet,statistics',
    id=video_id
).execute()

# 📤 Extract data from response
if response['items']:
    video = response['items'][0]
    title = video['snippet']['title']
    description = video['snippet']['description']
    channel = video['snippet']['channelTitle']
    published_date = video['snippet']['publishedAt']
    views = video['statistics'].get('viewCount')
    likes = video['statistics'].get('likeCount')
    comments = video['statistics'].get('commentCount')

    print(f'Title: {title}')
    print(f'Description: {description}')
    print(f'Channel: {channel}')
    print(f'Published Date: {published_date}')
    print(f'Views: {views}')
    print(f'Likes: {likes}')
    print(f'Comments: {comments}')
else:
    print('No video found')
