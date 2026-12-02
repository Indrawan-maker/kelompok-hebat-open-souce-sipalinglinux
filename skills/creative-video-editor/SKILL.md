---
name: creative-video-editor
description: >-
  Structured video editing, pacing, Edit Decision List (EDL), and deterministic
  FFmpeg workflow for content creators and editors. Covers 3-second retention
  hooks, silence trimming, EBU R128 audio normalization (-14 LUFS), 9:16 vertical
  reframing, and lossless assembly without hallucinated FFmpeg flags.
---

# Creative Video Editor & Deterministic FFmpeg Workflow

## Purpose
Separate **creative pacing decisions** (hook, rhythm, B-roll, storytelling) from **deterministic media execution** (`ffprobe`/`ffmpeg` commands) so creators get consistent, broadcast-ready edits quickly.

## 1. Editorial Pacing & Retention Checklist
- **0–3s Hook:** Start with visual movement, result preview, or a sharp curiosity gap—never start with slow intros or dead air.
- **Pattern Interrupts:** Shift visual framing (B-roll, zoom 1.05x punch-in, text callout, or screen capture) every **5–10 seconds** for short-form or **15–30 seconds** for long-form.
- **Audio First:** Clear voice clarity matters more than fancy transitions. Remove dead air (>1.5s pauses), duck background music (`-18` to `-24 dB` under voice), and normalize final loudness to **`-14 LUFS`** (YouTube/Reels/TikTok standard).

## 2. Standard Edit Decision List (EDL) Format
Always draft a clean cutlist before running rendering commands:
```markdown
| Timecode | Segment | Visual / B-Roll | Audio / SFX | Cut Note |
| --- | --- | --- | --- | --- |
| 00:00–00:03 | HOOK | Close-up result preview | Whoosh + VO | Hard cut, no fade |
| 00:03–00:18 | SETUP | Screen recording + 1.05x zoom | Soft bed (-22dB) | Trim silence |
```

## 3. Verified Deterministic FFmpeg Recipes
Always inspect input streams first with `ffprobe -hide_banner input.mp4`.

- **Normalize Audio to `-14 LUFS` (Web Standard):**
  ```bash
  ffmpeg -i input.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 output_norm.mp4
  ```
- **Reframe 16:9 to Vertical 9:16 (1080x1920) Safely:**
  ```bash
  ffmpeg -i input.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=black" -c:v libx264 -crf 23 -c:a aac output_9x16.mp4
  ```
- **Lossless Trim & Seamless Concat:**
  ```bash
  ffmpeg -ss 00:00:05 -to 00:00:35 -i input.mp4 -c copy clip1.mp4
  ffmpeg -f concat -safe 0 -i clips.txt -c copy final_cut.mp4
  ```
