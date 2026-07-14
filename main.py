import cv2
import mediapipe as mp
import numpy as np
from PIL import Image, ImageDraw, ImageFont

# Membuka webcam (0 = kamera utama)
cap = cv2.VideoCapture(0)

# Inisialisasi MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# Untuk menggambar titik dan garis
mp_draw = mp.solutions.drawing_utils

def is_peace_sign(hand_landmarks):

    landmarks = hand_landmarks.landmark

    index_up = landmarks[8].y < landmarks[6].y

    middle_up = landmarks[12].y < landmarks[10].y

    ring_down = landmarks[16].y > landmarks[14].y

    pinky_down = landmarks[20].y > landmarks[18].y

    return (
        index_up
        and middle_up
        and ring_down
        and pinky_down
    )

# Mengecek apakah kamera berhasil dibuka
if not cap.isOpened():
    print("Webcam tidak dapat dibuka!")
    exit()

font_title = ImageFont.truetype(
    "fonts/BebasNeue-Regular.ttf",
    55
)

font_subtitle = ImageFont.truetype(
    "fonts/Montserrat-Bold.ttf",
    40
)

def draw_promo(frame):

    img = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    draw = ImageDraw.Draw(img)

    width, height = img.size

    # -------------------------
    # Garis Atas
    # -------------------------
    draw.line(
        [(width//2-220, 120), (width//2+220, 120)],
        fill="white",
        width=3
    )

    # -------------------------
    # Judul
    # -------------------------
    # Shadow
    draw.text(
        (width//2 + 2, 172),
        "AYOO DAFTAR",
        font=font_title,
        fill=(0, 0, 0),
        anchor="mm"
    )

# Teks utama
    draw.text(
        (width//2, 170),
        "AYOO DAFTAR",
        font=font_title,
        fill=(255, 225, 52),
        anchor="mm"
    )

    # -------------------------
    # Isi
    # -------------------------
    # Shadow
    draw.text(
        (width//2 + 2, 292),
        "ILMU KOMPUTER\nUNPAK",
        font=font_subtitle,
        fill=(0, 0, 0),
        anchor="mm",
        align="center"
    )

# Teks utama
    draw.text(
        (width//2, 290),
        "ILMU KOMPUTER\nUNPAK",
        font=font_subtitle,
        fill=(255, 225, 52),
        anchor="mm",
        align="center"
    )

    # -------------------------
    # Garis Bawah
    # -------------------------
    draw.line(
        [(width//2-220, 430), (width//2+220, 430)],
        fill="white",
        width=3
    )

    return cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)

while True:

    # Membaca frame dari webcam
    ret, frame = cap.read()

    if not ret:
        print("Frame gagal dibaca.")
        break

     # Membalik tampilan agar seperti kamera selfie
    frame = cv2.flip(frame, 1)

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb_frame)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(
            frame,
            hand_landmarks,
            mp_hands.HAND_CONNECTIONS
        )

            if is_peace_sign(hand_landmarks):
                frame = cv2.GaussianBlur(
                    frame,
                    (31, 31),
                    0
                )

                frame = draw_promo(frame)

                cv2.putText(
                frame,
                "PEACE DETECTED",
                (20, 100),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255, 255, 255),
                2
            )

    # Menampilkan frame ke jendela
    cv2.putText(
    frame,
    "Workshop Unpak",
    (20, 50),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (255, 255, 255),
    2
    )

    cv2.imshow("MediaPipe Promo Camera", frame)

    # Tekan tombol Q untuk keluar
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Membersihkan resource
cap.release()
cv2.destroyAllWindows()

