#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test script for Baidu Crawler
"""

import json
from baidu_crawler import BaiduCrawler


def test_homepage():
    """Test fetching Baidu homepage"""
    print("\n" + "="*60)
    print("Test 1: Fetching Baidu Homepage")
    print("="*60)
    
    crawler = BaiduCrawler()
    result = crawler.get_homepage()
    
    print(json.dumps(result, ensure_ascii=False, indent=2))
    
    if result.get('success'):
        print("✓ Homepage test PASSED")
    else:
        print("✗ Homepage test FAILED")
    
    return result.get('success', False)


def test_search():
    """Test searching with keyword"""
    print("\n" + "="*60)
    print("Test 2: Searching for 'Python'")
    print("="*60)
    
    crawler = BaiduCrawler()
    result = crawler.search("Python")
    
    print(json.dumps(result, ensure_ascii=False, indent=2))
    
    if result.get('success') and result.get('results'):
        print(f"\n✓ Search test PASSED - Found {len(result['results'])} results")
        
        print("\nFirst 3 results:")
        for item in result['results'][:3]:
            print(f"\n  [{item['index']}] {item['title']}")
            print(f"      Link: {item['link']}")
            print(f"      Desc: {item['description'][:80]}...")
    else:
        print("✗ Search test FAILED")
    
    return result.get('success', False)


def test_search_chinese():
    """Test searching with Chinese keyword"""
    print("\n" + "="*60)
    print("Test 3: Searching for '机器学习'")
    print("="*60)
    
    crawler = BaiduCrawler()
    result = crawler.search("机器学习")
    
    if result.get('success') and result.get('results'):
        print(f"✓ Chinese search test PASSED - Found {len(result['results'])} results")
        
        print("\nFirst 3 results:")
        for item in result['results'][:3]:
            print(f"\n  [{item['index']}] {item['title']}")
            print(f"      Link: {item['link']}")
            print(f"      Desc: {item['description'][:80]}...")
    else:
        print("✗ Chinese search test FAILED")
        print(json.dumps(result, ensure_ascii=False, indent=2))
    
    return result.get('success', False)


def test_empty_keyword():
    """Test error handling with empty keyword"""
    print("\n" + "="*60)
    print("Test 4: Error Handling - Empty Keyword")
    print("="*60)
    
    crawler = BaiduCrawler()
    result = crawler.search("")
    
    print(json.dumps(result, ensure_ascii=False, indent=2))
    
    if not result.get('success') and result.get('error'):
        print("✓ Error handling test PASSED")
    else:
        print("✗ Error handling test FAILED")
    
    return not result.get('success', True)


def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("Baidu Crawler Test Suite")
    print("="*60)
    
    tests = [
        ("Homepage Test", test_homepage),
        ("Search Test", test_search),
        ("Chinese Search Test", test_search_chinese),
        ("Error Handling Test", test_empty_keyword)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            success = test_func()
            results.append((test_name, success))
        except Exception as e:
            print(f"\n✗ {test_name} FAILED with exception: {str(e)}")
            results.append((test_name, False))
    
    print("\n" + "="*60)
    print("Test Summary")
    print("="*60)
    
    passed = sum(1 for _, success in results if success)
    total = len(results)
    
    for test_name, success in results:
        status = "✓ PASSED" if success else "✗ FAILED"
        print(f"{test_name}: {status}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed!")
    else:
        print(f"\n⚠️  {total - passed} test(s) failed")


if __name__ == '__main__':
    main()
