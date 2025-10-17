# 百度网页爬虫 - 快速开始

这是为 Macaca 项目添加的一个百度网页爬虫功能示例。

## 📋 项目文件

- `baidu_crawler.py` - 主爬虫程序
- `requirements.txt` - Python依赖包
- `test_crawler.py` - 测试脚本
- `example_usage.py` - 使用示例
- `CRAWLER_README.md` - 详细文档

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行示例

#### 访问百度首页
```bash
python3 baidu_crawler.py
```

#### 搜索关键词
```bash
python3 baidu_crawler.py "Python编程"
```

#### 运行测试
```bash
python3 test_crawler.py
```

#### 查看完整示例
```bash
python3 example_usage.py
```

## 💡 Python代码示例

```python
from baidu_crawler import BaiduCrawler

# 创建爬虫实例
crawler = BaiduCrawler()

# 搜索
result = crawler.search("人工智能")

# 打印结果
if result['success']:
    for item in result['results']:
        print(f"{item['title']}: {item['link']}")
```

## 📖 更多信息

详细文档请查看 [CRAWLER_README.md](CRAWLER_README.md)

## ⚠️ 注意事项

1. 本工具仅供学习和研究使用
2. 请遵守百度的使用条款和robots.txt规则
3. 建议控制请求频率，避免被封禁
4. 不得用于商业目的或非法用途

## 📝 功能特性

✅ 支持关键词搜索  
✅ 支持分页查询  
✅ 提取标题、链接、描述  
✅ JSON格式输出  
✅ 完善的错误处理  
✅ 详细的日志记录  
✅ 反爬虫对策（User-Agent等）  

## 🛠️ 技术栈

- Python 3.7+
- requests - HTTP请求
- BeautifulSoup4 - HTML解析
- lxml - 解析器

---

返回 [主README](README.md) | [中文README](README.zh.md)
