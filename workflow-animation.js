/* An authored reconstruction of saved handoffs, not a live service monitor. */
(()=>{
const root=document.getElementById('workflow-visual');if(!root)return;
const steps=[
 {name:'Creative brief',phase:'YOU SET THE DIRECTION',route:['you','codex'],title:'Your request becomes an editing objective',
  description:'Codex receives your requests for a tighter architectural showcase, titles, restrained color, sound, and 24 fps delivery.',
  message:'Natural-language instructions in this chat.',purpose:'Specify the result and constraints before choosing tools.',
  payload:{summary:'75-second showcase; teaser; restrained titles and color; piano plus sparse outdoor ambience',delivery_fps:24},evidence:'CAPCUT_EDIT_CHANGELOG.md'},
 {name:'Upload + request',phase:'CODEX CALLS A CLOUD TOOL',route:['codex','plugin','cloud'],title:'The plugin makes CapCut available to Codex',
  description:'The original footage is uploaded and referenced by a CapCut media ID. The AI editing interface receives an editing request. The diagram groups upload and job submission; it does not claim all video bytes traveled inside an MCP message.',
  message:'Tool arguments, a media reference, and separately transferred media bytes.',purpose:'Let CapCut edit existing footage and return a trackable editing job.',
  payload:{source_file:'pagoda_walk.mp4',source_reference:'vid://v12c36gd000cdc7fe6vog65mpti7istg',job_status:'completed'},evidence:'workflow-evidence/capcut_seed.json'},
 {name:'Rough-cut result',phase:'CAPCUT RETURNS A PROPOSAL',route:['cloud','plugin','codex'],kind:'data',title:'An AI cut comes back as media and timeline data',
  description:'CapCut supplies a 75-second, 30 fps preview and the editable seed: nine source excerpts, muted source audio, and a piano segment. Progress is retrieved through the editing job interface.',
  message:'Preview media, structured timeline JSON, media IDs, and task status.',purpose:'Give Codex an inspectable starting point for refinement.',
  payload:{preview:{seconds:75,fps:30,frames:2250},seed:{video_segments:9,piano_segments:1,text_segments:0,color_filter_segments:0}},evidence:'workflow-evidence/capcut_seed.json'},
 {name:'Local refinement',phase:'CODEX DIRECTS EXPLICIT EDITS',route:['codex','builder','codex'],title:'Builder functions revise the timeline locally',
  description:'Codex writes a Python script calling CapCut’s bundled draft-editing functions. These modify a local dictionary; they are not another autonomous AI edit. Validation and warnings return with the changed draft.',
  message:'Python function arguments → revised JSON, affected segment IDs, and validation results.',purpose:'Replace navigation-heavy passages, widen room coverage, add labels/ambience, and correct the source overrun.',
  payload:{operations:26,example:{segment:'video_3',source_seconds:[58,70],timeline_seconds:[22,34]},outputs:['capcut_polished.json','capcut_polish_audit.json']},evidence:'workflow-evidence/polish_capcut_draft.py'},
 {name:'Save + read back',phase:'A COMPLETE DRAFT CROSSES THE CLOUD BOUNDARY',route:['codex','plugin','cloud','plugin','codex'],kind:'data',title:'The cloud stores a versioned editable draft',
  description:'Codex sends the complete revised stdraft with its session/base version. The interface returns a package version, a cloud read-back, and editor links. The saved snapshot becomes the local renderer’s timing input.',
  message:'Full draft JSON and version information → stored draft, read-back JSON, and editor URLs.',purpose:'Persist the edit and verify what CapCut stored, while guarding against stale versions.',
  payload:{saved_file:'capcut_saved_cloud.json',video_segments:9,text_segments:3,audio_segments:3,color_filter_segments:1,note:'Read-back can differ structurally from submitted JSON.'},evidence:'workflow-evidence/capcut_saved_cloud.json'},
 {name:'Studio blocked',phase:'THE INTERACTIVE EXPORT ROUTE FAILS',route:['codex','editor'],kind:'fail',title:'The saved draft does not guarantee a working editor',
  description:'Editor links were opened, but repeated sign-in/loading failures prevented usable playback/export. Plugin/cloud operations had succeeded. The precise internal authentication/startup cause was not established.',
  message:'Editor navigation and authentication UI; no successful final Studio export.',purpose:'This attempted route would have supplied interactive editing and export, but it remained blocked.',
  payload:{observed:'Repeated sign-in requests; final login click unresponsive; editor failed to initialize',draft_saved:true,successful_studio_export:false},evidence:'CAPCUT_PLUGIN_NOTES.md'},
 {name:'Approve fallback',phase:'YOU AUTHORIZE A DIFFERENT FINISH',route:['codex','you','codex'],kind:'data',title:'You approve a local 24 fps render',
  description:'After the editor blockage, you explicitly authorize local rendering with a comparable subtle color correction. Codex can proceed using the saved timeline and local media.',
  message:'Explanation of the blocker → explicit approval in the chat.',purpose:'Authorize the changed rendering route and the replacement for CapCut’s proprietary filter.',
  payload:{approved_route:'Local rendering',fps:24,color:'Comparable subtle local correction; not the proprietary CapCut LUT'},evidence:'CAPCUT_PLUGIN_NOTES.md'},
 {name:'Build recipe',phase:'CODEX TRANSLATES INTENT INTO EXECUTABLE INSTRUCTIONS',route:['codex','python'],title:'Saved shot timing becomes a local finishing recipe',
  description:'Python reads the cloud snapshot’s nine video timings. Codex explicitly writes the local text styles, color filters, audio gains, and routing. The script does not automatically translate every CapCut feature.',
  message:'Saved JSON + original video + two catalog audio files + authored Python/ASS/filter graph.',purpose:'Make the final operations explicit and reproducible from the original 24 fps source.',
  payload:{video:'pagoda_walk.mp4',audio:['capcut_piano.m4a','capcut_wind_birds.mp3'],timing:'capcut_saved_cloud.json',titles:'polished_titles.ass',filters:'polished_render.ffgraph'},evidence:'workflow-evidence/render_polished_local.py'},
 {name:'Render locally',phase:'PYTHON STARTS A MEDIA PROCESS',route:['python','ffmpeg'],title:'FFmpeg performs the actual picture and sound processing',
  description:'Python launches FFmpeg using subprocess.run and an argument list. FFmpeg reads local files, cuts and joins footage, applies the grade and titles, mixes audio, and encodes H.264/AAC.',
  message:'Command arguments, file paths, ASS subtitles, and an FFmpeg filter graph.',purpose:'Produce the final 75-second movie at the requested 24 fps.',
  payload:{video:{codec:'libx264',crf:18,fps:24,size:'1280×720'},audio:{codec:'aac',sample_rate:48000,bitrate:'192k'},output:'pagoda_polished_24fps.mp4'},evidence:'workflow-evidence/polished_render_recipe.json'},
 {name:'Verify output',phase:'MEASUREMENTS RETURN TO CODEX',route:['ffmpeg','python','codex'],kind:'data',title:'Files and measurements close the feedback loop',
  description:'FFprobe checks metadata; FFmpeg checks decoding, black intervals, and audio level. Python saves measurements and creates a sampled review sheet. Codex inspects the results and playback.',
  message:'MP4 + metadata + process logs + measured JSON + sample frames.',purpose:'Check the delivered artifact rather than trusting a successful job status alone.',
  payload:{seconds:75,frames:1800,fps:'24/1',decode_errors:[],black_intervals_detected:[],integrated_LUFS:-23.47,true_peak_dBTP:-5.76,note:'Configured checks and sampled visual review; not an exhaustive image audit.'},evidence:'workflow-evidence/polished_final_verification.json'},
 {name:'Serve playback',phase:'LOCAL FILES REACH THE BROWSER',route:['python','player'],kind:'data',title:'The comparison player requests local video bytes',
  description:'Originally, a local Python server served the final and seek-optimized original with byte-range support. This public edition delivers the same relative media assets through GitHub Pages. Browser video elements play them; JavaScript maps polished time to source time and selects one audio mix.',
  message:'Local HTTP requests/responses carrying media bytes and the shot map.',purpose:'Compare corresponding images without a CapCut Studio session.',
  payload:{host:'127.0.0.1:64078',range_requests:true,example:{polished_second:25,original_second:61},audio:'One selected soundtrack unmuted'},evidence:'workflow-evidence/serve_video_player.py'},
 {name:'Explain the edit',phase:'CODEX ADDS THE REVIEW INTERFACE',route:['codex','player'],title:'Authored notes follow the polished timeline',
  description:'Codex writes the Color, Pacing, Sound, and title explanations in JavaScript. Player events select the matching note as you watch or seek. Neither CapCut nor a live AI service interprets each frame during playback.',
  message:'HTML, CSS, timed JavaScript notes, and the shot-time mapping.',purpose:'Make editing decisions visible and allow a guided comparison.',
  payload:{guide:'pagoda-live-guide.js',chapters:7,features:['Timed notes','Previous/next change','Optional chapter pause'],ElevenLabs:'Not used'},evidence:'pagoda-live-guide.js'}
];
const svgNS='http://www.w3.org/2000/svg';
const nodes={you:[110,64],codex:[450,64],plugin:[790,64],builder:[110,244],cloud:[450,244],editor:[790,244],python:[110,424],ffmpeg:[450,424],player:[790,424]};
const el=id=>document.getElementById(id);const play=el('wv-play');let index=0,playing=false,elapsed=0,lastTime=0,animation=0,paths=[],packets=[];
const reduced=matchMedia('(prefers-reduced-motion: reduce)');
function svgEl(tag,attrs){const item=document.createElementNS(svgNS,tag);for(const[k,v]of Object.entries(attrs))item.setAttribute(k,String(v));return item;}
function paint(){
 const step=steps[index];el('wv-counter').textContent=`Step ${index+1} of ${steps.length}`;
 el('wv-phase').textContent=step.phase;el('wv-title').textContent=step.title;el('wv-description').textContent=step.description;
 el('wv-message').textContent=step.message;el('wv-purpose').textContent=step.purpose;
 el('wv-envelope-label').textContent='Evidence-derived summary / illustrative envelope. This is not a raw API request or network transcript.';
 el('wv-payload').textContent=JSON.stringify(step.payload,null,2);el('wv-evidence').href=step.evidence;
 el('wv-edges').replaceChildren();el('wv-packets').replaceChildren();paths=[];packets=[];
 document.querySelectorAll('.wv-node').forEach(n=>{n.classList.toggle('wv-active',step.route.includes(n.dataset.node));n.classList.toggle('wv-blocked',step.kind==='fail'&&n.dataset.node==='editor');});
 for(let i=0;i<step.route.length-1;i++){
  const [ax,ay]=nodes[step.route[i]],[bx,by]=nodes[step.route[i+1]];
  // Offset return lanes so a request and its reply stay visually distinct.
  const dx=bx-ax,dy=by-ay,dist=Math.hypot(dx,dy),bend=(i%2?1:-1)*26;
  const edge=Math.min(94/Math.abs(dx),43/Math.abs(dy));
  const sx=ax+dx*edge,sy=ay+dy*edge,ex=bx-dx*edge,ey=by-dy*edge;
  const cx=(sx+ex)/2-dy/dist*bend,cy=(sy+ey)/2+dx/dist*bend;
  const kind=step.kind==='data'?' wv-data':step.kind==='fail'?' wv-fail':'';
  const path=svgEl('path',{d:`M ${sx} ${sy} Q ${cx} ${cy} ${ex} ${ey}`,class:'wv-edge'+kind});
  el('wv-edges').append(path);paths.push(path);
  const packet=svgEl('circle',{r:6,class:'wv-packet'+kind,visibility:'hidden'});el('wv-packets').append(packet);packets.push(packet);
 }
 el('wv-prev').disabled=index===0;el('wv-next').disabled=index===steps.length-1;
 [...el('wv-stages').children].forEach((button,i)=>button.setAttribute('aria-pressed',String(i===index)));
 updateMotion();
}
function updateMotion(){
 const fraction=Math.min(1,elapsed/Number(el('wv-speed').value));el('wv-progress-fill').style.width=`${fraction*100}%`;
 const travel=fraction*paths.length;const active=Math.min(paths.length-1,Math.floor(travel));
 for(let i=0;i<paths.length;i++){
  const show=playing&&!reduced.matches&&i===active;packets[i].setAttribute('visibility',show?'visible':'hidden');
  if(show){const point=paths[i].getPointAtLength(paths[i].getTotalLength()*Math.min(.99,travel-i));packets[i].setAttribute('cx',point.x);packets[i].setAttribute('cy',point.y);}
 }
}
function pause(){playing=false;cancelAnimationFrame(animation);play.textContent='Play walkthrough';updateMotion();}
function visible(){return !document.getElementById('workflow').hidden&&!document.hidden;}
function tick(now){
 if(!playing)return;if(!visible()){pause();return;}
 elapsed+=Math.min(100,now-lastTime);lastTime=now;
 if(elapsed>=Number(el('wv-speed').value)){
  if(index===steps.length-1){elapsed=Number(el('wv-speed').value);pause();return;}
  index++;elapsed=0;paint();
 }else updateMotion();
 animation=requestAnimationFrame(tick);
}
function start(){if(index===steps.length-1&&elapsed>=Number(el('wv-speed').value)){index=0;elapsed=0;paint();}playing=true;play.textContent='Pause walkthrough';lastTime=performance.now();animation=requestAnimationFrame(tick);}
function choose(next){pause();index=next;elapsed=0;paint();}
steps.forEach((step,i)=>{const button=document.createElement('button');button.type='button';button.textContent=`${i+1}. ${step.name}`;button.setAttribute('aria-pressed','false');button.addEventListener('click',()=>choose(i));el('wv-stages').append(button);});
play.addEventListener('click',()=>playing?pause():start());el('wv-prev').addEventListener('click',()=>choose(Math.max(0,index-1)));el('wv-next').addEventListener('click',()=>choose(Math.min(steps.length-1,index+1)));el('wv-reset').addEventListener('click',()=>choose(0));
el('wv-speed').addEventListener('change',()=>{elapsed=0;updateMotion();});
new MutationObserver(()=>{if(!visible()&&playing)pause();}).observe(document.getElementById('workflow'),{attributes:true,attributeFilter:['hidden']});
document.addEventListener('visibilitychange',()=>{if(document.hidden&&playing)pause();});
paint();
})();
