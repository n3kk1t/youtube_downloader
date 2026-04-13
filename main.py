import os
import yt_dlp
import time


def history_writer(url,format):
    with open('history.txt', 'a') as f:
        f.write(time.asctime())
        f.write("\n")
        if format==1:
            f.write("mp4\n")
        else:
            f.write('mp3\n')
        f.write(url)
        f.write("\n")

        f.write("\n")
        f.close()

def yt_downloading(format,url, output_path):
    try:
        if format==1:
            ydl_options = {
                'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
                'outtmpl': f'{output_path}/%(title)s.%(ext)s',
                'noplaylists': True,
            }

        if format==2:#mp3
            ydl_options = {
                'format': 'bestaudio/best',  # Лучшее аудио
                'outtmpl': os.path.join(output_path, '%(title)s.%(ext)s'),
                'noplaylists': True,
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',  # Конвертируем в MP3
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',  # Качество: 128, 192, 256, 320
                }],
                'quiet': False,
            }


        with yt_dlp.YoutubeDL(ydl_options) as ydl:
            ydl.download([url])
            print("Download succses!")
    except yt_dlp.DownloadError as de:
        print(str(de))
        try:
            with yt_dlp.YoutubeDL({'listformats':True}) as ydl:
                ydl.download([url])
        except Exception as e:
            print("failed")


if __name__=="__main__":
    urls = ""
    output_path = 'Downloads'
    if not os.path.exists(output_path):
        print("You don`t have the directory!")
        os.mkdir(output_path)

    print("Welcome to youtube downloader!")
    print(f"Your path to download is:{os.getcwd()}")
    print("___________________________________________________________")
    print("Select the format:")
    print("1. mp4")
    print("2. mp3")
    format = int(input())

    while not urls:
        print("Input your link!")
        urls = input()

    history_writer(urls,format)
    yt_downloading(format, urls, output_path)
