#!/usr/bin/env python3
"""
使用 Playwright 生成完整 PDF（确保内容不截断）
"""
import markdown
import sys
from pathlib import Path

def export_full_pdf(md_path, pdf_path=None):
    md_file = Path(md_path)
    if not md_file.exists():
        print(f"文件不存在: {md_path}")
        sys.exit(1)
    
    if pdf_path is None:
        pdf_path = md_file.with_suffix('.pdf')
    
    article_dir = md_file.parent
    
    # 读取完整 markdown
    with open(md_path, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    print(f"Markdown content length: {len(md_content)} chars")
    
    # 转换 markdown 为 HTML
    html_content = markdown.markdown(md_content, extensions=['tables', 'fenced_code', 'toc'])
    
    # 构建完整 HTML（包含所有样式）
    full_html = f'''<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
@page {{
    size: A4;
    margin: 2cm;
}}
body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft YaHei", sans-serif;
    line-height: 1.6;
    color: #333;
    max-width: 100%;
}}
h1 {{
    color: #1a1a1a;
    border-bottom: 2px solid #e0e0e0;
    padding-bottom: 10px;
    font-size: 24pt;
    page-break-after: avoid;
}}
h2 {{
    color: #2a2a2a;
    margin-top: 24pt;
    border-bottom: 1px solid #eee;
    padding-bottom: 5px;
    font-size: 18pt;
    page-break-after: avoid;
}}
h3 {{
    color: #444;
    margin-top: 18pt;
    font-size: 14pt;
    page-break-after: avoid;
}}
table {{
    border-collapse: collapse;
    width: 100%;
    margin: 12pt 0;
    font-size: 10pt;
    page-break-inside: avoid;
}}
th, td {{
    border: 1px solid #ddd;
    padding: 8px;
    text-align: left;
}}
th {{
    background-color: #f5f5f5;
    font-weight: 600;
}}
tr:nth-child(even) {{
    background-color: #fafafa;
}}
code {{
    background-color: #f4f4f4;
    padding: 2px 4px;
    border-radius: 3px;
    font-family: "SF Mono", Monaco, monospace;
    font-size: 9pt;
}}
pre {{
    background-color: #f8f8f8;
    padding: 12px;
    border-radius: 6px;
    overflow-x: auto;
    font-size: 9pt;
    page-break-inside: avoid;
}}
blockquote {{
    border-left: 4px solid #ddd;
    margin: 12pt 0;
    padding-left: 16px;
    color: #666;
    font-style: italic;
    page-break-inside: avoid;
}}
img {{
    max-width: 100%;
    height: auto;
    margin: 12pt 0;
    display: block;
    page-break-inside: avoid;
}}
.info-box, div[id^="footnotes"] {{
    background-color: #f8f9fa;
    border-left: 4px solid #1a73e8;
    padding: 12px;
    margin: 12pt 0;
    font-size: 10pt;
    page-break-inside: avoid;
}}
hr {{
    border: none;
    border-top: 1px solid #eee;
    margin: 20pt 0;
}}
a {{
    color: #1a73e8;
    text-decoration: none;
}}
sup {{
    font-size: 8pt;
    color: #666;
}}
/* 确保长内容不分页 */
.article-content {{
    page-break-before: auto;
}}
</style>
</head>
<body>
<div class="article-content">
{html_content}
</div>
</body>
</html>'''
    
    # 保存临时 HTML
    html_path = md_file.with_suffix('.temp.html')
    html_path.write_text(full_html, encoding='utf-8')
    print(f"HTML saved: {html_path}")
    
    try:
        from playwright.sync_api import sync_playwright
        
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            
            # 加载 HTML
            page.goto(f"file:///{html_path.absolute().as_posix()}")
            
            # 等待页面完全加载
            page.wait_for_load_state('networkidle')
            page.wait_for_timeout(2000)  # 额外等待确保渲染完成
            
            # 获取页面高度信息
            page_height = page.evaluate('document.body.scrollHeight')
            print(f"Page height: {page_height}px")
            
            # 导出 PDF
            page.pdf(
                path=str(pdf_path),
                format='A4',
                margin={'top': '20mm', 'right': '20mm', 'bottom': '20mm', 'left': '20mm'},
                print_background=True,
                display_header_footer=True,
                header_template='<div style="font-size:9px; margin-left:20px; width:100%;">State of AI 2026</div>',
                footer_template='<div style="font-size:9px; margin-left:20px; width:100%;"><span class="pageNumber"></span> / <span class="totalPages"></span></div>'
            )
            
            browser.close()
        
        # 删除临时 HTML
        html_path.unlink()
        
        print(f"PDF exported: {pdf_path}")
        
        # 检查文件大小
        file_size = pdf_path.stat().st_size / 1024  # KB
        print(f"File size: {file_size:.1f} KB")
        
        return pdf_path
        
    except Exception as e:
        print(f"Error: {e}")
        if html_path.exists():
            html_path.unlink()
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python export_full_pdf.py <article.md> [output.pdf]")
        sys.exit(1)
    
    pdf_path = sys.argv[2] if len(sys.argv) > 2 else None
    export_full_pdf(sys.argv[1], pdf_path)
