#!/usr/bin/env python3
"""Fix Streamlit deprecation warnings"""

with open('app_dashboard.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace use_container_width=True with width='stretch'
content = content.replace('use_container_width=True', "width='stretch'")

with open('app_dashboard.py', 'w', encoding='utf-8') as f:
    f.write(content)

print('✅ Updated all use_container_width occurrences')
