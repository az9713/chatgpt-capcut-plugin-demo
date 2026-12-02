# How the polished video was made

This account explains this project's actual workflow, verified against its saved drafts, Python scripts, render recipe, and verification report on December 1, 2026. The final result is a **75-second, 720p, 24 fps video**. The comparison player and its live explanations are a separate review interface.

<div class="workflow-callout"><strong>Who did what?</strong> Codex coordinated and wrote the finishing code. CapCut AI proposed the first edit and supplied catalog media. Python translated the saved shot timings into FFmpeg instructions. FFmpeg rendered and encoded the final movie. The browser plays the files and synchronizes the comparison. <strong>ElevenLabs was not part of the delivered render.</strong></div>

## Watch the tools work together

<div id="workflow-animation-slot"></div>

The animation reconstructs the application-level handoffs from this project's saved evidence. The message cards summarize those handoffs; they are not verbatim network logs. Moving dots show the direction of a handoff, not processing speed or elapsed time. Blue denotes instructions, green denotes data/results, and amber marks the failed browser-export route.

## The workflow at a glance

<ol class="workflow-flow">
<li><strong>You → Codex</strong><span>Creative requests, corrections, 24 fps requirement, and approval of the local-render fallback.</span></li>
<li><strong>Codex ↔ CapCut plugin ↔ CapCut services</strong><span>Upload footage; request and retrieve a rough cut; find catalog media; save the revised editable draft.</span></li>
<li><strong>Saved JSON + local media → Python → FFmpeg</strong><span>Read nine shot timings; explicitly recreate text, color, and sound; render the final MP4.</span></li>
<li><strong>Final MP4 → verification → comparison player</strong><span>Check format and decoding, measure audio, inspect sample frames, then serve both videos with timed explanations.</span></li>
</ol>

These arrows represent tool requests and data transfers. CapCut and FFmpeg did not negotiate with each other. Codex was the coordinator between a cloud editing service and local programs.

## The role of each component

| Component | What it actually did here | What it handed to the next step |
|---|---|---|
| You | Set the direction; requested the improvements and 24 fps; reported failed logins; explicitly authorized local rendering with a comparable color treatment. | Instructions in the chat, including acceptance of the fallback. |
| Codex | Interpreted the requests, inspected source media and saved results, revised shot boundaries, wrote and ran the finishing and verification scripts, and built the player/report. | Structured plugin requests, JSON drafts, Python code, an FFmpeg command/filter graph, and HTML/JavaScript. |
| CapCut plugin | Exposed tool interfaces for uploading, AI editing, material lookup, and cloud-draft exchange. Its bundled Python editing functions modified the local draft. | Source media ID, editing session/status, rough-cut preview, editable draft data, catalog references, and browser-editor links. |
| CapCut AI / cloud | Produced the first 75-second rough cut, muted source-clip audio, selected the piano, and stored the refined cloud draft. | A 30 fps rough-cut preview and an editable description of clips and assets. The refined cloud draft also contains the added labels, ambience, and filter. |
| CapCut browser editor | Was the attempted interactive playback/export destination. Repeated sign-in/loading failures prevented a usable editing/export session. | No successful final 24 fps Studio export. The saved cloud draft remained usable as data. |
| Python and local files | Loaded JSON, validated shot timing, constructed the command, wrote subtitle/filter files, launched FFmpeg, and saved verification results. | Explicit instructions plus paths to the original footage and two audio files. |
| FFmpeg / FFprobe | FFmpeg decoded, cut, concatenated, color-corrected, composited titles, mixed audio, and encoded the final file. FFprobe read media metadata; FFmpeg also performed decode, black-frame, and loudness checks. | The final H.264/AAC MP4, logs, and measurements. These are conventional media-processing operations, not new generative AI footage. |
| Browser + local Python HTTP server | Served files over localhost with byte-range seeking; played both videos; mapped polished time to original time; displayed explanations. | The interactive comparison you see. It does not need a CapCut session. |
| ElevenLabs | No role in the delivered render. The audio inputs are the saved CapCut piano and nature recording. | No ElevenLabs voice, music, sound-effects file, or API handoff is referenced by the renderer. |

## How they communicated: the actual handoffs

### 1. Your words became tool requests

Codex received your requests through this chat. The creative brief concerned a tighter architectural showcase, a teaser and ending, restrained titles and color, a piano bed, and sparse outdoor ambience. This is a summary of the intent, **not a recovered verbatim CapCut prompt**: the local evidence set does not contain a complete original request/response transcript.

The plugin interface uses named tools with structured arguments and structured results. MCP is the tool protocol/interface used by the assistant; it is not a video format or an editing model. We can describe the tool boundary and its returned artifacts without claiming access to CapCut's private internal services.

### 2. The video crossed into CapCut as media bytes

The original `pagoda_walk.mp4` was uploaded to CapCut. CapCut assigned it the media identifier recorded in `capcut_edit_status.json`. Subsequent drafts refer to the upload through a `vid://…` source reference. That reference is a handle to footage, not the footage itself.

The upload and draft are cloud-side state. The original file also remained on this computer and later became the local renderer's video input. The final was rendered from that original, rather than from the compressed 30 fps rough-cut preview.

### 3. AI editing returned a proposal, not the finished deliverable

The plugin's AI-edit interface starts an editing job; progress/result polling retrieves its updates and results. The saved state records a completed AI session. Its editable seed, `capcut_seed.json`, contains nine source ranges and a piano segment spanning 75 seconds.

The returned preview was 30 fps and the seed lacked the later titles, ambience, and color filter. Codex inspected and refined this proposal. A source range even extended to 201 seconds although the source ends at 200.750 seconds; the final edit corrects that overrun.

CapCut's internal model, scoring rules, exact scene-understanding process, and private rendering implementation are not exposed by these artifacts. The output shows what it selected; it does not reveal every reason inside the model.

### 4. Codex revised a machine-readable timeline

`polish_capcut_draft.py` imports bundled CapCut builder functions such as `update_placement`, `update_material`, `apply_text`, `apply_audio`, and `apply_filter`. These functions run locally on a Python dictionary representing the draft. Calling one is not the same as sending a new instruction to CapCut AI.

The script changes the nine source ranges and placements, mutes their embedded audio, adds three text elements, adds two ambience placements with fades, and applies a 12%-strength catalog filter. Each operation returns a draft, validation result, affected segment IDs, and any warnings. The script saves 26 operations in `capcut_polish_audit.json`.

Some builder warnings say `SOURCE_RANGE_UNVERIFIED`: the builder did not know real media lengths. Structural validity alone therefore did not prove safe source ranges. Separate assertions check all nine final video ranges against 200.750 seconds; the ambience excerpts were also checked against the supplied recording's duration.

### 5. The revised JSON was saved to the cloud and read back

The cloud-draft interface accepts a complete stdraft JSON document, session ID, and base package version. The package ID is a version marker that helps detect conflicting saves. A successful save produces a new version and editor links; the interface can also return a read-back snapshot.

The project retains both `capcut_polished.json` (local revised draft) and `capcut_saved_cloud.json` (cloud read-back). The latter is what the final renderer opens. Read-back conversion can change IDs, expand fields, or omit unsupported features; it should not be treated as a byte-for-byte copy of the submitted JSON. The saved read-back includes all nine video segments plus the text, audio, and color-filter entries relevant here.

### 6. The browser-editor route failed; you approved a local route

The plugin's draft and media operations succeeded, while embedded/Chrome editor initialization remained blocked by the repeated login/loading behavior you reported. A connected plugin account and a working browser editor are distinct parts of the workflow. The evidence does not establish the underlying authentication bug's root cause.

The available plugin interface did not supply a direct final-export operation. After your explicit approval, Codex used the saved edit data and local media to produce the final file. No successful Studio export is being implied by the word “polished.”

### 7. Python passed files and arguments to FFmpeg

`render_polished_local.py` loads `capcut_saved_cloud.json`, selects the `VIDEO` segments, and sorts them by `timeline.start.ms`. It asserts that there are nine segments totaling 75,000 milliseconds. For each one, it takes the original-source start and its timeline duration, then constructs an FFmpeg input and trim operation.

Here is one real segment, with unrelated fields omitted:

```json
{
  "id": "video_3",
  "type": "VIDEO",
  "attributes": {"start.ms": 58000, "end.ms": 70000, "volume": 0.0},
  "timeline": {"start.ms": 22000, "duration.ms": 12000, "end.ms": 34000}
}
```

This means: take original seconds **58–70** and place those 12 seconds at polished seconds **22–34**. Source time and destination time are different clocks. At polished second 25, the matching original time is `58 + (25 − 22) = 61` seconds.

The Python process launches FFmpeg through `subprocess.run(args, cwd=WORK, …)`, passing an argument list, a filter-graph file, and media file paths. FFmpeg reads those local files and writes the MP4 and logs. This step makes no request to CapCut or ElevenLabs.

## What FFmpeg actually did to the picture and sound

### Picture: decode → cut → join → grade → title → encode

For each shot, FFmpeg seeks into the original, trims the required duration, resets timestamps to zero, sets square pixels, and maintains 24 fps. It concatenates the nine shots using straight cuts. Global `colorbalance` and `eq` filters apply the gentle correction. The `ass` filter draws the titles from `polished_titles.ass` using local fonts and timed fades.

The render uses `libx264`, preset `medium`, CRF 18, High profile, and `yuv420p`; audio is AAC at 192 kbit/s and 48 kHz. The MP4 uses `+faststart`, which places its index near the beginning for easier playback. `-r 24` and constant-frame-rate output specify the requested delivery format. These choices are recorded in `polished_render_recipe.json`; the file has 1,800 video frames over 75 seconds.

### Sound: two existing recordings become three timeline layers

The inputs are `capcut_piano.m4a` and `capcut_wind_birds.mp3`. The second filename ends in `.mp3`, but the supplied file was identified as AAC media; FFmpeg reads the media contents rather than trusting the extension. These are catalog recordings, not audio generated by ElevenLabs for this project.

The piano spans the full 75 seconds, with −5.5 dB gain and opening/closing fades. The nature recording is split into two excerpts: source 0–15 seconds at polished 0–15, and source 30–35 at polished 70–75. The latter is delayed by 70,000 milliseconds. Both receive +11 dB gain, 80 Hz high-pass and 8 kHz low-pass filters, and fades. `amix` combines the three layers with automatic normalization disabled; a limiter is configured before the final 75-second trim.

The original video's embedded audio is absent from the final mix. It remains playable through the comparison's Original audio selector. The delivered mix measured −23.47 LUFS integrated and −5.76 dBTP true peak. The analyzer's `input_*` fields describe the actual file; its `output_*` fields describe hypothetical loudness normalization, not another processing pass applied to this deliverable.

### The translation was selective and explicit

The Python renderer **imports the shot timings from the cloud JSON; it does not automatically render every CapCut field**. Codex wrote the local text styles, color filters, audio gains, and mix routing explicitly in the script. Consequently:

- Pacing follows the saved nine-shot edit and original-source ranges.
- Text content and timing are preserved, while local font rendering and fades are recreated.
- The proprietary CapCut color filter is replaced by the approved comparable FFmpeg correction, not the same LUT.
- The audio uses the selected CapCut sources and intended placements, with locally measured gains rather than a literal conversion of cloud volume percentages.

The saved renderer and filter graph are the authoritative recipe for what is baked into the final MP4. The cloud draft records editorial intent and its CapCut representation. They are related artifacts with documented differences.

## How verification and the live explanations work

`verify_polished_local.py` invokes FFprobe for stream metadata and FFmpeg for a full decode, black-interval detection, and loudness measurement. It extracts 12 sample frames and uses Pillow to arrange a review sheet. Saved results confirm 75 seconds, 1280 × 720, 24/1 fps, 1,800 frames, stereo 48 kHz AAC, no reported decode errors, and no intervals detected by the configured black-frame check. Sampled visual review is not a frame-by-frame audit.

The comparison is ordinary HTML/JavaScript with two video elements. `pagoda-shot-map.json` supplies the mapping between polished and original times. JavaScript seeks the original at edit boundaries and corrects drift during playback; an audio selector unmutes one soundtrack at a time. Turning off Match scenes makes independent viewing possible.

`pagoda-live-guide.js` holds authored notes with time ranges. Playback/time updates and seeking select the relevant Color, Pacing, Sound, and title explanation. These are not live AI interpretations of each frame, nor are they burned into the video. The optional chapter pause and previous/next controls are player functions.

The Python HTTP server binds to `127.0.0.1:64078` and supports HTTP byte ranges, allowing the browser to request portions of a video when seeking. Playback uses local copies of the final and seek-optimized original. This local review stage needs neither CapCut login nor a cloud rendering call. That describes the original local review. This public edition serves relative assets directly through GitHub Pages, so viewers do not need that server.

## Which parts remain opaque?

The application-level workflow is inspectable: inputs, selected cuts, source references, local edits, finishing code, output parameters, and checks. CapCut's internal AI reasoning and backend implementation remain opaque. This report also cannot reconstruct exact prompt text, every transient network response, upload transport internals, or a full cost ledger from files that were not retained.

No ElevenLabs media or integration is in the delivered render's input graph. If narration is desired later, ElevenLabs could be introduced as a new, explicit step: script → speech API → audio file → timed placement/mix → new export. That is a possible extension, not part of what happened here.

A useful next improvement would be a single machine-readable finishing manifest for shots, titles, color, and audio, from which both renderer and explanations are generated. Currently the finishing script and live guide contain separately authored settings and notes. A unified manifest would make future revisions easier to audit and reduce the risk of an explanation drifting away from a changed render.

## Inspect the evidence

These links open selected copies of the actual project artifacts, published alongside this page. Machine-specific paths have been normalized and internal cloud file-path fields removed; editorial settings and results are preserved. Private session/editor links and standalone catalog audio downloads are excluded.

| Evidence | What it lets you inspect |
|---|---|
| [AI seed](workflow-evidence/capcut_seed.json) | CapCut's initial nine shots and piano segment. |
| [Draft-editing script](workflow-evidence/polish_capcut_draft.py) and [operation audit](workflow-evidence/capcut_polish_audit.json) | Codex's explicit draft changes and builder warnings. |
| [Local revised draft](workflow-evidence/capcut_polished.json) and [cloud read-back](workflow-evidence/capcut_saved_cloud.json) | The two representations of the refined CapCut edit. |
| [Local rendering script](workflow-evidence/render_polished_local.py) | Exactly how JSON, original footage, titles, and audio become an FFmpeg invocation. |
| [Full render recipe](workflow-evidence/polished_render_recipe.json) and [filter graph](workflow-evidence/polished_render.ffgraph) | Shot objects, command arguments, and every final filter/mix operation. |
| [Title file](workflow-evidence/polished_titles.ass) | Text, fonts, placement, timing, and fades used in the MP4. |
| [Verification script](workflow-evidence/verify_polished_local.py) and [saved results](workflow-evidence/polished_final_verification.json) | What was checked, thresholds, and measured outcomes. |
| [Sample-frame review sheet](workflow-evidence/polished_final_review.jpg) | Twelve rendered frames reviewed across the finished movie. |
| [Shot map](pagoda-shot-map.json), [live-guide JavaScript](pagoda-live-guide.js), and [server code](workflow-evidence/serve_video_player.py) | How comparison synchronization, explanations, and local delivery work. |

For exact change-by-change justifications and the full shot table, return to the **Editing changes** tab. This workflow tab explains the machinery that implemented those changes.
