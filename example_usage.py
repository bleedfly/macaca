#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Example usage of Baidu Crawler
演示百度爬虫的各种使用方法
"""

import json
import time
from baidu_crawler import BaiduCrawler


def example_1_basic_search():
    """Example 1: Basic search"""
    print("\n" + "="*60)
    print("Example 1: Basic Search (基础搜索)")
    print("="*60)
    
    crawler = BaiduCrawler()
    result = crawler.search("Python编程")
    
    if result['success']:
        print(f"Found {result['total_results']} results for '{result['keyword']}'")
        
        for item in result['results']:
            print(f"\n[{item['index']}] {item['title']}")
            print(f"    {item['link']}")


def example_2_multiple_keywords():
    """Example 2: Search multiple keywords"""
    print("\n" + "="*60)
    print("Example 2: Multiple Keywords Search (多关键词搜索)")
    print("="*60)
    
    crawler = BaiduCrawler()
    keywords = ["人工智能", "机器学习", "深度学习"]
    
    for keyword in keywords:
        print(f"\nSearching for: {keyword}")
        result = crawler.search(keyword)
        
        if result['success']:
            print(f"  ✓ Found {result['total_results']} results")
            if result['results']:
                print(f"  Top result: {result['results'][0]['title']}")
        else:
            print(f"  ✗ Failed: {result.get('error')}")
        
        time.sleep(2)


def example_3_paginated_search():
    """Example 3: Paginated search"""
    print("\n" + "="*60)
    print("Example 3: Paginated Search (分页搜索)")
    print("="*60)
    
    crawler = BaiduCrawler()
    keyword = "区块链"
    
    for page in range(1, 3):
        print(f"\n--- Page {page} ---")
        result = crawler.search(keyword, page=page)
        
        if result['success']:
            print(f"Found {result['total_results']} results on page {page}")
            
            for item in result['results'][:3]:
                print(f"  • {item['title']}")
        
        time.sleep(2)


def example_4_save_to_json():
    """Example 4: Save results to JSON file"""
    print("\n" + "="*60)
    print("Example 4: Save to JSON File (保存为JSON文件)")
    print("="*60)
    
    crawler = BaiduCrawler()
    result = crawler.search("云计算")
    
    if result['success']:
        filename = "baidu_search_results.json"
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        
        print(f"✓ Results saved to {filename}")
        print(f"  Total results: {result['total_results']}")
    else:
        print(f"✗ Search failed: {result.get('error')}")


def example_5_filter_results():
    """Example 5: Filter and process results"""
    print("\n" + "="*60)
    print("Example 5: Filter Results (筛选结果)")
    print("="*60)
    
    crawler = BaiduCrawler()
    result = crawler.search("大数据")
    
    if result['success']:
        print(f"Total results: {result['total_results']}")
        
        results_with_description = [
            r for r in result['results'] 
            if r['description'] and len(r['description']) > 50
        ]
        
        print(f"Results with detailed description: {len(results_with_description)}")
        
        for item in results_with_description[:3]:
            print(f"\n• {item['title']}")
            print(f"  {item['description'][:100]}...")


def example_6_error_handling():
    """Example 6: Error handling"""
    print("\n" + "="*60)
    print("Example 6: Error Handling (错误处理)")
    print("="*60)
    
    crawler = BaiduCrawler()
    
    print("\nTest 1: Empty keyword")
    result1 = crawler.search("")
    print(f"  Result: {result1}")
    
    print("\nTest 2: Valid search")
    result2 = crawler.search("测试")
    if result2['success']:
        print(f"  ✓ Success: Found {result2['total_results']} results")
    else:
        print(f"  ✗ Failed: {result2.get('error')}")


def example_7_detailed_output():
    """Example 7: Detailed output of single result"""
    print("\n" + "="*60)
    print("Example 7: Detailed Output (详细输出)")
    print("="*60)
    
    crawler = BaiduCrawler()
    result = crawler.search("物联网技术")
    
    if result['success'] and result['results']:
        first_result = result['results'][0]
        
        print("\nDetailed information of first result:")
        print(json.dumps(first_result, ensure_ascii=False, indent=2))


def main():
    """Run all examples"""
    print("="*60)
    print("Baidu Crawler Usage Examples")
    print("百度爬虫使用示例")
    print("="*60)
    
    examples = [
        example_1_basic_search,
        example_2_multiple_keywords,
        example_3_paginated_search,
        example_4_save_to_json,
        example_5_filter_results,
        example_6_error_handling,
        example_7_detailed_output
    ]
    
    for i, example in enumerate(examples, 1):
        try:
            example()
            if i < len(examples):
                print("\n" + "-"*60)
                print("Waiting 3 seconds before next example...")
                print("-"*60)
                time.sleep(3)
        except Exception as e:
            print(f"\n✗ Example {i} failed with error: {str(e)}")
    
    print("\n" + "="*60)
    print("All examples completed!")
    print("="*60)


if __name__ == '__main__':
    main()
