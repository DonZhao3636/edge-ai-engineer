from pathlib import Path

import cv2


OUTPUT_PATH = Path("outputs/camera_frame.jpg")
camera = cv2.VideoCapture(0)

try:
    if not camera.isOpened():
        print("Error: camera could not be opened.")
    else:
        success, frame = camera.read()

        if not success:
            print("Error: camera opened, but no frame was captured.")
        else:
            height, width, channels = frame.shape

            print("Frame captured successfully!")
            print(f"Frame shape: {frame.shape}")
            print(f"Width: {width} pixels")
            print(f"Height: {height} pixels")
            print(f"Channels: {channels}")
            print(f"Data type: {frame.dtype}")
            print(f"Memory: {frame.nbytes:,} bytes")
            print(f"Top-left BGR pixel: {frame[0, 0]}")

            OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
            saved = cv2.imwrite(str(OUTPUT_PATH), frame)

            if saved:
                print(f"Image saved to {OUTPUT_PATH}")
            else:
                print("Error: image could not be saved.")

finally:
    camera.release()
    print("Camera released.")