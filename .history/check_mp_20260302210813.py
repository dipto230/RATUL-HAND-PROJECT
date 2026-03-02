import mediapipe

print("MediaPipe location:", mediapipe.__file__)
print("MediaPipe version:", mediapipe.__version__)
print("Has solutions:", hasattr(mediapipe, "solutions"))

print("\nAll attributes:")
print(dir(mediapipe))