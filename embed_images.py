import os
import re
import base64
import mimetypes

def get_base64_data_uri(filepath):
    if not os.path.exists(filepath):
        print(f"Warning: File not found - {filepath}")
        return None
    
    mime_type, _ = mimetypes.guess_type(filepath)
    if not mime_type:
        mime_type = 'application/octet-stream'
        
    with open(filepath, 'rb') as f:
        encoded_string = base64.b64encode(f.read()).decode('utf-8')
        
    return f"data:{mime_type};base64,{encoded_string}"

def main():
    with open('index.html', 'r', encoding='utf-8') as f:
        html_content = f.read()

    def replace_src(match):
        path = match.group(1)
        if path.startswith('images/'):
            filepath = os.path.normpath(path)
            data_uri = get_base64_data_uri(filepath)
            if data_uri:
                return f'src="{data_uri}"'
        return match.group(0)

    html_content = re.sub(r'src="([^"]+)"', replace_src, html_content)

    def replace_src_single(match):
        path = match.group(1)
        if path.startswith('images/'):
            filepath = os.path.normpath(path)
            data_uri = get_base64_data_uri(filepath)
            if data_uri:
                return f"src='{data_uri}'"
        return match.group(0)

    html_content = re.sub(r"src='([^']+)'", replace_src_single, html_content)

    def replace_url(match):
        quote = match.group(1) or ''
        path = match.group(2)
        if path.startswith('images/'):
            filepath = os.path.normpath(path)
            data_uri = get_base64_data_uri(filepath)
            if data_uri:
                return f"url({quote}{data_uri}{quote})"
        return match.group(0)

    html_content = re.sub(r'url\((["\']?)([^)"\']+)\1\)', replace_url, html_content)

    with open('index_embed.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
        
    print("Successfully created index_embed.html")

if __name__ == "__main__":
    main()
