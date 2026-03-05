import cv2
import numpy as np
import pygame
import time
import os
import threading

class FireDetector:
    def __init__(self, alert_sound_path="alert.mp3"):
        self.alert_sound_path = alert_sound_path
        self.is_running = False
        self.fire_detected = False
        self.threshold = 25000
        self.pixel_count = 0
        self.video = None
        self.lock = threading.Lock()
        
        # Initialize Pygame mixer for audio
        try:
            pygame.mixer.init()
        except:
            pass

    def play_alert_sound(self):
        """Plays the alert sound if it exists."""
        if os.path.exists(self.alert_sound_path):
            if not pygame.mixer.music.get_busy():
                pygame.mixer.music.load(self.alert_sound_path)
                pygame.mixer.music.play()
        else:
            print("ALARM! FIRE DETECTED! (Alert sound file missing)")

    def get_frame(self):
        """Reads a frame and performs fire detection."""
        if self.video is None or not self.video.isOpened():
            self.video = cv2.VideoCapture(0)
        
        success, frame = self.video.read()
        if not success:
            return None, False

        # 1. Blur the frame to reduce noise
        blur = cv2.GaussianBlur(frame, (21, 21), 0)
        
        # 2. Convert BGR to HSV
        hsv = cv2.cvtColor(blur, cv2.COLOR_BGR2HSV)

        # 3. Define fire color range in HSV
        lower = np.array([15, 100, 100], dtype="uint8")
        upper = np.array([35, 255, 255], dtype="uint8")

        # 4. Create a mask
        mask = cv2.inRange(hsv, lower, upper)

        # 5. Count non-zero pixels
        self.pixel_count = int(cv2.countNonZero(mask))
        
        # 6. Check against threshold
        is_fire = self.pixel_count > self.threshold
        
        with self.lock:
            self.fire_detected = is_fire

        if is_fire:
            # Add visual feedback on the frame
            cv2.putText(frame, "FIRE DETECTED!", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)
            # Add a red border
            cv2.rectangle(frame, (0,0), (frame.shape[1], frame.shape[0]), (0, 0, 255), 20)
            self.play_alert_sound()

        # Return original frame and detection status
        return frame, is_fire

    def release(self):
        if self.video:
            self.video.release()
        pygame.mixer.quit()

    def get_status(self):
        with self.lock:
            return {
                "fire_detected": self.fire_detected,
                "pixel_count": self.pixel_count,
                "threshold": self.threshold
            }
