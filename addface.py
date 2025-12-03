# import cv2
# import os

# save_path = "family"

# if not os.path.exists(save_path):
#     os.makedirs(save_path)

# name = input("Enter family member name: ")
# filename = f"{save_path}/{name}.jpg"

# cap = cv2.VideoCapture(0)

# print("Camera starting... Press SPACE to capture")

# while True:
#     ret, frame = cap.read()
#     cv2.imshow("Capture Image", frame)

#     key = cv2.waitKey(1)
#     if key == 32:   # SPACE key
#         cv2.imwrite(filename, frame)
#         print(f"Saved as {filename}")
#         break

# cap.release()
# cv2.destroyAllWindows()




import cv2
import os
import face_recognition

save_path = "family"

if not os.path.exists(save_path):
    os.makedirs(save_path)

name = input("Enter family member name: ")
filename = f"{save_path}/{name}.jpg"

# -------------------------------
# Load all existing family faces
# -------------------------------
known_encodings = []

for file in os.listdir(save_path):
    file_path = os.path.join(save_path, file)

    # Load face only if image file
    try:
        img = face_recognition.load_image_file(file_path)
        enc = face_recognition.face_encodings(img)[0]
        known_encodings.append(enc)
    except:
        pass

cap = cv2.VideoCapture(0)
print("Camera started... Press SPACE to capture")

while True:
    ret, frame = cap.read()
    cv2.imshow("Add Face", frame)

    key = cv2.waitKey(1)
    if key == 32:  # SPACE key pressed
        # Encode new face
        rgb = frame[:, :, ::-1]
        new_faces = face_recognition.face_encodings(rgb)

        if len(new_faces) == 0:
            print("❌ No face found! Try again.")
            continue

        new_enc = new_faces[0]

        # -------------------------------
        # Duplicate FACE CHECK
        # -------------------------------
        is_duplicate = False

        for old_enc in known_encodings:
            match = face_recognition.compare_faces([old_enc], new_enc, tolerance=0.45)
            if match[0]:
                is_duplicate = True
                break
        
        if is_duplicate:
            print("❌ Duplicate Face Detected! This person already exists.")
        else:
            cv2.imwrite(filename, frame)
            print(f"✔ New Face Added Successfully as {filename}")
        
        break

cap.release()
cv2.destroyAllWindows()
