# Long 16:9 videos ("One car. Eight eras.")
Work folder: /home/claude/vid/golf8 (cut/ spr/ bg/ out/). All figures METRIC, power in HP.
The user speaks the text himself (ElevenLabs, his own voice) and sends one MP3. NEVER commit his voice: this repo is public.
1. `golf8_script.py` = text and subtitles. `golf8_elevenlabs.txt` = paste text.
2. `golf8/asr.py` (sherpa-onnx parakeet-tdt-0.6b-v2-int8, from the k2-fsa GitHub release) -> words.json; `align.py` -> start/end of every line; `timing.py` -> chapter gaps, shot list, voice.wav, tl.json.
3. `cutout.py` (rembg) -> `prep.py` (glass, plates, factory colours, Harlequin panels) -> spr/*.png.
4. `leng.py` = engine, `shots1-3.py` = storyboard. Look first: `prev.py out.jpg shots3 b3_0,z1_0 .4,.9`.
5. `render.py 0 31` and `render.py 31 58` in parallel (about 4 min); one shot: `render.py only b3_0`.
6. `music.py` (score per decade + effects from out/*.json), `mix.py`, `thumb.py`.
Check: transcribe the finished mix and compare with the script, look at one frame per shot.
7. `teaser.py render` = 9:16 teaser (post and story) for TikTok and Instagram, with the live waveform of his voice. The long video also gets an .srt for YouTube.

## Plan (user, 2026-12-27)
- Do not post the full long video on TikTok. Per long video: one 9:16 teaser for TikTok and Instagram.
- Vertical story parts cut from the long videos come LATER, once there are several long videos to refer to. Do not make them before he asks.
- Golf parts to use then: the horse name, Bimotor / Pikes Peak, Harlequin, W12.
- Teaser music: keep it quiet (MUS .19 in teaser.py) and never cut it out for a line.

## His voice (from 2026-12-27)
- Polish every MP3 he sends first: `python3 studio/voice_polish.py in.mp3 out.wav` (less boxy, clearer, even level). Use its output instead of the small EQ in golf8/timing.py.
- New sentences need ElevenLabs: he sends an MP3, or the secret ELEVENLABS_API_KEY is set (`tts.py`, `voice.yml`; never run live yet). Never clone his voice with another tool without asking.
- He speaks about 180 words per minute; suggest ElevenLabs speed 0.95.
