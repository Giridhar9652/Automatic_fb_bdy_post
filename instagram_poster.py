"""
Instagram Poster Module
Posts content to Instagram after approval
"""
from instagrapi import Client
from instagrapi.exceptions import LoginRequired
import logging
from typing import List, Dict
import time
import config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class InstagramPoster:
    """Posts content to Instagram"""
    
    def __init__(self):
        self.username = config.INSTAGRAM_USERNAME
        self.password = config.INSTAGRAM_PASSWORD
        self.client = None
    
    def login(self) -> bool:
        """
        Login to Instagram
        
        Returns:
            True if login successful
        """
        try:
            self.client = Client()
            self.client.delay_range = [1, 3]  # Delay between requests
            
            logger.info(f"Logging in to Instagram as {self.username}...")
            self.client.login(self.username, self.password)
            
            logger.info("✅ Instagram login successful")
            return True
        
        except LoginRequired:
            logger.error("Instagram login failed - credentials may be incorrect")
            return False
        except Exception as e:
            logger.error(f"Error logging in to Instagram: {str(e)}")
            return False
    
    def post_photo(self, image_path: str, caption: str) -> bool:
        """
        Post a photo to Instagram
        
        Args:
            image_path: Path to image file
            caption: Post caption
            
        Returns:
            True if post successful
        """
        try:
            if not self.client:
                logger.error("Not logged in to Instagram")
                return False
            
            logger.info(f"Posting to Instagram: {image_path[:50]}...")
            
            # Upload photo
            media = self.client.photo_upload(
                path=image_path,
                caption=caption
            )
            
            logger.info(f"✅ Posted successfully! Media ID: {media.pk}")
            return True
        
        except Exception as e:
            logger.error(f"Error posting to Instagram: {str(e)}")
            return False
    
    def post_all(self, posts_data: List[Dict], image_paths: List[str]) -> Dict:
        """
        Post all approved posts to Instagram
        
        Args:
            posts_data: List of post data
            image_paths: List of image paths
            
        Returns:
            Dictionary with results
        """
        results = {
            'total': len(posts_data),
            'successful': 0,
            'failed': 0,
            'posts': []
        }
        
        # Login first
        if not self.login():
            logger.error("Failed to login to Instagram")
            return results
        
        # Post each item
        for i, (post, image_path) in enumerate(zip(posts_data, image_paths), 1):
            logger.info(f"\n{'='*60}")
            logger.info(f"Posting {i}/{len(posts_data)}: {post['news']['headline'][:50]}...")
            logger.info(f"{'='*60}")
            
            success = self.post_photo(image_path, post['caption'])
            
            post_result = {
                'index': i,
                'headline': post['news']['headline'],
                'success': success,
                'image_path': image_path
            }
            
            results['posts'].append(post_result)
            
            if success:
                results['successful'] += 1
                logger.info(f"✅ Post {i} successful")
            else:
                results['failed'] += 1
                logger.error(f"❌ Post {i} failed")
            
            # Wait between posts to avoid rate limiting
            if i < len(posts_data):
                wait_time = 30  # 30 seconds between posts
                logger.info(f"Waiting {wait_time}s before next post...")
                time.sleep(wait_time)
        
        # Summary
        logger.info(f"\n{'='*60}")
        logger.info(f"POSTING COMPLETE")
        logger.info(f"{'='*60}")
        logger.info(f"Total: {results['total']}")
        logger.info(f"Successful: {results['successful']}")
        logger.info(f"Failed: {results['failed']}")
        
        return results
    
    def logout(self):
        """Logout from Instagram"""
        try:
            if self.client:
                self.client.logout()
                logger.info("Logged out from Instagram")
        except Exception as e:
            logger.error(f"Error logging out: {str(e)}")


if __name__ == "__main__":
    # Test Instagram poster (dry run)
    print("Instagram Poster Module")
    print("="*60)
    print("This module handles posting to Instagram after approval.")
    print("Configure your Instagram credentials in .env file.")
    print("="*60)
