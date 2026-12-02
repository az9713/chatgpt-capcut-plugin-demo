# Codex + CapCut: an inspectable video-editing demo

An architectural walkthrough becomes a 75-second showcase through a combination of **Codex coordination, CapCut AI editing and catalog assets, and an explicitly approved local FFmpeg finish**. This repository shows the result, the decisions, the handoffs, and the limits of what happened.

Related context: [the X post by @gdb supplied with this project](https://x.com/gdb/status/2127498902857236819). This repository documents our own experiment; it is not an official OpenAI or CapCut demonstration. We link the post without reproducing or relying on unverified post text.

## Play the original and polished videos together

**[Open “Pagoda at Dusk — compare the improvements”](https://az9713.github.io/chatgpt-capcut-plugin-demo/)**

[![Original and polished dining-room frames, with the original on the left and polished on the right. Click to open the synchronized player.](assets/comparison-preview.jpg)](https://az9713.github.io/chatgpt-capcut-plugin-demo/)

The live page plays both videos side by side, matches corresponding source moments, and explains **color, pacing, sound, and titles as the polished version plays**. Press **Play both** to begin. Select Original or Polished audio to hear one soundtrack at a time; disable Match scenes to watch the full original independently. Optional chapter pauses and previous/next controls support a guided review.

GitHub's README view does not execute this interactive HTML/JavaScript player. The image above and the links below open the actual live web pages on GitHub Pages.

| Measurement | Original | Delivered polished video |
|---|---:|---:|
| Duration | 200.750 s | 75.000 s |
| Frame rate | 24 fps | 24 fps |
| Resolution | 1280 × 720 | 1280 × 720 |
| Final frame count | — | 1,800 |
| Presentation | Continuous walkthrough | Nine selected shots, teaser, titles, restrained grade, piano, and sparse outdoor ambience |

The runtime reduction is **62.64%**, achieved by selecting and rearranging footage. Playback was not sped up. In matched mode the original jumps over removed passages, so turn matching off to judge the full original pacing.

## Live pages

Every published HTML document is a live GitHub Pages page, not a source-code link.

| Page | What to explore |
|---|---|
| [Showcase home](https://az9713.github.io/chatgpt-capcut-plugin-demo/) | The synchronized side-by-side player and live explanations. |
| [Comparison player](https://az9713.github.io/chatgpt-capcut-plugin-demo/pagoda-player.html) | The same player at its named URL. |
| [Comparison alias](https://az9713.github.io/chatgpt-capcut-plugin-demo/pagoda-comparison.html) | An alternate entry to the same comparison. |
| [Polished video only](https://az9713.github.io/chatgpt-capcut-plugin-demo/pagoda-single-player.html) | Watch or download the final 24 fps movie. |
| [Editing changes](https://az9713.github.io/chatgpt-capcut-plugin-demo/CAPCUT_EDIT_CHANGELOG.html#changes) | Every change, its justification, and its implementation owner. |
| [How it was made](https://az9713.github.io/chatgpt-capcut-plugin-demo/CAPCUT_EDIT_CHANGELOG.html#workflow) | The toolchain, data formats, local/cloud boundary, and evidence. |
| [Animated communication walkthrough](https://az9713.github.io/chatgpt-capcut-plugin-demo/CAPCUT_EDIT_CHANGELOG.html#workflow-visual) | Follow 12 handoffs; inspect the message summaries and source artifacts. |
| [Standalone workflow animation](https://az9713.github.io/chatgpt-capcut-plugin-demo/workflow-animation.html) | The animation as its own web page. |
| [CapCut: frame by frame](https://az9713.github.io/chatgpt-capcut-plugin-demo/CAPCUT_EDIT_CHANGELOG.html#capcut) | Nine-shot audit, frame inspector, and downloadable frame ledgers. |

## Who contributed what?

| Component | Actual contribution |
|---|---|
| **You** | Creative direction, corrections, requested 24 fps, and explicit approval of the local-render fallback. |
| **Codex** | Coordinated tools, inspected results, refined shots, authored finishing code and annotations, verified output, and built this site. |
| **CapCut AI** | Proposed the first 75-second cut: nine source excerpts, muted source audio, and a piano selection. Its preview was 30 fps. |
| **CapCut plugin and cloud** | Uploaded/referenced footage, exposed editing and material tools, provided catalog assets, and stored/read back the refined editable draft. Bundled Python builder functions applied Codex's explicit changes. |
| **FFmpeg / FFprobe and Python** | Read the saved shot timings, recreated text/color/audio finishing locally, encoded the final H.264/AAC MP4, and checked media properties, decoding, black intervals, and sound levels. |
| **Browser and GitHub Pages** | Deliver the public player, synchronize matching source moments, and display timed explanations. |
| **ElevenLabs** | Not used in the delivered render. Both added audio sources came from CapCut's catalog. |

```mermaid
flowchart LR
  U[User direction and approval] --> C[Codex]
  C <--> P[CapCut plugin]
  P <--> A[CapCut AI, assets and cloud draft]
  C --> B[Local builder: revised timeline JSON]
  B --> C
  C --> R[Python finishing recipe]
  A -. saved snapshot and catalog media .-> R
  R --> F[FFmpeg: render at 24 fps]
  F --> V[Verification and final MP4]
  V --> W[GitHub Pages comparison player]
  C --> W
```

The arrows summarize data dependencies and tool orchestration. The public animation separates individual exchanges and distinguishes instructions, results, and the blocked export route.

## What improved?

- **Pacing:** a three-second destination teaser, a shorter route through the building, more useful dining/library coverage, and a five-second landscape ending.
- **Color:** a deliberately subtle global correction moderates the amber cast while retaining dusk warmth.
- **Text:** “Pagoda at Dusk,” “Library,” and “Tea Room” appear briefly with fades.
- **Sound:** one quiet piano bed replaces the original soundtrack; wind and birds appear around the exterior and ending, with measured gains and fades.
- **Reviewability:** source-time matching, separate audio choices, live explanations, an animated workflow, and frame-indexed ledgers reveal how the result was assembled.

## The friction is part of the demo

The plugin's editing, asset, and cloud-draft operations succeeded. The CapCut browser editor repeatedly requested sign-in despite sign-ins, remained on loading/login screens, and the final login click did not respond. We did not obtain a successful final Studio export. After approval, the final was rendered locally from the original 24 fps footage and saved edit data.

The final color treatment is a comparable FFmpeg correction, **not a pixel-identical rendering of CapCut's proprietary filter**. The local text styles and final audio gains were also specified explicitly. CapCut did not automatically perform every improvement, and no new architectural imagery or narration was generated.

CapCut's private model reasoning is not exposed. The 2,250-row preview ledger reconstructs nominal requested source times at 30 fps; it does not prove its private image-resampling algorithm. The 1,800-row final ledger derives source frame indices from the explicit local 24 fps recipe. See the third report tab for the exact distinction.

## Evidence and reproducibility

- [Initial AI seed](workflow-evidence/capcut_seed.json), [draft-editing script](workflow-evidence/polish_capcut_draft.py), [26-operation audit](workflow-evidence/capcut_polish_audit.json), and [cloud read-back](workflow-evidence/capcut_saved_cloud.json).
- [Rendering script](workflow-evidence/render_polished_local.py), [command recipe](workflow-evidence/polished_render_recipe.json), [filter graph](workflow-evidence/polished_render.ffgraph), and [title file](workflow-evidence/polished_titles.ass).
- [Verification code](workflow-evidence/verify_polished_local.py), [saved measurements](workflow-evidence/polished_final_verification.json), and [12-frame review sheet](workflow-evidence/polished_final_review.jpg).
- [Every preview frame](workflow-evidence/capcut_preview_frames.csv), [every final frame](workflow-evidence/polished_final_frames.csv), and [ledger generator](workflow-evidence/build_capcut_frame_audit.py).

Published evidence normalizes machine-specific paths and omits internal cloud file-path fields. Private session/editor links, credentials, and standalone catalog audio downloads are not included. Editorial settings and measured results are preserved. Standalone audio copies obtained through CapCut are needed to repeat the local render; viewing this demo requires no CapCut account.

The final measures **−23.47 LUFS integrated**, **−5.76 dBTP true peak**, and **6.50 LU loudness range**. Saved checks report no decoding errors and no black intervals under the configured detector. These are bounded checks plus sampled visual review, not an exhaustive visual inspection of every frame.

## Run the site locally

```sh
git clone https://github.com/az9713/chatgpt-capcut-plugin-demo.git
cd chatgpt-capcut-plugin-demo
python scripts/serve.py
```

Open `http://127.0.0.1:64078/`. The small server supports HTTP byte ranges for synchronized video seeking. The deployed site uses GitHub Pages instead of this local server.

To rebuild the report HTML from Markdown:

```sh
python -m pip install -r requirements.txt
python scripts/build_site.py
python scripts/check_site.py
```

The browser assets are plain HTML, CSS, SVG, and JavaScript; no API keys, service calls, or frontend build tool are required to watch the videos or explore the explanations. GitHub Pages publishes the repository's `main` branch at the root with `.nojekyll`.
