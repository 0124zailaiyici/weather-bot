#!/bin/bash

# 南宁天气预报定时发送系统安装脚本

set -e

echo "🌤️ 南宁天气预报定时发送系统安装脚本"
echo "========================================"

# 检查Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3未安装，请先安装Python3"
    exit 1
fi

echo "✅ Python3已安装: $(python3 --version)"

# 检查pip
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3未安装，请先安装pip3"
    exit 1
fi

echo "✅ pip3已安装"

# 安装依赖
echo "📦 安装依赖..."
pip3 install requests

# 检查git
if ! command -v git &> /dev/null; then
    echo "❌ Git未安装，请先安装Git"
    exit 1
fi

echo "✅ Git已安装: $(git --version)"

# 创建目录
echo "📁 创建项目目录..."
mkdir -p weather-bot
cd weather-bot

# 检查是否已初始化
if [ ! -d ".git" ]; then
    echo "🔧 初始化Git仓库..."
    git init
fi

# 创建必要目录
mkdir -p .github/workflows

echo ""
echo "✅ 安装完成！"
echo ""
echo "📋 下一步操作："
echo ""
echo "1. 注册和风天气API（免费）"
echo "   访问: https://dev.qweather.com/"
echo "   获取API Key"
echo ""
echo "2. 开启QQ邮箱SMTP服务"
echo "   访问: https://mail.qq.com/"
echo "   设置 → 账户 → POP3/SMTP服务 → 开启"
echo "   生成授权码"
echo ""
echo "3. 创建GitHub仓库"
echo "   访问: https://github.com/"
echo "   创建新仓库: weather-bot"
echo ""
echo "4. 配置GitHub Secrets"
echo "   在仓库设置中添加以下Secrets:"
echo "   - QWEATHER_API_KEY: 和风天气API Key"
echo "   - EMAIL_USERNAME: QQ邮箱地址"
echo "   - EMAIL_PASSWORD: QQ邮箱授权码"
echo "   - EMAIL_TO: 接收天气的邮箱地址"
echo ""
echo "5. 测试运行"
echo "   进入仓库 → Actions → Run workflow"
echo ""
echo "📖 详细说明请查看: FINAL_README.md"
echo ""
echo "🌤️ 祝你每天都有好心情！"
