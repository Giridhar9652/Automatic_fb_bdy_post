# Complete Usage Guide 📖

## Table of Contents
1. [Installation](#installation)
2. [Configuration](#configuration)
3. [Running the Bot](#running-the-bot)
4. [Approval Workflow](#approval-workflow)
5. [Automation](#automation)
6. [Customization](#customization)
7. [Troubleshooting](#troubleshooting)

---

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Internet connection
- Instagram account
- OpenAI API key
- Gmail account (for email approval)

### Quick Install

```bash
# Clone or download the project
cd finance-news-bot

# Run setup script
chmod +x setup.sh
./setup.sh

# Or manual installation
pip install -r requirements.txt
cp .env.example .env
mkdir -p output/images output/logs
```

---

## Configuration

### 1. OpenAI API Key

**Get your API key:**
1. Visit https://platform.openai.com/api-keys
2. Sign up or log in
3. Click "Create new secret key"
4. Copy the key (starts with `sk-`)
5. Add to `.env`: `OPENAI_API_KEY=sk-your-key-here`

**Pricing:** ~$0.002 per post (GPT-4) or ~$0.0002 per post (GPT-3.5-turbo)

### 2. Instagram Credentials

**Setup:**
1. Use a dedicated Instagram account (recommended)
2. Add to `.env`:
   ```
   INSTAGRAM_USERNAME=your_username
   INSTAGRAM_PASSWORD=your_password
   ```

**Important:**
- If 2FA is enabled, you may need to disable it or use app-specific password
- Instagram may require verification on first login
- Consider using a business account for better API access

### 3. Email Configuration (Gmail)

**Get App Password:**
1. Go to https://myaccount.google.com/security
2. Enable 2-Factor Authentication
3. Go to "App passwords"
4. Select "Mail" and generate password
5. Copy the 16-character password

**Add to .env:**
```env
EMAIL_SENDER=your_email@gmail.com
EMAIL_PASSWORD=your_16_char_app_password
EMAIL_RECIPIENT=your_email@gmail.com
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
```

### 4. WhatsApp Configuration (Optional)

**Setup Twilio:**
1. Sign up at https://www.twilio.com/
2. Get Account SID and Auth Token from dashboard
3. Enable WhatsApp Sandbox
4. Follow instructions to connect your WhatsApp number

**Add to .env:**
```env
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_FROM=whatsapp:+14155238886
TWILIO_WHATSAPP_TO=whatsapp:+91XXXXXXXXXX
```

### 5. Approval Method

Choose how you want to receive approval requests:

```env
APPROVAL_METHOD=email        # Email only
APPROVAL_METHOD=whatsapp     # WhatsApp only
APPROVAL_METHOD=both         # Both email and WhatsApp
```

---

## Running the Bot

### Test Mode (Recommended First)

Test everything without posting to Instagram:

```bash
python test_bot.py
```

This runs comprehensive tests on all modules.

### Preview Mode

Generate posts without publishing:

```bash
python main.py --preview
```

**What it does:**
- ✅ Fetches top 3 finance news
- ✅ Generates AI captions
- ✅ Creates post images
- ✅ Shows preview in terminal
- ✅ Saves images to `output/images/`
- ❌ Does NOT post to Instagram
- ❌ Does NOT send approval requests

**Check the output:**
```bash
ls -lh output/images/
cat output/posts_*.json
```

### Normal Mode (With Approval)

Run the complete workflow:

```bash
python main.py
```

**Workflow:**
1. Fetches top 3 finance news from Indian sources
2. Generates AI-powered captions
3. Creates branded post images
4. Sends approval request (Email/WhatsApp)
5. Waits for your approval (timeout: 1 hour)
6. Posts to Instagram after approval
7. Logs all activities

### Auto-Approve Mode (Use with Caution!)

Skip approval and post immediately:

```bash
python main.py --auto-approve
```

⚠️ **Warning:** This will post without your review! Only use if you trust the AI completely.

---

## Approval Workflow

### Method 1: Email Approval

**Receive:**
- Email with subject: "📊 Instagram Posts Approval Required"
- Preview of all 3 posts with images
- Full captions and source links

**Approve:**
- **Option A:** Reply to email with "APPROVE"
- **Option B:** Edit approval file (see Method 3)

**Reject:**
- Reply to email with "REJECT"

### Method 2: WhatsApp Approval

**Receive:**
- WhatsApp message with post summaries
- Link to check email for full details

**Approve:**
- Reply with "APPROVE"
- Or edit approval file (see Method 3)

**Reject:**
- Reply with "REJECT"

### Method 3: Manual File Approval

**Edit the approval file:**

```bash
nano output/approval_status.json
```

**Change status:**
```json
{
  "timestamp": "2025-11-11T09:00:00",
  "status": "pending",    ← Change this
  "posts_count": 3,
  "posts": [...]
}
```

**To approve:**
```json
"status": "approved"
```

**To reject:**
```json
"status": "rejected"
```

**Save and exit:** The bot checks this file every 60 seconds.

---

## Automation

### Option 1: Cron Job (Linux/Mac)

**Setup:**
```bash
crontab -e
```

**Add daily run at 9 AM:**
```cron
0 9 * * * cd /path/to/finance-news-bot && python main.py >> output/logs/cron.log 2>&1
```

**Other schedules:**
```cron
# Every day at 6 PM
0 18 * * * cd /path/to/finance-news-bot && python main.py

# Monday to Friday at 9 AM
0 9 * * 1-5 cd /path/to/finance-news-bot && python main.py

# Every 6 hours
0 */6 * * * cd /path/to/finance-news-bot && python main.py
```

### Option 2: Python Scheduler

**Run the built-in scheduler:**
```bash
python scheduler.py
```

This keeps running and executes the bot at scheduled times.

**Customize schedule:**
Edit `scheduler.py`:
```python
# Daily at 9 AM
schedule.every().day.at("09:00").do(run_bot)

# Add more schedules
schedule.every().day.at("18:00").do(run_bot)  # 6 PM
schedule.every().monday.at("10:00").do(run_bot)  # Monday only
```

### Option 3: Systemd Service (Linux)

**Install as system service:**

1. Edit `finance-news-bot.service`:
   ```bash
   nano finance-news-bot.service
   ```

2. Update paths:
   ```ini
   User=your_username
   WorkingDirectory=/path/to/finance-news-bot
   ExecStart=/usr/bin/python3 /path/to/finance-news-bot/scheduler.py
   ```

3. Install service:
   ```bash
   sudo cp finance-news-bot.service /etc/systemd/system/
   sudo systemctl daemon-reload
   sudo systemctl enable finance-news-bot
   sudo systemctl start finance-news-bot
   ```

4. Check status:
   ```bash
   sudo systemctl status finance-news-bot
   ```

---

## Customization

### Change News Sources

Edit `config.py`:

```python
NEWS_SOURCES = {
    'your_source': {
        'name': 'Your Source Name',
        'rss': 'https://yoursource.com/rss',
        'url': 'https://yoursource.com'
    }
}
```

### Customize Post Template

Edit `content_generator.py` → `_create_prompt()` method:

```python
prompt = f"""
Create an engaging Instagram post caption...

Your custom requirements here...
"""
```

### Change Image Design

Edit `image_creator.py` → `colors` dictionary:

```python
self.colors = {
    'background': '#YOUR_COLOR',
    'accent': '#YOUR_COLOR',
    'text_primary': '#YOUR_COLOR',
    'text_secondary': '#YOUR_COLOR',
    'card_bg': '#YOUR_COLOR'
}
```

### Modify Hashtags

Edit `config.py`:

```python
POST_SETTINGS = {
    'hashtags': ['#YourTag1', '#YourTag2', '#YourTag3'],
}
```

### Change Posting Schedule

Edit `scheduler.py`:

```python
# Change from 9 AM to your preferred time
schedule.every().day.at("YOUR_TIME").do(run_bot)
```

---

## Troubleshooting

### Common Issues

#### 1. "No module named 'X'"

**Solution:**
```bash
pip install -r requirements.txt
```

#### 2. "Instagram login failed"

**Causes:**
- Wrong username/password
- 2FA enabled
- Instagram security check

**Solutions:**
- Verify credentials in `.env`
- Disable 2FA or use app-specific password
- Log in manually first to verify account
- Use a dedicated account for automation

#### 3. "OpenAI API error"

**Causes:**
- Invalid API key
- Insufficient credits
- Rate limit exceeded

**Solutions:**
- Check API key in `.env`
- Add credits at https://platform.openai.com/account/billing
- Wait and retry if rate limited
- Check usage at https://platform.openai.com/usage

#### 4. "No news fetched"

**Causes:**
- Internet connection issue
- RSS feeds temporarily unavailable
- Sources blocking requests

**Solutions:**
- Check internet connection
- Try again later
- Test individual sources: `python news_fetcher.py`
- Add more news sources in `config.py`

#### 5. "Image creation failed"

**Causes:**
- Missing fonts
- No write permissions
- Pillow installation issue

**Solutions:**
```bash
# Install fonts
sudo dnf install dejavu-sans-fonts dejavu-serif-fonts

# Fix permissions
chmod 755 output/images

# Reinstall Pillow
pip install --upgrade pillow
```

#### 6. "Email sending failed"

**Causes:**
- Wrong email credentials
- App password not generated
- SMTP blocked

**Solutions:**
- Generate Gmail app password
- Check credentials in `.env`
- Ensure 2FA is enabled on Gmail
- Try different SMTP server

#### 7. "Approval timeout"

**Cause:** No approval received within 1 hour

**Solutions:**
- Check your email/WhatsApp
- Manually edit approval file
- Increase timeout in `config.py`:
  ```python
  APPROVAL_TIMEOUT = 7200  # 2 hours
  ```

### Debug Mode

**Enable detailed logging:**

Edit `main.py`:
```python
logging.basicConfig(level=logging.DEBUG)
```

**Check logs:**
```bash
tail -f output/logs/bot_*.log
```

### Test Individual Modules

```bash
# Test news fetcher
python news_fetcher.py

# Test content generator
python content_generator.py

# Test image creator
python image_creator.py

# Test approval handler
python approval_handler.py

# Run all tests
python test_bot.py
```

---

## Best Practices

### 1. Security
- ✅ Never commit `.env` file
- ✅ Use app-specific passwords
- ✅ Rotate API keys regularly
- ✅ Use dedicated Instagram account
- ✅ Keep logs secure

### 2. Content Quality
- ✅ Always review posts in preview mode first
- ✅ Check AI-generated content for accuracy
- ✅ Verify news sources are reliable
- ✅ Monitor engagement and adjust

### 3. Instagram Guidelines
- ✅ Don't post too frequently (max 3-4 per day)
- ✅ Maintain consistent posting schedule
- ✅ Engage with your audience
- ✅ Follow Instagram's Terms of Service
- ✅ Avoid spammy behavior

### 4. Monitoring
- ✅ Check logs regularly
- ✅ Monitor API usage and costs
- ✅ Track Instagram account health
- ✅ Review post performance

### 5. Maintenance
- ✅ Update dependencies regularly
- ✅ Backup your configuration
- ✅ Test after updates
- ✅ Keep documentation updated

---

## File Structure Reference

```
finance-news-bot/
├── main.py                    # Main orchestrator
├── news_fetcher.py            # News fetching module
├── content_generator.py       # AI caption generator
├── image_creator.py           # Image creation module
├── approval_handler.py        # Approval workflow
├── instagram_poster.py        # Instagram posting
├── scheduler.py               # Automated scheduling
├── config.py                  # Configuration
├── test_bot.py               # Test suite
├── setup.sh                  # Setup script
├── requirements.txt          # Dependencies
├── .env                      # Your credentials (create this)
├── .env.example             # Template
├── .gitignore               # Git ignore rules
├── README.md                # Main documentation
├── QUICKSTART.md            # Quick start guide
├── USAGE_GUIDE.md           # This file
├── finance-news-bot.service # Systemd service
└── output/                  # Output directory
    ├── images/             # Generated images
    ├── logs/               # Log files
    ├── approval_status.json
    └── posts_*.json        # Posts data
```

---

## Support & Resources

### Documentation
- `README.md` - Main documentation
- `QUICKSTART.md` - Quick start guide
- `USAGE_GUIDE.md` - This comprehensive guide

### Logs
- `output/logs/bot_*.log` - Main bot logs
- `output/logs/scheduler.log` - Scheduler logs
- `output/logs/cron.log` - Cron job logs

### Data Files
- `output/posts_*.json` - Generated posts data
- `output/approval_status.json` - Current approval status

### External Resources
- OpenAI API: https://platform.openai.com/docs
- Instagram API: https://developers.facebook.com/docs/instagram
- Instagrapi: https://github.com/adw0rd/instagrapi
- Twilio: https://www.twilio.com/docs

---

**Happy Automating! 🚀**

For issues or questions, check the logs and test individual modules first.
