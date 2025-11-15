from django.shortcuts import render, redirect
from . import extractor
import yt_dlp

def index(request):
    context = {}
    if request.method == 'POST':
        url = request.POST.get('url')

        # url = "https://youtu.be/1XFrurl4J6M?si=2QuWLkEe-p0iWx2o"

        ydl_opts = {
            'quiet': True,
            'skip_download': True,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            
            title = info.get('title')
            thumbnail = info.get('thumbnail')
            formats = []
            for fmt in info.get('formats', []):
                formats.append({
                    "format_note": fmt.get('format_note'),
                    "format_id": fmt.get('format_id'),
                    "ext": fmt.get('ext'),
                    "url": fmt.get('url')
                })
                
            context = {
                "title": title,
                "thumbnail": thumbnail,
                "formats": formats
            }
                
            # print("Title:", info.get('title'))
            # print("Thumbnail URL:", info.get('thumbnail'))
            # print("Available Formats:")
            # for fmt in info.get('formats', []):
            #     print(f" - Quality {fmt.get('format_note')}, Format ID: {fmt.get('format_id')}, Extension: {fmt.get('ext')}, URL: {fmt.get('url')}")
            # return render(request, 'main/result.html', {'data': data})
    return render(request, 'main/index.html', context)


