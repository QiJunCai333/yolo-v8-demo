import os
import cv2
from PIL import Image

src = r"f:\EdgeDownload\Hubstudio\AI\copilot_skills_project\yolo-v8-demo\pictures_package\image_detection_results\532287da0f6594323dadc03268b3c702_detection_result.mp4"
dst = r"f:\EdgeDownload\Hubstudio\AI\copilot_skills_project\yolo-v8-demo\pictures_package\image_detection_results\532287da0f6594323dadc03268b3c702_detection_preview.gif"

cap = cv2.VideoCapture(src)
if not cap.isOpened():
    raise SystemExit("open source failed")

frames = []
index = 0
step = 5
max_frames = 90
max_width = 420

while True:
    ok, frame = cap.read()
    if not ok:
        break
    if index % step == 0:
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        h, w = frame.shape[:2]
        if w > max_width:
            new_h = int(h * max_width / w)
            frame = cv2.resize(frame, (max_width, new_h), interpolation=cv2.INTER_AREA)
        img = Image.fromarray(frame).convert("P", palette=Image.ADAPTIVE, colors=128)
        frames.append(img)
        if len(frames) >= max_frames:
            break
    index += 1

cap.release()

if not frames:
    raise SystemExit("no frames extracted")

frames[0].save(
    dst,
    save_all=True,
    append_images=frames[1:],
    duration=120,
    loop=0,
    optimize=True,
)

print(dst)
print(os.path.getsize(dst))
print(len(frames))
