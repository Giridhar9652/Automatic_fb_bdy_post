"""
Scheduler for Finance News Instagram Bot
Runs the bot at specified times daily
"""
import schedule
import time
import logging
from datetime import datetime
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import FinanceNewsBot
import config

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(os.path.join(config.LOGS_DIR, 'scheduler.log')),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


def run_bot():
    """Run the bot"""
    logger.info("="*80)
    logger.info(f"🕐 Scheduled run triggered at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info("="*80)
    
    try:
        bot = FinanceNewsBot()
        success = bot.run(auto_approve=False)
        
        if success:
            logger.info("✅ Scheduled run completed successfully")
        else:
            logger.error("❌ Scheduled run failed")
    
    except Exception as e:
        logger.error(f"❌ Error in scheduled run: {str(e)}", exc_info=True)


def main():
    """Main scheduler loop"""
    logger.info("="*80)
    logger.info("🤖 Finance News Instagram Bot Scheduler Started")
    logger.info("="*80)
    
    # Schedule daily run at 9:00 AM
    schedule.every().day.at("09:00").do(run_bot)
    
    # You can add multiple schedules:
    # schedule.every().day.at("18:00").do(run_bot)  # Evening post
    # schedule.every().monday.at("10:00").do(run_bot)  # Monday only
    
    logger.info("📅 Scheduled to run daily at 09:00 AM")
    logger.info("⏳ Waiting for scheduled time...")
    logger.info("Press Ctrl+C to stop the scheduler")
    logger.info("="*80)
    
    # Keep the scheduler running
    try:
        while True:
            schedule.run_pending()
            time.sleep(60)  # Check every minute
    
    except KeyboardInterrupt:
        logger.info("\n👋 Scheduler stopped by user")
    except Exception as e:
        logger.error(f"❌ Scheduler error: {str(e)}", exc_info=True)


if __name__ == "__main__":
    main()
