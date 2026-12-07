"""venv: whisper (faster-whisper; ffmpeg on PATH)

Light transcription with word timestamps: faster-whisper large-v3-turbo, low RAM.
    python transcribe.py <audio_or_video> <out.json> [model] [--device auto|cuda|cpu] [--language en]
--device auto (default): the NVIDIA GPU when ctranslate2 sees one (int8_float16), else the CPU (int8; Macs).
Writes {"language", "duration", "device", "segments":[{"start","end","text","words":[{"word","start","end","prob"}]}]}
"""
import argparse
import json
import os
import pathlib
import subprocess
import sys
import time


def cuda_dll_dirs() -> None:
    """Windows: use the CUDA libraries inside the venv's wheels (torch/nvidia-*), no system CUDA toolkit."""
    if os.name != "nt":
        return
    venv = pathlib.Path(sys.executable).parent.parent
    for d in [venv / "Lib/site-packages/torch/lib", *venv.glob("Lib/site-packages/nvidia/*/bin")]:
        if d.is_dir():
            os.add_dll_directory(str(d))
            os.environ["PATH"] = str(d) + os.pathsep + os.environ["PATH"]


def pick_device(want: str):
    if want == "cpu":
        return "cpu", "int8"
    import ctranslate2
    n = ctranslate2.get_cuda_device_count()
    if want == "cuda" and not n:
        sys.exit("--device cuda: no CUDA device visible to ctranslate2")
    return ("cuda", "int8_float16") if n else ("cpu", "int8")


def peak_ram_mb() -> float:
    if os.name != "nt":
        import resource
        r = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        return r / 2**20 if sys.platform == "darwin" else r / 1024  # bytes on macOS, KB on Linux
    import ctypes
    import ctypes.wintypes

    class PMC(ctypes.Structure):
        _fields_ = [("cb", ctypes.wintypes.DWORD), ("PageFaultCount", ctypes.wintypes.DWORD)] + [
            (n, ctypes.c_size_t) for n in ("PeakWorkingSetSize", "WorkingSetSize", "QuotaPeakPagedPoolUsage",
                                           "QuotaPagedPoolUsage", "QuotaPeakNonPagedPoolUsage",
                                           "QuotaNonPagedPoolUsage", "PagefileUsage", "PeakPagefileUsage")]
    c = PMC()
    c.cb = ctypes.sizeof(c)
    k32 = ctypes.WinDLL("kernel32")
    k32.GetCurrentProcess.restype = ctypes.c_void_p
    k32.K32GetProcessMemoryInfo.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.wintypes.DWORD]
    k32.K32GetProcessMemoryInfo(k32.GetCurrentProcess(), ctypes.byref(c), c.cb)
    return c.PeakWorkingSetSize / 2**20


def main() -> None:
    ap = argparse.ArgumentParser(description="faster-whisper transcription with word timestamps (JSON out).")
    ap.add_argument("src", help="audio or video file")
    ap.add_argument("out", help="output .json")
    ap.add_argument("model", nargs="?", default="large-v3-turbo")
    ap.add_argument("--device", choices=["auto", "cuda", "cpu"], default="auto")
    ap.add_argument("--language", default="en")
    a = ap.parse_args()

    cuda_dll_dirs()
    import numpy as np
    from faster_whisper import WhisperModel

    t0 = time.time()
    device, compute = pick_device(a.device)
    model = WhisperModel(a.model, device=device, compute_type=compute)
    # Decode with ffmpeg (16 kHz mono float) instead of PyAV: works for any video/audio file.
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", a.src, "-vn", "-ac", "1", "-ar", "16000",
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    audio = np.frombuffer(raw, np.float32)
    segments, info = model.transcribe(audio, language=a.language, word_timestamps=True, vad_filter=True, beam_size=5)
    result = {"language": info.language, "duration": info.duration, "device": f"{device}/{compute}", "segments": []}
    for s in segments:
        result["segments"].append({
            "start": round(s.start, 3), "end": round(s.end, 3), "text": s.text.strip(),
            "words": [{"word": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3),
                       "prob": round(w.probability, 3)} for w in (s.words or [])],
        })
    pathlib.Path(a.out).write_text(json.dumps(result, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"OK model={a.model} device={device}/{compute} audio={info.duration:.1f}s took={time.time() - t0:.1f}s "
          f"segments={len(result['segments'])} peak_RAM={peak_ram_mb():.0f}MB")


if __name__ == "__main__":
    main()
