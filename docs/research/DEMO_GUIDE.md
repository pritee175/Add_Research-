# Verified live video presentation guide

## Start the correct environment

From `<repository-root>` in PowerShell:

```powershell
.\.venv-video\Scripts\python.exe -B baselines/web_demo.py
```

Open http://127.0.0.1:8765. The video environment and exact CLIP ViT-L/14
revision are installed locally. No internet is required for inference. Starting
with `.venv-cpu` still supports stored results/live text, but not live video.

## Demonstration sequence

1. Explain the historical and corrected result tables without calling either a new
   independent test. Show the two-branch architecture.
2. Select A_0004 in stored historical test cards. Video playback is now available.
   **Show stored prediction** reveals a saved historical result; it does not run
   inference. That card used the historical train+validation model.
3. In the live-video section, select a permitted original MP4 from `ad_dataset/videos/`.
   Empty text fields produce genuine image-only inference on five sampled frames.
   Supplying transcript and/or screen text enables probability-average fusion.
   No automatic ASR/OCR runs in this path.
4. Click Classify and allow CPU processing time. A verified browser upload of
   A_0004 plus explicitly supplied recorded speech/screen text displayed promotional,
   P(promotional)=0.92, text=0.97 and image=0.87. Completion was observed within
   154 seconds, a polling upper bound rather than a performance guarantee. Each
   upload starts a new inference process; allow several minutes on this laptop.
5. Explain that the live model was trained on all 112 original ads. These smoke
   examples establish functionality, not fresh test accuracy or calibrated confidence.

## Feature comparison caveat

Three preselected original videos were tested without training or tuning. Same
original JPEG inputs reproduced cached vectors with cosine >0.99999. Live five-fraction
sampling is different from historical manifest sampling/JPEG extraction: A_0004
live/cache cosine is 0.9127 and B_0028 is 0.9549, while manifest-time comparisons
are >0.997. Predictions need not equal stored cards; training sets also differ.
See `media_restore_v1/live_comparison.csv` and `live_inference.json`.

## Offline fallback and readiness

`offline_demo.html` remains an explicitly stored-results fallback without live
inference or embedded videos. Its served version was browser-tested previously;
rehearse direct file opening on the actual presentation computer.

- [x] 131 supplied videos restored byte-for-byte; all 112 required originals available.
- [x] Full audio/video decoding checked; two stale durations and two timestamp-only anomalies documented.
- [x] All 112 neutral media loaded in the browser; all three packets have identical verified source bytes.
- [x] Empty annotation export and invalid-save protection verified; zero human responses generated.
- [x] Exact model weights/hash and CPU video dependency compatibility checked.
- [x] Image-only and fused functional inference tested on three fixed original videos.
- [x] Actual web upload, video playback and fused result verified without browser console errors.
- [x] Protected historical/corrected artifacts, original sources, IDs and CPU environment preserved.
- [ ] Team rehearses presentation timing and audio on its actual hardware.
- [ ] Humans review duplicate candidates and annotate independently; agreement remains pending.
- [ ] Genuinely unseen holdout and remaining paper evidence completed.

The live prototype is demonstrated; independent scientific validation is still
incomplete. Use `HUMAN_VALIDATION_PROTOCOL.md` for packet distribution and collection.

## Reliable timed presentation sequence

Before presenting: rehearse locally, verify audio, keep offline_demo.html and verified
result tables openable, and start the server with .venv-video. Run only one upload at
a time. A process is started per upload; starting the server alone does not preload CLIP.

- Minute 0: identify stored versus live modes and start one permitted live upload.
  Text must be explicitly supplied for fusion; otherwise the result is image-only.
- Minutes 0–3: explain architecture, frozen corrected evaluation, limitations and
  annotation workflow while inference runs. The observed 154 seconds is an upper-bound
  observation from one check, not a guarantee. Allow additional time on the actual laptop.
- When output appears: show the branch scores and explain that this trained-on example
  is a functional demonstration, not independent validation. Do not restart a pending request.
- If the result is delayed or fails: say so and switch to offline_demo.html/stored cards.
  Explicitly label the fallback stored; never present it as the live request's output.
- Finish with human annotation and untouched holdout as pending scientific work.

Preserve the existing offline artifact. Do not add videos or hidden live calls to it.
