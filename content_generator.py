"""
Content Generator Module
Generates Instagram captions using OpenAI API
"""
import openai
import logging
from typing import Dict
import config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ContentGenerator:
    """Generates Instagram post captions using AI"""
    
    def __init__(self):
        openai.api_key = config.OPENAI_API_KEY
        self.max_length = config.POST_SETTINGS['target_caption_length']
        self.hashtags = config.POST_SETTINGS['hashtags']
    
    def generate_caption(self, news_item: Dict) -> str:
        """
        Generate Instagram caption for a news item
        
        Args:
            news_item: Dictionary containing headline, summary, source, link
            
        Returns:
            Formatted Instagram caption
        """
        try:
            prompt = self._create_prompt(news_item)
            
            # Use OpenAI API to generate caption
            response = openai.chat.completions.create(
                model="gpt-4",  # or "gpt-3.5-turbo" for faster/cheaper option
                messages=[
                    {"role": "system", "content": "You are a professional finance content creator for Instagram, specializing in Indian finance and business news. Create engaging, informative, and concise posts."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=400,
                temperature=0.7
            )
            
            caption = response.choices[0].message.content.strip()
            
            # Format the final caption
            formatted_caption = self._format_caption(caption, news_item)
            
            logger.info(f"Generated caption for: {news_item['headline'][:50]}...")
            return formatted_caption
        
        except Exception as e:
            logger.error(f"Error generating caption: {str(e)}")
            # Fallback to manual caption
            return self._create_fallback_caption(news_item)
    
    def _create_prompt(self, news_item: Dict) -> str:
        """Create prompt for OpenAI"""
        prompt = f"""
Create an engaging Instagram post caption for the following Indian finance news:

Headline: {news_item['headline']}
Summary: {news_item['summary']}

Requirements:
1. Start with an attention-grabbing title or emoji
2. Write a 2-3 sentence summary that's easy to understand
3. Include a key takeaway or insight for the audience
4. Keep it between 150-250 words
5. Use professional but conversational tone
6. Make it relevant to Indian finance context
7. End with a call-to-action question
8. DO NOT include hashtags (they will be added separately)
9. DO NOT include source attribution (it will be added separately)

Focus on making it informative, engaging, and valuable for finance enthusiasts.
"""
        return prompt
    
    def _format_caption(self, ai_caption: str, news_item: Dict) -> str:
        """Format the final caption with hashtags and source"""
        # Remove any hashtags that AI might have added
        caption_lines = [line for line in ai_caption.split('\n') if not line.strip().startswith('#')]
        clean_caption = '\n'.join(caption_lines).strip()
        
        # Add call-to-action if not present
        if '?' not in clean_caption[-100:]:
            clean_caption += "\n\nWhat's your take on this update? Comment below 👇"
        
        # Add hashtags
        hashtags = ' '.join(self.hashtags)
        
        # Format final caption
        formatted = f"{clean_caption}\n\n{hashtags}\n\n"
        formatted += f"📚 Source: {news_item['source']}\n"
        formatted += f"🔗 Read more: {news_item['link']}"
        
        return formatted
    
    def _create_fallback_caption(self, news_item: Dict) -> str:
        """Create a fallback caption if AI generation fails"""
        caption = f"📊 {news_item['headline']}\n\n"
        caption += f"{news_item['summary'][:200]}...\n\n"
        caption += "This is an important development in the Indian finance sector. "
        caption += "Stay informed about the latest updates!\n\n"
        caption += "What's your take on this update? Comment below 👇\n\n"
        caption += ' '.join(self.hashtags) + "\n\n"
        caption += f"📚 Source: {news_item['source']}\n"
        caption += f"🔗 Read more: {news_item['link']}"
        
        return caption
    
    def generate_post_title(self, news_item: Dict) -> str:
        """Generate a short title for the post (for image)"""
        headline = news_item['headline']
        
        # Truncate if too long
        if len(headline) > 80:
            headline = headline[:77] + "..."
        
        return headline
    
    def generate_key_points(self, news_item: Dict) -> list:
        """Extract 2-3 key points from the news"""
        try:
            prompt = f"""
Extract 2-3 key bullet points from this finance news:

Headline: {news_item['headline']}
Summary: {news_item['summary']}

Requirements:
- Each point should be 10-15 words maximum
- Focus on the most important facts or impacts
- Use simple, clear language
- Format as bullet points

Return only the bullet points, nothing else.
"""
            
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a finance news analyst. Extract key points concisely."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=150,
                temperature=0.5
            )
            
            points_text = response.choices[0].message.content.strip()
            points = [p.strip('•-* ').strip() for p in points_text.split('\n') if p.strip()]
            
            return points[:3]
        
        except Exception as e:
            logger.error(f"Error generating key points: {str(e)}")
            # Fallback: use first sentence of summary
            return [news_item['summary'][:100] + "..."]


if __name__ == "__main__":
    # Test the content generator
    test_news = {
        'headline': 'RBI keeps repo rate unchanged at 6.5% for fifth consecutive time',
        'summary': 'The Reserve Bank of India maintained its key lending rate at 6.5% for the fifth straight policy meeting, as expected by economists. The central bank continues to focus on bringing inflation down to its 4% target while supporting economic growth.',
        'source': 'The Economic Times',
        'link': 'https://economictimes.indiatimes.com/example'
    }
    
    generator = ContentGenerator()
    caption = generator.generate_caption(test_news)
    
    print("\n" + "="*80)
    print("GENERATED INSTAGRAM CAPTION")
    print("="*80 + "\n")
    print(caption)
    print("\n" + "="*80)
