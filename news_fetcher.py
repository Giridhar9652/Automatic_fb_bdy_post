"""
News Fetcher Module
Fetches top finance news from Indian sources
"""
import requests
import feedparser
from bs4 import BeautifulSoup
from datetime import datetime
import logging
from typing import List, Dict
import config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class NewsFetcher:
    """Fetches finance news from Indian sources"""
    
    def __init__(self):
        self.sources = config.NEWS_SOURCES
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def fetch_from_rss(self, source_key: str) -> List[Dict]:
        """Fetch news from RSS feed"""
        try:
            source = self.sources[source_key]
            feed = feedparser.parse(source['rss'])
            
            news_items = []
            for entry in feed.entries[:5]:  # Get top 5 items
                news_item = {
                    'headline': entry.title,
                    'summary': entry.get('summary', entry.get('description', ''))[:300],
                    'link': entry.link,
                    'source': source['name'],
                    'published': entry.get('published', datetime.now().strftime('%Y-%m-%d')),
                    'source_key': source_key
                }
                # Clean HTML tags from summary
                news_item['summary'] = BeautifulSoup(news_item['summary'], 'html.parser').get_text()
                news_items.append(news_item)
            
            logger.info(f"Fetched {len(news_items)} items from {source['name']}")
            return news_items
        
        except Exception as e:
            logger.error(f"Error fetching from {source_key}: {str(e)}")
            return []
    
    def fetch_economic_times(self) -> List[Dict]:
        """Fetch from Economic Times"""
        return self.fetch_from_rss('economic_times')
    
    def fetch_moneycontrol(self) -> List[Dict]:
        """Fetch from Moneycontrol"""
        return self.fetch_from_rss('moneycontrol')
    
    def fetch_livemint(self) -> List[Dict]:
        """Fetch from LiveMint"""
        return self.fetch_from_rss('livemint')
    
    def fetch_business_standard(self) -> List[Dict]:
        """Fetch from Business Standard"""
        return self.fetch_from_rss('business_standard')
    
    def get_top_news(self, count: int = 3) -> List[Dict]:
        """
        Get top N finance news from all sources
        
        Args:
            count: Number of top news items to return
            
        Returns:
            List of news items
        """
        all_news = []
        
        # Fetch from all sources
        all_news.extend(self.fetch_economic_times())
        all_news.extend(self.fetch_moneycontrol())
        all_news.extend(self.fetch_livemint())
        all_news.extend(self.fetch_business_standard())
        
        # Remove duplicates based on headline similarity
        unique_news = self._remove_duplicates(all_news)
        
        # Sort by relevance (for now, just take the first N)
        top_news = unique_news[:count]
        
        logger.info(f"Selected top {len(top_news)} news items")
        return top_news
    
    def _remove_duplicates(self, news_list: List[Dict]) -> List[Dict]:
        """Remove duplicate news items based on headline similarity"""
        unique_news = []
        seen_headlines = set()
        
        for news in news_list:
            # Create a normalized version of headline for comparison
            normalized = news['headline'].lower().strip()[:50]
            
            if normalized not in seen_headlines:
                seen_headlines.add(normalized)
                unique_news.append(news)
        
        return unique_news
    
    def validate_news_item(self, news_item: Dict) -> bool:
        """Validate that news item has all required fields"""
        required_fields = ['headline', 'summary', 'link', 'source']
        return all(field in news_item and news_item[field] for field in required_fields)


if __name__ == "__main__":
    # Test the news fetcher
    fetcher = NewsFetcher()
    top_news = fetcher.get_top_news(3)
    
    print(f"\n{'='*80}")
    print(f"TOP 3 FINANCE NEWS - {datetime.now().strftime('%B %d, %Y')}")
    print(f"{'='*80}\n")
    
    for i, news in enumerate(top_news, 1):
        print(f"📰 News {i}: {news['headline']}")
        print(f"📚 Source: {news['source']}")
        print(f"📝 Summary: {news['summary'][:150]}...")
        print(f"🔗 Link: {news['link']}")
        print(f"{'-'*80}\n")
