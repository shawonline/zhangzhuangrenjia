#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
考古修复工具 - 清理从WordPress扒下来的静态页面链接
"""

import os
import re
from pathlib import Path

# 项目根目录
ROOT_DIR = Path(__file__).parent

# 所有HTML文件
html_files = list(ROOT_DIR.glob('**/*.html'))
# 排除备份文件
html_files = [f for f in html_files if '.bak' not in str(f)]

print(f"找到 {len(html_files)} 个HTML文件")

# 定义新的简洁导航菜单 (按照你的要求,移除商店和新闻中心)
def get_nav_menu(current_file_path):
    """根据当前文件位置,生成正确的相对路径导航菜单"""

    # 计算相对于根目录的深度
    rel_path = current_file_path.relative_to(ROOT_DIR)
    depth = len(rel_path.parents) - 1

    # 生成相对路径前缀
    prefix = '../' * depth if depth > 0 else ''

    # 新的简洁导航菜单
    nav_menu = f'''<ul id="menu-zzrj" class="menu">
<li id="menu-item-31" class="menu-item menu-item-type-post_type menu-item-object-page menu-item-home menu-item-31"><a href="{prefix}index.html">首页</a></li>
<li id="menu-item-73" class="menu-item menu-item-type-post_type menu-item-object-page menu-item-73"><a href="{prefix}aboutus/index.html">关于我们</a></li>
<li id="menu-item-79" class="menu-item menu-item-type-post_type menu-item-object-page menu-item-79"><a href="{prefix}vision/index.html">远景规划</a></li>
<li id="menu-item-46" class="menu-item menu-item-type-post_type menu-item-object-page menu-item-46"><a href="{prefix}contactus/index.html">联系我们</a></li>
</ul>'''

    return nav_menu

# 处理每个文件
for html_file in html_files:
    print(f"\n处理: {html_file.relative_to(ROOT_DIR)}")

    # 读取文件
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()

    original_content = content

    # 计算相对路径前缀
    rel_path = html_file.relative_to(ROOT_DIR)
    depth = len(rel_path.parents) - 1
    prefix = '../' * depth if depth > 0 else ''

    # 1. 替换菜单栏
    # 找到菜单部分并替换
    menu_pattern = r'<ul id="menu-zzrj" class="menu">.*?</ul>'
    new_menu = get_nav_menu(html_file)
    content = re.sub(menu_pattern, new_menu, content, flags=re.DOTALL)

    # 2. 修复各种奇怪的链接
    replacements = [
        # 修复首页链接
        (r'href="author/yushaw/index\.html"', f'href="{prefix}index.html"'),
        (r'href="../author/yushaw/index\.html"', f'href="{prefix}index.html"'),
        (r'href="../../author/yushaw/index\.html"', f'href="{prefix}index.html"'),
        (r'href="../../../author/yushaw/index\.html"', f'href="{prefix}index.html"'),

        # 修复WordPress动态URL残留
        (r'href="index\.html%3Fp=76\.html"', f'href="{prefix}vision/index.html"'),
        (r'href="../index\.html%3Fp=76\.html"', f'href="{prefix}vision/index.html"'),
        (r'href="index\.html%3Fp=221\.html"', f'href="{prefix}category/农业/index.html"'),
        (r'href="../index\.html%3Fp=221\.html"', f'href="{prefix}category/农业/index.html"'),
        (r'href="index\.html%3Fp=65\.html"', f'href="{prefix}aboutus/index.html"'),
        (r'href="../index\.html%3Fp=65\.html"', f'href="{prefix}aboutus/index.html"'),
        (r'href="index\.html%3Fp=44\.html"', f'href="{prefix}contactus/index.html"'),
        (r'href="../index\.html%3Fp=44\.html"', f'href="{prefix}contactus/index.html"'),

        # 修复logo链接
        (r'<a href="author/yushaw/index\.html">', f'<a href="{prefix}index.html">'),
        (r'<a href="../author/yushaw/index\.html">', f'<a href="{prefix}index.html">'),
        (r'<a href="../../author/yushaw/index\.html">', f'<a href="{prefix}index.html">'),

        # 修复搜索表单action
        (r'action="author/yushaw/index\.html"', f'action="{prefix}index.html"'),
        (r'action="../author/yushaw/index\.html"', f'action="{prefix}index.html"'),
        (r'action="../../author/yushaw/index\.html"', f'action="{prefix}index.html"'),

        # 修复其他锚点链接
        (r'href="author/yushaw/index\.html#', f'href="{prefix}index.html#'),
        (r'href="../author/yushaw/index\.html#', f'href="{prefix}index.html#'),
    ]

    for pattern, replacement in replacements:
        content = re.sub(pattern, replacement, content)

    # 3. 修复商店链接 (虽然从导航移除了,但页面内可能还有链接)
    content = re.sub(r'href="shop/index\.html"', f'href="{prefix}shop/index.html"', content)
    content = re.sub(r'href="../shop/index\.html"', f'href="{prefix}shop/index.html"', content)

    # 保存修改
    if content != original_content:
        # 先备份
        backup_file = str(html_file) + '.bak'
        if not os.path.exists(backup_file):
            with open(backup_file, 'w', encoding='utf-8') as f:
                f.write(original_content)

        # 写入新内容
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(content)

        print(f"  ✓ 已修复")
    else:
        print(f"  - 无需修改")

print("\n" + "="*50)
print("链接修复完成!")
print("="*50)
