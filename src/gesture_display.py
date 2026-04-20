from PIL import Image, ImageTk
import tkinter as tk
import os
import webbrowser


def show_gesture(image_path, emotion, gesture_text):
    if not os.path.exists(image_path):
        print("Gesture file not found:", image_path)
        return

    try:
        #  If running inside Tkinter (GUI available)
        if tk._default_root is not None:

            window = tk.Toplevel()
            window.title(f"{emotion.capitalize()} Gesture")

            label = tk.Label(window)
            label.pack()

            gif = Image.open(image_path)

            frames = []
            try:
                while True:
                    frame = ImageTk.PhotoImage(gif.copy().convert("RGBA"))
                    frames.append(frame)
                    gif.seek(len(frames))
            except EOFError:
                pass

            def update(index):
                frame = frames[index]
                label.config(image=frame)
                window.after(100, update, (index + 1) % len(frames))

            update(0)

            text_label = tk.Label(window, text=gesture_text, font=("Segoe UI", 12))
            text_label.pack(pady=5)

        # 🔥 If running in CLI (no GUI)
        else:
            print(f"Opening gesture externally: {gesture_text}")

            # proper absolute file path
            abs_path = os.path.abspath(image_path)
            webbrowser.open(f"file://{abs_path}")

    except Exception as e:
        print("Error displaying gesture:", e)