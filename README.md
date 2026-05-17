# 免费天气预报定时发送方案

## 问题分析

你希望每天早上6-9点收到南宁天气预报，但早上不会开电脑。

**关键问题**：Hermes Agent（你的QQ机器人）需要在电脑上运行才能工作。如果你早上不开电脑，Hermes Agent无法发送消息。

## 解决方案

### 方案1：GitHub Actions + 和风天气API + 邮件发送（推荐）

**完全免费**，无需电脑运行。

#### 步骤1：注册和风天气API（免费）

1. 访问 https://dev.qweather.com/
2. 注册免费账户
3. 创建项目，获取API Key
4. 免费额度：每天1000次调用

#### 步骤2：创建GitHub仓库

1. 登录GitHub
2. 创建新仓库：`weather-bot`
3. 上传天气查询脚本

#### 步骤3：配置GitHub Actions

创建 `.github/workflows/weather.yml` 文件：

```yaml
name: Daily Weather Report

on:
  schedule:
    # 每天早上6点（UTC时间，北京时间14点）
    - cron: '0 22 * * *'
  workflow_dispatch:  # 允许手动触发

jobs:
  weather:
    runs-on: ubuntu-latest
    
    steps:
    - name: Checkout repository
      uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.9'
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install requests
    
    - name: Query weather
      env:
        QWEATHER_API_KEY: ${{ secrets.QWEATHER_API_KEY }}
      run: |
        python weather_query.py
    
    - name: Send email
      uses: dawidd6/action-send-mail@v3
      with:
        server_address: smtp.gmail.com
        server_port: 587
        username: ${{ secrets.EMAIL_USERNAME }}
        password: ${{ secrets.EMAIL_PASSWORD }}
        subject: "🌤️ 南宁天气预报"
        body: file://weather_output.txt
        to: ${{ secrets.EMAIL_TO }}
        from: "Weather Bot"
```

#### 步骤4：配置GitHub Secrets

在仓库设置中添加以下Secrets：

1. `QWEATHER_API_KEY`：和风天气API Key
2. `EMAIL_USERNAME`：你的邮箱地址
3. `EMAIL_PASSWORD`：邮箱应用密码
4. `EMAIL_TO`：接收天气的邮箱地址

#### 步骤5：测试运行

1. 手动触发GitHub Actions
2. 检查是否收到天气邮件
3. 确认定时任务正常

### 方案2：cron-job.org + 和风天气API + 邮件发送

**完全免费**，无需GitHub账户。

#### 步骤1：注册cron-job.org

1. 访问 https://cron-job.org/
2. 注册免费账户

#### 步骤2：创建定时任务

1. 创建新任务
2. 设置时间：每天早上6点
3. 设置URL：你的天气查询脚本URL

#### 步骤3：部署天气查询脚本

1. 使用免费托管服务（如Vercel、Netlify）
2. 部署天气查询API
3. 配置邮件发送功能

### 方案3：使用Telegram Bot（替代QQ）

如果你有Telegram账户，可以使用Telegram Bot：

1. 创建Telegram Bot
2. 使用GitHub Actions定时发送天气
3. 通过Telegram接收天气预报

## 推荐方案

**方案1（GitHub Actions）** 是最佳选择，因为：

1. **完全免费**：GitHub Actions每月2000分钟免费
2. **稳定可靠**：GitHub服务器24/7运行
3. **易于维护**：代码版本控制，便于修改
4. **扩展性强**：可以轻松添加更多功能

## 下一步行动

1. **注册和风天气API**：获取免费API Key
2. **创建GitHub仓库**：上传天气查询脚本
3. **配置GitHub Actions**：设置定时任务
4. **配置邮件发送**：设置邮箱和收件人
5. **测试运行**：确保一切正常

## 注意事项

1. **API限制**：和风天气免费版每天1000次调用，足够使用
2. **邮件限制**：Gmail每天发送限制500封，足够个人使用
3. **时区设置**：GitHub Actions使用UTC时间，需要转换为北京时间
4. **安全性**：API Key和邮箱密码存储在GitHub Secrets中，安全可靠

## 技术支持

如果遇到问题，可以：

1. 查看GitHub Actions日志
2. 检查API调用是否正常
3. 验证邮件配置是否正确
4. 参考和风天气API文档

## 总结

这个方案完全免费，无需电脑运行，每天早上自动发送南宁天气预报到你的邮箱。你可以通过手机邮箱App随时查看天气信息。
