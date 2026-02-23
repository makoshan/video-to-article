#!/usr/bin/env python3
"""Step 1: 下载视频字幕"""
import subprocess
import sys

def download_subtitles(url, output="video"):
    cmd = [
        "yt-dlp",
        "--write-auto-subs",
        "--sub-langs", "en,zh-CN,zh-TW",
        "--skip-download",
        "--output", output,
        url
    ]
    try:
        subprocess.run(cmd, check=True)
        print(f"字幕已保存: {output}.en.vtt")
        return f"{output}.en.vtt"
    except subprocess.CalledProcessError as e:
        print(f"下载失败: {e}")
        sys.exit(1)
    except FileNotFoundError:
        print("请先安装 yt-dlp: pip install yt-dlp")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python 1_download.py <YouTube_URL>")
        sys.exit(1)
    download_subtitles(sys.argv[1])
