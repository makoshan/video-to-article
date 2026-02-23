#!/usr/bin/env python3
"""
完整视频转文章工作流
用法: python workflow.py "https://youtu.be/VIDEO_ID" --title "文章标题"
"""

import argparse
import subprocess
import sys
from pathlib import Path

def run_step(step_name, cmd):
    print(f"\n{'='*50}")
    print(f"Step: {step_name}")
    print('='*50)
    result = subprocess.run(cmd, shell=True)
    if result.returncode != 0:
        print(f"⚠️  {step_name} failed")
        return False
    return True

def main():
    parser = argparse.ArgumentParser(description='Video to Article Workflow')
    parser.add_argument('url', help='YouTube video URL')
    parser.add_argument('--title', '-t', help='Article title')
    parser.add_argument('--output', '-o', default='output.md', help='Output markdown file')
    parser.add_argument('--skip-images', action='store_true', help='Skip image generation')
    args = parser.parse_args()
    
    skill_dir = Path(__file__).parent
    output_dir = Path(args.output).parent
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Step 1: Download subtitles
    if not run_step("Download Subtitles", 
                    f'python "{skill_dir}/scripts/1_download.py" "{args.url}"'):
        return 1
    
    # Step 2: Clean subtitles
    if not run_step("Clean Subtitles",
                    f'python "{skill_dir}/scripts/2_clean.py" video.en.vtt > transcript.txt'):
        return 1
    
    print("\n" + "="*50)
    print("Step 3: Generate Article (AI)")
    print("="*50)
    print("转录文本已保存到 transcript.txt")
    print("请使用以下提示模板生成文章：")
    print(f'  python "{skill_dir}/scripts/3_prompt_template.py"')
    print(f"\n输出文件: {args.output}")
    input("\n文章生成完成后按回车继续...")
    
    # Step 4: Generate images
    if not args.skip_images:
        if Path(args.output).exists():
            if not run_step("Generate Images",
                            f'python "{skill_dir}/scripts/4_generate_images.py" "{args.output}"'):
                return 1
        else:
            print(f"⚠️  {args.output} 不存在，跳过配图生成")
    
    # Step 5: Export PDF
    if Path(args.output).exists():
        if not run_step("Export PDF",
                        f'python "{skill_dir}/scripts/5_export_pdf.py" "{args.output}"'):
            return 1
    
    print("\n" + "="*50)
    print("Workflow Complete!")
    print("="*50)
    print(f"Markdown: {args.output}")
    if Path(args.output.replace('.md', '.pdf')).exists():
        print(f"PDF: {args.output.replace('.md', '.pdf')}")
    print(f"Images: {output_dir}/images/")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
