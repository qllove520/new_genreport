# Genreport3.1 - Firefox版本

## 概述
这是一个基于Selenium和Firefox浏览器的自动化测试报告生成工具，用于从禅道系统导出数据并生成验收测试报告。

## 版本信息
- **当前版本**: v3.1 (Firefox版本)
- **浏览器**: Firefox + geckodriver
- **Python版本**: 3.7+

## 主要功能
- 禅道数据导出（需求、Bug、测试单）
- 验收测试报告自动填写
- 数据图表生成
- BUG查询和操作
- 用户信息管理

## 快速开始

### 1. 安装Firefox浏览器
访问 [Firefox官网](https://www.mozilla.org/firefox/) 下载并安装最新版本。

### 2. 下载geckodriver
访问 [geckodriver releases](https://github.com/mozilla/geckodriver/releases) 下载适合您系统的版本。

### 3. 配置geckodriver
将`geckodriver.exe`放置在项目根目录，或编辑`config/settings.py`指定完整路径。

### 4. 安装Python依赖
```bash
pip install selenium PyQt5 openpyxl pandas
```

### 5. 测试配置
```bash
python test_firefox.py
```

### 6. 运行程序
```bash
python main.py
```

## 详细文档
- [Firefox版本安装和使用说明](README_Firefox.md)
- [故障排除指南](README_Firefox.md#故障排除)

## 系统要求
- Windows 10/11
- Firefox浏览器（最新版本）
- geckodriver
- Python 3.7+

## 更新日志
- v3.1: 迁移到Firefox浏览器，优化配置选项
- v3.0: 原始Edge版本

## 技术支持
如遇问题，请参考`README_Firefox.md`文件中的故障排除部分。
