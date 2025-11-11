"""
Test script for Finance News Instagram Bot
Tests all modules independently
"""
import sys
import os
from datetime import datetime

# Color codes for terminal output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'


def print_header(text):
    """Print formatted header"""
    print(f"\n{BLUE}{'='*80}{RESET}")
    print(f"{BLUE}{text}{RESET}")
    print(f"{BLUE}{'='*80}{RESET}\n")


def print_success(text):
    """Print success message"""
    print(f"{GREEN}✅ {text}{RESET}")


def print_error(text):
    """Print error message"""
    print(f"{RED}❌ {text}{RESET}")


def print_warning(text):
    """Print warning message"""
    print(f"{YELLOW}⚠️  {text}{RESET}")


def test_imports():
    """Test if all required modules can be imported"""
    print_header("TEST 1: Checking Python Imports")
    
    modules = [
        ('requests', 'Requests library'),
        ('bs4', 'BeautifulSoup4'),
        ('PIL', 'Pillow (PIL)'),
        ('feedparser', 'FeedParser'),
        ('openai', 'OpenAI'),
        ('instagrapi', 'Instagrapi'),
        ('twilio', 'Twilio'),
        ('dotenv', 'Python-dotenv'),
        ('schedule', 'Schedule')
    ]
    
    failed = []
    
    for module, name in modules:
        try:
            __import__(module)
            print_success(f"{name} imported successfully")
        except ImportError as e:
            print_error(f"{name} import failed: {str(e)}")
            failed.append(name)
    
    if failed:
        print_error(f"\nFailed imports: {', '.join(failed)}")
        print_warning("Run: pip install -r requirements.txt")
        return False
    else:
        print_success("\nAll imports successful!")
        return True


def test_config():
    """Test configuration"""
    print_header("TEST 2: Checking Configuration")
    
    try:
        import config
        
        # Check critical config values
        checks = [
            (config.OPENAI_API_KEY, "OpenAI API Key"),
            (config.INSTAGRAM_USERNAME, "Instagram Username"),
            (config.INSTAGRAM_PASSWORD, "Instagram Password"),
            (config.EMAIL_SENDER, "Email Sender"),
            (config.EMAIL_PASSWORD, "Email Password"),
            (config.EMAIL_RECIPIENT, "Email Recipient"),
        ]
        
        missing = []
        
        for value, name in checks:
            if value and value != f"your_{name.lower().replace(' ', '_')}_here":
                print_success(f"{name} configured")
            else:
                print_error(f"{name} not configured")
                missing.append(name)
        
        if missing:
            print_warning(f"\nMissing configuration: {', '.join(missing)}")
            print_warning("Edit .env file and add your credentials")
            return False
        else:
            print_success("\nAll configuration values set!")
            return True
    
    except Exception as e:
        print_error(f"Configuration error: {str(e)}")
        return False


def test_directories():
    """Test if required directories exist"""
    print_header("TEST 3: Checking Directories")
    
    import config
    
    directories = [
        (config.OUTPUT_DIR, "Output directory"),
        (config.IMAGES_DIR, "Images directory"),
        (config.LOGS_DIR, "Logs directory"),
    ]
    
    all_exist = True
    
    for directory, name in directories:
        if os.path.exists(directory):
            print_success(f"{name} exists: {directory}")
        else:
            print_error(f"{name} missing: {directory}")
            all_exist = False
    
    if not all_exist:
        print_warning("\nCreating missing directories...")
        os.makedirs(config.OUTPUT_DIR, exist_ok=True)
        os.makedirs(config.IMAGES_DIR, exist_ok=True)
        os.makedirs(config.LOGS_DIR, exist_ok=True)
        print_success("Directories created!")
    
    return True


def test_news_fetcher():
    """Test news fetcher"""
    print_header("TEST 4: Testing News Fetcher")
    
    try:
        from news_fetcher import NewsFetcher
        
        fetcher = NewsFetcher()
        print("Fetching news from sources...")
        
        news_items = fetcher.get_top_news(count=3)
        
        if news_items and len(news_items) > 0:
            print_success(f"Fetched {len(news_items)} news items")
            
            for i, news in enumerate(news_items, 1):
                print(f"\n  {i}. {news['headline'][:60]}...")
                print(f"     Source: {news['source']}")
            
            return True
        else:
            print_error("No news items fetched")
            return False
    
    except Exception as e:
        print_error(f"News fetcher error: {str(e)}")
        return False


def test_content_generator():
    """Test content generator"""
    print_header("TEST 5: Testing Content Generator")
    
    try:
        from content_generator import ContentGenerator
        
        test_news = {
            'headline': 'Test Finance News Headline',
            'summary': 'This is a test summary for finance news.',
            'source': 'Test Source',
            'link': 'https://example.com'
        }
        
        generator = ContentGenerator()
        print("Generating test caption...")
        
        caption = generator.generate_caption(test_news)
        
        if caption and len(caption) > 50:
            print_success("Caption generated successfully")
            print(f"\nGenerated caption preview:")
            print(f"{caption[:200]}...")
            return True
        else:
            print_error("Caption generation failed")
            return False
    
    except Exception as e:
        print_error(f"Content generator error: {str(e)}")
        if "api_key" in str(e).lower():
            print_warning("Check your OpenAI API key in .env file")
        return False


def test_image_creator():
    """Test image creator"""
    print_header("TEST 6: Testing Image Creator")
    
    try:
        from image_creator import ImageCreator
        
        test_news = {
            'headline': 'Test Finance News',
            'summary': 'Test summary',
            'source': 'Test Source',
            'source_key': 'test',
            'link': 'https://example.com'
        }
        
        test_title = "Test Finance News Headline"
        test_points = ["Point 1", "Point 2", "Point 3"]
        
        creator = ImageCreator()
        print("Creating test image...")
        
        image_path = creator.create_post_image(test_news, test_title, test_points, 1)
        
        if os.path.exists(image_path):
            print_success(f"Image created: {image_path}")
            return True
        else:
            print_error("Image creation failed")
            return False
    
    except Exception as e:
        print_error(f"Image creator error: {str(e)}")
        return False


def test_approval_handler():
    """Test approval handler"""
    print_header("TEST 7: Testing Approval Handler")
    
    try:
        from approval_handler import ApprovalHandler
        
        handler = ApprovalHandler()
        
        print_success(f"Approval method: {handler.approval_method}")
        print_success(f"Approval file: {handler.approval_file}")
        
        if handler.approval_method in ['email', 'both']:
            if handler.email_sender and handler.email_recipient:
                print_success("Email configuration found")
            else:
                print_warning("Email not fully configured")
        
        if handler.approval_method in ['whatsapp', 'both']:
            if handler.twilio_client:
                print_success("WhatsApp (Twilio) configuration found")
            else:
                print_warning("WhatsApp not configured")
        
        return True
    
    except Exception as e:
        print_error(f"Approval handler error: {str(e)}")
        return False


def run_all_tests():
    """Run all tests"""
    print(f"\n{BLUE}{'='*80}{RESET}")
    print(f"{BLUE}Finance News Instagram Bot - Test Suite{RESET}")
    print(f"{BLUE}Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}{RESET}")
    print(f"{BLUE}{'='*80}{RESET}")
    
    tests = [
        ("Imports", test_imports),
        ("Configuration", test_config),
        ("Directories", test_directories),
        ("News Fetcher", test_news_fetcher),
        ("Content Generator", test_content_generator),
        ("Image Creator", test_image_creator),
        ("Approval Handler", test_approval_handler),
    ]
    
    results = []
    
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print_error(f"Test '{name}' crashed: {str(e)}")
            results.append((name, False))
    
    # Summary
    print_header("TEST SUMMARY")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        if result:
            print_success(f"{name}: PASSED")
        else:
            print_error(f"{name}: FAILED")
    
    print(f"\n{BLUE}{'='*80}{RESET}")
    
    if passed == total:
        print_success(f"ALL TESTS PASSED ({passed}/{total})")
        print_success("\n🎉 Your bot is ready to run!")
        print(f"\nNext steps:")
        print(f"  1. Run preview: python main.py --preview")
        print(f"  2. Run with approval: python main.py")
    else:
        print_error(f"SOME TESTS FAILED ({passed}/{total} passed)")
        print_warning("\n⚠️  Fix the failed tests before running the bot")
    
    print(f"{BLUE}{'='*80}{RESET}\n")


if __name__ == "__main__":
    run_all_tests()
