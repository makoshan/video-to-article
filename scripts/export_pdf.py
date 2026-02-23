#!/usr/bin/env python3
"""
使用 pandoc 生成完整 PDF
"""
import subprocess
import sys
from pathlib import Path

def export_pdf_with_pandoc(md_path, pdf_path=None):
    md_file = Path(md_path)
    if not md_file.exists():
        print(f"文件不存在: {md_path}")
        sys.exit(1)
    
    if pdf_path is None:
        pdf_path = md_file.with_suffix('.pdf')
    
    article_dir = md_file.parent
    
    # 使用 pandoc 生成 PDF
    try:
        cmd = [
            'pandoc',
            str(md_path),
            '-o', str(pdf_path),
            '--pdf-engine=xelatex',
            '-V', 'CJKmainfont=SimSun',
            '-V', 'geometry:margin=2cm',
            '-V', 'fontsize=11pt',
            '--toc',
            '--toc-depth=2',
            '-f', 'markdown+smart',
            '-t', 'pdf'
        ]
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"PDF generated: {pdf_path}")
            return pdf_path
        else:
            print(f"pandoc error: {result.stderr}")
            print("Falling back to weasyprint...")
            
    except FileNotFoundError:
        print("pandoc not found. Trying weasyprint...")
    
    # 降级方案：使用 weasyprint
    try:
        import markdown
        from weasyprint import HTML, CSS
        
        with open(md_path, 'r', encoding='utf-8') as f:
            md_content = f.read()
        
        html_content = markdown.markdown(md_content, extensions=['tables', 'fenced_code'])
        
        full_html = f'''<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<style>
@page {{ size: A4; margin: 2cm; }}
body {{ font-family: "Segoe UI", "Microsoft YaHei", sans-serif; line-height: 1.6; color: #333; }}
h1 {{ color: #1a1a1a; border-bottom: 2px solid #e0e0e0; padding-bottom: 10px; font-size: 24pt; }}
h2 {{ color: #2a2a2a; margin-top: 24pt; border-bottom: 1px solid #eee; padding-bottom: 5px; font-size: 18pt; page-break-after: avoid; }}
h3 {{ color: #444; margin-top: 18pt; font-size: 14pt; }}
table {{ border-collapse: collapse; width: 100%; margin: 12pt 0; font-size: 10pt; }}
th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
th {{ background-color: #f5f5f5; font-weight: 600; }}
tr:nth-child(even) {{ background-color: #fafafa; }}
code {{ background-color: #f4f4f4; padding: 2px 4px; border-radius: 3px; font-family: monospace; font-size: 9pt; }}
pre {{ background-color: #f8f8f8; padding: 12px; border-radius: 6px; overflow-x: auto; font-size: 9pt; }}
blockquote {{ border-left: 4px solid #ddd; margin: 12pt 0; padding-left: 16px; color: #666; font-style: italic; }}
img {{ max-width: 100%; height: auto; margin: 12pt 0; display: block; page-break-inside: avoid; }}
.info-box {{ background-color: #e3f2fd; border-left: 4px solid #1a73e8; padding: 12px; margin: 12pt 0; }}
hr {{ border: none; border-top: 1px solid #eee; margin: 20pt 0; }}
a {{ color: #1a73e8; text-decoration: none; }}
sup {{ font-size: 8pt; color: #666; }}
</style>
</head>
<body>
{html_content}
</body>
</html>'''
        
        HTML(string=full_html, base_url=str(article_dir)).write_pdf(str(pdf_path))
        print(f"PDF generated with weasyprint: {pdf_path}")
        return pdf_path
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python export_pdf.py <article.md> [output.pdf]")
        sys.exit(1)
    
    pdf_path = sys.argv[2] if len(sys.argv) > 2 else None
    export_pdf_with_pandoc(sys.argv[1], pdf_path)
