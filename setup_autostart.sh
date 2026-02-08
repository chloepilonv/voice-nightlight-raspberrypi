#!/bin/bash
# Setup Voice Nightlight to run automatically on Raspberry Pi boot

set -e

INSTALL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SERVICE_FILE="/etc/systemd/system/voice-nightlight.service"

echo "🌙 Setting up Voice Nightlight autostart..."

# Create systemd service file
sudo tee $SERVICE_FILE > /dev/null <<EOF
[Unit]
Description=Voice Nightlight - Bedtime Voice Recorder
After=network.target sound.target

[Service]
Type=simple
User=$USER
WorkingDirectory=$INSTALL_DIR
Environment="PATH=$INSTALL_DIR/venv/bin"
ExecStart=$INSTALL_DIR/venv/bin/python3 $INSTALL_DIR/voice_nightlight.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

# Reload systemd
sudo systemctl daemon-reload

# Enable service
sudo systemctl enable voice-nightlight.service

echo ""
echo "✅ Autostart configured!"
echo ""
echo "Commands:"
echo "  Start:   sudo systemctl start voice-nightlight"
echo "  Stop:    sudo systemctl stop voice-nightlight"
echo "  Status:  sudo systemctl status voice-nightlight"
echo "  Logs:    sudo journalctl -u voice-nightlight -f"
echo "  Disable: sudo systemctl disable voice-nightlight"
echo ""
echo "The service will now start automatically on boot!"
