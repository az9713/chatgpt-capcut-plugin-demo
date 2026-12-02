const reportTabs=[...document.querySelectorAll('[role="tab"]')];
function activateReportTab(id,focus=false){
 for(const tab of reportTabs){
  const active=tab.getAttribute('aria-controls')===id;
  tab.setAttribute('aria-selected',String(active));tab.tabIndex=active?0:-1;
  document.getElementById(tab.getAttribute('aria-controls')).hidden=!active;
  if(active&&focus)tab.focus();
 }
}
function readReportHash(){
 let id;try{id=decodeURIComponent(location.hash.slice(1));}catch{ id=''; }
 const target=document.getElementById(id);
 const panel=target?.closest('[role="tabpanel"]');
 activateReportTab(panel?.id||'changes');
 if(target&&target!==panel)requestAnimationFrame(()=>target.scrollIntoView());
}
for(const [index,tab]of reportTabs.entries()){
 tab.addEventListener('click',()=>{const id=tab.getAttribute('aria-controls');activateReportTab(id);history.replaceState(null,'','#'+id);});
 tab.addEventListener('keydown',event=>{
  let next;if(event.key==='ArrowRight')next=(index+1)%reportTabs.length;
  if(event.key==='ArrowLeft')next=(index+reportTabs.length-1)%reportTabs.length;
  if(event.key==='Home')next=0;if(event.key==='End')next=reportTabs.length-1;
  if(next===undefined)return;event.preventDefault();reportTabs[next].click();reportTabs[next].focus();
 });
}
addEventListener('hashchange',readReportHash);readReportHash();
