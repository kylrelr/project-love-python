import cv2
import mediapipe as mp
NAMA = "AREK" 
PESAN = "Love You"
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=False, max_num_hands=1, min_detection_confidence=0.7)
cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, img = cap.read()
    if not success: break
    
    img = cv2.flip(img, 1) 
    h, w, _ = img.shape
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    if results.multi_hand_landmarks:
        for hand_lms in results.multi_hand_landmarks:
            index_finger = hand_lms.landmark[8]
            cx, cy = int(index_finger.x * w), int(index_finger.y * h)
            cv2.circle(img, (cx, cy), 30, (0, 0, 255), -1)
            cv2.putText(img, NAMA, (cx - 100, cy - 70), 
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
            cv2.putText(img, PESAN, (cx - 60, cy - 45), 
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
    cv2.imshow("Efek Jari", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
            break
cap.release()
cv2.destroyAllWindows()