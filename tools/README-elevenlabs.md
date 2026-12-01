# Narration with ElevenLabs (standard from 2026-12-01)

Voice: Jessica, voice_id cgSgspJ2msm6clMCkdW9, model eleven_v4, stability 0.5, similarity 0.75.
Used on every channel (Facebook, Instagram, LinkedIn). Plan: Starter (commercial license).
Kokoro Heart (tools/narrate.py) is retired for published videos.

Why: per-line TTS stitched together and sped up to fit scene windows sounded robotic.
Now: one continuous take per video, written for speaking (contractions, natural phrasing),
and the video is re-timed to the voice.

Steps
1. Write the spoken script as lines that match the video's cues. Spell numbers and times as spoken.
   Facebook and LinkedIn end with "The link's in the caption." Instagram ends with "The link's in our bio."
2. Generate with timings (Composio workbench, ElevenLabs connection):
   proxy_execute('POST', '/v1/text-to-speech/cgSgspJ2msm6clMCkdW9/with-timestamps', 'elevenlabs',
                 body={'text': ' '.join(lines), 'model_id': 'eleven_v4',
                       'voice_settings': {'stability': 0.5, 'similarity_boost': 0.75}})
   Save base64-decoded audio_base64 as NAME-ts.mp3 and {"lines": lines, "alignment": alignment} as NAME-ts.json.
3. The cloud workspace cannot download ElevenLabs file URLs. Commit both files to this repo under
   audio/elevenlabs/ with GITHUB_CREATE_OR_UPDATE_FILE_CONTENTS (base64 content for the mp3), then git pull.
4. Build the mix and time map:
   python3 tools/narrate_el.py cues.json audio/elevenlabs/NAME-ts.mp3 out.wav out-warp.json [pad] [hold]
   cues.json holds the video's original cue windows; the script cuts the take exactly between lines using
   the character timings, places each line with a small pad, and writes a time map.
5. Render the video on the time map (JS items in the v2 pipeline):
   python3 render.py warp ITEM_ID out-warp.json OUT_NAME
   PIL documentary pipelines are already voice-first: write per-line files and run timeline.py with GAP = 0.
6. Mux: ffmpeg -i video.mp4 -i out.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -ar 48000
   -af loudnorm=I=-16:TP=-1.5:LRA=11 -shortest -movflags +faststart final.mp4
Music sits about 14 dB under the voice; sound effects are light. Check the last frame of every video.
