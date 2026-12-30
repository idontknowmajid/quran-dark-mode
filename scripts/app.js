// S: [slug, name, Arabic, page, position on page 0-1]; P: same for paras
const S=__S__,P=__P__;
const $=i=>document.getElementById(i),B=document.body.dataset,base=B.base,full=B.kind==='full';
if(B.kind==='home'){
  const key=s=>s.toLowerCase().replace(/ee/g,'i').replace(/oo/g,'u').replace(/e/g,'a').replace(/o/g,'u').replace(/[^a-z0-9\u0600-\u06ff]/g,'').replace(/(.)\1/g,'$1'),rows=[...document.querySelectorAll('#surahs li')];
  $('q').oninput=()=>{const q=key($('q').value);let any=0;rows.forEach((r,i)=>{r.hidden=q&&!key(r.textContent).includes(q);any+=!r.hidden});$('none').hidden=any>0};
}else{
  const imgs=document.querySelectorAll('.pages img'),FIRST=2;
  const here=()=>{const y=scrollY+innerHeight*.3,step=imgs[1].offsetTop-imgs[0].offsetTop,i=Math.max(0,Math.min(imgs.length-1,Math.floor((y-imgs[0].offsetTop)/step)));return[i+FIRST,(y-imgs[i].offsetTop)/imgs[i].offsetHeight]};
  const go=(p,f)=>{const m=imgs[p-FIRST];scrollTo(0,m.offsetTop+m.offsetHeight*f);last=scrollY};
  const show=k=>{
    const d=k==='s'?S:P;let now=-1;
    if(full){const[p,f]=here();d.forEach((x,i)=>{if(x[3]<p||(x[3]===p&&x[4]<=f))now=i})}else now=d.findIndex(x=>x[0]===B.slug);
    $('ts').setAttribute('aria-selected',k==='s');$('tp').setAttribute('aria-selected',k!=='s');
    $('list').innerHTML=d.map((x,i)=>`<li><a href="${base}${x[0]}/" data-i="${i}"${i===now?' class="now" aria-current="true"':''}><span class="n">${i+1}</span><span>${x[1]}</span><span class="a" lang="ar">${x[2]}</span></a></li>`).join('');
    $('list').onclick=e=>{const a=e.target.closest('a');if(!a||!full||e.metaKey||e.ctrlKey)return;e.preventDefault();$('menu').close();const x=d[a.dataset.i];go(x[3],x[4])};
    $('list').scrollTop=0;if(now>0)$('list').children[now].scrollIntoView({block:'center'});
  };
  $('open').onclick=()=>{$('menu').showModal();show(B.kind==='para'?'p':'s')};
  $('ts').onclick=()=>show('s');$('tp').onclick=()=>show('p');
  $('close').onclick=()=>$('menu').close();
  $('menu').onclick=e=>{if(e.target===$('menu'))$('menu').close()};
  // the button hides while reading down; scroll up or tap a page to bring it back
  var last=scrollY;
  addEventListener('scroll',()=>{const y=scrollY;if(Math.abs(y-last)<12)return;$('open').classList.toggle('off',y>last&&y>80);last=y},{passive:true});
  document.querySelector('.pages').onclick=()=>$('open').classList.toggle('off');
}
