#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Baidu Web Crawler
A simple web crawler for Baidu search engine.
"""

import requests
from bs4 import BeautifulSoup
import json
import logging
import time
import sys
from urllib.parse import quote, urljoin

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class BaiduCrawler:
    """Baidu search results crawler"""
    
    def __init__(self):
        self.base_url = "https://www.baidu.com"
        self.search_url = "https://www.baidu.com/s"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        }
        self.session = requests.Session()
        self.session.headers.update(self.headers)
        
    def get_homepage(self):
        """
        Get Baidu homepage
        
        Returns:
            dict: Response data including status code and content
        """
        try:
            logger.info(f"Fetching Baidu homepage: {self.base_url}")
            response = self.session.get(self.base_url, timeout=10)
            response.raise_for_status()
            
            logger.info(f"Successfully fetched homepage. Status code: {response.status_code}")
            return {
                'success': True,
                'status_code': response.status_code,
                'url': response.url,
                'title': self._extract_title(response.text)
            }
        except requests.RequestException as e:
            logger.error(f"Error fetching homepage: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def search(self, keyword, page=1, results_per_page=10):
        """
        Search Baidu with given keyword
        
        Args:
            keyword (str): Search keyword
            page (int): Page number (default: 1)
            results_per_page (int): Number of results per page (default: 10)
            
        Returns:
            dict: Search results containing title, link, description, etc.
        """
        if not keyword:
            logger.error("Keyword cannot be empty")
            return {
                'success': False,
                'error': 'Keyword cannot be empty'
            }
        
        try:
            pn = (page - 1) * results_per_page
            params = {
                'wd': keyword,
                'pn': pn,
                'rn': results_per_page
            }
            
            logger.info(f"Searching Baidu for: '{keyword}' (page {page})")
            response = self.session.get(self.search_url, params=params, timeout=10)
            response.raise_for_status()
            
            logger.info(f"Search request successful. Status code: {response.status_code}")
            
            results = self._parse_search_results(response.text)
            
            return {
                'success': True,
                'keyword': keyword,
                'page': page,
                'total_results': len(results),
                'results': results
            }
            
        except requests.RequestException as e:
            logger.error(f"Error during search: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
        except Exception as e:
            logger.error(f"Unexpected error: {str(e)}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def _extract_title(self, html_content):
        """
        Extract page title from HTML content
        
        Args:
            html_content (str): HTML content
            
        Returns:
            str: Page title
        """
        try:
            soup = BeautifulSoup(html_content, 'html.parser')
            title = soup.find('title')
            return title.get_text() if title else 'No title found'
        except Exception as e:
            logger.error(f"Error extracting title: {str(e)}")
            return 'Error extracting title'
    
    def _parse_search_results(self, html_content):
        """
        Parse Baidu search results from HTML content
        
        Args:
            html_content (str): HTML content
            
        Returns:
            list: List of search results
        """
        results = []
        
        try:
            soup = BeautifulSoup(html_content, 'html.parser')
            
            result_divs = soup.find_all('div', class_='result')
            if not result_divs:
                result_divs = soup.find_all('div', attrs={'class': lambda x: x and 'result' in x})
            
            logger.info(f"Found {len(result_divs)} search results")
            
            for idx, div in enumerate(result_divs, 1):
                result = self._extract_result_info(div, idx)
                if result:
                    results.append(result)
            
        except Exception as e:
            logger.error(f"Error parsing search results: {str(e)}")
        
        return results
    
    def _extract_result_info(self, result_div, index):
        """
        Extract information from a single search result
        
        Args:
            result_div: BeautifulSoup element containing result
            index (int): Result index
            
        Returns:
            dict: Result information
        """
        try:
            result = {'index': index}
            
            title_tag = result_div.find('h3')
            if title_tag:
                link_tag = title_tag.find('a')
                if link_tag:
                    result['title'] = link_tag.get_text(strip=True)
                    result['link'] = link_tag.get('href', '')
                else:
                    result['title'] = title_tag.get_text(strip=True)
                    result['link'] = ''
            else:
                result['title'] = 'No title'
                result['link'] = ''
            
            abstract_div = result_div.find('div', class_='c-abstract')
            if not abstract_div:
                abstract_div = result_div.find('div', attrs={'class': lambda x: x and 'abstract' in str(x).lower()})
            
            if abstract_div:
                result['description'] = abstract_div.get_text(strip=True)
            else:
                span_abstract = result_div.find('span', class_='content-right_8Zs40')
                if span_abstract:
                    result['description'] = span_abstract.get_text(strip=True)
                else:
                    result['description'] = 'No description available'
            
            source_div = result_div.find('span', class_='c-color-gray')
            if source_div:
                result['source'] = source_div.get_text(strip=True)
            else:
                result['source'] = ''
            
            return result
            
        except Exception as e:
            logger.error(f"Error extracting result info: {str(e)}")
            return None


def main():
    """Main function to demonstrate crawler usage"""
    
    if len(sys.argv) < 2:
        print("Usage: python baidu_crawler.py <search_keyword> [page_number]")
        print("Example: python baidu_crawler.py 'Python编程' 1")
        print("\nOr run without arguments to test homepage fetching:")
        
        crawler = BaiduCrawler()
        homepage_result = crawler.get_homepage()
        print("\n" + "="*50)
        print("Baidu Homepage Test")
        print("="*50)
        print(json.dumps(homepage_result, ensure_ascii=False, indent=2))
        return
    
    keyword = sys.argv[1]
    page = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    
    crawler = BaiduCrawler()
    
    print(f"\n{'='*50}")
    print(f"Searching Baidu for: '{keyword}' (Page {page})")
    print("="*50)
    
    results = crawler.search(keyword, page=page)
    
    print("\n" + json.dumps(results, ensure_ascii=False, indent=2))
    
    if results.get('success') and results.get('results'):
        print(f"\n{'='*50}")
        print(f"Summary: Found {results['total_results']} results")
        print("="*50)
        
        for result in results['results']:
            print(f"\n[{result['index']}] {result['title']}")
            print(f"    Link: {result['link']}")
            print(f"    Description: {result['description'][:100]}...")
            if result.get('source'):
                print(f"    Source: {result['source']}")


if __name__ == '__main__':
    main()
