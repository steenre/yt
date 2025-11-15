import yt_dlp

url = "https://youtu.be/1XFrurl4J6M?si=2QuWLkEe-p0iWx2o"

ydl_opts = {
    'quiet': True,
    'skip_download': True,
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(url, download=False)
    print("Title:", info.get('title'))
    print("Thumbnail URL:", info.get('thumbnail'))
    print("Available Formats:")
    for fmt in info.get('formats', []):
        print(f" - Quality {fmt.get('format_note')}, Format ID: {fmt.get('format_id')}, Extension: {fmt.get('ext')}, URL: {fmt.get('url')}")
    