# Quick Start Guide 🚀

Get your Finance News Instagram Bot running in 5 minutes!

## Step 1: Setup (2 minutes)

Run the setup script:

```bash
chmod +x setup.sh
./setup.sh
```

Or manually:

```bash
pip install -r requirements.txt
cp .env.example .env
mkdir -p output/images output/logs
```

## Step 2: Configure (2 minutes)

Edit `.env` file:

```bash
nano .env
```

**Minimum required:**

```env
OPENAI_API_KEY=sk-your-openai-key-here
INSTAGRAM_USERNAME=your_instagram_username
INSTAGRAM_PASSWORD=your_instagram_password
EMAIL_SENDER=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
EMAIL_RECIPIENT=your_email@gmail.com
APPROVAL_METHOD=email
```

### Get OpenAI API Key:
1. Go to https://platform.openai.com/api-keys
2. Create new secret key
3. Copy and paste into `.env`

### Get Gmail App Password:
1. Go to Google Account → Security
2. Enable 2-Factor Authentication
3. Go to App Passwords
4. Generate password for "Mail"
5. Copy and paste into `.env`

## Step 3: Test (1 minute)

Run in preview mode (doesn't post to Instagram):

```bash
python main.py --preview
```

This will:
- ✅ Fetch top 3 finance news
- ✅ Generate AI captions
- ✅ Create post images
- ✅ Show preview in terminal
- ✅ Save images to `output/images/`

Check the images:

```bash
ls -lh output/images/
```

## Step 4: Run with Approval

```bash
python main.py
```

Workflow:
1. Bot fetches news and creates posts
2. You receive email with preview
3. Reply "APPROVE" or edit approval file
4. Bot posts to Instagram

## Approval Methods

### Email Approval (Recommended)

1. Check your email
2. Review posts with images
3. Reply with "APPROVE" or "REJECT"

### Manual File Approval

```bash
nano output/approval_status.json
```

Change:
```json
"status": "pending"
```

To:
```json
"status": "approved"
```

## Daily Automation

### Option 1: Cron Job (Linux/Mac)

```bash
crontab -e
```

Add (runs daily at 9 AM):
```
0 9 * * * cd /path/to/project && python main.py >> output/logs/cron.log 2>&1
```

### Option 2: Task Scheduler (Windows)

1. Open Task Scheduler
2. Create Basic Task
3. Trigger: Daily at 9:00 AM
4. Action: Start a program
5. Program: `python`
6. Arguments: `main.py`
7. Start in: `/path/to/project`

## Troubleshooting

### "No module named 'openai'"
```bash
pip install -r requirements.txt
```

### "Instagram login failed"
- Check username/password in `.env`
- Use app-specific password if 2FA enabled
- Try logging in manually first

### "OpenAI API error"
- Check API key is valid
- Ensure you have credits
- Check https://platform.openai.com/usage

### "No news fetched"
- Check internet connection
- Try running `python news_fetcher.py` to test
- Some sources may be temporarily unavailable

### "Image creation failed"
- Install fonts: `sudo dnf install dejavu-sans-fonts`
- Check write permissions: `chmod 755 output/images`

## Common Commands

```bash
# Preview without posting
python main.py --preview

# Run with approval
python main.py

# Auto-approve (skip approval)
python main.py --auto-approve

# Test news fetcher
python news_fetcher.py

# Test content generator
python content_generator.py

# Test image creator
python image_creator.py

# View logs
tail -f output/logs/*.log

# Check approval status
cat output/approval_status.json
```

## File Locations

- **Images**: `output/images/post_*.png`
- **Logs**: `output/logs/bot_*.log`
- **Approval**: `output/approval_status.json`
- **Posts Data**: `output/posts_*.json`

## Tips

1. **Always test in preview mode first**
2. **Review AI-generated content** - it may need tweaking
3. **Monitor your Instagram account** after posting
4. **Check logs** if something goes wrong
5. **Keep your .env file secure** - never share it

## Example Output

```
🪙 Post 1: RBI Maintains Repo Rate at 6.5%

📊 Big News from RBI!

The Reserve Bank of India has kept the repo rate unchanged at 6.5% for the fifth consecutive policy meeting. This decision aligns with market expectations as the central bank continues its balancing act between controlling inflation and supporting economic growth.

Key Takeaway: Borrowing costs remain stable, which is good news for existing loan holders. However, this also means deposit rates are likely to stay at current levels.

What's your take on this monetary policy decision? Comment below 👇

#FinanceIndia #StockMarket #Economy #BusinessNews

📚 Source: The Economic Times
🔗 Read more: https://economictimes.indiatimes.com/...
```

## Need Help?

1. Check `README.md` for detailed documentation
2. Review logs in `output/logs/`
3. Test individual modules
4. Verify API credentials

---

**You're all set! 🎉**

Run `python main.py --preview` to get started!
