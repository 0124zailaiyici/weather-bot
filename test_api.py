#!/usr/bin/env python3
"""
天气查询测试脚本
用于测试和风天气API是否正常工作
"""

import requests
import json
import os

# 和风天气API配置
QWEATHER_API_KEY = os.getenv('QWEATHER_API_KEY', 'your_api_key_here')
QWEATHER_API_HOST = 'devapi.qweather.com'

# 南宁市邕宁区龙庭路坐标
NANNING_LAT = 22.8170
NANNING_LON = 108.3665

def test_geoapi():
    """测试GeoAPI，获取南宁坐标"""
    print("测试GeoAPI...")
    url = f'https://{QWEATHER_API_HOST}/v2/city/lookup'
    params = {
        'location': '南宁',
        'key': QWEATHER_API_KEY,
        'lang': 'zh'
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if data.get('code') == '200':
            location = data['location'][0]
            print(f"城市: {location['name']}")
            print(f"坐标: {location['lon']}, {location['lat']}")
            print(f"区域: {location['adm1']} {location['adm2']}")
            return location
        else:
            print(f"API错误: {data.get('code')}")
            return None
    except Exception as e:
        print(f"请求失败: {e}")
        return None

def test_weather_api():
    """测试天气API"""
    print("\n测试天气API...")
    url = f'https://{QWEATHER_API_HOST}/v7/weather/3d'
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
            daily = data['daily']
            today = daily[0]
            print(f"日期: {today['fxDate']}")
            print(f"温度: {today['tempMin']}°C ~ {today['tempMax']}°C")
            print(f"天气: {today['textDay']} → {today['textNight']}")
            print(f"风向: {today['windDirDay']} {today['windScaleDay']}级")
            print(f"湿度: {today['humidity']}%")
            return True
        else:
            print(f"API错误: {data.get('code')}")
            return False
    except Exception as e:
        print(f"请求失败: {e}")
        return False

def test_now_api():
    """测试实时天气API"""
    print("\n测试实时天气API...")
    url = f'https://{QWEATHER_API_HOST}/v7/weather/now'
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
            now = data['now']
            print(f"当前温度: {now['temp']}°C")
            print(f"体感温度: {now['feelsLike']}°C")
            print(f"天气: {now['text']}")
            print(f"风向: {now['windDir']} {now['windScale']}级")
            print(f"湿度: {now['humidity']}%")
            print(f"更新时间: {now['obsTime']}")
            return True
        else:
            print(f"API错误: {data.get('code')}")
            return False
    except Exception as e:
        print(f"请求失败: {e}")
        return False

def main():
    """主函数"""
    print("=== 和风天气API测试 ===\n")
    
    # 检查API Key
    if QWEATHER_API_KEY == 'your_api_key_here':
        print("⚠️  请设置QWEATHER_API_KEY环境变量")
        print("   或修改脚本中的API Key")
        print("\n获取API Key:")
        print("1. 访问 https://dev.qweather.com/")
        print("2. 注册免费账户")
        print("3. 创建项目，获取API Key")
        return
    
    # 测试GeoAPI
    location = test_geoapi()
    
    # 测试天气API
    weather_ok = test_weather_api()
    
    # 测试实时天气API
    now_ok = test_now_api()
    
    print("\n=== 测试结果 ===")
    if location and weather_ok and now_ok:
        print("✅ 所有API测试通过！")
        print("\n你可以继续配置GitHub Actions了。")
    else:
        print("❌ 部分API测试失败")
        print("请检查API Key是否正确，或网络连接是否正常。")

if __name__ == '__main__':
    main()
