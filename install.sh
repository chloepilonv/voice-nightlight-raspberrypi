#!/bin/bash
# Voice Nightlight Setup Script for Raspberry Pi 4
# Run this script to install all dependencies

set -e

echo "🌙 Voice Nightlight - Installation Script"
echo "=========================================="
echo ""

# Update system
echo "📦 Updating system packages..."
sudo apt-get update

# Install system dependencies
echo "📦 Installing system dependencies..."
sudo apt-get install -y \
    python3-pip \
    python3-dev \
    python3-venv \
    portaudio19-dev \
    libportaudio2 \
    libasound2-dev \
    git

# Create virtual environment
echo "🐍 Creating Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install Python dependencies
echo "📦 Installing Python packages..."
pip install -r requirements.txt

# Copy environment template
if [ ! -f .env ]; then
    echo "📝 Creating .env file from template..."
    cp .env.example .env
    echo ""
    echo "⚠️  IMPORTANT: Edit .env file with your API keys!"
    echo "   nano .env"
else
    echo "✅ .env file already exists"
fi

# Create recordings directory
mkdir -p recordings

# Make main script executable
chmod +x voice_nightlight.py

echo ""
echo "✅ Installation complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env file with your API keys:"
echo "   nano .env"
echo ""
echo "2. Get your API keys:"
echo "   - Picovoice: https://console.picovoice.ai/"
echo "   - OpenAI: https://platform.openai.com/api-keys"
echo "   - Telegram: Message @BotFather on Telegram"
echo ""
echo "3. Test your microphone:"
echo "   arecord -l"
echo "   arecord -d 5 test.wav"
echo "   aplay test.wav"
echo ""
echo "4. Run the application:"
echo "   source venv/bin/activate"
echo "   python3 voice_nightlight.py"
echo ""
echo "5. (Optional) Set up autostart on boot:"
echo "   sudo ./setup_autostart.sh"
