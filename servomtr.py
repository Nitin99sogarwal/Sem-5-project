

import cv2
import face_recognition
import requests
import os

ESP_IP = "http://10.48.150.131"

def send(cmd):
    try:
        requests.get(f"{ESP_IP}/gate?cmd={cmd}", timeout=1)
        print("Sent:", cmd)
    except:
        print("ESP unreachable")

# Load family
# Load family
known_faces = []
known_names = []

folder = "family"
for f in os.listdir(folder):
    path = f"{folder}/{f}"

    # Load image
    img = face_recognition.load_image_file(path)

    # Try to extract face
    encs = face_recognition.face_encodings(img)

    # If no face found → skip
    if len(encs) == 0:
        print(f"[WARNING] No face detected in: {f} (Skipping)")
        continue

    # Add the encoding
    enc = encs[0]
    known_faces.append(enc)
    known_names.append(f.split(".")[0])

# print("Loaded faces:", known_names)


cap = cv2.VideoCapture(0)

frame_count = 0
name_to_show = "Detecting..."

while True:
    ret, frame = cap.read()
    small = cv2.resize(frame, (0,0), fx=0.25, fy=0.25)  # 4x faster
    rgb_small = small[:, :, ::-1]

    # Process every 8th frame
    if frame_count % 8 == 0:
        faces = face_recognition.face_locations(rgb_small)
        encs = face_recognition.face_encodings(rgb_small, faces)

        if len(encs) == 0:
            name_to_show = "No Person"
            send(0)
        else:
            for enc in encs:
                matches = face_recognition.compare_faces(known_faces, enc)
                name = "Unknown"
                if True in matches:
                    name = known_names[matches.index(True)]
                
                name_to_show = name
                
                if name != "Unknown":
                    send(1)
                else:
                    send(0)

    frame_count += 1

    # Show name on normal size frame
    cv2.putText(frame, name_to_show, (30,40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    cv2.imshow("Camera Preview", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()



# brown=G,red=3v,yellow=D4