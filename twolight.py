import speech_recognition as sr
import requests

ESP_IP = "http://10.48.150.131"
# ESP_IP = "http://10.68.100.131"

# " \
# ""   # ESP8266 IP

def send_command(cmd):
    try:
        url = f"{ESP_IP}/{cmd}"
        r = requests.get(url, timeout=5)
        print(f"[✓] Sent {cmd} | Status:", r.status_code)
    except:
        print("✗ Could not connect to ESP8266")


# --- INTENT DETECTION FOR 2 LIGHTS ---
def detect_intent(text):
    text = text.lower()

    # ----- LIGHT 1 -----
    if "light" in text and ("1" in text or "one" in text or "first" in text):
        if "on" in text:
            return "LIGHT1ON"
        if "off" in text:
            return "LIGHT1OFF"

    # ----- LIGHT 2 -----
    if "light" in text and ("2" in text or "two" in text or "second" in text):
        if "on" in text:
            return "LIGHT2ON"
        if "off" in text:
            return "LIGHT2OFF"

    # ----- BOTH LIGHTS -----
    if "both" in text or "two lights" in text or "all lights" in text:
        if "on" in text:
            return "LIGHT1ON_AND_LIGHT2ON"
        if "off" in text:
            return "LIGHT1OFF_AND_LIGHT2OFF"

    return None



def live_voice_to_text():
    recognizer = sr.Recognizer()
    mic = sr.Microphone()

    print("\n🎤 Voice Control Started...\n")

    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
        print("Mic ready, speak...\n")

        while True:
            try:
                audio = recognizer.listen(source, timeout=2, phrase_time_limit=4)
                text = recognizer.recognize_google(audio).lower()
                print("You said:", text)

                intent = detect_intent(text)

                if intent == "LIGHT1ON":
                    send_command("LIGHT1ON")

                elif intent == "LIGHT1OFF":
                    send_command("LIGHT1OFF")

                elif intent == "LIGHT2ON":
                    send_command("LIGHT2ON")

                elif intent == "LIGHT2OFF":
                    send_command("LIGHT2OFF")

                elif intent == "LIGHT1ON_AND_LIGHT2ON":
                    send_command("LIGHT1ON")
                    send_command("LIGHT2ON")

                elif intent == "LIGHT1OFF_AND_LIGHT2OFF":
                    send_command("LIGHT1OFF")
                    send_command("LIGHT2OFF")

            except sr.WaitTimeoutError:
                print("Waiting...")
            except sr.UnknownValueError:
                print("Could not understand...")
            except KeyboardInterrupt:
                print("\nStopped by user.")
                break


if __name__ == "__main__":
    live_voice_to_text()
