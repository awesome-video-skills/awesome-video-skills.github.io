const $=q=>document.querySelector(q),frame=$('#film'),play=$('.play'),head=$('.head'),clips=[...document.querySelectorAll('.clips button')],code=$('#code'),bits=JSON.parse($('#bits').textContent);
let film,on=false,t=0,last=0,seen=true,shown=-1;
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
function show(){
  film.seek(t);
  let i=clips.length-1;while(i&&t<+clips[i].dataset.at)i--;
  const c=clips[i],end=+(clips[i+1]?.dataset.at||film.duration),p=(t-c.dataset.at)/(end-c.dataset.at);
  head.style.transform=`translateX(${c.offsetLeft+c.offsetWidth*p}px)`;
  if(i!==shown){shown=i;code.innerHTML=bits[i];clips.forEach((b,k)=>k===i?b.setAttribute('aria-current','true'):b.removeAttribute('aria-current'))}
}
function tick(n){if(!on||!seen)return;t=(t+Math.min(.1,(n-last)/1000))%film.duration;last=n;show();requestAnimationFrame(tick)}
function go(v){on=v;play.textContent=on?'Pause':'Play';if(on){last=performance.now();requestAnimationFrame(tick)}}
play.onclick=()=>film&&go(!on);
clips.forEach(b=>b.onclick=()=>{if(film){t=+b.dataset.at+(on?0:1);show()}});
new IntersectionObserver(e=>{const was=seen;seen=e[0].isIntersecting;if(seen&&!was&&on){last=performance.now();requestAnimationFrame(tick)}}).observe(frame);
async function start(){film=frame.contentWindow.__video;if(!film)return;await film.loaded;if(still){t=12;show()}else{show();go(true)}}
frame.contentDocument?.readyState==='complete'&&frame.contentWindow.__video?start():frame.addEventListener('load',start);
