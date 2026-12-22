await (async()=>{const W=ms=>new Promise(s=>setTimeout(s,ms));await W(2500);
const q=s=>document.querySelector(s);const t=(q('h1')||{}).innerText||'';
const pm=q('meta[itemprop=price]');let precio=pm?pm.content:'';if(!precio){const f=q('.ui-pdp-price__second-line .andes-money-amount__fraction');precio=f?f.innerText:'';}
const rating=((q('.ui-pdp-review__rating')||{}).innerText||'').trim();const op=(((q('.ui-pdp-review__amount')||{}).innerText||'').match(/[\d.,]+/)||[''])[0];
const img=((q('.ui-pdp-gallery__figure img')||q('figure img')||{}).src||'');const imgid=(img.match(/D_NQ_NP_(?:2X_)?([\w-]+?)-[A-Z]\.\w+$/)||img.match(/D_\w+?_([\d]+-ML\w+_\d+)/)||['',''])[1];
const specs={};document.querySelectorAll('.andes-table tr, table tr').forEach(r=>{const th=r.querySelector('th'),td=r.querySelector('td');if(th&&td&&Object.keys(specs).length<14)specs[th.innerText.trim()]=td.innerText.trim();});
const feats=[...document.querySelectorAll('.ui-vpp-highlighted-specs__features-list li, .ui-pdp-features li')].map(l=>l.innerText.trim()).slice(0,6);
const vend=((q('.ui-pdp-subtitle')||{}).innerText||'');const seller=((q('.ui-pdp-seller__link-trigger-button, .ui-pdp-seller__header__title')||{}).innerText||'').slice(0,60);
let link='';const btn=[...document.querySelectorAll('button,a')].find(b=>b.innerText.trim()==='Compartir'&&b.closest('nav,header,[class*=affiliat],[class*=Affiliat]'))||[...document.querySelectorAll('button')].find(b=>b.innerText.trim()==='Compartir');
if(btn){btn.click();for(let i=0;i<14&&!link;i++){await W(700);const ta=[...document.querySelectorAll('textarea,input')].map(x=>x.value).find(v=>/meli\.la\//.test(v));if(ta)link=ta.match(/https:\/\/meli\.la\/\w+/)[0];}}
const d={t,precio,rating,op,imgid,vend,seller,specs,feats,link,url:location.href.split('?')[0].split('#')[0]};localStorage.setItem('lqficha_'+(location.pathname.match(/MLM\d+/)||['x'])[0],JSON.stringify(d));return JSON.stringify(d).slice(0,990);})()
