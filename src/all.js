document.addEventListener('click',async e=>{
  const b=e.target.closest('[data-copy]');
  if(b){try{await navigator.clipboard.writeText(b.dataset.copy);b.textContent='Copied'}catch{b.textContent='Select it'}setTimeout(()=>b.textContent='Copy',1600)}
  const c=e.target.closest('button.clip');
  if(c){const d=document.createElement('div');d.className=c.className;d.style.cssText=c.style.cssText;d.innerHTML=`<video controls autoplay playsinline poster="${c.querySelector('img').src}" src="${c.dataset.src}"></video>`;c.replaceWith(d);d.firstChild.focus()}
});
