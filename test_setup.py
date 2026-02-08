#!/usr/bin/env python3
"""
Voice Nightlight - Test Script
Tests all components before full deployment
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

def test_environment():
    """Test that .env file exists and has required keys"""
    print("🔍 Testing environment configuration...")
    
    if not Path('.env').exists():
        print("❌ .env file not found!")
        print("   Copy .env.example to .env and add your API keys")
        return False
    
    load_dotenv()
    
    checks = {
        'PICOVOICE_ACCESS_KEY': os.getenv('PICOVOICE_ACCESS_KEY'),
        'OPENAI_API_KEY': os.getenv('OPENAI_API_KEY'),
    }
    
    all_ok = True
    for key, value in checks.items():
        if value and 'your_' not in value:
            print(f"  ✅ {key}: configured")
        else:
            print(f"  ❌ {key}: missing or not configured")
            all_ok = False
    
    # Optional keys
    telegram_token = os.getenv('TELEGRAM_BOT_TOKEN')
    telegram_chat = os.getenv('TELEGRAM_CHAT_ID')
    
    if telegram_token and telegram_chat and 'your_' not in telegram_token:
        print(f"  ✅ Telegram: configured")
    else:
        print(f"  ⚠️  Telegram: not configured (optional)")
    
    return all_ok


def test_audio():
    """Test PyAudio and microphone"""
    print("\n🔍 Testing audio system...")
    
    try:
        import pyaudio
        pa = pyaudio.PyAudio()
        
        # List audio devices
        device_count = pa.get_device_count()
        print(f"  ℹ️  Found {device_count} audio devices")
        
        # Find input devices
        input_devices = []
        for i in range(device_count):
            info = pa.get_device_info_by_index(i)
            if info['maxInputChannels'] > 0:
                input_devices.append({
                    'index': i,
                    'name': info['name'],
                    'channels': info['maxInputChannels'],
                    'rate': int(info['defaultSampleRate'])
                })
        
        if input_devices:
            print(f"  ✅ Found {len(input_devices)} input device(s):")
            for dev in input_devices:
                print(f"     - {dev['name']} ({dev['channels']} ch, {dev['rate']} Hz)")
        else:
            print("  ❌ No input devices found!")
            pa.terminate()
            return False
        
        pa.terminate()
        return True
        
    except ImportError:
        print("  ❌ PyAudio not installed")
        print("     Run: pip install pyaudio")
        return False
    except Exception as e:
        print(f"  ❌ Audio error: {e}")
        return False


def test_porcupine():
    """Test Porcupine wake word detection"""
    print("\n🔍 Testing Porcupine wake word...")
    
    try:
        import pvporcupine
        load_dotenv()
        
        access_key = os.getenv('PICOVOICE_ACCESS_KEY')
        if not access_key or 'your_' in access_key:
            print("  ❌ Picovoice access key not configured")
            return False
        
        porcupine = pvporcupine.create(
            access_key=access_key,
            keywords=['porcupine']
        )
        
        print(f"  ✅ Porcupine initialized")
        print(f"     Wake word: 'porcupine'")
        print(f"     Frame length: {porcupine.frame_length}")
        print(f"     Sample rate: {porcupine.sample_rate} Hz")
        
        porcupine.delete()
        return True
        
    except ImportError:
        print("  ❌ Porcupine not installed")
        print("     Run: pip install pvporcupine")
        return False
    except Exception as e:
        print(f"  ❌ Porcupine error: {e}")
        print("     Check your access key at https://console.picovoice.ai/")
        return False


def test_openai():
    """Test OpenAI API connection"""
    print("\n🔍 Testing OpenAI API...")
    
    try:
        from openai import OpenAI
        load_dotenv()
        
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key or 'your_' in api_key:
            print("  ❌ OpenAI API key not configured")
            return False
        
        client = OpenAI(api_key=api_key)
        
        # Test with a simple API call
        models = client.models.list()
        print(f"  ✅ OpenAI API connected")
        print(f"     API key is valid")
        
        return True
        
    except ImportError:
        print("  ❌ OpenAI library not installed")
        print("     Run: pip install openai")
        return False
    except Exception as e:
        print(f"  ❌ OpenAI API error: {e}")
        print("     Check your API key at https://platform.openai.com/api-keys")
        return False


def test_telegram():
    """Test Telegram bot configuration"""
    print("\n🔍 Testing Telegram bot...")
    
    try:
        import requests
        load_dotenv()
        
        token = os.getenv('TELEGRAM_BOT_TOKEN')
        chat_id = os.getenv('TELEGRAM_CHAT_ID')
        
        if not token or not chat_id or 'your_' in token:
            print("  ⚠️  Telegram not configured (optional)")
            return True  # Not an error, just optional
        
        # Test bot
        url = f"https://api.telegram.org/bot{token}/getMe"
        response = requests.get(url)
        
        if response.status_code == 200:
            bot_info = response.json()
            if bot_info['ok']:
                bot_name = bot_info['result']['first_name']
                bot_username = bot_info['result']['username']
                print(f"  ✅ Telegram bot connected")
                print(f"     Bot: @{bot_username} ({bot_name})")
                print(f"     Chat ID: {chat_id}")
                return True
        
        print(f"  ❌ Telegram bot error: {response.text}")
        return False
        
    except ImportError:
        print("  ❌ Requests library not installed")
        return False
    except Exception as e:
        print(f"  ❌ Telegram error: {e}")
        return False


def main():
    """Run all tests"""
    print("=" * 60)
    print("🌙 Voice Nightlight - System Test")
    print("=" * 60)
    
    results = {
        'Environment': test_environment(),
        'Audio': test_audio(),
        'Porcupine': test_porcupine(),
        'OpenAI': test_openai(),
        'Telegram': test_telegram(),
    }
    
    print("\n" + "=" * 60)
    print("📊 Test Results")
    print("=" * 60)
    
    for test_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} - {test_name}")
    
    all_critical_passed = results['Environment'] and results['Audio'] and \
                          results['Porcupine'] and results['OpenAI']
    
    print("\n" + "=" * 60)
    if all_critical_passed:
        print("✅ All critical tests passed!")
        print("🚀 Ready to run: python3 voice_nightlight.py")
    else:
        print("❌ Some tests failed - fix errors before running")
        print("📖 Check README.md for troubleshooting")
    print("=" * 60)
    
    return 0 if all_critical_passed else 1


if __name__ == "__main__":
    sys.exit(main())
