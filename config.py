"""
Configuration management for Finance News Instagram Bot
"""
import os
from dotenv import load_dotenv

load_dotenv()

# OpenAI Configuration
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

# Instagram Configuration
INSTAGRAM_USERNAME = os.getenv('INSTAGRAM_USERNAME')
INSTAGRAM_PASSWORD = os.getenv('INSTAGRAM_PASSWORD')

# Email Configuration
EMAIL_SENDER = os.getenv('EMAIL_SENDER')
EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD')
EMAIL_RECIPIENT = os.getenv('EMAIL_RECIPIENT')
SMTP_SERVER = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
SMTP_PORT = int(os.getenv('SMTP_PORT', 587))

# WhatsApp Configuration (Twilio)
TWILIO_ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
TWILIO_WHATSAPP_FROM = os.getenv('TWILIO_WHATSAPP_FROM')
TWILIO_WHATSAPP_TO = os.getenv('TWILIO_WHATSAPP_TO')

# Approval Method
APPROVAL_METHOD = os.getenv('APPROVAL_METHOD', 'email')  # email, whatsapp, or both

# News API Keys
NEWSAPI_KEY = os.getenv('NEWSAPI_KEY')

# Indian Finance News Sources
NEWS_SOURCES = {
    'economic_times': {
        'name': 'The Economic Times',
        'rss': 'https://economictimes.indiatimes.com/markets/rssfeeds/1977021501.cms',
        'url': 'https://economictimes.indiatimes.com/markets'
    },
    'moneycontrol': {
        'name': 'Moneycontrol',
        'rss': 'https://www.moneycontrol.com/rss/latestnews.xml',
        'url': 'https://www.moneycontrol.com/news/business/'
    },
    'livemint': {
        'name': 'LiveMint',
        'rss': 'https://www.livemint.com/rss/money',
        'url': 'https://www.livemint.com/money'
    },
    'business_standard': {
        'name': 'Business Standard',
        'rss': 'https://www.business-standard.com/rss/finance-101.rss',
        'url': 'https://www.business-standard.com/finance'
    }
}

# Instagram Post Settings
POST_SETTINGS = {
    'max_caption_length': 2200,
    'target_caption_length': 200,
    'hashtags': ['#FinanceIndia', '#StockMarket', '#Economy', '#BusinessNews'],
    'image_size': (1080, 1080),  # Instagram square post
    'font_size_title': 60,
    'font_size_body': 40,
    'font_size_source': 30
}

# Approval Settings
APPROVAL_TIMEOUT = 3600  # 1 hour in seconds
APPROVAL_CHECK_INTERVAL = 60  # Check every 60 seconds

# Output Directories
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), 'output')
IMAGES_DIR = os.path.join(OUTPUT_DIR, 'images')
LOGS_DIR = os.path.join(OUTPUT_DIR, 'logs')

# Create directories if they don't exist
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(IMAGES_DIR, exist_ok=True)
os.makedirs(LOGS_DIR, exist_ok=True)
