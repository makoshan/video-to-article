#!/usr/bin/env python3
"""
Video Subtitle Downloader and Processor
Downloads subtitles from YouTube videos and converts to clean text.

Usage:
    python download_subtitles.py "VIDEO_URL" [output_name]
    
Example:
    python download_subtitles.py "https://youtu.be/xxxxx" "interview_gabriel"
"""

import subprocess
import sys
import re
from pathlib import Path


def download_subtitles(url: str, output_name: str = "video") -> str:
    """
    Download subtitles using yt-dlp.
    
    Args:
        url: YouTube video URL
        output_name: Base name for output files
        
    Returns:
        Path to downloaded subtitle file
    """
    print(f"[*] Downloading subtitles from: {url}")
    
    # Try manual subtitles first, fall back to auto-generated
    for sub_type, flag in [("manual", "--write-subs"), ("auto", "--write-auto-subs")]:
        try:
            cmd = [
                "yt-dlp",
                flag,
                "--sub-langs", "en,en-US,en-GB",
                "--skip-download",
                "--output", output_name,
                url
            ]
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            
            # Find the downloaded file
            vtt_files = list(Path(".").glob(f"{output_name}*.vtt"))
            if vtt_files:
                print(f"[OK] Downloaded {sub_type} subtitles: {vtt_files[0]}")
                return str(vtt_files[0])
                
        except subprocess.CalledProcessError:
            continue
    
    raise FileNotFoundError("Could not download subtitles. Check if video has subtitles available.")


def clean_vtt(vtt_content: str) -> str:
    """
    Convert VTT content to clean plain text.
    
    Args:
        vtt_content: Raw VTT file content
        
    Returns:
        Clean text without timestamps and tags
    """
    lines = []
    skip_next = False
    
    for line in vtt_content.split('\n'):
        line = line.strip()
        
        # Skip VTT header
        if line.startswith('WEBVTT'):
            continue
            
        # Skip empty lines
        if not line:
            continue
            
        # Skip timestamp lines (00:00:00.000 --> 00:00:05.000)
        if re.match(r'\d{2}:\d{2}:\d{2}[.,]?\d*\s*-->', line):
            continue
            
        # Skip cue identifiers (just numbers)
        if re.match(r'^\d+$', line):
            continue
            
        # Remove HTML-like tags <c.tag>
        line = re.sub(r'<[^\u003e]+>', '', line)
        
        # Remove positioning info
        line = re.sub(r'align:[^\s]+', '', line)
        line = re.sub(r'position:[^\s]+', '', line)
        
        if line.strip():
            lines.append(line.strip())
    
    return '\n'.join(lines)


def extract_metadata(url: str) -> dict:
    """
    Extract video metadata using yt-dlp.
    
    Args:
        url: YouTube video URL
        
    Returns:
        Dictionary with title, uploader, upload_date, duration
    """
    try:
        cmd = [
            "yt-dlp",
            "--dump-json",
            "--skip-download",
            url
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        
        import json
        data = json.loads(result.stdout)
        
        return {
            'title': data.get('title', 'Unknown'),
            'uploader': data.get('uploader', 'Unknown'),
            'upload_date': data.get('upload_date', 'Unknown'),
            'duration': data.get('duration', 0),
            'description': data.get('description', ''),
            'url': url
        }
        
    except Exception as e:
        print(f"[!] Error extracting metadata: {e}")
        return {
            'title': 'Unknown',
            'uploader': 'Unknown',
            'upload_date': 'Unknown',
            'duration': 0,
            'description': '',
            'url': url
        }


def format_duration(seconds: int) -> str:
    """Convert seconds to HH:MM:SS format."""
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    
    if hours > 0:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    else:
        return f"{minutes:02d}:{secs:02d}"


def main():
    if len(sys.argv) < 2:
        print("Usage: python download_subtitles.py 'VIDEO_URL' [output_name]")
        sys.exit(1)
    
    url = sys.argv[1]
    output_name = sys.argv[2] if len(sys.argv) > 2 else "video_subs"
    
    print("=" * 60)
    print("Video Subtitle Downloader")
    print("=" * 60)
    print()
    
    # Download subtitles
    try:
        vtt_file = download_subtitles(url, output_name)
    except FileNotFoundError as e:
        print(f"[ERROR] {e}")
        sys.exit(1)
    
    # Extract metadata
    print("[*] Extracting metadata...")
    metadata = extract_metadata(url)
    
    # Read and clean VTT
    print("[*] Cleaning subtitle file...")
    with open(vtt_file, 'r', encoding='utf-8') as f:
        vtt_content = f.read()
    
    clean_text = clean_vtt(vtt_content)
    
    # Save clean text
    clean_file = f"{output_name}_clean.txt"
    with open(clean_file, 'w', encoding='utf-8') as f:
        # Add header with metadata
        f.write(f"# {metadata['title']}\n")
        f.write(f"# By: {metadata['uploader']}\n")
        f.write(f"# Date: {metadata['upload_date']}\n")
        f.write(f"# Duration: {format_duration(metadata['duration'])}\n")
        f.write(f"# URL: {metadata['url']}\n")
        f.write("#\n" + "="*60 + "\n\n")
        f.write(clean_text)
    
    print(f"[OK] Clean transcript saved: {clean_file}")
    
    # Save metadata separately
    meta_file = f"{output_name}_metadata.json"
    import json
    with open(meta_file, 'w', encoding='utf-8') as f:
        json.dump(metadata, f, indent=2, ensure_ascii=False)
    
    print(f"[OK] Metadata saved: {meta_file}")
    print()
    print("=" * 60)
    print("Next steps:")
    print(f"  1. Review: {clean_file}")
    print(f"  2. Create article using template in templates/")
    print(f"  3. Save final article to: articles/{output_name}.md")
    print("=" * 60)


if __name__ == "__main__":
    main()
