# CapCut, frame by frame: what it contributed and why

The saved CapCut preview contains **2,250 frames at 30 fps over 75 seconds**; FFprobe verified those numbers for this report. The delivered polished movie contains **1,800 frames at 24 fps**. Those are two different outputs. A frame number must always identify which output it belongs to.

<div class="workflow-callout"><strong>CapCut's substantive AI contribution was selection and assembly:</strong> nine source excerpts, their order and lengths, muted source audio, and a piano choice. Codex then revised that edit, used CapCut's builder/cloud system to store titles, ambience, and a filter, and rendered the final locally. CapCut did not generate new architectural imagery for this movie.</div>

## Inspect any frame

Choose a frame below to see its owning shot, requested original-source time, recorded operation, editorial justification, and fate in the final edit. The complete CSV ledgers provide one row for every frame: **2,250 preview rows and 1,800 final rows**.

For CapCut's preview, source times are the **nominal requests reconstructed from the seed timeline**. Its private 24-to-30 fps conversion and behavior beyond the source end are not recorded, so these times do not prove which source image was used in every encoded preview frame. For the final, source frame indices follow the explicit local 24 fps edit recipe. Neither ledger claims a fresh AI decision for every image.

<div id="frame-inspector" class="frame-inspector" aria-label="Frame contribution inspector">
<div class="frame-inputs"><label for="audit-version">Output to inspect</label><select id="audit-version"><option value="seed">CapCut AI preview · 30 fps · 2,250 frames</option><option value="final">Delivered final · 24 fps · 1,800 frames</option></select><label for="audit-frame">Frame index (starts at 0)</label><input id="audit-frame" type="number" min="0" max="2249" step="1" value="0"><button id="audit-prev" type="button">Previous frame</button><button id="audit-next" type="button">Next frame</button></div>
<label for="audit-scrub">Browse the frame ledger</label><input id="audit-scrub" type="range" min="0" max="2249" step="1" value="0">
<div id="audit-detail" aria-live="polite"></div><noscript><p>Enable JavaScript for the frame inspector, or download the complete CSV ledgers below.</p></noscript>
</div>

[Download every CapCut preview frame](workflow-evidence/capcut_preview_frames.csv) · [Download every delivered final frame](workflow-evidence/polished_final_frames.csv) · [Inspect the generated shot data](capcut-frame-audit.json)

## Reading the frame ranges

All frame ranges below are **zero-based and inclusive**. Timeline and source time ranges are start-inclusive and end-exclusive. At 30 fps, frames 0–89 occupy 0–3 seconds. At 24 fps, frames 0–71 occupy that same three-second duration. Removing frames by cutting passages is different from accelerating the camera.

The seed's chosen durations sum to exactly 75 seconds. Its nine timeline intervals cover all 2,250 preview frames. Within each shot, the recorded instruction is to continue the selected source excerpt; no masks, per-frame retouching, geometry repair, or synthesized in-between-frame settings are present in the seed.

## Blow-by-blow: CapCut AI's original nine choices

The operations and numbers are recorded facts. The “why” column gives an **editorial interpretation of the observable result**, not a quotation of CapCut's hidden reasoning. Scene descriptions use the project's source review; frames in transitional passages can face walls or stairs rather than a named room.

| CapCut preview frames / time | Recorded source selection | What CapCut did | Editorial justification and limits | What happened in the final |
|---|---|---|---|---|
| **0–89 / 0–3 s** | `video_0`: source **195–198 s** | Moved a three-second excerpt from near the end to the beginning. | A brief landscape/tea-room-window teaser previews the destination. Its role is a hook; there is no evidence of a new image-generation pass. | Codex shifted the excerpt to **197.5–200.5 s**, still 3 s, final frames **0–71**. |
| **90–329 / 3–11 s** | `video_1`: source **0–8 s** | Returned to the opening exterior for eight seconds. | Establishes the building after the teaser and restores an exterior-to-interior tour. Eight seconds limited the amount of approach shown. | Codex extended this to **0–12 s**, final time 3–15 s, frames **72–359**, and added the title later. |
| **330–539 / 11–18 s** | `video_2`: source **16–23 s** | Skipped source 8–16 s and retained a seven-second entry passage. | Removes eight seconds of connecting travel while retaining orientation. A hard jump can compress space, which is why recognizable entry coverage matters. | Same source excerpt survives, moved to final time **15–22 s**, frames **360–527**. |
| **540–779 / 18–26 s** | `video_3`: source **62–70 s** | Jumped ahead by 39 source seconds, retaining eight seconds of dining-room coverage. | Prioritizes a furnished destination over navigation. The first cut was quite brief for examining room details. | Codex widened it to **58–70 s**, final time 22–34 s, frames **528–815**. The revised incoming source gap is 35 s. |
| **780–1019 / 26–34 s** | `video_4`: source **90–98 s** | Skipped source 70–90 s and selected an eight-second library approach/reveal. | Advances to the next useful interior. It trades some route continuity for faster access to the room. | Codex started two seconds earlier at **88 s**, final time 34–44 s, frames **816–1055**. |
| **1020–1439 / 34–48 s** | `video_5`: source **98–112 s** | Continued directly from the previous source range for fourteen seconds. | Gives the library more sustained attention. Although it is a separate timeline segment, its source start matches the preceding source end, so the seed does not introduce a time jump there. | Codex extended it to **98–113 s**, final time 44–59 s, frames **1056–1415**. |
| **1440–1589 / 48–53 s** | `video_6`: source **140–145 s** | Jumped ahead 28 source seconds and kept five seconds of a later connecting/stair passage. | Possibly intended as a bridge; the retained passage spent valuable showcase time on navigation. That limitation is visible in the cut, but the model's motive is unrecorded. | Codex replaced it with **113–119 s**, continuing the library instead: final time 59–65 s, frames **1416–1559**. |
| **1590–2099 / 53–70 s** | `video_7`: source **168–185 s** | Skipped 23 source seconds, then retained seventeen seconds approaching the tea-room destination. | A longer lead-in can preserve a sense of travel. Here it consumed substantial time on approach/wall-facing views, delaying the payoff. | Codex replaced it with a **5 s reveal at 190.75–195.75 s**, final time 65–70 s, frames **1560–1679**. |
| **2100–2249 / 70–75 s** | `video_8`: requested source **196–201 s** | Added a five-second closing excerpt from near the end. | Reserves a landscape payoff, but requests **0.250 s past the 200.750 s source end**. The seed is demonstrably overlong; the preview's exact last-image handling is not established by its timeline. | Codex corrected the range to **195.75–200.75 s**, final frames **1680–1799**. FFmpeg rendered the delivered ending. |

## What CapCut instructed across those frames

### Video: source selection and ordering

All nine video entries refer to the same uploaded source ID, and all have `volume: 0`. The seed describes source ranges and timeline placements at 1280 × 720. It contains no text, color-filter, or transition segments. The edit is assembled from existing footage. The source camera motion comes from the original render; CapCut did not create the pagoda model or animate that camera in this workflow.

Its preview is 30 fps despite the source being 24 fps. Metadata establishes the output rate, but does not establish whether CapCut duplicated, blended, or otherwise resampled individual images. The delivered file avoids using that preview as its source: it returns to the original 24 fps footage.

### Audio: a soundtrack spans the whole edit

The seed selects the CapCut piano resource `v1281bgd000cdc7fgu7og65k0s8tti60` as `bgm_patch`, placed at timeline 0–75 s on layer 100. Its settings specify volume **0.14**, a **2,000 ms fade-in**, a **3,500 ms fade-out**, and `auto_loop: true`. A source end of 120.059 s is recorded, longer than the 75-second placement; that field alone is not evidence that a repeat was needed.

Those fade durations correspond nominally to preview frames **0–59** at the opening and a closing fade starting at **71.5 s / frame 2145**, running to the 75-second end. Audio is processed in samples, however, so a video-frame index is just a time reference. The seed does not reveal the cloud renderer's gain/fade curve implementation. Its volume value 0.14 should not be conflated with the final renderer's −5.5 dB adjustment.

The editorial purpose is a consistent musical bed and avoidance of competing embedded music. The nature sounds, their placements, and their final mixing were later additions directed by Codex; they were not choices present in this seed. Neither the piano nor ambience was synthesized through ElevenLabs for this render.

## What CapCut did after the first AI cut

The distinction here is between **CapCut AI choosing an edit** and **CapCut tools executing Codex's explicit instructions**.

| Stage | CapCut's actual role | Decision owner and justification |
|---|---|---|
| Local builder edits | Bundled Python functions changed and validated timeline dictionaries: 18 placement/trim operations, three text additions, four ambience/add-fade operations, and one filter addition. | Codex specified the new values. Keeping library coverage and shortening navigation were editorial refinements, not independently re-decided by CapCut AI. |
| Cloud save/read-back | Stored the revised draft and returned its CapCut representation, including the nine revised video segments, three text entries, three audio entries, and one filter. | Codex supplied the draft. The cloud read-back demonstrates stored state, not proof that the browser editor played or exported it. |
| Catalog assets | Supplied the selected piano and the wind/bird recording; provided references to fonts and a color filter. | Piano selection is present in the AI seed. Codex directed later ambience placement and finishing settings. |
| Browser editor | Received the attempted editor navigation, but remained unusable amid repeated sign-in/loading failures. | No successful final export occurred there. The evidence establishes the observed blockage, not its precise internal cause. |
| Final movie | The saved shot data and catalog audio were inputs to the approved local finish. | Codex wrote the recipe and FFmpeg rendered it; CapCut did not output the delivered 24 fps MP4. |

## CapCut's contribution in the delivered 1,800 frames

Every delivered frame uses source timing from the **Codex-revised CapCut cloud draft**, then receives the same local color correction. Source-image identity comes from the local edit recipe, not from a verified pixel match against the cloud preview. The per-frame ledger records the source index and the active title for each delivered frame.

| Delivered frame range | Later finishing operation | Attribution and purpose |
|---|---|---|
| **0–1799** | Nine-shot selection, globally applied subtle cool-neutral balancing, final encoding at 24 fps. | CapCut AI supplied the initial structure; Codex revised the shots. Codex supplied local color parameters and FFmpeg applied/encoded them. The cloud's 12% proprietary filter is not the filter used in the MP4. |
| **84–179** / 3.5–7.5 s | “Pagoda at Dusk,” including its fades. | Codex added the title to the CapCut draft and recreated it locally. It names the presentation without making unsupported location/history claims. |
| **1152–1235** / 48–51.5 s | “Library,” including its fades. | Same decision/implementation split. The label orients the viewer while remaining brief. |
| **1608–1679** / 67–70 s | “Tea Room,” including its fades. | Same split; identifies the short reveal after the long approach was removed. |
| **0–359** and **1680–1799** | Outdoor ambience is scheduled beneath the piano. | CapCut supplied the recording. Codex specified placement, gain, filtering, and fades; FFmpeg mixed it. A scheduled audio/title interval can start at zero gain/opacity during a fade. |

No record supports saying that CapCut sharpened every frame, denoised the footage, repaired architecture, stabilized the camera, added room-specific masks, or generated narration. The “polish” here is editing, restrained color/text finishing, and soundtrack design. It should be judged on those changes.

## How to audit a particular frame yourself

For a delivered frame index `f`, polished time is `f / 24`. Locate the shot whose timeline contains that time; the recipe's original-source frame is `source_start_seconds × 24 + (f − shot_start_seconds × 24)`. All final boundaries land on original 24 fps frames.

For example, final **frame 600** starts at polished second **25**. It belongs to `video_3`, which begins at polished 22 s using source 58 s. Thus its original-source time is **61 s**, source frame **1464**. The frame receives the global local grade, has no active title, and falls in the piano-only interior section. CapCut's first cut had selected source 62–70 s for this room; Codex widened the source coverage to 58–70 s before the local render.

The CSVs are computed from the actual saved JSON, not typed by hand. They include frame index, output time, shot, requested source time, source-range status, recorded operation, rationale, and final fate; the final ledger also includes the recipe's source frame and scheduled finishing layers. Repeated explanations across neighboring rows are intentional: the saved edit usually applies the same instruction across a whole shot.

## Evidence and the boundary of certainty

- [CapCut AI seed](workflow-evidence/capcut_seed.json): the first selection, ordering, muted source audio, and piano settings.
- [Preview metadata](workflow-evidence/capcut_preview_probe.json): 30 fps, 2,250 frames, 75 s; measured from the saved CapCut preview for this tab.
- [Draft-editing code](workflow-evidence/polish_capcut_draft.py), [26-operation audit](workflow-evidence/capcut_polish_audit.json), and [cloud read-back](workflow-evidence/capcut_saved_cloud.json): which changes followed and who supplied their values.
- [Final render recipe](workflow-evidence/polished_render_recipe.json), [rendering code](workflow-evidence/render_polished_local.py), and [verification](workflow-evidence/polished_final_verification.json): what actually produced the final file.
- [Frame-ledger generator](workflow-evidence/build_capcut_frame_audit.py): how the two complete frame ledgers were derived.

This is a frame-indexed audit of recorded instructions and their rationale. It is not a claim to have recovered hidden model thoughts, observed every private backend operation, or visually inspected all 4,050 encoded frames. A codec-level image-matching analysis would be a separate investigation, particularly for the preview's 24-to-30 fps conversion and its overlong final request.
