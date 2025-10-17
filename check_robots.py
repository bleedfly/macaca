#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Baidu robots.txt checker
Check Baidu's robots.txt to understand crawling rules
"""

import requests


def check_baidu_robots():
    """
    Fetch and display Baidu's robots.txt
    """
    robots_url = "https://www.baidu.com/robots.txt"
    
    print("="*60)
    print("Baidu robots.txt Checker")
    print("="*60)
    print(f"\nFetching: {robots_url}\n")
    
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(robots_url, headers=headers, timeout=10)
        response.raise_for_status()
        
        print("Status Code:", response.status_code)
        print("\n" + "="*60)
        print("robots.txt Content:")
        print("="*60)
        print(response.text)
        
        print("\n" + "="*60)
        print("Important Notes:")
        print("="*60)
        print("1. Review the rules above before crawling")
        print("2. Respect the Disallow directives")
        print("3. Follow the Crawl-delay if specified")
        print("4. Use responsible crawling practices")
        
    except requests.RequestException as e:
        print(f"Error fetching robots.txt: {str(e)}")
        print("\nPlease visit https://www.baidu.com/robots.txt manually")


if __name__ == '__main__':
    check_baidu_robots()
