# Finance News Instagram Bot 📊

An automated bot that fetches top finance news from Indian sources, generates engaging Instagram posts using AI, and publishes them after your approval.

## Features

✅ **Automated News Fetching** - Pulls top 3 finance stories from trusted Indian sources  
✅ **AI-Powered Content** - Generates professional Instagram captions using OpenAI  
✅ **Beautiful Images** - Creates branded post images automatically  
✅ **Approval Workflow** - Sends posts for approval via Email/WhatsApp  
✅ **Instagram Publishing** - Posts automatically after approval  
✅ **Comprehensive Logging** - Tracks all operations with detailed logs  

## Supported News Sources

- The Economic Times
- Moneycontrol
- LiveMint
- Business Standard
- Reuters India
- BloombergQuint

## Installation

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Copy the example environment file and fill in your credentials:

```bash
cp .env.example .env
```

Edit `.env` and add your credentials:

```env
# OpenAI API Key (required)
OPENAI_API_KEY=sk-your-key-here

# Instagram Credentials (required)
INSTAGRAM_USERNAME=your_username
INSTAGRAM_PASSWORD=your_password

# Email Configuration (for approval)
EMAIL_SENDER=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
EMAIL_RECIPIENT=your_approval_email@gmail.com

# WhatsApp Configuration (optional, via Twilio)
TWILIO_ACCOUNT_SID=your_sid
TWILIO_AUTH_TOKEN=your_token
TWILIO_WHATSAPP_FROM=whatsapp:+14155238886
TWILIO_WHATSAPP_TO=whatsapp:+91XXXXXXXXXX

# Approval Method: email, whatsapp, or both
APPROVAL_METHOD=email
```

### 3. Setup Gmail App Password (for Email Approval)

1. Go to Google Account Settings
2. Enable 2-Factor Authentication
3. Generate an App Password for "Mail"
4. Use this password in `EMAIL_PASSWORD`

### 4. Setup Twilio (for WhatsApp Approval - Optional)

1. Sign up at [Twilio](https://www.twilio.com/)
2. Get your Account SID and Auth Token
3. Enable WhatsApp Sandbox
4. Add credentials to `.env`

## Usage

### Preview Mode (Recommended First)

Test the bot without posting to Instagram:

```bash
python main.py --preview
```

This will:
- Fetch news
- Generate captions
- Create images
- Show preview in console
- Save images to `output/images/`

### Normal Mode (With Approval)

Run the complete workflow with approval:

```bash
python main.py
```

Workflow:
1. Fetches top 3 finance news
2. Generates AI captions
3. Creates post images
4. Sends approval request (Email/WhatsApp)
5. Waits for your approval
6. Posts to Instagram after approval

### Auto-Approve Mode (Use with Caution!)

Skip approval and post immediately:

```bash
python main.py --auto-approve
```

⚠️ **Warning**: This will post without your review!

## Approval Process

### Method 1: Email Approval

1. Check your email for the approval request
2. Review all posts with images and captions
3. Reply with "APPROVE" or "REJECT"
4. Or edit the approval file directly

### Method 2: WhatsApp Approval

1. Receive WhatsApp notification
2. Reply with "APPROVE" or "REJECT"
3. Or edit the approval file

### Method 3: Manual File Edit

Edit the approval status file:

```bash
nano output/approval_status.json
```

Change `"status": "pending"` to `"status": "approved"` or `"status": "rejected"`

## Project Structure

```
.
├── main.py                  # Main orchestrator
├── news_fetcher.py          # Fetches news from Indian sources
├── content_generator.py     # Generates AI captions
├── image_creator.py         # Creates post images
├── approval_handler.py      # Handles approval workflow
├── instagram_poster.py      # Posts to Instagram
├── config.py                # Configuration management
├── requirements.txt         # Python dependencies
├── .env                     # Environment variables (create this)
├── .env.example            # Environment template
├── output/                 # Output directory
│   ├── images/            # Generated post images
│   ├── logs/              # Execution logs
│   └── approval_status.json
└── README.md              # This file
```

## Testing Individual Modules

Test each module independently:

```bash
# Test news fetcher
python news_fetcher.py

# Test content generator
python content_generator.py

# Test image creator
python image_creator.py

# Test approval handler
python approval_handler.py
```

## Scheduling (Cron Job)

To run the bot daily at 9 AM:

```bash
# Edit crontab
crontab -e

# Add this line (adjust path)
0 9 * * * cd /path/to/project && python main.py >> output/logs/cron.log 2>&1
```

## Output Format

Each post follows this format:

```
🪙 Post 1: [Title]

[AI-generated engaging caption with context and insights]

What's your take on this update? Comment below 👇

#FinanceIndia #StockMarket #Economy #BusinessNews

📚 Source: [Publication Name]
🔗 Read more: [Article Link]
```

## Troubleshooting

### Instagram Login Issues

- Use app-specific password if 2FA is enabled
- Instagram may require verification on first login
- Consider using a dedicated account for automation

### OpenAI API Errors

- Check your API key is valid
- Ensure you have sufficient credits
- Rate limits: wait and retry

### News Fetching Issues

- Some sources may block scrapers
- RSS feeds may be temporarily unavailable
- Check your internet connection

### Image Creation Issues

- Ensure fonts are installed: `sudo dnf install dejavu-sans-fonts`
- Check write permissions for `output/images/`

## Best Practices

1. **Always use preview mode first** to test
2. **Review posts before approval** - AI can make mistakes
3. **Monitor Instagram account** for any issues
4. **Keep logs** for debugging
5. **Backup your .env file** securely
6. **Don't share API keys** publicly

## Security Notes

- Never commit `.env` file to git
- Use app-specific passwords
- Rotate API keys regularly
- Monitor API usage and costs
- Use a dedicated Instagram account

## Limitations

- Instagram may rate-limit automated posting
- OpenAI API has usage costs
- Some news sources may block scraping
- Approval timeout is 1 hour by default

## Future Enhancements

- [ ] Support for Instagram Stories
- [ ] Multiple post templates
- [ ] Sentiment analysis for news
- [ ] Analytics and engagement tracking
- [ ] Support for more news sources
- [ ] Video content generation
- [ ] Multi-language support

## License

This project is for educational purposes. Ensure compliance with:
- Instagram's Terms of Service
- OpenAI's Usage Policies
- News sources' Terms of Use

## Support

For issues or questions:
1. Check the logs in `output/logs/`
2. Review this README
3. Test individual modules
4. Check API credentials

## Credits

Built with:
- OpenAI GPT for content generation
- Instagrapi for Instagram API
- Pillow for image creation
- BeautifulSoup for web scraping
- Twilio for WhatsApp integration

---

**Happy Automating! 🚀**
