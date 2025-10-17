#!/bin/bash
# Setup and test script for Baidu Crawler
# 百度爬虫安装和测试脚本

set -e

echo "========================================"
echo "Baidu Web Crawler Setup"
echo "百度网页爬虫安装"
echo "========================================"
echo

# Check Python version
echo "Checking Python version..."
python3 --version

if [ $? -ne 0 ]; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

echo "✓ Python 3 is installed"
echo

# Install dependencies
echo "Installing dependencies..."
echo "安装依赖包..."
pip3 install -r requirements.txt --user

if [ $? -ne 0 ]; then
    echo "Error: Failed to install dependencies"
    exit 1
fi

echo "✓ Dependencies installed successfully"
echo

# Run syntax check
echo "Checking Python syntax..."
python3 -m py_compile baidu_crawler.py test_crawler.py example_usage.py check_robots.py

if [ $? -ne 0 ]; then
    echo "Error: Syntax check failed"
    exit 1
fi

echo "✓ All Python files are syntactically correct"
echo

# Display usage
echo "========================================"
echo "Installation Complete!"
echo "安装完成！"
echo "========================================"
echo
echo "Usage examples:"
echo "使用示例："
echo
echo "1. Test homepage access:"
echo "   python3 baidu_crawler.py"
echo
echo "2. Search with keyword:"
echo "   python3 baidu_crawler.py 'Python编程'"
echo
echo "3. Run test suite:"
echo "   python3 test_crawler.py"
echo
echo "4. Run usage examples:"
echo "   python3 example_usage.py"
echo
echo "5. Check robots.txt:"
echo "   python3 check_robots.py"
echo
echo "For detailed documentation, see:"
echo "详细文档请查看："
echo "  - CRAWLER_README.md (完整文档)"
echo "  - README_CRAWLER_CN.md (快速开始)"
echo "  - IMPLEMENTATION_SUMMARY.md (实现总结)"
echo
echo "========================================"
