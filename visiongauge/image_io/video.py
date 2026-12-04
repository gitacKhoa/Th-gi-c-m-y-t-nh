"""Extract video frames for the still-image inspection workflow."""

import math
from pathlib import Path
from tempfile import TemporaryDirectory

import cv2

from visiongauge.errors import VisionGaugeError


MAX_VIDEO_FRAMES = 50
MAX_FRAME_BYTES = 100_000_000
VIDEO_TYPES = ("mp4", "mov", "avi")


def sample_video(data: bytes, filename: str, interval_seconds: float) -> list[tuple[str, bytes]]:
    """Sample decoded frames at intervals and preserve their original pixel dimensions."""
    if not math.isfinite(interval_seconds) or not 0.25 <= interval_seconds <= 60:
        raise VisionGaugeError("Khoảng lấy mẫu phải từ 0,25 đến 60 giây.")
    suffix = Path(filename).suffix.lower().lstrip(".")
    if suffix not in VIDEO_TYPES:
        raise VisionGaugeError("Chọn video MP4, MOV hoặc AVI.")

    frames = []
    total_bytes = 0
    with TemporaryDirectory() as directory:
        path = Path(directory) / f"input.{suffix}"
        path.write_bytes(data)
        capture = cv2.VideoCapture(str(path))
        try:
            fps = capture.get(cv2.CAP_PROP_FPS)
            if not capture.isOpened() or not math.isfinite(fps) or fps <= 0:
                raise VisionGaugeError("Không đọc được video hoặc tốc độ khung hình.")
            frame_index = 0
            next_frame = 0
            while len(frames) < MAX_VIDEO_FRAMES and capture.grab():
                if frame_index == next_frame:
                    timestamp_ms = capture.get(cv2.CAP_PROP_POS_MSEC)
                    seconds = timestamp_ms / 1000 if timestamp_ms > 0 and math.isfinite(timestamp_ms) else frame_index / fps
                    decoded, frame = capture.retrieve()
                    if not decoded:
                        raise VisionGaugeError("Không giải mã được khung hình video.")
                    encoded, png = cv2.imencode(".png", frame)
                    if not encoded:
                        raise VisionGaugeError("Không chuyển được khung hình video sang PNG.")
                    total_bytes += png.nbytes
                    if total_bytes > MAX_FRAME_BYTES:
                        raise VisionGaugeError("Các khung hình vượt 100 MB. Tăng khoảng lấy mẫu hoặc dùng clip ngắn hơn.")
                    label = f"{Path(filename).stem} @ {seconds:.3f}s (frame {frame_index}).png"
                    frames.append((label, png.tobytes()))
                    next_frame = max(frame_index + 1, round(len(frames) * interval_seconds * fps))
                frame_index += 1
        finally:
            capture.release()
    if not frames:
        raise VisionGaugeError("Video không có khung hình đọc được.")
    return frames
