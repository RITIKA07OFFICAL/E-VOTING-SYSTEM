# import cv2
# import os

# def register_face(username):
#     cam = cv2.VideoCapture(0)
#     ret, frame = cam.read()
    
#     if not os.path.exists("faces"):
#         os.makedirs("faces")

#     cv2.imwrite(f"faces/{username}.jpg", frame)
#     cam.release()
#     return True


# def verify_face(username):
#     cam = cv2.VideoCapture(0)
#     ret, frame = cam.read()
#     cam.release()

#     stored_path = f"faces/{username}.jpg"

#     if not os.path.exists(stored_path):
#         return False

#     stored_img = cv2.imread(stored_path)

#     # Simple comparison (basic version)
#     diff = abs(stored_img.astype("int") - frame.astype("int")).mean()

#     if diff < 50:
#         return True
#     else:
#         return 

import cv2
import os
import numpy as np

FACES_DIR = "faces"

if not os.path.exists(FACES_DIR):
    os.makedirs(FACES_DIR)
# ---------------- CAPTURE FACE ----------------
def capture_face():
    cam = cv2.VideoCapture(0)
    ret, frame = cam.read()
    cam.release()
    return frame


# ---------------- COMPARE FACES ----------------
def is_same_face(img1, img2, threshold=50):
    diff = np.mean(np.abs(img1.astype("float") - img2.astype("float")))
    return diff < threshold


# ---------------- CHECK FACE EXISTS ----------------
def face_exists(new_face):
    for file in os.listdir(FACES_DIR):
        path = os.path.join(FACES_DIR, file)
        existing_face = cv2.imread(path)

        if existing_face is not None:
            if is_same_face(new_face, existing_face):
                return True
    return False


# ---------------- REGISTER FACE ----------------
def register_face(username):
    new_face = capture_face()

    if new_face is None:
        return False, "Camera error"

    # 🚨 Check if face already exists
    if face_exists(new_face):
        return False, "Face already registered!"

    cv2.imwrite(f"{FACES_DIR}/{username}.jpg", new_face)
    return True, "Face registered successfully"


# ---------------- VERIFY FACE ----------------
def verify_face(username):
    stored_path = f"{FACES_DIR}/{username}.jpg"

    if not os.path.exists(stored_path):
        return False

    stored_face = cv2.imread(stored_path)
    new_face = capture_face()

    if new_face is None:
        return False

    return is_same_face(stored_face, new_face)