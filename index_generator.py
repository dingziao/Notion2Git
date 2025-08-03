import os
from datetime import datetime

def generate_index_html(root_dir="."):
    """Generate index.html for the backup directory."""
    
    # Collect all HTML files and directories
    items = []
    
    for item in os.listdir(root_dir):
        if item == "index.html" or item.startswith("."):
            continue
            
        item_path = os.path.join(root_dir, item)
        if item.endswith(".html"):
            items.append({"name": item, "type": "file", "path": item})
    
    # Sort items by name
    items.sort(key=lambda x: x["name"])
    
    # Generate HTML content
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Notion Backup</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }}
        .container {{ max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
        h1 {{ color: #333; border-bottom: 2px solid #eee; padding-bottom: 10px; }}
        .item {{ display: block; padding: 12px; margin: 5px 0; text-decoration: none; color: #333; border: 1px solid #ddd; border-radius: 4px; transition: background 0.2s; background: #fff; }}
        .item:hover {{ background: #f0f0f0; }}
        .icon {{ margin-right: 10px; }}
        .timestamp {{ color: #666; font-size: 0.9em; margin-top: 20px; text-align: center; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>📚 Notion Backup</h1>
        <p>Generated on {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
        
        <div class="items">
"""
    
    for item in items:
        html_content += f'            <a href="{item["path"]}" class="item"><span class="icon">📄</span>{item["name"]}</a>\n'
    
    html_content += f"""        </div>
        
        <div class="timestamp">
            Last updated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
        </div>
    </div>
</body>
</html>"""
    
    # Write index.html
    with open(os.path.join(root_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(html_content)
    
    print("Generated index.html")
    return True