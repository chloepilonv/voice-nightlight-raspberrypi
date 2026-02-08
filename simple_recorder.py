#!/usr/bin/env python3
"""
Voice Nightlight - Simple Version
No wake word detection - press Enter to start/stop recording
Perfect for testing without Picovoice API key
"""

import os
import sys
import time
import wave
import pyaudio
from datetime import datetime
from openai import OpenAI
import requests
from pathlib import Path
from dotenv import load_dotenv
import threading

load_dotenv()

class SimpleVoiceRecorder:
    def __init__(self):
        self.RATE = 16000
        self.CHANNELS = 1
        self.CHUNK = 1024
        self.FORMAT = pyaudio.paInt16
        
        self.openai_key = os.getenv('OPENAI_API_KEY')
        self.telegram_token = os.getenv('TELEGRAM_BOT_TOKEN')
        self.telegram_chat_id = os.getenv('TELEGRAM_CHAT_ID')
        
        self.recordings_dir = Path("recordings")
        self.recordings_dir.mkdir(exist_ok=True)
        
        self.recording = False
        self.frames = []
        
    def record_audio(self):
        """Record audio in background thread"""
        pa = pyaudio.PyAudio()
        stream = pa.open(
            rate=self.RATE,
            channels=self.CHANNELS,
            format=self.FORMAT,
            input=True,
            frames_per_buffer=self.CHUNK
        )
        
        print("🔴 Recording... Press Enter to stop.")
        
        while self.recording:
            data = stream.read(self.CHUNK, exception_on_overflow=False)
            self.frames.append(data)
        
        stream.stop_stream()
        stream.close()
        pa.terminate()
        
    def save_recording(self):
        """Save recorded audio to WAV file"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = self.recordings_dir / f"recording_{timestamp}.wav"
        
        wf = wave.open(str(filename), 'wb')
        wf.setnchannels(self.CHANNELS)
        wf.setsampwidth(pyaudio.PyAudio().get_sample_size(self.FORMAT))
        wf.setframerate(self.RATE)
        wf.writeframes(b''.join(self.frames))
        wf.close()
        
        duration = len(self.frames) * self.CHUNK / self.RATE
        print(f"✅ Saved: {filename} ({duration:.1f}s)")
        
        return filename
    
    def transcribe_audio(self, audio_file):
        """Transcribe using OpenAI Whisper"""
        if not self.openai_key:
            print("⚠️  OpenAI API key not set - skipping transcription")
            return None
            
        print("📝 Transcribing...")
        
        try:
            client = OpenAI(api_key=self.openai_key)
            with open(audio_file, "rb") as f:
                transcript = client.audio.transcriptions.create(
                    model="whisper-1",
                    file=f,
                    language="fr"  # Change to "en" for English
                )
            
            text = transcript.text
            print(f"✅ Transcription: {text[:100]}...")
            return text
            
        except Exception as e:
            print(f"❌ Transcription error: {e}")
            return None
    
    def send_to_telegram(self, text):
        """Send to Telegram"""
        if not self.telegram_token or not self.telegram_chat_id:
            print("⚠️  Telegram not configured")
            return False
            
        try:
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
            print(f"❌ Error: {e}")
            return False
    
    def run(self):
        """Main loop"""
        print("\n" + "="*60)
        print("🌙 SIMPLE VOICE RECORDER")
        print("="*60)
        print("\nPress Enter to START recording")
        print("Press Enter again to STOP recording")
        print("Press Ctrl+C to quit\n")
        
        try:
            while True:
                input("Press Enter to start recording...")
                
                # Start recording
                self.recording = True
                self.frames = []
                
                # Record in background thread
                record_thread = threading.Thread(target=self.record_audio)
                record_thread.start()
                
                # Wait for user to press Enter to stop
                input()
                
                # Stop recording
                self.recording = False
                record_thread.join()
                
                # Save and process
                if self.frames:
                    audio_file = self.save_recording()
                    
                    # Transcribe
                    text = self.transcribe_audio(audio_file)
                    
                    if text:
                        # Save transcription
                        txt_file = audio_file.with_suffix('.txt')
                        with open(txt_file, 'w', encoding='utf-8') as f:
                            f.write(text)
                        print(f"💾 Transcription saved: {txt_file}")
                        
                        # Send to Telegram
                        self.send_to_telegram(text)
                    
                    print("\n" + "-"*60 + "\n")
                else:
                    print("⚠️  No audio recorded\n")
                    
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")


def main():
    recorder = SimpleVoiceRecorder()
    recorder.run()


if __name__ == "__main__":
    main()
