#!/usr/bin/env python3
"""
天气预报查询脚本
使用和风天气API查询南宁天气
"""

import requests
import json
import os
from datetime import datetime

# 和风天气API配置
# 需要在 https://dev.qweather.com/ 注册免费账户获取API Key
QWEATHER_API_KEY = os.getenv('QWEATHER_API_KEY', 'your_api_key_here')
QWEATHER_API_HOST = 'devapi.qweather.com'  # 免费版使用devapi
QWEATHER_API_HOST_V7 = 'devapi.qweather.com'

# 南宁市邕宁区龙庭路的坐标（需要先通过GeoAPI查询）
# 这里使用南宁市中心坐标作为示例
NANNING_LAT = 22.8170
NANNING_LON = 108.3665

def get_weather_forecast():
    """获取天气预报"""
    url = f'https://{QWEATHER_API_HOST_V7}/v7/weather/3d'
    params = {
        'location': f'{NANNING_LON},{NANNING_LAT}',
        'key': QWEATHER_API_KEY,
        'lang': 'zh'
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if data.get('code') == '200':
            return data
        else:
            print(f"API错误: {data.get('code')}")
            return None
    except Exception as e:
        print(f"请求失败: {e}")
        return None

def format_weather_message(weather_data):
    """格式化天气信息"""
    if not weather_data or 'daily' not in weather_data:
        return "无法获取天气数据"
    
    daily = weather_data['daily']
    today = daily[0] if len(daily) > 0 else None
    
    if not today:
        return "无天气数据"
    
    # 提取今日天气信息
    date = today.get('fxDate', '未知')
    temp_max = today.get('tempMax', '未知')
    temp_min = today.get('tempMin', '未知')
    text_day = today.get('textDay', '未知')
    text_night = today.get('textNight', '未知')
    wind_dir = today.get('windDirDay', '未知')
    wind_scale = today.get('windScaleDay', '未知')
    humidity = today.get('humidity', '未知')
    
    message = f"""🌤️ 南宁天气预报 ({date})

🌡️ 温度: {temp_min}°C ~ {temp_max}°C
☀️ 白天: {text_day}
🌙 夜间: {text_night}
💨 风向: {wind_dir} {wind_scale}级
💧 湿度: {humidity}%

📍 位置: 南宁市邕宁区龙庭路
⏰ 更新时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"""
    
    return message

def main():
    """主函数"""
    print("正在查询南宁天气...")
    weather_data = get_weather_forecast()
    
    if weather_data:
        message = format_weather_message(weather_data)
        print(message)
        
        # 将天气信息写入文件，供GitHub Actions使用
        with open('weather_output.txt', 'w', encoding='utf-8') as f:
            f.write(message)
        
        print("\n天气信息已保存到 weather_output.txt")
    else:
        print("查询天气失败")

if __name__ == '__main__':
    main()
