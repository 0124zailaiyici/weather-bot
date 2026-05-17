# QQ消息发送方案

## 方案1：使用QQ邮箱（推荐）

### 步骤1：开启QQ邮箱SMTP服务

1. 登录QQ邮箱：https://mail.qq.com/
2. 进入“设置” → “账户”
3. 开启“POP3/SMTP服务”
4. 生成授权码（不是QQ密码）

### 步骤2：配置邮件发送

在GitHub Actions中配置：

```yaml
- name: Send email
  uses: dawidd6/action-send-mail@v3
  with:
    server_address: smtp.qq.com
    server_port: 587
    username: your-qq-email@qq.com
    password: your-authorization-code
    subject: "🌤️ 南宁天气预报"
    body: file://weather_output.txt
    to: your-qq-email@qq.com
    from: "Weather Bot"
```

### 步骤3：接收邮件

1. 在QQ邮箱中设置邮件提醒
2. 开启手机QQ邮箱通知
3. 每天早上自动接收天气邮件

## 方案2：使用QQ机器人API（需要QQ机器人）

### 步骤1：获取QQ机器人

1. 申请QQ机器人：https://bot.q.qq.com/
2. 获取机器人QQ号和Token
3. 配置机器人权限

### 步骤2：实现QQ消息发送

```python
import requests

def send_qq_message(user_id, message):
    """通过QQ机器人发送消息"""
    # 这里需要使用QQ机器人API
    # 具体实现取决于你使用的QQ机器人框架
    pass
```

### 步骤3：配置定时发送

在GitHub Actions中调用QQ消息发送函数。

## 方案3：使用Telegram Bot（替代QQ）

### 步骤1：创建Telegram Bot

1. 在Telegram中搜索 @BotFather
2. 发送 /newbot 创建机器人
3. 获取Bot Token

### 步骤2：获取Chat ID

1. 向Bot发送消息
2. 访问 https://api.telegram.org/bot<YourBOTToken>/getUpdates
3. 获取Chat ID

### 步骤3：配置消息发送

```python
import requests

def send_telegram_message(chat_id, message):
    """通过Telegram Bot发送消息"""
    token = "YOUR_BOT_TOKEN"
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    data = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "Markdown"
    }
    response = requests.post(url, data=data)
    return response.json()
```

## 推荐方案

**方案1（QQ邮箱）** 是最佳选择，因为：

1. **完全免费**：QQ邮箱SMTP服务免费
2. **无需额外账户**：使用现有QQ账户
3. **稳定可靠**：腾讯服务器24/7运行
4. **易于配置**：只需开启SMTP服务

## 实现步骤

### 1. 开启QQ邮箱SMTP服务

1. 登录QQ邮箱
2. 进入“设置” → “账户”
3. 开启“POP3/SMTP服务”
4. 生成授权码

### 2. 配置GitHub Secrets

在GitHub仓库设置中添加：

1. `EMAIL_USERNAME`：你的QQ邮箱地址
2. `EMAIL_PASSWORD`：QQ邮箱授权码
3. `EMAIL_TO`：接收天气的邮箱地址（可以是自己）

### 3. 测试邮件发送

1. 手动触发GitHub Actions
2. 检查是否收到天气邮件
3. 确认定时任务正常

## 注意事项

1. **授权码**：使用QQ邮箱授权码，不是QQ密码
2. **发送限制**：QQ邮箱每天发送限制50封，足够个人使用
3. **邮件格式**：建议使用纯文本格式，避免被识别为垃圾邮件
4. **时间设置**：GitHub Actions使用UTC时间，需要转换为北京时间

## 总结

使用QQ邮箱接收天气预报是最简单、最免费的方案。每天早上自动发送天气邮件到你的QQ邮箱，你可以通过手机QQ邮箱App随时查看。
