#!/bin/bash
# 南宁天气查询脚本（使用 wttr.in，完全免费，无需API Key）

# 查询南宁天气（中文）
WEATHER=$(curl -s "wttr.in/Nanning?lang=zh&format=%l:+%c+%t+%h+%w+%S+%s" 2>/dev/null)

# 获取详细信息
DETAIL=$(curl -s "wttr.in/Nanning?lang=zh&format=j1" 2>/dev/null | python3 -c "
import json, sys
try:
    data = json.load(sys.stdin)
    current = data['current_condition'][0]
    weather = data['weather'][0]
    
    # 天气描述中文翻译
    desc = current['weatherDesc'][0]['value']
    desc_map = {
        'Light Rain Shower': '小阵雨',
        'Moderate or heavy rain shower': '中到大阵雨',
        'Patchy rain possible': '局部可能有雨',
        'Sunny': '晴天',
        'Partly cloudy': '多云',
        'Cloudy': '阴天',
        'Overcast': '阴天',
        'Mist': '薄雾',
        'Fog': '雾',
        'Light rain': '小雨',
        'Moderate rain': '中雨',
        'Heavy rain': '大雨',
        'Thundery outbreaks possible': '可能有雷阵雨',
    }
    desc_cn = desc_map.get(desc, desc)
    
    print(f\"🌡️ 当前温度: {current['temp_C']}°C (体感 {current['FeelsLikeC']}°C)\")
    print(f\"☁️ 天气状况: {desc_cn}\")
    print(f\"💧 湿度: {current['humidity']}%\")
    print(f\"💨 风速: {current['windspeedKmph']} km/h\")
    print(f\"📊 今日温度: {weather['mintempC']}°C ~ {weather['maxtempC']}°C\")
    print(f\"🌅 日出: {weather['astronomy'][0]['sunrise']}\")
    print(f\"🌇 日落: {weather['astronomy'][0]['sunset']}\")
except Exception as e:
    print(f'解析失败: {e}')
" 2>/dev/null)

# 输出结果
echo "🌤️ 南宁天气预报"
echo "📍 位置: 南宁市邕宁区"
echo "⏰ 更新: $(date '+%Y-%m-%d %H:%M:%S')"
echo ""
echo "$DETAIL"
echo ""
echo "祝你今天好心情！😊"
