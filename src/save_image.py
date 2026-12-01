import cv2

cap = cv2.VideoCapture("Personal_Project/Automation_Project/Inputs/Input.mp4")

# Đọc frame đầu tiên
ret, frame = cap.read()

if ret:
    print("Kich thuoc:", frame.shape)

    # Lưu ảnh gốc
    cv2.imwrite("Personal_Project/Automation_Project/Outputs/frame.png", frame)

cap.release()