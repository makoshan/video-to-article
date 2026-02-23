#!/usr/bin/env python3
"""
Step 5: 导出文章为 PDF（支持图片）
使用 markdown-pdf + base64 图片嵌入
"""
import re
import sys
import base64
from pathlib import Path

def image_to_base64(image_path):
    """将图片转为 base64"""
    if not image_path.exists():
        return None
    with open(image_path, 'rb') as f:
        data = f.read()
    ext = image_path.suffix.lower()
    mime = {'png': 'image/png', 'jpg': 'image/jpeg', 'jpeg': 'image/jpeg', 'gif': 'image/gif', 'svg': 'image/svg+xml'}.get(ext, 'image/png')
    return f"data:{mime};base64,{base64.b64encode(data).decode()}"

def preprocess_markdown_for_pdf(md_path):
    """
    预处理 markdown：
    1. 将 wikilink 图片转换为标准格式
    2. 将本地图片转为 base64
    """
    article_dir = md_path.parent
    content = md_path.read_text(encoding='utf-8')
    
    # 处理 wikilink 格式 ![[image.png]]{...}
    wikilink_pattern = r'!\[\[([^\]]+)\]\](?:\{[^}]*\})?'
    
    def convert_wikilink(match):
        img_name = match.group(1)
        
        # 确保有扩展名
        if not any(img_name.endswith(ext) for ext in ['.png', '.jpg', '.jpeg', '.gif']):
            img_name += '.png'
        
        # 尝试在 images 目录中查找
        img_path = article_dir / 'images' / img_name
        
        if img_path.exists():
            base64_data = image_to_base64(img_path)
            return f'![]({base64_data})'
        else:
            print(f"  Warning: Image not found: {img_path}")
            # 保留原样作为占位符
            return f'![{img_name}]'
    
    content = re.sub(wikilink_pattern, convert_wikilink, content)
    
    # 处理标准格式中的本地路径
    standard_pattern = r'!\[([^\]]*)\]\(([^)]+)\)'
    
    def convert_standard(match):
        alt = match.group(1)
        img_path_str = match.group(2)
        
        # 跳过 URL 和 base64
        if img_path_str.startswith(('http://', 'https://', 'data:')):
            return match.group(0)
        
        img_path = article_dir / img_path_str
        if img_path.exists():
            base64_data = image_to_base64(img_path)
            return f'![{alt}]({base64_data})'
        
        # 尝试在 images 目录中查找
        img_path = article_dir / 'images' / img_path_str
        if img_path.exists():
            base64_data = image_to_base64(img_path)
            return f'![{alt}]({base64_data})'
        
        print(f"  Warning: Image not found: {img_path_str}")
        return match.group(0)
    
    content = re.sub(standard_pattern, convert_standard, content)
    
    return content

def export_pdf(md_path, pdf_path=None):
    """导出 PDF"""
    md_file = Path(md_path)
    if not md_file.exists():
        print(f"文件不存在: {md_path}")
        sys.exit(1)
    
    if pdf_path is None:
        pdf_path = md_file.with_suffix('.pdf')
    else:
        pdf_path = Path(pdf_path)
    
    print("Preprocessing markdown...")
    processed_md = preprocess_markdown_for_pdf(md_file)
    
    # 保存预处理后的 markdown（用于调试）
    debug_md = md_file.with_suffix('.debug.md')
    debug_md.write_text(processed_md, encoding='utf-8')
    print(f"Debug markdown saved: {debug_md}")
    
    print("Generating PDF...")
    try:
        from markdown_pdf import MarkdownPdf, Section
        
        pdf = MarkdownPdf(toc_level=2)
        pdf.add_section(Section(processed_md, toc=True))
        pdf.save(str(pdf_path))
        
        print(f"PDF exported: {pdf_path}")
        
        # 检查文件大小
        file_size = pdf_path.stat().st_size / 1024  # KB
        print(f"File size: {file_size:.1f} KB")
        
        # 清理调试文件
        debug_md.unlink()
        
        return pdf_path
        
    except Exception as e:
        print(f"PDF export failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python 5_export_pdf.py <article.md> [output.pdf]")
        sys.exit(1)
    
    pdf_path = sys.argv[2] if len(sys.argv) > 2 else None
    export_pdf(sys.argv[1], pdf_path)
