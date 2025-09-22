from pytubefix import YouTube
from pathlib import Path

def download_video(video_url: str, download_folder: str = "downloads"):
    # Create downloads folder if not exists
    download_dir = Path(download_folder)
    download_dir.mkdir(parents=True, exist_ok=True)

    try:
        yt = YouTube(video_url)
    except Exception as e:
        print(f"Error initializing YouTube object: {e}")
        return

    try:
        print("Title     :", yt.title)
        print("Length    :", yt.length, "seconds")
        print("Views     :", yt.views)
    except Exception as e:
        print(f"Error getting video details: {e}")
        # even if this fails, continue to try downloading

    try:
        # Filter progressive streams (video + audio) in mp4
        stream = (yt.streams
                  .filter(progressive=True, file_extension="mp4")
                  .order_by("resolution")
                  .desc()
                  .first())
        if not stream:
            # fallback: any stream of highest resolution
            stream = yt.streams.order_by("resolution").desc().first()
        if not stream:
            print("No stream found to download.")
            return

        print(f"Downloading at resolution: {stream.resolution if hasattr(stream, 'resolution') else 'unknown'}")
        stream.download(output_path=str(download_dir))
        print("✅ Download complete!")
    except Exception as e:
        print(f"Error downloading video: {e}")


if __name__ == "__main__":
    # Use the clean YouTube watch URL (no query params like si=... if unnecessary)
    video_link = "https://youtu.be/Qo4IOTAbGAM?si=co59hJ9lQ000w-nw"
    download_video(video_link)
