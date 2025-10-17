# 百度网页爬虫 (Baidu Web Crawler)

一个简单但功能完整的百度搜索爬虫，支持搜索结果抓取和信息提取。

## 功能特性

- ✅ 支持百度首页访问
- ✅ 支持搜索关键词查询
- ✅ 提取搜索结果的标题、链接、描述等信息
- ✅ 自定义User-Agent等请求头，避免反爬虫拦截
- ✅ 完善的错误处理和异常捕获
- ✅ 支持分页查询
- ✅ 结构化JSON输出
- ✅ 详细的日志记录

## 安装依赖

首先确保你已经安装了Python 3.7或更高版本，然后安装所需的依赖包：

```bash
pip install -r requirements.txt
```

依赖包包括：
- `requests`: 用于发送HTTP请求
- `beautifulsoup4`: 用于解析HTML内容
- `lxml`: BeautifulSoup的解析器

## 使用方法

### 1. 作为命令行工具使用

#### 测试首页访问

```bash
python baidu_crawler.py
```

#### 搜索关键词

```bash
python baidu_crawler.py "Python编程"
```

#### 搜索指定页码

```bash
python baidu_crawler.py "机器学习" 2
```

### 2. 作为Python模块使用

```python
from baidu_crawler import BaiduCrawler

# 创建爬虫实例
crawler = BaiduCrawler()

# 访问百度首页
homepage_result = crawler.get_homepage()
print(homepage_result)

# 搜索关键词
search_result = crawler.search("人工智能", page=1)

# 打印结果
import json
print(json.dumps(search_result, ensure_ascii=False, indent=2))

# 遍历搜索结果
if search_result['success']:
    for result in search_result['results']:
        print(f"标题: {result['title']}")
        print(f"链接: {result['link']}")
        print(f"描述: {result['description']}")
        print("-" * 50)
```

## 输出格式

### 搜索结果JSON格式

```json
{
  "success": true,
  "keyword": "Python编程",
  "page": 1,
  "total_results": 10,
  "results": [
    {
      "index": 1,
      "title": "标题内容",
      "link": "https://example.com",
      "description": "描述内容",
      "source": "来源信息"
    }
  ]
}
```

## 主要功能说明

### BaiduCrawler 类

#### `get_homepage()`
获取百度首页内容。

**返回值:**
- `success`: 是否成功
- `status_code`: HTTP状态码
- `url`: 实际访问的URL
- `title`: 页面标题

#### `search(keyword, page=1, results_per_page=10)`
搜索百度并返回结果。

**参数:**
- `keyword` (str): 搜索关键词
- `page` (int): 页码，默认为1
- `results_per_page` (int): 每页结果数，默认为10

**返回值:**
- `success`: 是否成功
- `keyword`: 搜索关键词
- `page`: 当前页码
- `total_results`: 返回的结果总数
- `results`: 结果列表

## 技术特点

### 1. 请求头设置
使用真实浏览器的User-Agent，包含完整的请求头信息，提高成功率。

### 2. 错误处理
- 网络请求异常处理
- HTML解析异常处理
- 参数验证

### 3. 日志记录
使用Python标准logging模块，记录：
- INFO: 正常操作流程
- ERROR: 错误和异常信息

### 4. 遵守爬虫规范
- 使用合理的请求频率
- 设置适当的超时时间
- 建议在使用前查看百度的robots.txt

## 注意事项

1. **合法使用**: 请遵守百度的使用条款和robots.txt规则
2. **请求频率**: 避免过于频繁的请求，建议在循环中添加适当延迟
3. **反爬虫**: 百度有反爬虫机制，如遇到验证码或封禁，请降低请求频率
4. **数据使用**: 爬取的数据仅供学习和研究使用，不得用于商业目的

## robots.txt 说明

百度的robots.txt位于: https://www.baidu.com/robots.txt

请在使用前查看并遵守相关规则。

## 错误处理示例

```python
from baidu_crawler import BaiduCrawler
import time

crawler = BaiduCrawler()

keywords = ["Python", "机器学习", "深度学习"]

for keyword in keywords:
    result = crawler.search(keyword)
    
    if result['success']:
        print(f"成功获取 '{keyword}' 的搜索结果")
        print(f"共找到 {result['total_results']} 条结果")
    else:
        print(f"搜索 '{keyword}' 失败: {result.get('error')}")
    
    # 添加延迟，避免请求过快
    time.sleep(2)
```

## 扩展建议

如需扩展功能，可以考虑：

1. 添加代理池支持
2. 实现验证码识别
3. 支持更多搜索参数（如时间范围、文件类型等）
4. 数据持久化（保存到数据库或文件）
5. 并发请求支持
6. 导出为CSV或Excel格式

## 常见问题

### Q: 为什么有时候无法获取结果？
A: 可能原因包括：
- 网络连接问题
- 百度反爬虫机制触发
- HTML结构变化

解决方法：
- 检查网络连接
- 降低请求频率
- 更新解析逻辑

### Q: 如何避免被封禁？
A: 建议：
- 使用代理IP
- 设置合理的请求间隔（2-5秒）
- 不要在短时间内发送大量请求
- 使用真实的浏览器请求头

## 许可证

本项目遵循 MIT 许可证。

## 免责声明

本工具仅供学习和研究使用。使用者应当遵守相关法律法规和网站的使用条款，不得将本工具用于任何非法用途。作者不对使用本工具产生的任何后果负责。
