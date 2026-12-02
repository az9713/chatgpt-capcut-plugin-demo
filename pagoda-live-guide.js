'use strict';

// Review annotations follow the delivered polished timeline, not wall-clock time.
const editGuideCues = [
  {start:0,end:3,title:'Mountain-view teaser',
   color:'Compare the pink sky and timber. The same gentle, slightly cooler correction is used throughout.',
   pacing:'Three seconds from the ending move to the front, previewing the destination before the tour begins.'},
  {start:3,end:15,title:'Exterior and opening title',
   color:'Look at the pale walls and timber: slightly less amber and saturation, with the dusk warmth preserved.',
   pacing:'Returning to the exterior establishes the building. Twelve seconds give the approach room to breathe.'},
  {start:15,end:22,title:'Entry: skip the connecting passage',
   color:'Pale interior walls are a useful reference. The correction moderates the warm cast without making the room look cold.',
   pacing:'The cut jumps from source 00:12 to 00:16, removing four seconds of connecting movement.'},
  {start:22,end:34,title:'Dining room: prioritize the room',
   color:'Compare the light walls against the wooden ceiling. Saturation is reduced gently; the setting still reads as sunset.',
   pacing:'The source jumps from 00:23 to 00:58. Removing 35 seconds of navigation gets you to the furnished room sooner.'},
  {start:34,end:65,title:'Library: keep the useful room coverage',
   color:'Compare cream walls, warm wood, and the sky through the windows. This is subtle balancing, not a dramatic new look.',
   pacing:'An 18-second source gap is skipped. Then 31 continuous seconds explore the library, replacing more stair and wall-facing travel.'},
  {start:65,end:70,title:'Tea room: reveal and label',
   color:'Look at the pale screens and warm timber. The global correction preserves their relationship and the sunset outside.',
   pacing:'The source jumps from 01:59 to 03:10.750, omitting 71.75 seconds of travel to reach the tea-room reveal.'},
  {start:70,end:75,title:'Mountain view: a calmer ending',
   color:'Compare the mountain, pink sky, and window frames. The gentle grade preserves the dusk palette.',
   pacing:'Five seconds are reserved for the landscape payoff. This source range stays within the video’s actual ending.'}
];

const guideTitle=document.getElementById('guide-title');
const guideRange=document.getElementById('guide-range');
const guideColor=document.getElementById('guide-color');
const guidePacing=document.getElementById('guide-pacing');
const guideSound=document.getElementById('guide-sound');
const guideText=document.getElementById('guide-text');
const guideListening=document.getElementById('guide-listening');
const guideMode=document.getElementById('guide-mode');
const guideToggle=document.getElementById('guide-toggle');
const guideBody=document.getElementById('guide-body');
const guidePause=document.getElementById('guide-pause');
const guidePrevious=document.getElementById('guide-previous');
const guideNext=document.getElementById('guide-next');
let lastGuideIndex=-1,guideUpdating=false,guideSoundKey='',guideTextKey='',guideAudioKey='',guideModeKey='';

function guideIndex(t){for(let i=editGuideCues.length-1;i>=0;i--)if(t>=editGuideCues[i].start)return i;return 0;}
function guideTime(t){const m=Math.floor(t/60),s=Math.floor(t%60);return String(m).padStart(2,'0')+':'+String(s).padStart(2,'0');}

function soundExplanation(t){
 if(t<2)return ['intro-fade','The piano fades in over two seconds. Quiet wind and birds establish the outdoor setting beneath it.'];
 if(t<13.5)return ['outdoor','One piano bed plays with quiet wind and birds. Only the polished mix includes these added nature sounds.'];
 if(t<15)return ['outdoor-fade','The outdoor ambience fades out before the interior. The piano continues smoothly across the cut.'];
 if(t<70)return ['interior','Piano alone carries the interior scenes. Original embedded audio is replaced, avoiding two competing soundtracks.'];
 if(t<70.7)return ['ending-rise','Wind and birds gently return under the piano as the mountain-view ending begins.'];
 if(t<71.5)return ['ending-bed','Quiet nature ambience reconnects the closing landscape with the outdoor opening.'];
 if(t<73.5)return ['music-fade','The piano begins its 3.5-second fade-out, giving the closing image space to settle.'];
 return ['both-fade','Both piano and nature ambience fade away during the final seconds, avoiding an abrupt audio stop.'];
}

function onScreenExplanation(t){
 if(t>=3.5&&t<7.5)return ['title','On screen: “Pagoda at Dusk” names the project. Its short fade and restrained placement keep the architecture prominent.'];
 if(t>=48&&t<51.5)return ['library','On screen: “Library” briefly identifies the room, using a small lower label with a soft fade.'];
 if(t>=67&&t<70)return ['tea','On screen: “Tea Room” identifies the reveal without interrupting the camera movement.'];
 return ['none',''];
}

function updateGuide(t){
 if(guideUpdating)return;
 guideUpdating=true;
 try{
  const i=guideIndex(t),cue=editGuideCues[i],oldIndex=lastGuideIndex;
  const changed=i!==oldIndex;
  if(changed){
   // Set the index first: pausing triggers player events and re-enters update().
   lastGuideIndex=i;
   guideTitle.textContent=cue.title;
   guideRange.textContent=guideTime(cue.start)+'–'+guideTime(cue.end)+' · change '+(i+1)+' of '+editGuideCues.length;
   guideColor.textContent=cue.color;guidePacing.textContent=cue.pacing;
   guidePrevious.disabled=i===0;guideNext.disabled=i===editGuideCues.length-1;
  }
  const sound=soundExplanation(t);
  if(sound[0]!==guideSoundKey){guideSoundKey=sound[0];guideSound.textContent=sound[1];}
  const text=onScreenExplanation(t);
  if(text[0]!==guideTextKey){guideTextKey=text[0];guideText.textContent=text[1];guideText.hidden=!text[1];}
  if(audio.value!==guideAudioKey){
   guideAudioKey=audio.value;
   guideListening.textContent=audio.value==='polished'?'Hearing: polished mix':audio.value==='original'?'Hearing: original audio. Select Polished to hear the described mix.':'Both videos muted. Select Polished to hear the described mix.';
  }
  if(String(match.checked)!==guideModeKey){
   guideModeKey=String(match.checked);
   guideMode.textContent=match.checked?'Notes follow the polished timeline; the left side jumps to the matching source moment.':'Notes follow the polished video only. Enable Match scenes to align the original frames.';
  }
  if(changed&&oldIndex>=0&&guidePause.checked&&!polished.paused&&!polished.seeking){
   pauseBoth();state.textContent='Paused for explanation: '+cue.title;
  }
 }finally{guideUpdating=false;}
}

guideToggle.onclick=()=>{
 const hide=!guideBody.hidden;guideBody.hidden=hide;
 guideToggle.textContent=hide?'Show explanations':'Hide explanations';
 guideToggle.setAttribute('aria-expanded',String(!hide));
 document.body.classList.toggle('guide-visible',!hide);
};
function jumpGuide(direction){
 pauseBoth();const target=Math.max(0,Math.min(editGuideCues.length-1,guideIndex(polished.currentTime)+direction));
 seekPolished(editGuideCues[target].start);updateGuide(polished.currentTime);
}
guidePrevious.onclick=()=>jumpGuide(-1);guideNext.onclick=()=>jumpGuide(1);
updateGuide(polished.currentTime);
