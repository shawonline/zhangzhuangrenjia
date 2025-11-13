#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
移除所有页面顶栏的搜索框
"""

import re
from pathlib import Path

# 项目根目录
ROOT_DIR = Path('/Users/yushaw/dev/zhangzhuangrenjia')

# 所有HTML文件
html_files = list(ROOT_DIR.glob('**/*.html'))
# 排除备份文件
html_files = [f for f in html_files if '.bak' not in str(f)]

print(f"找到 {len(html_files)} 个HTML文件")

# 搜索框的HTML代码模式
search_widget_pattern = r'<div class="module widget-wrap search-widget-wrap left">.*?</div>\s*</div>\s*</div>'

modified_count = 0

for html_file in html_files:
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()

    original_content = content

    # 移除搜索框
    if re.search(search_widget_pattern, content, re.DOTALL):
        content = re.sub(search_widget_pattern, '</div>\n        </div>', content, flags=re.DOTALL)

        # 保存修改
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(content)

        print(f"✓ {html_file.relative_to(ROOT_DIR)}")
        modified_count += 1

print(f"\n{'='*50}")
print(f"完成! 共修改 {modified_count} 个文件")
print(f"{'='*50}")
