# 快速开始指南

## 5分钟快速设置

### 第1步：获取API Key（2分钟）

1. 访问 https://dev.qweather.com/
2. 点击"注册"创建免费账户
3. 登录后进入"控制台"
4. 创建新项目，选择"Web API"
5. 复制API Key

### 第2步：开启QQ邮箱SMTP（2分钟）

1. 登录QQ邮箱：https://mail.qq.com/
2. 进入"设置" → "账户"
3. 找到"POP3/SMTP服务"
4. 点击"开启"，按照提示操作
5. 生成授权码并保存

### 第3步：创建GitHub仓库（1分钟）

1. 访问 https://github.com/
2. 点击"New repository"
3. 仓库名：`weather-bot`
4. 选择"Public"
5. 点击"Create repository"

### 第4步：上传代码

```bash
# 克隆仓库
git clone https://github.com/你的用户名/weather-bot.git
cd weather-bot

# 复制文件
cp /path/to/weather_query.py .
cp -r /path/to/.github .

# 提交并推送
git add .
git commit -m "Initial commit"
git push origin main
```

### 第5步：配置Secrets

1. 进入仓库页面
2. 点击"Settings" → "Secrets and variables" → "Actions"
3. 点击"New repository secret"
4. 添加以下Secrets：

   | Name | Value |
   |------|-------|
   | `QWEATHER_API_KEY` | 你的API Key |
   | `EMAIL_USERNAME` | 你的QQ邮箱 |
   | `EMAIL_PASSWORD` | 邮箱授权码 |
   | `EMAIL_TO` | 接收邮箱 |

### 第6步：测试运行

1. 进入仓库 → Actions
2. 选择"Daily Weather Report"
3. 点击"Run workflow"
4. 等待运行完成
5. 检查邮箱是否收到天气邮件

## 完成！

现在每天早上6点，你都会收到南宁天气预报邮件。

## 常见问题

**Q: 如何修改发送时间？**  
A: 修改`.github/workflows/weather.yml`中的cron表达式。

**Q: 如何修改查询城市？**  
A: 修改`weather_query.py`中的坐标。

**Q: 如何查看执行日志？**  
A: 进入仓库 → Actions → 选择运行记录。

**Q: 如何停止定时任务？**  
A: 进入仓库 → Actions → 选择工作流 → Disable workflow。

## 需要帮助？

查看详细文档：
- `FINAL_README.md` - 完整说明
- `QQ_MESSAGE.md` - QQ消息方案
- `test_api.py` - API测试脚本
