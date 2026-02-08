# ⚡ Quick Start Guide

Get your Voice Nightlight running in 10 minutes!

## 📋 What You Need

- ✅ Raspberry Pi 4 (you have this)
- ⚠️ Microphone (use headphones with mic for now, order USB mic)
- 🌐 Internet connection
- 💳 API keys (free tier available)

## 🚀 Setup in 5 Steps

### Step 1: Copy Files to Your Pi

```bash
# If files are on your computer, transfer to Pi:
# Option A: Use scp
scp -r voice-nightlight/ pi@raspberrypi.local:~/

# Option B: Use USB stick
# Option C: Clone from GitHub (if you pushed it)
```

Or manually create each file on the Pi.

### Step 2: Run Installation

```bash
cd ~/voice-nightlight
chmod +x install.sh
./install.sh
```

This installs Python packages and creates the `.env` file.

### Step 3: Get Your API Keys (10 minutes)

#### Picovoice (2 min)
1. Go to: https://console.picovoice.ai/
2. Sign up with email (free)
3. Click "AccessKey" → Copy it
4. Paste into `.env` file

#### OpenAI (3 min)
1. Go to: https://platform.openai.com/signup
2. Create account (free $5 credit for new users)
3. Go to: https://platform.openai.com/api-keys
4. Click "Create new secret key"
5. Copy and paste into `.env` file

#### Telegram (5 min) - RECOMMENDED
1. Open Telegram app on your phone
2. Search for **@BotFather**
3. Send: `/newbot`
4. Choose name: "My Night Notes"
5. Choose username: "mynightnotes_bot" (must be unique)
6. Copy the bot token (long string)
7. Paste into `.env` file as `TELEGRAM_BOT_TOKEN`

Now get your chat ID:
1. Search for **@userinfobot** on Telegram
2. Send: `/start`
3. Copy your ID (just the number)
4. Paste into `.env` file as `TELEGRAM_CHAT_ID`

Finally:
1. Search for your bot (the username you created)
2. Send: `/start` to it
3. This activates the chat!

### Step 4: Edit Config File

```bash
nano .env
```

Should look like:
```
PICOVOICE_ACCESS_KEY=A1b2C3d4E5...
OPENAI_API_KEY=sk-proj-A1b2C3...
TELEGRAM_BOT_TOKEN=1234567890:ABCdef...
TELEGRAM_CHAT_ID=123456789
```

Save: `Ctrl+X`, then `Y`, then `Enter`

### Step 5: Test & Run!

```bash
# Test your setup
source venv/bin/activate
python3 test_setup.py

# If all tests pass, run it!
python3 voice_nightlight.py
```

## 🎤 First Test

1. Make sure your mic is plugged in (or headphones)
2. Say: **"Porcupine"** clearly
3. You should see: `🎤 Wake word detected!`
4. Say something: "Remember to buy milk tomorrow"
5. Press `Ctrl+C` to stop recording
6. Wait 5-10 seconds for transcription
7. Check your Telegram! 📱

## ❓ Troubleshooting

### "No audio device found"
```bash
# Check if mic is connected
arecord -l

# Test recording
arecord -d 5 test.wav
aplay test.wav
```

### "Invalid access key"
- Double-check you copied the FULL key from Picovoice
- Make sure no extra spaces in `.env` file

### "OpenAI API error"
- Check your API key is correct
- Verify you have credits: https://platform.openai.com/usage
- New accounts get $5 free

### Not receiving Telegram messages
- Did you start a chat with your bot?
- Check chat ID is correct (just numbers, no spaces)
- Bot token should be very long (45+ characters)

## 💡 Usage Tips

**For tonight:**
- Place Pi near your bed (1-2 meters)
- Say "Porcupine" to start recording
- Speak naturally
- Press Ctrl+C or say "stop recording"
- Check Telegram in the morning!

**Wake words:**
- "Porcupine" - easier to say
- "Jarvis" - sounds cooler

## 📱 Delivery Options

**Using Telegram** (recommended):
- Instant notification
- Works on any phone
- Easy to copy/paste notes

**Using Email** (alternative):
- Add email settings to `.env`:
```
SMTP_USER=your.email@gmail.com
SMTP_PASSWORD=your_app_password
```
- For Gmail: Need to create App Password
- Messages might be delayed or in spam

## 🔄 Run Automatically on Boot

Once it works well:
```bash
chmod +x setup_autostart.sh
sudo ./setup_autostart.sh
sudo systemctl start voice-nightlight
```

Now it starts when Pi boots!

## 📊 Costs

- **Picovoice**: Free (1 wake word)
- **OpenAI Whisper**: ~€0.006/minute
  - 5 min/night = €0.03/night = €1/month
- **Telegram**: Free
- **Total**: ~€1/month

## 🛒 Next Steps

1. **Order better mic**: The USB one you found is perfect (€15)
2. **Test for a week**: Make sure it's useful
3. **Automate it**: Set up autostart
4. **Add nightlight**: USB LED strip (€8)
5. **3D print case**: Make it look nice

## 🎯 Success Checklist

- [ ] All files copied to Pi
- [ ] Installation completed
- [ ] API keys configured
- [ ] Test script passed
- [ ] Microphone working
- [ ] Wake word detected
- [ ] Recording works
- [ ] Transcription received
- [ ] Telegram message delivered
- [ ] Used it for one night
- [ ] Actually helpful!

---

**Need help?** Check the full README.md for detailed troubleshooting.

**Working perfectly?** Order that USB mic and make it permanent!
