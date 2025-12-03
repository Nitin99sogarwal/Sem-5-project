# import speech_recognition as sr

# def live_voice_to_text():
#     recognizer = sr.Recognizer()
#     mic = sr.Microphone()

#     print("🎤 Real-time Voice to Text Converter Started...")
#     print("Speak something! (Press Ctrl+C to stop)\n")

#     with mic as source:
#         # Adjust for ambient noise to improve accuracy
#         recognizer.adjust_for_ambient_noise(source)
#         print("✅ Microphone calibrated, start speaking...\n")

#         while True:
#             try:
#                 # Capture audio in small phrases
#                 audio = recognizer.listen(source, timeout=2, phrase_time_limit=2)

#                 # Convert speech to text using Google's Speech API
#                 text = recognizer.recognize_google(audio)
#                 print(f"🗣 You said: {text}")

#                 # Example: detect commands
#                 if "on light" in text.lower():
#                     print("💡 Detected command: Turn on light")
                
#                 elif "off light" in text.lower():
#                     print("💡 Detected command: Turn off light")

#                 elif "good morning" in text.lower():
#                     print("💡 Detected command: Turn on light")

#                 elif "good night" in text.lower():
#                     print("💡 Detected command: Turn off light")
                
#                 elif "on fan" in text.lower():
#                     print("💡 Detected command: Turn on light")
                
#                 elif "off fan" in text.lower():
#                     print("🌀 Detected command: Turn off fan")

#             except sr.WaitTimeoutError:
#                 # No speech detected in timeout period
#                 print("⏳ Waiting for your voice...")
#                 continue
#             except sr.UnknownValueError:
#                 print("❌ Could not understand, please try again...")
#             except sr.RequestError:
#                 print("⚠ Network error — check your internet connection.")
#             except KeyboardInterrupt:
#                 print("\n🛑 Stopped by user.")
#                 break

# if __name__ == "__main__":
#     live_voice_to_text()




# intend find


# import openai

# Set your API key
# openai.api_key = "your-api-key"

# # Transcribe audio using the Whisper model
# response = openai.Audio.transcribe(
# model="whisper-1",
# file=open("audio_file.mp3", "rb")
# )

# # Print the transcription
# print(response['text'])



import speech_recognition as sr
import requests

ESP_IP = "http://10.44.53.131"   # ESP IP

def send_command(command):
    try:
        r = requests.get(f"{ESP_IP}/{command.upper()}", timeout=5)
        print(f"Light turned {command.upper()} | Status:", r.status_code)
    except:
        pass


def detect_intent(text):
    words = text.split()

    # Normalize
    text = text.lower()

    # INTENT: Light ON
    if "light" in text and "on" in text:
        return "on"

    if "light" in text and "off" in text:
        return "off"
    if ("light" in words or "lights" in words) and ("on" in words or "start" in words) and ("good" in words and "morning" in words  ):
        return "on"

    # INTENT: Light OFF
    if ("light" in words or "lights" in words) and ("off" in words or "stop" in words) and ("good" in words and "night" in words):
        return "off"

    # More intelligent: partial matches

    return None



def live_voice_to_text():
    recognizer = sr.Recognizer()
    mic = sr.Microphone()

    print("Voice to Light Control Started...\n")
    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
        print("Mic ready, start speaking...")

        while True:
            try:
                audio = recognizer.listen(source, timeout=2, phrase_time_limit=4)
                text = recognizer.recognize_google(audio).lower()
                print("You said:", text)

                intent = detect_intent(text)
                if intent == "on":
                    send_command("on")
                elif intent == "off":
                    send_command("off")

            except sr.WaitTimeoutError:
                print("Waiting for your voice...")
            except sr.UnknownValueError:
                print("Could not understand...")
            except KeyboardInterrupt:
                print("Stopped by user.")
                break


live_voice_to_text()
