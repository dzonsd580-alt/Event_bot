import yt_dlp
import os
from aiogram.types import FSInputFile
import asyncio

os.makedirs('downloads', exist_ok=True)

def downaload_media(url, user_id):
    option={
        'format':'best[ext=mp4]/best',
        'outtmpl':f'downloads/{user_id}_video.mp4',
        'noplaylist':True
    }

    audio_option={
        'format':'bestaudio/best',
        'outtmpl':f'downloads/{user_id}_audio',
        'noplaylist':True,
        'postprocessors':[{
            'key':"FFmpegExtractAudio",
            'preferredcodec':'mp3',
            'preferredquality':'192',
        }],
    }

    
    with yt_dlp.YoutubeDL(option) as ydl:
        ydl.download([url])

    with yt_dlp.YoutubeDL(audio_option) as ydl:
            ydl.download([url])
    
    return f'downloads/{user_id}_video.mp4', f'downloads/{user_id}_audio.mp3'


