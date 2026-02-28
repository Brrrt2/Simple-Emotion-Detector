"""
Very simple one-file Face Mood Detector.

Uses only:
- OpenCV window for video
- DeepFace for emotion

Run:
    python simple_face_mood.py
Press 'q' in the window to quit.
"""

import cv2
from deepface import DeepFace


EMOTION_INTERVAL_FRAMES = 15  # analyze every N frames to avoid lag


def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open camera.")
        return

    frame_count = 0
    last_emotion_text = "Detecting..."

    while True:
        success, frame = cap.read()
        if not success or frame is None:
            print("Error: Could not read frame from camera.")
            break

        frame_count += 1

        # Only run emotion model every N frames (lighter on CPU)
        if frame_count % EMOTION_INTERVAL_FRAMES == 0:
            try:
                result = DeepFace.analyze(
                    frame,
                    actions=["emotion"],
                    enforce_detection=False,
                    silent=True,
                )

                if isinstance(result, list):
                    result = result[0]

                emotions = result.get("emotion", {})
                if emotions:
                    emotion, confidence = max(emotions.items(), key=lambda x: x[1])
                    last_emotion_text = f"{emotion.capitalize()} ({confidence:.1f}%)"
                else:
                    last_emotion_text = "No face detected"
            except Exception:
                # If anything goes wrong (no face, model issue, etc.), keep it simple
                last_emotion_text = "No face / error"

        # Draw emotion text on the frame
        cv2.putText(
            frame,
            f"Emotion: {last_emotion_text}",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2,
            cv2.LINE_AA,
        )

        cv2.imshow("Face Mood (press 'q' to quit)", frame)

        # Exit when user presses 'q'
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()

