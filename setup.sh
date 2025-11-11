#!/bin/bash

# Finance News Instagram Bot - Setup Script
# This script sets up the environment for the bot

echo "================================================"
echo "Finance News Instagram Bot - Setup"
echo "================================================"
echo ""

# Check Python version
echo "Checking Python version..."
python3 --version

if [ $? -ne 0 ]; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python is installed"
echo ""

# Install pip if not available
echo "Checking pip..."
python3 -m pip --version

if [ $? -ne 0 ]; then
    echo "Installing pip..."
    python3 -m ensurepip --upgrade
fi

echo "✅ pip is available"
echo ""

# Upgrade pip
echo "Upgrading pip..."
python3 -m pip install --upgrade pip

# Install dependencies
echo ""
echo "Installing Python dependencies..."
python3 -m pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo "✅ Dependencies installed"
echo ""

# Install fonts (for image creation)
echo "Installing fonts..."
if command -v dnf &> /dev/null; then
    sudo dnf install -y dejavu-sans-fonts dejavu-serif-fonts
elif command -v apt-get &> /dev/null; then
    sudo apt-get install -y fonts-dejavu fonts-dejavu-core
elif command -v yum &> /dev/null; then
    sudo yum install -y dejavu-sans-fonts dejavu-serif-fonts
else
    echo "⚠️  Could not install fonts automatically. Please install DejaVu fonts manually."
fi

echo ""

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "✅ .env file created"
    echo "⚠️  Please edit .env and add your API keys and credentials"
else
    echo "✅ .env file already exists"
fi

echo ""

# Create output directories
echo "Creating output directories..."
mkdir -p output/images
mkdir -p output/logs

echo "✅ Output directories created"
echo ""

# Test imports
echo "Testing Python imports..."
python3 -c "
import requests
import feedparser
from PIL import Image
from bs4 import BeautifulSoup
import openai
from instagrapi import Client
print('✅ All imports successful')
"

if [ $? -ne 0 ]; then
    echo "❌ Some imports failed. Please check the error messages above."
    exit 1
fi

echo ""
echo "================================================"
echo "✅ Setup Complete!"
echo "================================================"
echo ""
echo "Next steps:"
echo "1. Edit .env file and add your credentials:"
echo "   nano .env"
echo ""
echo "2. Test the bot in preview mode:"
echo "   python3 main.py --preview"
echo ""
echo "3. Run the bot with approval workflow:"
echo "   python3 main.py"
echo ""
echo "For more information, see README.md"
echo "================================================"
