"""
Main Orchestrator for Finance News Instagram Bot
Coordinates the entire workflow from news fetching to Instagram posting
"""
import logging
import sys
from datetime import datetime
from typing import List, Dict
import json
import os

from news_fetcher import NewsFetcher
from content_generator import ContentGenerator
from image_creator import ImageCreator
from approval_handler import ApprovalHandler
from instagram_poster import InstagramPoster
import config

# Setup logging
log_file = os.path.join(config.LOGS_DIR, f'bot_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log')
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


class FinanceNewsBot:
    """Main bot orchestrator"""
    
    def __init__(self):
        self.news_fetcher = NewsFetcher()
        self.content_generator = ContentGenerator()
        self.image_creator = ImageCreator()
        self.approval_handler = ApprovalHandler()
        self.instagram_poster = InstagramPoster()
        
        self.posts_data = []
        self.image_paths = []
    
    def run(self, auto_approve: bool = False):
        """
        Run the complete workflow
        
        Args:
            auto_approve: If True, skip approval and post immediately (use with caution!)
        """
        logger.info("="*80)
        logger.info(f"🚀 FINANCE NEWS INSTAGRAM BOT STARTED")
        logger.info(f"📅 Date: {datetime.now().strftime('%B %d, %Y %H:%M:%S')}")
        logger.info("="*80)
        
        try:
            # Step 1: Fetch news
            logger.info("\n📰 STEP 1: Fetching top finance news...")
            news_items = self.fetch_news()
            
            if not news_items:
                logger.error("❌ No news items fetched. Exiting.")
                return False
            
            # Step 2: Generate content
            logger.info("\n✍️ STEP 2: Generating Instagram captions...")
            self.generate_content(news_items)
            
            # Step 3: Create images
            logger.info("\n🎨 STEP 3: Creating Instagram post images...")
            self.create_images()
            
            # Step 4: Save posts data
            self.save_posts_data()
            
            # Step 5: Send for approval
            if not auto_approve:
                logger.info("\n📧 STEP 4: Sending approval request...")
                approval_sent = self.approval_handler.send_approval_request(
                    self.posts_data, 
                    self.image_paths
                )
                
                if not approval_sent:
                    logger.error("❌ Failed to send approval request")
                    return False
                
                logger.info("\n⏳ STEP 5: Waiting for approval...")
                approved = self.approval_handler.wait_for_approval()
                
                if not approved:
                    logger.warning("❌ Posts not approved or timeout reached. Exiting.")
                    return False
            else:
                logger.warning("⚠️ AUTO-APPROVE MODE: Skipping approval step")
            
            # Step 6: Post to Instagram
            logger.info("\n📱 STEP 6: Posting to Instagram...")
            results = self.instagram_poster.post_all(self.posts_data, self.image_paths)
            
            # Step 7: Summary
            self.print_summary(results)
            
            logger.info("\n✅ BOT EXECUTION COMPLETED SUCCESSFULLY")
            return True
        
        except Exception as e:
            logger.error(f"\n❌ ERROR: {str(e)}", exc_info=True)
            return False
        
        finally:
            # Cleanup
            self.instagram_poster.logout()
    
    def fetch_news(self) -> List[Dict]:
        """Fetch top 3 news items"""
        news_items = self.news_fetcher.get_top_news(count=3)
        
        logger.info(f"✅ Fetched {len(news_items)} news items")
        for i, news in enumerate(news_items, 1):
            logger.info(f"  {i}. {news['headline'][:60]}... ({news['source']})")
        
        return news_items
    
    def generate_content(self, news_items: List[Dict]):
        """Generate captions and prepare post data"""
        for i, news in enumerate(news_items, 1):
            logger.info(f"\n  Generating content for post {i}...")
            
            # Generate caption
            caption = self.content_generator.generate_caption(news)
            
            # Generate title for image
            title = self.content_generator.generate_post_title(news)
            
            # Generate key points for image
            key_points = self.content_generator.generate_key_points(news)
            
            # Store post data
            post_data = {
                'index': i,
                'news': news,
                'caption': caption,
                'title': title,
                'key_points': key_points
            }
            
            self.posts_data.append(post_data)
            logger.info(f"  ✅ Content generated for post {i}")
        
        logger.info(f"\n✅ Generated content for {len(self.posts_data)} posts")
    
    def create_images(self):
        """Create images for all posts"""
        for post in self.posts_data:
            logger.info(f"\n  Creating image for post {post['index']}...")
            
            image_path = self.image_creator.create_post_image(
                post['news'],
                post['title'],
                post['key_points'],
                post['index']
            )
            
            self.image_paths.append(image_path)
            logger.info(f"  ✅ Image created: {image_path}")
        
        logger.info(f"\n✅ Created {len(self.image_paths)} images")
    
    def save_posts_data(self):
        """Save posts data to JSON file for reference"""
        output_file = os.path.join(
            config.OUTPUT_DIR, 
            f'posts_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
        )
        
        data = {
            'timestamp': datetime.now().isoformat(),
            'posts': [
                {
                    'index': post['index'],
                    'headline': post['news']['headline'],
                    'source': post['news']['source'],
                    'link': post['news']['link'],
                    'caption': post['caption'],
                    'image_path': self.image_paths[i]
                }
                for i, post in enumerate(self.posts_data)
            ]
        }
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        logger.info(f"\n💾 Posts data saved: {output_file}")
    
    def print_summary(self, results: Dict):
        """Print execution summary"""
        logger.info("\n" + "="*80)
        logger.info("📊 EXECUTION SUMMARY")
        logger.info("="*80)
        logger.info(f"Date: {datetime.now().strftime('%B %d, %Y %H:%M:%S')}")
        logger.info(f"Total Posts: {results['total']}")
        logger.info(f"Successful: {results['successful']} ✅")
        logger.info(f"Failed: {results['failed']} ❌")
        logger.info("\nPost Details:")
        
        for post in results['posts']:
            status = "✅" if post['success'] else "❌"
            logger.info(f"  {status} Post {post['index']}: {post['headline'][:50]}...")
        
        logger.info("="*80)
    
    def preview_posts(self):
        """Preview posts without posting (for testing)"""
        logger.info("="*80)
        logger.info("👀 PREVIEW MODE - Posts will NOT be published")
        logger.info("="*80)
        
        # Fetch and generate content
        news_items = self.fetch_news()
        if not news_items:
            return
        
        self.generate_content(news_items)
        self.create_images()
        
        # Display preview
        logger.info("\n" + "="*80)
        logger.info("GENERATED POSTS PREVIEW")
        logger.info("="*80)
        
        for i, post in enumerate(self.posts_data, 1):
            logger.info(f"\n🪙 POST {i}")
            logger.info("-"*80)
            logger.info(f"Headline: {post['news']['headline']}")
            logger.info(f"Source: {post['news']['source']}")
            logger.info(f"Image: {self.image_paths[i-1]}")
            logger.info(f"\nCaption:\n{post['caption']}")
            logger.info("-"*80)
        
        logger.info("\n✅ Preview complete. Check the output/images directory for images.")


def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Finance News Instagram Bot')
    parser.add_argument('--preview', action='store_true', 
                       help='Preview posts without publishing')
    parser.add_argument('--auto-approve', action='store_true',
                       help='Skip approval and post immediately (use with caution!)')
    
    args = parser.parse_args()
    
    bot = FinanceNewsBot()
    
    if args.preview:
        bot.preview_posts()
    else:
        bot.run(auto_approve=args.auto_approve)


if __name__ == "__main__":
    main()
