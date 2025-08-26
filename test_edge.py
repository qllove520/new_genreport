#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Edge 浏览器测试脚本
用于验证 Edge WebDriver 配置是否正确
"""

import os
import sys
import time

# 添加项目根目录到 Python 路径
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

try:
    from selenium import webdriver
    from selenium.webdriver.edge.service import Service as EdgeService
    from selenium.webdriver.edge.options import Options as EdgeOptions
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from config.settings import EDGEDRIVER_PATH, ZEN_TAO_BASE_URL
    print("✓ 成功导入所有必要的模块")
except ImportError as e:
    print(f"✗ 导入模块失败: {e}")
    sys.exit(1)

def test_edge_driver():
    """测试 Edge WebDriver 配置"""
    print("\n=== Edge WebDriver 测试 ===")
    
    # 检查 EDGEDRIVER_PATH 配置
    print(f"EDGEDRIVER_PATH: {EDGEDRIVER_PATH}")
    if EDGEDRIVER_PATH and os.path.exists(EDGEDRIVER_PATH):
        print(f"✓ msedgedriver.exe 文件存在: {EDGEDRIVER_PATH}")
    elif EDGEDRIVER_PATH:
        print(f"✗ msedgedriver.exe 文件不存在: {EDGEDRIVER_PATH}")
    else:
        print("ℹ 未指定 msedgedriver.exe 路径，将尝试从系统 PATH 查找")
    
    # 配置 Edge 选项
    edge_options = EdgeOptions()
    edge_options.add_argument("--headless")  # 无头模式
    edge_options.add_argument("--window-size=1920,1080")
    edge_options.add_argument("--disable-web-security")
    edge_options.add_argument("--disable-dev-shm-usage")
    edge_options.add_argument("--no-sandbox")
    edge_options.add_argument("--disable-gpu")
    
    # 设置下载目录
    download_dir = os.path.join(os.getcwd(), "test_downloads")
    if not os.path.exists(download_dir):
        os.makedirs(download_dir)
    
    prefs = {
        "download.default_directory": download_dir,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "safebrowsing.enabled": False,
        "profile.default_content_setting_values.automatic_downloads": 1
    }
    edge_options.add_experimental_option("prefs", prefs)
    
    # 设置用户代理
    edge_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0")
    
    driver = None
    try:
        print("\n正在启动 Edge 浏览器...")
        
        # 尝试启动 Edge 浏览器
        if EDGEDRIVER_PATH and os.path.exists(EDGEDRIVER_PATH):
            service = EdgeService(executable_path=EDGEDRIVER_PATH)
            driver = webdriver.Edge(service=service, options=edge_options)
        else:
            driver = webdriver.Edge(options=edge_options)
        
        print("✓ Edge 浏览器启动成功")
        
        # 设置超时
        driver.set_page_load_timeout(30)
        driver.set_script_timeout(30)
        
        # 测试访问网页
        print("正在访问测试页面...")
        driver.get("https://www.baidu.com")
        
        # 等待页面加载
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "kw"))
        )
        
        print("✓ 页面加载成功")
        
        # 获取页面标题
        title = driver.title
        print(f"页面标题: {title}")
        
        # 测试 JavaScript 执行
        result = driver.execute_script("return document.title;")
        print(f"JavaScript 执行结果: {result}")
        
        print("✓ 所有测试通过！Edge WebDriver 配置正确")
        
    except Exception as e:
        print(f"✗ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        
    finally:
        if driver:
            print("正在关闭浏览器...")
            driver.quit()
            print("✓ 浏览器已关闭")

def main():
    """主函数"""
    print("Edge 浏览器配置测试")
    print("=" * 50)
    
    # 测试 Edge WebDriver
    test_edge_driver()
    
    print("\n测试完成！")

if __name__ == "__main__":
    main()
