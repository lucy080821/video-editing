# Reel 2026-12-14 · Các loại thịt trong tiếng Anh (Vox cắt dán giấy, khổ dọc)

This reel uses the collage toolkit in `tools/doc/collage/`, adapted to a 1080×1920 frame.

1. Run `python3 build_reel.py` to write `reel_script.json`. It checks that every `at` anchor appears in the narration.
2. Gather images:
   - Run `fetch_commons.py images.json assets` for Commons images.
   - Sheep, calf and deer come from Pixabay.
   - Make the halftone stickers with `make_paper.sticker()`.
   - All credits are in `credits.json`.
3. Run `doc_media.py reel_script.json out` to make the voice and music. Music is medieval folk (lute and recorder).
4. Run `python3 timeline.py reel_script.json out` to build the timeline, mix the audio and write the subtitles.
5. Run `node render.js out still 1,3,5,...` to check stills every 2 seconds.
6. Run `node render.js out 4` to render, then concatenate the parts, add the audio and apply loudnorm at -14 LUFS.
7. Run `node thumb.js` to make the thumbnail.

What differs from the 16:9 collage stage:
- The end scene takes a list of `lines`.
- There are 3 scene transitions, each with its own SFX: slide (page), drop (whoosh) and swing (swipe).
- Subtitles sit around y 1400–1500, clear of the Shorts UI.
