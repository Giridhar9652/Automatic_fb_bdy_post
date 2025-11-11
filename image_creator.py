"""
Image Creator Module
Creates Instagram post images with news content
"""
from PIL import Image, ImageDraw, ImageFont
import textwrap
import logging
from typing import Dict, List
import os
import config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ImageCreator:
    """Creates Instagram post images"""
    
    def __init__(self):
        self.image_size = config.POST_SETTINGS['image_size']
        self.output_dir = config.IMAGES_DIR
        
        # Color scheme (professional finance theme)
        self.colors = {
            'background': '#0A1929',  # Dark blue
            'accent': '#00D9FF',      # Bright cyan
            'text_primary': '#FFFFFF',
            'text_secondary': '#B0BEC5',
            'card_bg': '#1A2332'
        }
    
    def create_post_image(self, news_item: Dict, title: str, key_points: List[str], index: int) -> str:
        """
        Create Instagram post image
        
        Args:
            news_item: News item dictionary
            title: Post title
            key_points: List of key points
            index: Post number (1, 2, or 3)
            
        Returns:
            Path to saved image
        """
        try:
            # Create image
            img = Image.new('RGB', self.image_size, self.colors['background'])
            draw = ImageDraw.Draw(img)
            
            # Load fonts (using default if custom not available)
            try:
                font_title = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", 50)
                font_body = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans.ttf", 35)
                font_small = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans.ttf", 28)
                font_source = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", 30)
            except:
                logger.warning("Custom fonts not found, using default")
                font_title = ImageFont.load_default()
                font_body = ImageFont.load_default()
                font_small = ImageFont.load_default()
                font_source = ImageFont.load_default()
            
            # Margins and spacing
            margin = 60
            y_position = margin
            
            # Draw header with accent bar
            draw.rectangle([(0, 0), (self.image_size[0], 15)], fill=self.colors['accent'])
            
            # Draw "Finance News India" branding
            y_position += 30
            draw.text((margin, y_position), "💰 FINANCE NEWS INDIA", 
                     fill=self.colors['accent'], font=font_source)
            y_position += 60
            
            # Draw title (wrapped)
            title_wrapped = textwrap.fill(title, width=30)
            draw.text((margin, y_position), title_wrapped, 
                     fill=self.colors['text_primary'], font=font_title)
            
            # Calculate title height
            title_lines = title_wrapped.count('\n') + 1
            y_position += (title_lines * 60) + 40
            
            # Draw separator line
            draw.line([(margin, y_position), (self.image_size[0] - margin, y_position)], 
                     fill=self.colors['accent'], width=3)
            y_position += 40
            
            # Draw key points
            for i, point in enumerate(key_points[:3], 1):
                # Wrap text
                wrapped_point = textwrap.fill(f"• {point}", width=35)
                draw.text((margin, y_position), wrapped_point, 
                         fill=self.colors['text_secondary'], font=font_body)
                
                point_lines = wrapped_point.count('\n') + 1
                y_position += (point_lines * 45) + 25
            
            # Draw source at bottom
            y_position = self.image_size[1] - 120
            draw.rectangle([(0, y_position), (self.image_size[0], y_position + 100)], 
                          fill=self.colors['card_bg'])
            
            source_text = f"Source: {news_item['source']}"
            draw.text((margin, y_position + 35), source_text, 
                     fill=self.colors['accent'], font=font_source)
            
            # Draw bottom accent bar
            draw.rectangle([(0, self.image_size[1] - 15), (self.image_size[0], self.image_size[1])], 
                          fill=self.colors['accent'])
            
            # Save image
            filename = f"post_{index}_{news_item['source_key']}.png"
            filepath = os.path.join(self.output_dir, filename)
            img.save(filepath, 'PNG', quality=95)
            
            logger.info(f"Created image: {filename}")
            return filepath
        
        except Exception as e:
            logger.error(f"Error creating image: {str(e)}")
            # Create a simple fallback image
            return self._create_fallback_image(news_item, title, index)
    
    def _create_fallback_image(self, news_item: Dict, title: str, index: int) -> str:
        """Create a simple fallback image if main creation fails"""
        img = Image.new('RGB', self.image_size, '#1A237E')
        draw = ImageDraw.Draw(img)
        
        # Use default font
        font = ImageFont.load_default()
        
        # Draw simple text
        text = f"Finance News #{index}\n\n{title[:100]}\n\nSource: {news_item['source']}"
        draw.text((50, 400), text, fill='white', font=font)
        
        # Save
        filename = f"post_{index}_fallback.png"
        filepath = os.path.join(self.output_dir, filename)
        img.save(filepath, 'PNG')
        
        return filepath
    
    def create_all_images(self, news_items: List[Dict], titles: List[str], 
                         key_points_list: List[List[str]]) -> List[str]:
        """
        Create images for all news items
        
        Returns:
            List of image file paths
        """
        image_paths = []
        
        for i, (news, title, points) in enumerate(zip(news_items, titles, key_points_list), 1):
            image_path = self.create_post_image(news, title, points, i)
            image_paths.append(image_path)
        
        logger.info(f"Created {len(image_paths)} images")
        return image_paths


if __name__ == "__main__":
    # Test the image creator
    test_news = {
        'headline': 'RBI keeps repo rate unchanged at 6.5%',
        'summary': 'The Reserve Bank of India maintained its key lending rate.',
        'source': 'The Economic Times',
        'source_key': 'economic_times',
        'link': 'https://example.com'
    }
    
    test_title = "RBI Maintains Repo Rate at 6.5%"
    test_points = [
        "Fifth consecutive policy meeting with unchanged rate",
        "Focus on bringing inflation to 4% target",
        "Supporting economic growth remains priority"
    ]
    
    creator = ImageCreator()
    image_path = creator.create_post_image(test_news, test_title, test_points, 1)
    
    print(f"\n✅ Test image created: {image_path}")
