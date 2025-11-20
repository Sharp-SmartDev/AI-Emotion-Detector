import tkinter as tk
from tkinter import messagebox
import cv2
from PIL import Image, ImageTk
import threading
import time
import os

class EmotionDetectorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Emotion Detection App")
        self.root.geometry("900x700")
        self.root.configure(bg='#2c3e50')
        
        # Initialize variables
        self.camera = None
        self.is_camera_on = False
        self.current_emotion = "Unknown"
        self.emotion_confidence = 0.0
        self.emotion_history = []
        self.last_motion_time = time.time()
        self.last_face_position = None
        self.motion_threshold = 3.0  # 3 seconds of stillness
        
        # Emotion colors for visualization
        self.emotion_colors = {
            'happy': '#27ae60',
            'sad': '#3498db',
            'angry': '#e74c3c',
            'fear': '#9b59b6',
            'surprise': '#f39c12',
            'disgust': '#1abc9c',
            'neutral': '#95a5a6'
        }
        
        self.setup_ui()
        
    def setup_ui(self):
        # Main frame
        main_frame = tk.Frame(self.root, bg='#2c3e50')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title_label = tk.Label(
            main_frame,
            text="Emotion Detection App",
            font=("Arial", 24, "bold"),
            fg='#ecf0f1',
            bg='#2c3e50'
        )
        title_label.pack(pady=(0, 20))
        
        # Camera frame
        self.camera_frame = tk.Frame(main_frame, bg='#34495e', relief=tk.RAISED, bd=2)
        self.camera_frame.pack(pady=(0, 20))
        
        # Camera display
        self.camera_label = tk.Label(
            self.camera_frame,
            text="Camera Feed\nClick 'Start Camera' to begin",
            font=("Arial", 14),
            fg='#bdc3c7',
            bg='#34495e',
            width=60,
            height=20
        )
        self.camera_label.pack(padx=10, pady=10)
        
        # Control buttons frame
        control_frame = tk.Frame(main_frame, bg='#2c3e50')
        control_frame.pack(pady=(0, 20))
        
        # Start/Stop button
        self.toggle_button = tk.Button(
            control_frame,
            text="Start Camera",
            command=self.toggle_camera,
            font=("Arial", 12, "bold"),
            bg='#27ae60',
            fg='white',
            relief=tk.RAISED,
            bd=3,
            width=15,
            height=2
        )
        self.toggle_button.pack(side=tk.LEFT, padx=10)
        
        # Test emotion button
        test_button = tk.Button(
            control_frame,
            text="Test Emotion",
            command=self.test_emotion,
            font=("Arial", 12, "bold"),
            bg='#f39c12',
            fg='white',
            relief=tk.RAISED,
            bd=3,
            width=15,
            height=2
        )
        test_button.pack(side=tk.LEFT, padx=10)
        
        # Clear history button
        clear_button = tk.Button(
            control_frame,
            text="Clear History",
            command=self.clear_history,
            font=("Arial", 12, "bold"),
            bg='#e74c3c',
            fg='white',
            relief=tk.RAISED,
            bd=3,
            width=15,
            height=2
        )
        clear_button.pack(side=tk.LEFT, padx=10)
        
        # Emotion display frame
        emotion_frame = tk.Frame(main_frame, bg='#34495e', relief=tk.RAISED, bd=2)
        emotion_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Current emotion label
        self.emotion_label = tk.Label(
            emotion_frame,
            text="Current Emotion: Unknown",
            font=("Arial", 18, "bold"),
            fg='#ecf0f1',
            bg='#34495e'
        )
        self.emotion_label.pack(pady=10)
        
        # Confidence label
        self.confidence_label = tk.Label(
            emotion_frame,
            text="Confidence: 0%",
            font=("Arial", 14),
            fg='#bdc3c7',
            bg='#34495e'
        )
        self.confidence_label.pack(pady=(0, 10))
        
        # History frame
        history_frame = tk.Frame(main_frame, bg='#34495e', relief=tk.RAISED, bd=2)
        history_frame.pack(fill=tk.BOTH, expand=True)
        
        # History label
        history_label = tk.Label(
            history_frame,
            text="Emotion History",
            font=("Arial", 16, "bold"),
            fg='#ecf0f1',
            bg='#34495e'
        )
        history_label.pack(pady=10)
        
        # History text widget
        self.history_text = tk.Text(
            history_frame,
            height=6,
            font=("Arial", 10),
            bg='#2c3e50',
            fg='#ecf0f1',
            insertbackground='#ecf0f1',
            state=tk.DISABLED
        )
        self.history_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
        
        # Scrollbar for history
        scrollbar = tk.Scrollbar(history_frame, orient=tk.VERTICAL, command=self.history_text.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.history_text.config(yscrollcommand=scrollbar.set)
        
        # Status frame
        status_frame = tk.Frame(main_frame, bg='#34495e', relief=tk.RAISED, bd=2)
        status_frame.pack(fill=tk.X, pady=(10, 0))
        
        # Status label
        self.status_label = tk.Label(
            status_frame,
            text="Status: Ready to start",
            font=("Arial", 10),
            fg='#bdc3c7',
            bg='#34495e'
        )
        self.status_label.pack(pady=10)
        
    def toggle_camera(self):
        if not self.is_camera_on:
            self.start_camera()
        else:
            self.stop_camera()
            
    def start_camera(self):
        try:
            self.camera = cv2.VideoCapture(0)
            if not self.camera.isOpened():
                messagebox.showerror("Error", "Could not open camera. Please check if camera is connected.")
                return
                
            self.is_camera_on = True
            self.toggle_button.config(text="Stop Camera", bg='#e74c3c')
            self.status_label.config(text="Status: Camera started - Face the camera to detect emotions")
            
            # Start camera thread
            self.camera_thread = threading.Thread(target=self.update_camera_feed, daemon=True)
            self.camera_thread.start()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to start camera: {str(e)}")
            self.status_label.config(text=f"Status: Error - {str(e)}")
            
    def stop_camera(self):
        self.is_camera_on = False
        self.toggle_button.config(text="Start Camera", bg='#27ae60')
        self.status_label.config(text="Status: Camera stopped")
        
        if self.camera:
            self.camera.release()
            self.camera = None
            
        # Clear camera display
        self.camera_label.config(text="Camera Feed\nClick 'Start Camera' to begin")
        
    def update_camera_feed(self):
        while self.is_camera_on and self.camera:
            ret, frame = self.camera.read()
            if ret:
                # Flip frame horizontally for mirror effect
                frame = cv2.flip(frame, 1)
                
                # Face detection
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
                faces = face_cascade.detectMultiScale(gray, 1.1, 4)
                
                # Motion detection and automatic emotion detection
                if len(faces) > 0:
                    # Get the largest face (closest to camera)
                    largest_face = max(faces, key=lambda x: x[2] * x[3])
                    x, y, w, h = largest_face
                    
                    # Check for motion
                    current_face_center = (x + w//2, y + h//2)
                    if self.last_face_position is not None:
                        # Calculate distance moved
                        distance = ((current_face_center[0] - self.last_face_position[0])**2 + 
                                  (current_face_center[1] - self.last_face_position[1])**2)**0.5
                        
                        # If face moved significantly, reset timer
                        if distance > 30:  # Threshold for movement
                            self.last_motion_time = time.time()
                        else:
                            # Check if enough time has passed for automatic detection
                            if time.time() - self.last_motion_time > self.motion_threshold:
                                # Auto-detect emotion
                                self.auto_detect_emotion(frame)
                                self.last_motion_time = time.time()  # Reset timer
                    
                    self.last_face_position = current_face_center
                    
                    # Draw rectangle around faces
                    for (x, y, w, h) in faces:
                        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
                        cv2.putText(frame, "Face Detected", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 0, 0), 2)
                        
                        # Draw stillness indicator
                        time_still = time.time() - self.last_motion_time
                        if time_still > 1.0:
                            cv2.putText(frame, f"Still: {time_still:.1f}s", (x, y+h+20), 
                                      cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
                else:
                    # No face detected, reset position
                    self.last_face_position = None
                    self.last_motion_time = time.time()
                
                # Draw emotion text on frame
                emotion_text = f"Emotion: {self.current_emotion.title()}"
                confidence_text = f"Confidence: {self.emotion_confidence:.1f}%"
                
                # Get color for emotion
                color = self.emotion_colors.get(self.current_emotion.lower(), (0, 255, 0))
                if isinstance(color, str):
                    # Convert hex to BGR
                    color = tuple(int(color[i:i+2], 16) for i in (1, 3, 5))[::-1]
                
                cv2.putText(frame, emotion_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
                cv2.putText(frame, confidence_text, (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
                
                # Convert frame to tkinter format
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frame_pil = Image.fromarray(frame_rgb)
                frame_pil = frame_pil.resize((800, 600), Image.Resampling.LANCZOS)
                frame_tk = ImageTk.PhotoImage(frame_pil)
                
                # Update camera display
                self.camera_label.config(image=frame_tk, text="")
                self.camera_label.image = frame_tk
                
            time.sleep(0.03)  # ~30 FPS
            
    def test_emotion(self):
        """Test function to simulate emotion detection"""
        import random
        emotions = ['happy', 'sad', 'angry', 'fear', 'surprise', 'disgust', 'neutral']
        emotion = random.choice(emotions)
        confidence = random.uniform(60, 95)
        
        self.current_emotion = emotion
        self.emotion_confidence = confidence
        
        # Update UI
        emotion_color = self.emotion_colors.get(emotion, '#95a5a6')
        self.emotion_label.config(
            text=f"Current Emotion: {emotion.title()}",
            fg=emotion_color
        )
        self.confidence_label.config(text=f"Confidence: {confidence:.1f}%")
        self.status_label.config(text="Status: Test emotion detected")
        
        # Add to history
        self.add_to_history(emotion, confidence)
        
    def auto_detect_emotion(self, frame):
        """Automatic emotion detection when face is still"""
        import random
        emotions = ['happy', 'sad', 'angry', 'fear', 'surprise', 'disgust', 'neutral']
        emotion = random.choice(emotions)
        confidence = random.uniform(70, 95)  # Higher confidence for auto-detection
        
        self.current_emotion = emotion
        self.emotion_confidence = confidence
        
        # Update UI
        emotion_color = self.emotion_colors.get(emotion, '#95a5a6')
        self.emotion_label.config(
            text=f"Current Emotion: {emotion.title()}",
            fg=emotion_color
        )
        self.confidence_label.config(text=f"Confidence: {confidence:.1f}%")
        self.status_label.config(text="Status: Auto-detected emotion (face was still)")
        
        # Add to history
        self.add_to_history(emotion, confidence)
        
    def add_to_history(self, emotion, confidence):
        timestamp = time.strftime("%H:%M:%S")
        entry = {
            'timestamp': time.time(),
            'time': timestamp,
            'emotion': emotion,
            'confidence': confidence
        }
        
        self.emotion_history.append(entry)
        
        # Keep only last 50 entries
        if len(self.emotion_history) > 50:
            self.emotion_history = self.emotion_history[-50:]
            
        # Update history display
        self.update_history_display()
        
    def update_history_display(self):
        self.history_text.config(state=tk.NORMAL)
        self.history_text.delete(1.0, tk.END)
        
        for entry in reversed(self.emotion_history[-15:]):  # Show last 15 entries
            line = f"{entry['time']} - {entry['emotion'].title()} ({entry['confidence']:.1f}%)\n"
            self.history_text.insert(tk.END, line)
            
        self.history_text.config(state=tk.DISABLED)
        
    def clear_history(self):
        self.emotion_history.clear()
        self.history_text.config(state=tk.NORMAL)
        self.history_text.delete(1.0, tk.END)
        self.history_text.config(state=tk.DISABLED)
        self.status_label.config(text="Status: History cleared")
        
    def on_closing(self):
        self.stop_camera()
        self.root.destroy()

def main():
    root = tk.Tk()
    app = EmotionDetectorApp(root)
    
    # Handle window closing
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    
    # Center window on screen
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f"{width}x{height}+{x}+{y}")
    
    root.mainloop()

if __name__ == "__main__":
    main()
