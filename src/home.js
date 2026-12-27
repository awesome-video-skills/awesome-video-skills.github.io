const $=q=>document.querySelector(q),frame=$('.film'),stage=$('#stage'),play=$('.play'),head=$('.head'),clips=[...document.querySelectorAll('.clips button')],code=$('#code'),bits=JSON.parse($('#bits').textContent);
let film,on=false,t=0,last=0,seen=true,shown=-1;
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
function show(){
  film.seek(t);
  let i=clips.length-1;while(i&&t<+clips[i].dataset.at)i--;
  const c=clips[i],end=+(clips[i+1]?.dataset.at||film.duration),p=(t-c.dataset.at)/(end-c.dataset.at);
  head.style.transform=`translateX(${c.offsetLeft+c.offsetWidth*p}px)`;
  if(i!==shown){shown=i;code.innerHTML=bits[i];clips.forEach((b,k)=>k===i?b.setAttribute('aria-current','true'):b.removeAttribute('aria-current'))}
}
function tick(n){
  if(!on||!seen)return;
  t+=Math.min(.1,(n-last)/1000);last=n;
  if(t>=film.duration){t=film.duration;show();on=false;play.textContent='Replay';return}
  show();requestAnimationFrame(tick)
}
function go(v){on=v;play.textContent=on?'Pause':'Play';if(on){if(t>=film.duration)t=0;last=performance.now();requestAnimationFrame(tick)}}
play.onclick=()=>film&&go(!on);
clips.forEach(b=>b.onclick=()=>{if(film){t=+b.dataset.at;if(!on)go(true);show()}});
new IntersectionObserver(e=>{const was=seen;seen=e[0].isIntersecting;if(seen&&!was&&on){last=performance.now();requestAnimationFrame(tick)}}).observe(frame);
new ResizeObserver(()=>{stage.style.transform=`scale(${Math.max(frame.clientWidth/1920,frame.clientHeight/1080)*1.002})`;if(film&&!on)show()}).observe(frame);
async function start(){film=window.__video;await film.loaded;if(still){t=12;show()}else{show();go(true)}}
start();
