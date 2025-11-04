import speech_recognition as sr

def live_voice_to_text():
    recognizer = sr.Recognizer()
    mic = sr.Microphone()

    print("🎤 Real-time Voice to Text Converter Started...")
    print("Speak something! (Press Ctrl+C to stop)\n")

    with mic as source:
        # Adjust for ambient noise to improve accuracy
        recognizer.adjust_for_ambient_noise(source)
        print("✅ Microphone calibrated, start speaking...\n")

        while True:
            try:
                # Capture audio in small phrases
                audio = recognizer.listen(source, timeout=2, phrase_time_limit=2)

                # Convert speech to text using Google's Speech API
                text = recognizer.recognize_google(audio)
                print(f"🗣 You said: {text}")

                # Example: detect commands
                if "on light" in text.lower():
                    print("💡 Detected command: Turn on light")
                
                elif "off light" in text.lower():
                    print("💡 Detected command: Turn off light")

                elif "good morning" in text.lower():
                    print("💡 Detected command: Turn on light")

                elif "good night" in text.lower():
                    print("💡 Detected command: Turn off light")
                
                elif "on fan" in text.lower():
                    print("💡 Detected command: Turn on light")
                
                elif "off fan" in text.lower():
                    print("🌀 Detected command: Turn off fan")

            except sr.WaitTimeoutError:
                # No speech detected in timeout period
                print("⏳ Waiting for your voice...")
                continue
            except sr.UnknownValueError:
                print("❌ Could not understand, please try again...")
            except sr.RequestError:
                print("⚠ Network error — check your internet connection.")
            except KeyboardInterrupt:
                print("\n🛑 Stopped by user.")
                break

if __name__ == "__main__":
    live_voice_to_text()