\# Eye Blink Detection



Real-time eye blink counter using Python and OpenCV. Detects faces and eyes from a webcam feed via Haar Cascade classifiers and counts blinks as they happen.



> \*\*Note:\*\* Add a demo GIF here — it's worth more than any description. Record your screen with the webcam window open and drop `demo.gif` in the repo root.



\---



\## Requirements



\- Python 3.x

\- OpenCV



```bash

pip install opencv-python

```



\---



\## Usage



```bash

python eye\_blink\_detection.py

```



A window named \*\*"My Camera"\*\* will open. The blink count is displayed live in the top-left corner. Press `Esc` to exit.



\---



\## How it works



Each video frame goes through three steps:



1\. \*\*Face detection\*\* — `haarcascade\_frontalface\_default.xml` locates the face region.

2\. \*\*Eye detection\*\* — `haarcascade\_eye.xml` finds eyes within that region.

3\. \*\*Blink logic\*\* — two or more detected eyes = open; fewer than two = closed. The counter increments on the closed → open transition (one completed blink).



Detected faces are outlined in green, eyes in blue, and the blink count is shown in red.



\---



\## Limitations



\- Works best in good lighting with a clearly visible face.

\- Only the first detected face is processed per frame.

\- Haar cascades can produce false or missed detections, so accuracy isn't guaranteed.



\---



\## Possible enhancements



\- Replace Haar cascades with landmark-based eye aspect ratio (EAR) detection for better accuracy.

\- Support multiple faces simultaneously.

\- Track blinks per minute or export blink history.

\- Add a start/stop GUI with video output saving.



\---



\## License



MIT

