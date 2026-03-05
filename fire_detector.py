import cv2
import numpy as np
import pygame
import time
import os

# Initialize Pygame mixer for audio
pygame.mixer.init()

# Path to the alert sound file
ALERT_SOUND_PATH = "alert.mp3"

def play_alert_sound():
    """Plays the alert sound if it exists."""
    if os.path.exists(ALERT_SOUND_PATH):
        if not pygame.mixer.music.get_busy():
            pygame.mixer.music.load(ALERT_SOUND_PATH)
            pygame.mixer.music.play()
    else:
        print("ALARM! FIRE DETECTED! (Alert sound file missing)")

def detect_fire():
    # Initialize the camera
    video = cv2.VideoCapture(0)
    
    if not video.isOpened():
        print("Error: Could not open webcam.")
        return

    print("Fire detection system started...")
    print("Press 'q' to exit.")

    while True:
        ret, frame = video.read()
        if not ret:
            break

        # 1. Blur the frame to reduce noise
        blur = cv2.GaussianBlur(frame, (21, 21), 0)
        
        # 2. Convert BGR to HSV
        hsv = cv2.cvtColor(blur, cv2.COLOR_BGR2HSV)

        # 3. Define fire color range in HSV (Tightened to reduce false positives)
        # Lower: [18, 50, 50] -> [15, 100, 100] (Requires more saturation and brightness)
        lower = np.array([15, 100, 100], dtype="uint8")
        upper = np.array([35, 255, 255], dtype="uint8")

        # 4. Create a mask
        mask = cv2.inRange(hsv, lower, upper)

        # 5. Count non-zero pixels in the mask
        no_red = cv2.countNonZero(mask)
        
        # 6. Sensitivity threshold (Increased to 25000 for better reliability)
        threshold = 25000 

        if int(no_red) > threshold:
            # Fire detected
            cv2.putText(frame, "FIRE DETECTED!", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
            play_alert_sound()
            
            # Print to terminal only occasionally so it doesn't scroll infinitely
            if int(time.time()) % 2 == 0: 
                print(f"ALARM: Fire Detected! (Pixel count: {no_red})")
        else:
            # No fire detected
            pass

        # Display the windows
        cv2.imshow("Original Feed", frame)
        cv2.imshow("Fire Mask", mask)

        # Exit on 'q' key
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    video.release()
    cv2.destroyAllWindows()
    pygame.mixer.quit()

if __name__ == "__main__":
    detect_fire()
