# Face Mood Detector

A small activity: **webcam → detect face → show emotion**.

- **Camera** — OpenCV  
- **Emotion** — DeepFace (happy, sad, angry, etc.)  
- **UI** — single OpenCV window (`simple_face_mood.py`)

## Quick setup

```bash
cd face_mood_detector
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt

python simple_face_mood.py
```

When you run it, a single window appears; the text on top shows the emotion.  
Press **q** in the window to close it.

## Tips

- First run may be slow while DeepFace downloads its model.
- No camera? Check that the webcam isn’t in use by another app.
- Laggy? In `simple_face_mood.py` you can increase `EMOTION_INTERVAL_FRAMES` (e.g. 25) to run emotion less often.

That’s it — just a simple activity, not a thesis project.
