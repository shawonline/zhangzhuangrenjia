#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
去除首页产品超链接
"""

import re
from pathlib import Path

# 读取首页
index_file = Path('/Users/yushaw/dev/zhangzhuangrenjia/index.html')

with open(index_file, 'r', encoding='utf-8') as f:
    content = f.read()

original_content = content

print("开始处理首页产品链接...")

# 1. 轮播图中的产品链接 - 将 <a> 改为 <rs-layer>
# 找到轮播图中的 <a id="slider-1-slide-1-layer-4" ... > ... </a>
slider_link_pattern = r'(<a\s+id="slider-1-slide-1-layer-4"\s+class="rs-layer"[^>]*href="[^"]*product[^"]*"[^>]*>)(.*?)(</a>)'
slider_replacement = r'<rs-layer\n\t\t\t\t\t\t\tid="slider-1-slide-1-layer-4" \n\t\t\t\t\t\t\tdata-type="image"\n\t\t\t\t\t\t\tdata-rsp_ch="on"\n\t\t\t\t\t\t\tdata-xy="x:c;y:c;"\n\t\t\t\t\t\t\tdata-text="w:normal;"\n\t\t\t\t\t\t\tdata-dim="w:1920px;h:500px;"\n\t\t\t\t\t\t\tdata-frame_999="o:0;st:w;"\n\t\t\t\t\t\t\tstyle="z-index:5;"\n\t\t\t\t\t\t>\2\n\t\t\t\t\t\t</rs-layer>'

if re.search(slider_link_pattern, content, re.DOTALL):
    content = re.sub(slider_link_pattern, slider_replacement, content, flags=re.DOTALL)
    print("✓ 已移除轮播图产品链接")

# 2. 产品列表 - 将整个产品卡片的 <a> 标签去掉,保留内容
# woocommerce-LoopProduct-link 这种链接
product_card_pattern = r'<a href="[^"]*" class="woocommerce-LoopProduct-link[^"]*">([^<]*(?:<(?!a\b)[^<]*)*)</a>'

def remove_product_card_links(match):
    return match.group(1)  # 只保留 <a> 标签内的内容

original_card_count = len(re.findall(product_card_pattern, content))
if original_card_count > 0:
    content = re.sub(product_card_pattern, remove_product_card_links, content)
    print(f"✓ 已移除 {original_card_count} 个产品卡片链接")

# 3. "加入购物车" 按钮链接也去掉
cart_button_pattern = r'</a><a href="index\.html%3Fadd-to-cart=\d+\.html"[^>]*>加入购物车</a>'
cart_replacement = r'</li>'
cart_count = len(re.findall(cart_button_pattern, content))
if cart_count > 0:
    # 需要先把 </a> 改掉
    content = re.sub(r'(class="woocommerce-loop-product__title">[^<]+</h2>\s*<span class="price">.*?</span>)\s*</a><a href="index\.html%3Fadd-to-cart=\d+\.html"[^>]*>[^<]*</a>(</li>)', r'\1\2', content, flags=re.DOTALL)
    print(f"✓ 已移除购物车按钮链接")

# 4. 底部图片产品链接 - 将图片链接改为无链接的图片
bottom_img_pattern = r'<a href="product/[^"]*" target="_blank" class="vc_single_image-wrapper[^"]*">(<img[^>]*>)</a>'
bottom_img_replacement = r'<div class="vc_single_image-wrapper   vc_box_border_grey">\1</div>'
bottom_img_count = len(re.findall(bottom_img_pattern, content))
if bottom_img_count > 0:
    content = re.sub(bottom_img_pattern, bottom_img_replacement, content)
    print(f"✓ 已移除 {bottom_img_count} 个底部图片产品链接")

# 保存修改
if content != original_content:
    # 创建备份
    backup_file = str(index_file) + '.bak2'
    with open(backup_file, 'w', encoding='utf-8') as f:
        f.write(original_content)

    # 写入新内容
    with open(index_file, 'w', encoding='utf-8') as f:
        f.write(content)

    print("\n✅ 首页产品链接已全部移除!")
    print(f"备份文件: {backup_file}")
else:
    print("\n⚠️  未发现需要修改的内容")
