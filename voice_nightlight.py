#!/usr/bin/env python3
"""
Voice Recording Nightlight (Veilleuse)
MVP for Raspberry Pi 4

Records voice notes at night with wake word activation.
Transcribes and sends to your phone the next morning.
"""

import os
import sys
import time
import wave
import struct
import pyaudio
import pvporcupine
from datetime import datetime
from openai import OpenAI
import requests
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class VoiceNightlight:
    def __init__(self):
        """Initialize the voice nightlight system"""
        self.porcupine = None
        self.pa = None
        self.audio_stream = None
        
        # Configuration
        self.RATE = 16000
        self.CHANNELS = 1
        self.CHUNK = 512
        self.FORMAT = pyaudio.paInt16
        
        # API keys from environment
        self.picovoice_key = os.getenv('PICOVOICE_ACCESS_KEY')
        self.openai_key = os.getenv('OPENAI_API_KEY')
        self.telegram_token = os.getenv('TELEGRAM_BOT_TOKEN')
        self.telegram_chat_id = os.getenv('TELEGRAM_CHAT_ID')
        
        # Recording settings
        self.recordings_dir = Path("recordings")
        self.recordings_dir.mkdir(exist_ok=True)
        
        # Wake/sleep words
        self.wake_keywords = ['porcupine', 'jarvis']  # Available free keywords
        self.stop_phrases = ['stop recording', 'stop', 'done', 'finish']
        
        print("🌙 Voice Nightlight initializing...")
        self._validate_config()
        
    def _validate_config(self):
        """Check that all required API keys are present"""
        if not self.picovoice_key:
            print("⚠️  Warning: PICOVOICE_ACCESS_KEY not set. Get free key at https://console.picovoice.ai/")
        if not self.openai_key:
            print("⚠️  Warning: OPENAI_API_KEY not set")
        if not self.telegram_token or not self.telegram_chat_id:
            print("⚠️  Warning: Telegram credentials not set (optional)")
    
    def initialize_audio(self):
        """Set up Porcupine wake word detection and PyAudio"""
        try:
            # Initialize Porcupine with default wake word
            self.porcupine = pvporcupine.create(
                access_key=self.picovoice_key,
                keywords=self.wake_keywords
            )
            
            # Initialize PyAudio
            self.pa = pyaudio.PyAudio()
            
            # Open audio stream
            self.audio_stream = self.pa.open(
                rate=self.RATE,
                channels=self.CHANNELS,
                format=self.FORMAT,
                input=True,
                frames_per_buffer=self.porcupine.frame_length
            )
            
            print(f"✅ Audio initialized (Wake words: {', '.join(self.wake_keywords)})")
            return True
            
        except Exception as e:
            print(f"❌ Failed to initialize audio: {e}")
            return False
    
    def listen_for_wake_word(self):
        """Listen for wake word activation"""
        print(f"\n👂 Listening for wake word: '{self.wake_keywords[0]}'...")
        
        try:
            while True:
                pcm = self.audio_stream.read(self.porcupine.frame_length, exception_on_overflow=False)
                pcm = struct.unpack_from("h" * self.porcupine.frame_length, pcm)
                
                keyword_index = self.porcupine.process(pcm)
                
                if keyword_index >= 0:
                    print(f"\n🎤 Wake word detected! Recording started...")
                    return True
                    
        except KeyboardInterrupt:
            return False
    
    def record_until_stop(self, max_duration=300):
        """
        Record audio until stop phrase or max duration
        max_duration in seconds (default 5 minutes)
        """
        print(f"🔴 Recording... (Say '{self.stop_phrases[0]}' to stop)")
        
        # Create new recording file
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = self.recordings_dir / f"recording_{timestamp}.wav"
        
        # Open WAV file for writing
        wf = wave.open(str(filename), 'wb')
        wf.setnchannels(self.CHANNELS)
        wf.setsampwidth(self.pa.get_sample_size(self.FORMAT))
        wf.setframerate(self.RATE)
        
        frames = []
        start_time = time.time()
        
        # Reopen stream for recording (different frame size)
        self.audio_stream.stop_stream()
        self.audio_stream.close()
        
        self.audio_stream = self.pa.open(
            rate=self.RATE,
            channels=self.CHANNELS,
            format=self.FORMAT,
            input=True,
            frames_per_buffer=self.CHUNK
        )
        
        try:
            while True:
                # Check if max duration exceeded
                if time.time() - start_time > max_duration:
                    print("\n⏱️  Max recording duration reached")
                    break
                
                # Read audio chunk
                data = self.audio_stream.read(self.CHUNK, exception_on_overflow=False)
                frames.append(data)
                
                # Simple voice activity detection (optional)
                # You could add stop phrase detection here with Vosk
                # For MVP, we'll use a simpler approach
                
        except KeyboardInterrupt:
            print("\n⏹️  Recording stopped by user")
        
        # Write all frames to file
        wf.writeframes(b''.join(frames))
        wf.close()
        
        duration = time.time() - start_time
        print(f"✅ Recording saved: {filename} ({duration:.1f}s)")
        
        return filename
    
    def transcribe_audio(self, audio_file):
        """Transcribe audio using OpenAI Whisper API"""
        print(f"\n📝 Transcribing audio...")
        
        try:
            client = OpenAI(api_key=self.openai_key)
            
            with open(audio_file, "rb") as f:
                transcript = client.audio.transcriptions.create(
                    model="whisper-1",
                    file=f,
                    language="fr"  # Change to "en" for English
                )
            
            text = transcript.text
            print(f"✅ Transcription complete ({len(text)} characters)")
            return text
            
        except Exception as e:
            print(f"❌ Transcription failed: {e}")
            return None
    
    def send_to_telegram(self, text, audio_file=None):
        """Send transcription to Telegram"""
        if not self.telegram_token or not self.telegram_chat_id:
            print("⚠️  Telegram not configured, skipping...")
            return False
        
        try:
            # Send text message
            url = f"https://api.telegram.org/bot{self.telegram_token}/sendMessage"
            
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
            message = f"🌙 *Night Note* ({timestamp})\n\n{text}"
            
            response = requests.post(url, json={
                "chat_id": self.telegram_chat_id,
                "text": message,
                "parse_mode": "Markdown"
            })
            
            if response.status_code == 200:
                print("✅ Sent to Telegram")
                return True
            else:
                print(f"❌ Telegram error: {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ Failed to send to Telegram: {e}")
            return False
    
    def send_email(self, text, audio_file=None):
        """Send transcription via email (SMTP)"""
        import smtplib
        from email.mime.text import MIMEText
        from email.mime.multipart import MIMEMultipart
        
        smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
        smtp_port = int(os.getenv('SMTP_PORT', '587'))
        smtp_user = os.getenv('SMTP_USER')
        smtp_password = os.getenv('SMTP_PASSWORD')
        recipient = os.getenv('EMAIL_RECIPIENT', smtp_user)
        
        if not smtp_user or not smtp_password:
            print("⚠️  Email not configured, skipping...")
            return False
        
        try:
            # Create message
            msg = MIMEMultipart()
            msg['From'] = smtp_user
            msg['To'] = recipient
            msg['Subject'] = f"🌙 Night Note - {datetime.now().strftime('%Y-%m-%d %H:%M')}"
            
            body = f"Your voice note from last night:\n\n{text}"
            msg.attach(MIMEText(body, 'plain'))
            
            # Send email
            with smtplib.SMTP(smtp_server, smtp_port) as server:
                server.starttls()
                server.login(smtp_user, smtp_password)
                server.send_message(msg)
            
            print("✅ Sent via email")
            return True
            
        except Exception as e:
            print(f"❌ Failed to send email: {e}")
            return False
    
    def save_transcription(self, text, audio_file):
        """Save transcription to text file"""
        txt_file = audio_file.with_suffix('.txt')
        
        with open(txt_file, 'w', encoding='utf-8') as f:
            f.write(f"Recorded: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Audio: {audio_file.name}\n")
            f.write(f"\n{'='*50}\n\n")
            f.write(text)
        
        print(f"💾 Transcription saved: {txt_file}")
        return txt_file
    
    def run(self):
        """Main loop - listen, record, transcribe, send"""
        print("\n" + "="*60)
        print("🌙 VOICE NIGHTLIGHT - Ready for bedtime notes")
        print("="*60)
        
        if not self.initialize_audio():
            print("❌ Failed to start. Check audio device and API keys.")
            return
        
        try:
            while True:
                # Wait for wake word
                if not self.listen_for_wake_word():
                    break
                
                # Record until stop
                audio_file = self.record_until_stop()
                
                # Transcribe
                text = self.transcribe_audio(audio_file)
                
                if text:
                    # Save locally
                    self.save_transcription(text, audio_file)
                    
                    # Send to phone
                    self.send_to_telegram(text, audio_file)
                    # Or use email:
                    # self.send_email(text, audio_file)
                    
                    print(f"\n📱 Note delivered!\n")
                
                print("\n" + "-"*60)
                # Reset stream for wake word detection
                self.audio_stream.stop_stream()
                self.audio_stream.close()
                
                self.audio_stream = self.pa.open(
                    rate=self.RATE,
                    channels=self.CHANNELS,
                    format=self.FORMAT,
                    input=True,
                    frames_per_buffer=self.porcupine.frame_length
                )
                
        except KeyboardInterrupt:
            print("\n\n👋 Shutting down gracefully...")
        
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        if self.audio_stream:
            self.audio_stream.stop_stream()
            self.audio_stream.close()
        
        if self.pa:
            self.pa.terminate()
        
        if self.porcupine:
            self.porcupine.delete()
        
        print("🌙 Good night!")


def main():
    """Entry point"""
    nightlight = VoiceNightlight()
    nightlight.run()


if __name__ == "__main__":
    main()
