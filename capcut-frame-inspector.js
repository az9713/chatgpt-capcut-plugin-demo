const frameVersion=document.getElementById('audit-version');
const frameNumber=document.getElementById('audit-frame');
const frameScrub=document.getElementById('audit-scrub');
const frameDetail=document.getElementById('audit-detail');
let frameAuditData;
function auditLine(label,value){
 const p=document.createElement('p');const strong=document.createElement('strong');
 strong.textContent=label+': ';p.append(strong,document.createTextNode(value));frameDetail.append(p);
}
function showAuditFrame(value){
 if(!frameAuditData)return;
 const version=frameVersion.value;const info=frameAuditData[version];
 const frame=Math.max(0,Math.min(info.count-1,Math.round(Number(value)||0)));
 for(const input of [frameNumber,frameScrub]){input.max=String(info.count-1);input.value=String(frame);}
 const shot=info.shots.find(s=>s.first<=frame&&frame<=s.last);
 const t=frame/info.fps;const source=shot.sourceStart+(frame-shot.first)/info.fps;
 frameDetail.replaceChildren();
 auditLine('Frame',`${frame} of ${info.count-1} · ${info.fps} fps · output ${t.toFixed(6)} s · ${shot.id} (${shot.label})`);
 auditLine('Shot coverage',`Frames ${shot.first}–${shot.last}; output ${shot.start}–${shot.start+shot.duration} s`);
 auditLine(version==='seed'?'Nominal source request':'Source according to local recipe',
  `${source.toFixed(6)} s${version==='final'?` · original frame ${Math.round(source*24)} at 24 fps`:''}`);
 if(version==='seed'){
  auditLine('Recorded CapCut action',shot.operation);
  auditLine('Image and sound instructions','Use the selected source excerpt; source audio muted; piano at seed volume 0.14. No title or color-filter segments.');
  auditLine('Source-image certainty','The preview’s 24-to-30 fps image resampling is not established by the saved draft. Requested time is not a verified pixel match.');
  if(shot.id==='video_8')auditLine('Overrun',source>=frameAuditData.sourceDuration?
   'This requested frame timestamp lies beyond the 200.750 s source end. The preview’s actual last-image handling is unknown.':
   'This frame starts within the source, but this shot requests 0.250 s beyond the source end.');
 }else{
  auditLine('Contribution','Codex revised this CapCut shot slot; FFmpeg rendered the original footage with local global color correction. The source index is recipe-derived, not a codec pixel-match result.');
  const title=frame>=84&&frame<180?'Pagoda at Dusk':frame>=1152&&frame<1236?'Library':frame>=1608&&frame<1680?'Tea Room':null;
  auditLine('Text layer',title?`${title} is scheduled, including its fade envelope. Codex authored it; FFmpeg draws it.`:'No title is scheduled on this frame.');
  auditLine('Audio layers',`CapCut piano, mixed locally${t<15||t>=70?'; wind/birds scheduled with fades':''}. Original audio muted.`);
 }
 if(t<2)auditLine('Music timing',version==='seed'?'Opening fade specified in seed.':'Local two-second piano fade-in.');
 else if(t>=71.5)auditLine('Music timing',version==='seed'?'Closing 3.5-second fade specified in seed.':'Local 3.5-second piano fade-out.');
 auditLine('Editorial justification (interpretation)',shot.why);
 auditLine('Fate of CapCut’s first choice',shot.fate);
 document.getElementById('audit-prev').disabled=frame===0;
 document.getElementById('audit-next').disabled=frame===info.count-1;
}
fetch('capcut-frame-audit.json').then(r=>{if(!r.ok)throw Error('Frame data unavailable');return r.json();})
 .then(data=>{frameAuditData=data;showAuditFrame(0);})
 .catch(()=>{frameDetail.textContent='The interactive ledger could not load. Use the complete CSV links below; check that the site data files loaded successfully.';});
frameNumber.addEventListener('input',()=>showAuditFrame(frameNumber.value));
frameScrub.addEventListener('input',()=>showAuditFrame(frameScrub.value));
frameVersion.addEventListener('change',()=>showAuditFrame(frameNumber.value));
document.getElementById('audit-prev').addEventListener('click',()=>showAuditFrame(Number(frameNumber.value)-1));
document.getElementById('audit-next').addEventListener('click',()=>showAuditFrame(Number(frameNumber.value)+1));
