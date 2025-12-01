import cv2
import numpy as np

# Load the jewelry image (ensure it has transparency)
jewel_img = cv2.imread('jewel.png', cv2.IMREAD_UNCHANGED)

def overlay_image_alpha(background, overlay, position):
    x, y = position
    h, w = overlay.shape[:2]

    if y + h > background.shape[0] or x + w > background.shape[1]:
        return background  # Don't draw if it goes outside frame

    # Separate channels
    overlay_rgb = overlay[:, :, :3]
    alpha_mask = overlay[:, :, 3] / 255.0

    for c in range(3):  # RGB channels
        background[y:y+h, x:x+w, c] = (
            (1.0 - alpha_mask) * background[y:y+h, x:x+w, c] +
            alpha_mask * overlay_rgb[:, :, c]
        )

    return background

# Open webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)  # Mirror image for natural feel

    # Resize jewel image
    jewel_resized = cv2.resize(jewel_img, (100, 100))

    # You can tweak this position manually
    position = (250, 150)

    frame = overlay_image_alpha(frame, jewel_resized, position)

    cv2.imshow("Virtual Jewelry Try-On", frame)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
