#!/bin/bash

# 修复所有HTML页面的链接问题

echo "开始修复链接..."

# 定义页面映射关系
declare -A page_mapping=(
    ["index.html%3Fp=76.html"]="vision/index.html"
    ["index.html%3Fp=221.html"]="category/农业/index.html"
    ["index.html%3Fp=65.html"]="aboutus/index.html"
    ["index.html%3Fp=44.html"]="contactus/index.html"
    ["author/yushaw/index.html"]="index.html"
)

# 查找所有HTML文件
find . -name "*.html" -type f ! -name "*.bak" | while read file; do
    echo "处理文件: $file"

    # 创建备份
    cp "$file" "$file.bak"

    # 修复首页链接 (author/yushaw/index.html -> index.html 或相对路径)
    # 修复其他页面链接

    # 根据文件所在目录计算相对路径
    file_dir=$(dirname "$file")
    depth=$(echo "$file_dir" | grep -o "/" | wc -l)

    if [ "$depth" -eq 1 ]; then
        # 根目录下的文件
        prefix=""
    elif [ "$depth" -eq 2 ]; then
        # 一级目录
        prefix="../"
    elif [ "$depth" -eq 3 ]; then
        # 二级目录
        prefix="../../"
    elif [ "$depth" -eq 4 ]; then
        # 三级目录
        prefix="../../../"
    fi

    # 替换链接
    sed -i '' \
        -e "s|href=\"author/yushaw/index.html\"|href=\"${prefix}index.html\"|g" \
        -e "s|href=\"../author/yushaw/index.html\"|href=\"${prefix}index.html\"|g" \
        -e "s|href=\"../../author/yushaw/index.html\"|href=\"${prefix}index.html\"|g" \
        -e "s|href=\"index.html%3Fp=76.html\"|href=\"${prefix}vision/index.html\"|g" \
        -e "s|href=\"../index.html%3Fp=76.html\"|href=\"${prefix}vision/index.html\"|g" \
        -e "s|href=\"index.html%3Fp=221.html\"|href=\"${prefix}category/农业/index.html\"|g" \
        -e "s|href=\"../index.html%3Fp=221.html\"|href=\"${prefix}category/农业/index.html\"|g" \
        -e "s|href=\"index.html%3Fp=65.html\"|href=\"${prefix}aboutus/index.html\"|g" \
        -e "s|href=\"../index.html%3Fp=65.html\"|href=\"${prefix}aboutus/index.html\"|g" \
        -e "s|href=\"index.html%3Fp=44.html\"|href=\"${prefix}contactus/index.html\"|g" \
        -e "s|href=\"../index.html%3Fp=44.html\"|href=\"${prefix}contactus/index.html\"|g" \
        -e "s|action=\"author/yushaw/index.html\"|action=\"${prefix}index.html\"|g" \
        -e "s|action=\"../author/yushaw/index.html\"|action=\"${prefix}index.html\"|g" \
        "$file"
done

echo "链接修复完成!"
