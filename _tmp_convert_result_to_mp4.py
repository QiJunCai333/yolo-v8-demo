import cv2
src = r"f:\EdgeDownload\Hubstudio\AI\copilot_skills_project\yolo-v8-demo\runs\detect\pictures_package\video_detection_results\predict_conf05_532287\532287da0f6594323dadc03268b3c702_raw.avi"
dst = r"f:\EdgeDownload\Hubstudio\AI\copilot_skills_project\yolo-v8-demo\runs\detect\pictures_package\video_detection_results\predict_conf05_532287\532287da0f6594323dadc03268b3c702_raw.mp4"
cap = cv2.VideoCapture(src)
if not cap.isOpened():
    raise SystemExit("open source failed")
fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(dst, fourcc, fps, (w, h))
if not out.isOpened():
    cap.release()
    raise SystemExit("open writer failed")
count = 0
while True:
    ok, frame = cap.read()
    if not ok:
        break
    out.write(frame)
    count += 1
cap.release()
out.release()
print(f"converted_frames={count}")
print(dst)
