# 🌤️ 南宁天气预报定时发送系统

## 系统概述

这是一个完全免费的天气预报定时发送系统，每天早上自动查询南宁天气并通过邮件发送给你。

## 系统架构

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│  GitHub Actions │    │  和风天气API    │    │  QQ邮箱SMTP     │
│  (定时触发)     │ →  │  (天气查询)     │ →  │  (邮件发送)     │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 功能特性

✅ **完全免费**：所有服务均免费使用  
✅ **自动运行**：每天早上6点自动执行  
✅ **稳定可靠**：GitHub服务器24/7运行  
✅ **易于维护**：代码版本控制，便于修改  
✅ **多渠道接收**：支持邮件、QQ、Telegram等  

## 快速开始

### 第一步：注册和风天气API（5分钟）

1. 访问 https://dev.qweather.com/
2. 点击"注册"创建免费账户
3. 登录后进入"控制台"
4. 创建新项目，选择"Web API"
5. 获取API Key（免费版每天1000次调用）

### 第二步：开启QQ邮箱SMTP服务（3分钟）

1. 登录QQ邮箱：https://mail.qq.com/
2. 进入"设置" → "账户"
3. 找到"POP3/SMTP服务"
4. 点击"开启"，按照提示操作
5. 生成授权码（保存好，不要泄露）

### 第三步：创建GitHub仓库（5分钟）

1. 登录GitHub：https://github.com/
2. 点击"New repository"
3. 仓库名：`weather-bot`
4. 选择"Public"（免费用户）
5. 点击"Create repository"

### 第四步：上传代码（3分钟）

1. 克隆仓库到本地：
   ```bash
   git clone https://github.com/你的用户名/weather-bot.git
   cd weather-bot
   ```

2. 复制以下文件到仓库：
   - `weather_query.py`（天气查询脚本）
   - `.github/workflows/weather.yml`（GitHub Actions配置）

3. 提交并推送：
   ```bash
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

### 第五步：配置GitHub Secrets（2分钟）

1. 进入仓库页面
2. 点击"Settings" → "Secrets and variables" → "Actions"
3. 点击"New repository secret"
4. 添加以下Secrets：

   | Name | Value |
   |------|-------|
   | `QWEATHER_API_KEY` | 你的和风天气API Key |
   | `EMAIL_USERNAME` | 你的QQ邮箱地址 |
   | `EMAIL_PASSWORD` | QQ邮箱授权码 |
   | `EMAIL_TO` | 接收天气的邮箱地址 |

### 第六步：测试运行（2分钟）

1. 进入仓库页面
2. 点击"Actions"标签
3. 选择"Daily Weather Report"
4. 点击"Run workflow"
5. 等待运行完成，检查是否收到天气邮件

## 文件说明

```
weather-bot/
├── .github/
│   └── workflows/
│       └── weather.yml      # GitHub Actions配置
├── weather_query.py         # 天气查询脚本
├── README.md               # 项目说明
├── QQ_MESSAGE.md           # QQ消息发送方案
└── weather_output.txt      # 天气输出文件（自动生成）
```

## 配置说明

### 时间配置

GitHub Actions使用UTC时间，需要转换为北京时间：

| 北京时间 | UTC时间 | cron表达式 |
|---------|---------|-----------|
| 06:00   | 22:00   | `0 22 * * *` |
| 07:00   | 23:00   | `0 23 * * *` |
| 08:00   | 00:00   | `0 0 * * *` |
| 09:00   | 01:00   | `0 1 * * *` |

### 天气API配置

和风天气API免费版限制：
- 每天1000次调用
- 每分钟60次请求
- 支持全球城市查询

### 邮件配置

QQ邮箱SMTP配置：
- 服务器：`smtp.qq.com`
- 端口：587
- 加密：TLS
- 认证：邮箱地址 + 授权码

## 常见问题

### Q1: 为什么选择GitHub Actions？

A1: GitHub Actions提供：
- 每月2000分钟免费执行时间
- 稳定可靠的服务器
- 无需维护服务器
- 完整的日志和监控

### Q2: 如何修改天气查询城市？

A2: 修改`weather_query.py`中的坐标：
```python
# 南宁市邕宁区龙庭路坐标
NANNING_LAT = 22.8170
NANNING_LON = 108.3665
```

### Q3: 如何修改发送时间？

A3: 修改`.github/workflows/weather.yml`中的cron表达式：
```yaml
on:
  schedule:
    - cron: '0 22 * * *'  # UTC 22:00 = 北京时间 06:00
```

### Q4: 如何查看执行日志？

A4: 进入仓库 → Actions → 选择运行记录 → 查看详细日志

### Q5: 如何停止定时任务？

A5: 进入仓库 → Actions → 选择工作流 → 点击"Disable workflow"

## 扩展功能

### 添加更多城市

修改`weather_query.py`，添加多个城市查询：
```python
CITIES = {
    '南宁': (22.8170, 108.3665),
    '北京': (39.9042, 116.4074),
    '上海': (31.2304, 121.4737),
}
```

### 添加天气预警

查询和风天气预警API，添加极端天气提醒。

### 添加生活指数

查询和风天气指数API，添加穿衣、洗车等生活建议。

## 技术支持

### 和风天气API文档
- 官网：https://dev.qweather.com/
- 文档：https://dev.qweather.com/docs/api/

### GitHub Actions文档
- 官网：https://docs.github.com/en/actions

### QQ邮箱SMTP文档
- 帮助中心：https://service.mail.qq.com/

## 许可证

MIT License - 完全免费使用

## 更新日志

### v1.0.0 (2026-05-18)
- 初始版本
- 支持南宁天气查询
- 支持邮件发送
- 支持GitHub Actions定时任务

---

**提示**：这个系统完全免费，无需电脑运行，每天早上自动发送天气预报到你的邮箱。你可以通过手机邮箱App随时查看天气信息。
