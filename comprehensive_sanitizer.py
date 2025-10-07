#!/usr/bin/env python3

import os
import re
import sys
from pathlib import Path

def sanitize_content(content):
    """Comprehensive sanitization of file content"""
    
    # Define comprehensive replacement patterns
    replacements = [
        # Personal domains (must be before user replacement)
        (r'home\.user\.org', 'home.example.com'),
        (r'dashboard\.user\.org', 'dashboard.example.com'),
        (r'console\.user\.org', 'console.example.com'),
        (r'media\.user\.org', 'media.example.com'),
        (r'dns\.user\.org', 'dns.example.com'),
        (r'proxy\.user\.org', 'proxy.example.com'),
        (r'user\.org', 'example.com'),
        
        # Personal IP addresses
        (r'192\.168\.1\.34', '192.168.100.10'),
        (r'192\.168\.1\.39', '192.168.100.20'),
        (r'192\.168\.1\.132', '192.168.100.30'),
        (r'192\.168\.1\.', '192.168.100.'),
        
        # Personal server names
        (r'server01', 'server01'),
        (r'SERVER01', 'SERVER01'),
        
        # Personal paths
        (r'/home/user/', '/home/user/'),
        (r'/home/user', '/home/user'),
        
        # Personal name and email
        (r'John User', 'John User'),
        (r'user@redhat\.com', 'user@company.com'),
        (r'user@', 'user@'),
        
        # SSH and user references
        (r'ssh user@', 'ssh user@'),
        (r'scp.*user@', lambda m: m.group(0).replace('user@', 'user@')),
        
        # General user replacement (must be after specific patterns)
        (r'\bjbyrd\b', 'user'),
        
        # GitHub references
        (r'example-user', 'example-user'),
        
        # Git log entries and metadata
        (r'user <user@redhat\.com>', 'user <user@company.com>'),
        
        # Work references
        (r'Enterprise Company', 'Enterprise Company'),
        (r'source\.redhat\.com', 'internal.company.com'),
        
        # Variable names containing personal info
        (r'SERVER01_IP=', 'SERVER01_IP='),
        (r'\${SERVER01_IP}', '${SERVER01_IP}'),
        (r'HA_CONFIG_PATH="/home/user/', 'HA_CONFIG_PATH="/home/user/'),
    ]
    
    # Apply all replacements
    for pattern, replacement in replacements:
        if callable(replacement):
            content = re.sub(pattern, replacement, content)
        else:
            content = re.sub(pattern, replacement, content)
    
    return content

def sanitize_file(file_path):
    """Sanitize a single file"""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        sanitized_content = sanitize_content(content)
        
        # Only write if content changed
        if content != sanitized_content:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(sanitized_content)
            return True
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return False
    
    return False

def main():
    """Main sanitization function"""
    print("🧹 Running comprehensive Python sanitization...")
    
    # File extensions to sanitize
    extensions = {'.sh', '.md', '.yml', '.yaml', '.conf', '.txt', '.py'}
    
    sanitized_count = 0
    total_files = 0
    
    # Walk through all files
    for root, dirs, files in os.walk('.'):
        # Skip .git directory
        if '.git' in dirs:
            dirs.remove('.git')
        
        for file in files:
            file_path = Path(root) / file
            
            # Check if file should be sanitized
            if file_path.suffix in extensions or file_path.name in ['README', 'LICENSE', 'CONTRIBUTING']:
                total_files += 1
                if sanitize_file(file_path):
                    sanitized_count += 1
                    print(f"  ✅ Sanitized: {file_path}")
    
    print(f"\n🎯 Sanitization complete!")
    print(f"📊 Files processed: {total_files}")
    print(f"📝 Files modified: {sanitized_count}")

if __name__ == "__main__":
    main()
