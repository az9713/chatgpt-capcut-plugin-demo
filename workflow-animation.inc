<section id="workflow-visual" class="wv" aria-label="Animated tool communication walkthrough">
<div class="wv-top"><div><span class="wv-eyebrow">INSIDE THIS PROJECT</span><h3>Follow one edit from request to playback</h3></div><span id="wv-counter" class="wv-count">Step 1 of 12</span></div>
<div class="wv-controls"><button id="wv-play" type="button">Play walkthrough</button><button id="wv-prev" type="button">Previous step</button><button id="wv-next" type="button">Next step</button><button id="wv-reset" type="button">Restart</button><label for="wv-speed">Pace</label><select id="wv-speed"><option value="7000">Read slowly</option><option value="4500" selected>Normal</option><option value="2200">Quick overview</option></select></div>
<div class="wv-progress" aria-hidden="true"><div id="wv-progress-fill"></div></div>
<div class="wv-map-wrap"><svg id="wv-map" viewBox="0 0 900 500" role="img" aria-labelledby="wv-svg-title wv-svg-desc">
<title id="wv-svg-title">Tools and data in the pagoda editing workflow</title><desc id="wv-svg-desc">Codex coordinates CapCut cloud editing and local Python and FFmpeg programs. The selected step highlights communicating components. A text explanation follows the diagram.</desc>
<defs><marker id="wv-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="context-stroke"/></marker></defs>
<g class="wv-lanes"><rect x="8" y="18" width="884" height="92" rx="14"/><rect x="8" y="195" width="884" height="100" rx="14"/><rect x="8" y="375" width="884" height="100" rx="14"/></g>
<g id="wv-edges"></g>
<g class="wv-node" data-node="you" transform="translate(20 25)"><rect width="180" height="78" rx="11"/><text x="90" y="31">You</text><text class="wv-sub" x="90" y="53">Direction + approval</text></g>
<g class="wv-node" data-node="codex" transform="translate(360 25)"><rect width="180" height="78" rx="11"/><text x="90" y="31">Codex</text><text class="wv-sub" x="90" y="53">Coordinator + code</text></g>
<g class="wv-node" data-node="plugin" transform="translate(700 25)"><rect width="180" height="78" rx="11"/><text x="90" y="31">CapCut plugin</text><text class="wv-sub" x="90" y="53">Tool interface</text></g>
<g class="wv-node" data-node="builder" transform="translate(20 205)"><rect width="180" height="78" rx="11"/><text x="90" y="31">Builder + JSON</text><text class="wv-sub" x="90" y="53">Local draft edits</text></g>
<g class="wv-node" data-node="cloud" transform="translate(360 205)"><rect width="180" height="78" rx="11"/><text x="90" y="31">CapCut cloud</text><text class="wv-sub" x="90" y="53">AI + assets + draft</text></g>
<g class="wv-node" data-node="editor" transform="translate(700 205)"><rect width="180" height="78" rx="11"/><text x="90" y="31">Browser editor</text><text class="wv-sub" x="90" y="53">Studio export blocked</text></g>
<g class="wv-node" data-node="python" transform="translate(20 385)"><rect width="180" height="78" rx="11"/><text x="90" y="31">Python + files</text><text class="wv-sub" x="90" y="53">Local finishing recipe</text></g>
<g class="wv-node" data-node="ffmpeg" transform="translate(360 385)"><rect width="180" height="78" rx="11"/><text x="90" y="31">FFmpeg / FFprobe</text><text class="wv-sub" x="90" y="53">Render + measure</text></g>
<g class="wv-node" data-node="player" transform="translate(700 385)"><rect width="180" height="78" rx="11"/><text x="90" y="31">Comparison player</text><text class="wv-sub" x="90" y="53">HTTP + browser</text></g>
<g id="wv-packets"></g>
</svg></div>
<div class="wv-legend"><span><i class="wv-blue"></i>Instructions</span><span><i class="wv-green"></i>Data / results</span><span><i class="wv-amber"></i>Blocked route</span><span>ElevenLabs: unused in this render</span></div>
<div id="wv-story" class="wv-story" aria-live="polite"><span id="wv-phase" class="wv-eyebrow"></span><h4 id="wv-title"></h4><p id="wv-description"></p><dl><div><dt>What crosses the boundary</dt><dd id="wv-message"></dd></div><div><dt>Why this step exists</dt><dd id="wv-purpose"></dd></div></dl><details><summary>Inspect the handoff and its evidence</summary><p id="wv-envelope-label"></p><pre><code id="wv-payload"></code></pre><a id="wv-evidence">Inspect supporting artifact</a></details></div>
<div id="wv-stages" class="wv-stages" role="group" aria-label="Choose a workflow step"></div>
<p class="wv-note">The cloud and local tools exchange explicit inputs and outputs through Codex. No direct CapCut-to-FFmpeg or ElevenLabs integration was used.</p>
</section>
