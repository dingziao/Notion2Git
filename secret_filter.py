import os
import re
import shutil
import html

# Common secret patterns - more precise to avoid false positives
SECRET_PATTERNS = [
    # Azure Storage Account Access Key
    r'DefaultEndpointsProtocol=https;AccountName=[^;]+;AccountKey=[A-Za-z0-9+/]{88}==;EndpointSuffix=[^\s\'"]+',
    r'AccountKey=[A-Za-z0-9+/]{88}==',
    r'[A-Za-z0-9+/]{86,88}==',  # Generic 86-88 char base64 key (Azure storage)
    
    # AWS Access Keys
    r'AKIA[0-9A-Z]{16}',
    r'aws_(?:access_key_id|secret_access_key)["\s]*[:=]["\s]*[A-Za-z0-9/+=]{20,}',
    
    # GitHub Tokens
    r'gh[ps]_[A-Za-z0-9_]{36,82}',
    
    # API Keys
    r'[Aa]pi[_-]?[Kk]ey["\s]*[:=]["\s]*[A-Za-z0-9]{32,}',
    r'[Ss]ecret[_-]?[Kk]ey["\s]*[:=]["\s]*[A-Za-z0-9]{32,}',
    
    # Database URLs
    r'(?:mongodb|postgres)://[^/\s]+:[^@\s]+@[^/\s]+',
    
    # JWT Tokens
    r'eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}',
]

def clean_file_content(file_path):
    """Remove secrets from file content."""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        original_content = content
        
        # Decode HTML entities first to catch encoded secrets
        content = html.unescape(content)
        
        # Apply all secret patterns
        for pattern in SECRET_PATTERNS:
            content = re.sub(pattern, '[REDACTED]', content, flags=re.IGNORECASE)
        
        # If content was modified, write it back
        if content != original_content:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Cleaned secrets from: {file_path}")
            return True
        
        return False
    except Exception as e:
        print(f"Error cleaning {file_path}: {e}")
        return False

def clean_directory(directory):
    """Clean secrets from all files in directory."""
    cleaned_files = 0
    
    for root, dirs, files in os.walk(directory):
        # Skip .git directory
        if '.git' in dirs:
            dirs.remove('.git')
        
        for file in files:
            file_path = os.path.join(root, file)
            
            # Only process text files
            if is_text_file(file_path):
                if clean_file_content(file_path):
                    cleaned_files += 1
    
    print(f"Cleaned {cleaned_files} files")
    return cleaned_files > 0

def is_text_file(file_path):
    """Check if file is likely a text file."""
    text_extensions = {'.txt', '.md', '.html', '.htm', '.json', '.xml', '.csv', '.log', '.py', '.js', '.css'}
    
    _, ext = os.path.splitext(file_path.lower())
    return ext in text_extensions