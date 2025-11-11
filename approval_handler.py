"""
Approval Handler Module
Handles approval workflow via Email and WhatsApp
"""
import smtplib
import os
import json
import time
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from datetime import datetime
from typing import List, Dict
import logging
from twilio.rest import Client
import config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ApprovalHandler:
    """Handles approval workflow for Instagram posts"""
    
    def __init__(self):
        self.approval_method = config.APPROVAL_METHOD
        self.approval_file = os.path.join(config.OUTPUT_DIR, 'approval_status.json')
        
        # Email setup
        self.email_sender = config.EMAIL_SENDER
        self.email_password = config.EMAIL_PASSWORD
        self.email_recipient = config.EMAIL_RECIPIENT
        self.smtp_server = config.SMTP_SERVER
        self.smtp_port = config.SMTP_PORT
        
        # WhatsApp setup (Twilio)
        if config.TWILIO_ACCOUNT_SID and config.TWILIO_AUTH_TOKEN:
            self.twilio_client = Client(config.TWILIO_ACCOUNT_SID, config.TWILIO_AUTH_TOKEN)
            self.whatsapp_from = config.TWILIO_WHATSAPP_FROM
            self.whatsapp_to = config.TWILIO_WHATSAPP_TO
        else:
            self.twilio_client = None
    
    def send_approval_request(self, posts_data: List[Dict], image_paths: List[str]) -> bool:
        """
        Send approval request via configured method
        
        Args:
            posts_data: List of post data (captions, news items)
            image_paths: List of image file paths
            
        Returns:
            True if request sent successfully
        """
        try:
            # Initialize approval status
            self._init_approval_status(posts_data)
            
            if self.approval_method == 'email' or self.approval_method == 'both':
                self._send_email_approval(posts_data, image_paths)
            
            if self.approval_method == 'whatsapp' or self.approval_method == 'both':
                self._send_whatsapp_approval(posts_data, image_paths)
            
            logger.info(f"Approval request sent via {self.approval_method}")
            return True
        
        except Exception as e:
            logger.error(f"Error sending approval request: {str(e)}")
            return False
    
    def _send_email_approval(self, posts_data: List[Dict], image_paths: List[str]):
        """Send approval request via email"""
        try:
            # Create message
            msg = MIMEMultipart('related')
            msg['Subject'] = f"📊 Instagram Posts Approval Required - {datetime.now().strftime('%B %d, %Y')}"
            msg['From'] = self.email_sender
            msg['To'] = self.email_recipient
            
            # Create HTML body
            html_body = self._create_email_html(posts_data, image_paths)
            
            # Attach HTML
            msg_alternative = MIMEMultipart('alternative')
            msg.attach(msg_alternative)
            msg_alternative.attach(MIMEText(html_body, 'html'))
            
            # Attach images
            for i, image_path in enumerate(image_paths, 1):
                with open(image_path, 'rb') as f:
                    img = MIMEImage(f.read())
                    img.add_header('Content-ID', f'<image{i}>')
                    img.add_header('Content-Disposition', 'inline', filename=os.path.basename(image_path))
                    msg.attach(img)
            
            # Send email
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.email_sender, self.email_password)
                server.send_message(msg)
            
            logger.info("Approval email sent successfully")
        
        except Exception as e:
            logger.error(f"Error sending email: {str(e)}")
            raise
    
    def _create_email_html(self, posts_data: List[Dict], image_paths: List[str]) -> str:
        """Create HTML email body"""
        html = f"""
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
                .container {{ max-width: 800px; margin: 0 auto; padding: 20px; }}
                .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                          color: white; padding: 30px; text-align: center; border-radius: 10px; }}
                .post {{ background: #f9f9f9; margin: 20px 0; padding: 20px; border-radius: 10px; 
                        border-left: 4px solid #667eea; }}
                .post-title {{ font-size: 20px; font-weight: bold; color: #667eea; margin-bottom: 10px; }}
                .caption {{ background: white; padding: 15px; border-radius: 5px; margin: 10px 0; 
                           white-space: pre-wrap; }}
                .image {{ max-width: 100%; height: auto; border-radius: 10px; margin: 15px 0; }}
                .approval-section {{ background: #e8f5e9; padding: 20px; border-radius: 10px; 
                                    margin: 30px 0; text-align: center; }}
                .button {{ display: inline-block; padding: 12px 30px; margin: 10px; 
                          text-decoration: none; border-radius: 5px; font-weight: bold; }}
                .approve {{ background: #4CAF50; color: white; }}
                .reject {{ background: #f44336; color: white; }}
                .footer {{ text-align: center; color: #666; margin-top: 30px; padding-top: 20px; 
                          border-top: 1px solid #ddd; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>📊 Instagram Posts Ready for Approval</h1>
                    <p>{datetime.now().strftime('%B %d, %Y')}</p>
                </div>
                
                <p>Hi! Your daily finance news Instagram posts are ready. Please review and approve:</p>
        """
        
        # Add each post
        for i, (post, image_path) in enumerate(zip(posts_data, image_paths), 1):
            html += f"""
                <div class="post">
                    <div class="post-title">🪙 Post {i}: {post['news']['headline'][:60]}...</div>
                    
                    <img src="cid:image{i}" class="image" alt="Post {i}">
                    
                    <h3>Caption:</h3>
                    <div class="caption">{post['caption']}</div>
                    
                    <p><strong>📚 Source:</strong> {post['news']['source']}</p>
                    <p><strong>🔗 Link:</strong> <a href="{post['news']['link']}">{post['news']['link']}</a></p>
                </div>
            """
        
        # Add approval instructions
        approval_file_path = os.path.abspath(self.approval_file)
        html += f"""
                <div class="approval-section">
                    <h2>✅ How to Approve</h2>
                    <p><strong>Option 1:</strong> Reply to this email with "APPROVE" to post all, or "REJECT" to cancel.</p>
                    <p><strong>Option 2:</strong> Edit the approval file directly:</p>
                    <code>{approval_file_path}</code>
                    <p>Change "status" to "approved" or "rejected"</p>
                </div>
                
                <div class="footer">
                    <p>🤖 Finance News Instagram Bot</p>
                    <p>This is an automated message. The bot will check for your approval every minute.</p>
                </div>
            </div>
        </body>
        </html>
        """
        
        return html
    
    def _send_whatsapp_approval(self, posts_data: List[Dict], image_paths: List[str]):
        """Send approval request via WhatsApp"""
        if not self.twilio_client:
            logger.warning("Twilio not configured, skipping WhatsApp notification")
            return
        
        try:
            # Create message text
            message = f"📊 *Instagram Posts Approval Required*\n"
            message += f"Date: {datetime.now().strftime('%B %d, %Y')}\n\n"
            
            for i, post in enumerate(posts_data, 1):
                message += f"🪙 *Post {i}:* {post['news']['headline'][:50]}...\n"
                message += f"Source: {post['news']['source']}\n\n"
            
            message += f"Please check your email for full details and images.\n\n"
            message += f"Reply with:\n"
            message += f"✅ APPROVE - to post all\n"
            message += f"❌ REJECT - to cancel\n\n"
            message += f"Or edit: {self.approval_file}"
            
            # Send WhatsApp message
            self.twilio_client.messages.create(
                from_=self.whatsapp_from,
                body=message,
                to=self.whatsapp_to
            )
            
            logger.info("WhatsApp notification sent successfully")
        
        except Exception as e:
            logger.error(f"Error sending WhatsApp message: {str(e)}")
    
    def _init_approval_status(self, posts_data: List[Dict]):
        """Initialize approval status file"""
        status = {
            'timestamp': datetime.now().isoformat(),
            'status': 'pending',  # pending, approved, rejected
            'posts_count': len(posts_data),
            'posts': [
                {
                    'index': i,
                    'headline': post['news']['headline'],
                    'source': post['news']['source']
                }
                for i, post in enumerate(posts_data, 1)
            ]
        }
        
        with open(self.approval_file, 'w') as f:
            json.dump(status, f, indent=2)
        
        logger.info(f"Approval status initialized: {self.approval_file}")
    
    def check_approval_status(self) -> str:
        """
        Check current approval status
        
        Returns:
            'approved', 'rejected', or 'pending'
        """
        try:
            if not os.path.exists(self.approval_file):
                return 'pending'
            
            with open(self.approval_file, 'r') as f:
                status = json.load(f)
            
            return status.get('status', 'pending')
        
        except Exception as e:
            logger.error(f"Error checking approval status: {str(e)}")
            return 'pending'
    
    def wait_for_approval(self, timeout: int = None) -> bool:
        """
        Wait for approval with timeout
        
        Args:
            timeout: Timeout in seconds (default from config)
            
        Returns:
            True if approved, False if rejected or timeout
        """
        if timeout is None:
            timeout = config.APPROVAL_TIMEOUT
        
        check_interval = config.APPROVAL_CHECK_INTERVAL
        elapsed = 0
        
        logger.info(f"Waiting for approval (timeout: {timeout}s)...")
        
        while elapsed < timeout:
            status = self.check_approval_status()
            
            if status == 'approved':
                logger.info("✅ Posts approved!")
                return True
            elif status == 'rejected':
                logger.info("❌ Posts rejected")
                return False
            
            time.sleep(check_interval)
            elapsed += check_interval
            
            if elapsed % 300 == 0:  # Log every 5 minutes
                logger.info(f"Still waiting for approval... ({elapsed}s elapsed)")
        
        logger.warning("⏰ Approval timeout reached")
        return False
    
    def update_approval_status(self, status: str):
        """Manually update approval status"""
        try:
            if os.path.exists(self.approval_file):
                with open(self.approval_file, 'r') as f:
                    data = json.load(f)
                
                data['status'] = status
                data['updated_at'] = datetime.now().isoformat()
                
                with open(self.approval_file, 'w') as f:
                    json.dump(data, f, indent=2)
                
                logger.info(f"Approval status updated to: {status}")
        
        except Exception as e:
            logger.error(f"Error updating approval status: {str(e)}")


if __name__ == "__main__":
    # Test approval handler
    test_posts = [
        {
            'news': {
                'headline': 'RBI keeps repo rate unchanged',
                'source': 'Economic Times',
                'link': 'https://example.com'
            },
            'caption': 'Test caption for post 1'
        }
    ]
    
    handler = ApprovalHandler()
    print(f"Approval file location: {handler.approval_file}")
    print(f"Approval method: {handler.approval_method}")
