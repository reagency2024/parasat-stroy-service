/* PARASAT Stroy Service — interactions */
(function(){
  'use strict';
  var d=document, root=d.documentElement;
  root.classList.add('js');
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var WA='77000000000'; // ЗАМЕНИТЕ: номер WhatsApp компании без "+"

  /* header shadow on scroll */
  var header=d.querySelector('.header');
  if(header){
    var onScroll=function(){header.classList.toggle('is-stuck',window.scrollY>8)};
    onScroll(); window.addEventListener('scroll',onScroll,{passive:true});
  }
  /* burger */
  var burger=d.querySelector('.burger');
  if(burger){
    burger.addEventListener('click',function(){
      var open=d.body.classList.toggle('nav-open');
      burger.setAttribute('aria-expanded',open);
      d.body.style.overflow=open?'hidden':'';
    });
    d.addEventListener('keydown',function(e){if(e.key==='Escape'&&d.body.classList.contains('nav-open')){burger.click();burger.focus()}});
  }

  /* reveal on scroll */
  var rv=d.querySelectorAll('.rv');
  if('IntersectionObserver' in window && !reduce){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
    rv.forEach(function(el){io.observe(el)});
  } else rv.forEach(function(el){el.classList.add('in')});

  /* ---------- before / after ---------- */
  d.querySelectorAll('.ba').forEach(function(ba){
    var handle=ba.querySelector('.ba__handle'), out=ba.querySelector('.ba__readout b');
    var pos=50, raf=0;
    function set(p){
      pos=Math.max(0,Math.min(100,p));
      ba.style.setProperty('--pos',pos+'%');
      handle.setAttribute('aria-valuenow',Math.round(pos));
      handle.setAttribute('aria-valuetext','После ремонта: '+Math.round(100-pos)+'% кадра');
      if(out) out.textContent=Math.round(100-pos)+'%';
    }
    function fromEvent(e){var r=ba.getBoundingClientRect();return (e.clientX-r.left)/r.width*100}
    var dragging=false;
    ba.addEventListener('pointerdown',function(e){
      if(e.button!==0) return;
      dragging=true; ba.classList.add('is-drag'); ba.setPointerCapture(e.pointerId);
      ba.style.transition='none'; set(fromEvent(e));
    });
    ba.addEventListener('pointermove',function(e){
      if(!dragging) return;
      cancelAnimationFrame(raf); var x=fromEvent(e); raf=requestAnimationFrame(function(){set(x)});
    });
    function end(){dragging=false;ba.classList.remove('is-drag')}
    ba.addEventListener('pointerup',end); ba.addEventListener('pointercancel',end);
    handle.addEventListener('keydown',function(e){
      var step=e.shiftKey?10:2;
      if(e.key==='ArrowLeft'){set(pos-step);e.preventDefault()}
      else if(e.key==='ArrowRight'){set(pos+step);e.preventDefault()}
      else if(e.key==='Home'){set(0);e.preventDefault()}
      else if(e.key==='End'){set(100);e.preventDefault()}
    });
    /* authored moment: time-lapse plays once, then the level line sweeps to the middle */
    var vid=ba.querySelector('.ba__video'), replay=ba.querySelector('.ba__replay');
    function sweep(from){
      var t0=null, to=50, dur=1500; from=from==null?96:from;
      function tick(t){
        if(dragging) return;
        if(!t0) t0=t; var k=Math.min(1,(t-t0)/dur);
        var e=1-Math.pow(1-k,4); set(from+(to-from)*e);
        if(k<1) requestAnimationFrame(tick);
      }
      setTimeout(function(){requestAnimationFrame(tick)},250);
    }
    function loadVid(){
      if(vid.dataset.loaded) return; vid.dataset.loaded=1;
      [['webm','video/webm'],['mp4','video/mp4']].forEach(function(x){var s=d.createElement('source');s.src=vid.dataset['src'+x[0][0].toUpperCase()+x[0].slice(1)];s.type=x[1];vid.appendChild(s)});
      vid.load();
    }
    function stopVid(){
      if(!ba.classList.contains('is-video')) return;
      ba.classList.remove('is-video'); try{vid.pause()}catch(_){}
    }
    function playVid(){
      loadVid(); set(4); ba.classList.add('is-video');
      try{vid.currentTime=0}catch(_){}
      var p=vid.play(); if(p&&p.catch) p.catch(function(){stopVid();sweep()});
    }
    if(vid){
      vid.addEventListener('ended',function(){stopVid();sweep(4)});
      vid.addEventListener('error',function(){stopVid();replay.hidden=true;set(50)},true);
      ba.addEventListener('pointerdown',stopVid,true);
      handle.addEventListener('keydown',stopVid,true);
      replay.addEventListener('pointerdown',function(e){e.stopPropagation()},true);
      replay.addEventListener('click',function(e){e.stopPropagation();playVid()});
    }
    if(ba.hasAttribute('data-intro') && !reduce && 'IntersectionObserver' in window){
      set(96);
      var o=new IntersectionObserver(function(es){
        if(!es[0].isIntersecting) return; o.disconnect();
        if(vid) playVid(); else sweep();
      },{threshold:.35});
      o.observe(ba);
    } else set(50);
  });

  /* ---------- FAQ tabs ---------- */
  d.querySelectorAll('[data-tabs]').forEach(function(box){
    var btns=box.querySelectorAll('[role=tab]');
    btns.forEach(function(b){
      b.addEventListener('click',function(){
        btns.forEach(function(x){x.setAttribute('aria-selected',x===b)});
        box.querySelectorAll('.faq-pane').forEach(function(p){p.hidden=p.id!==b.getAttribute('aria-controls')});
      });
    });
  });

  /* ---------- marquee: duplicate content for loop ---------- */
  d.querySelectorAll('.marquee__track').forEach(function(t){t.innerHTML+=t.innerHTML});

  /* ---------- calculator ---------- */
  var calc=d.querySelector('[data-calc]');
  if(calc){
    // Ориентировочные ставки за работы, ₸ за м² (ЗАМЕНИТЕ на реальный прайс)
    var RATE={cosmetic:[18000,32000],capital:[45000,70000],turnkey:[40000,75000],premium:[90000,150000],whitebox:[30000,45000]};
    var OBJ={office:1,cafe:1.25,shop:.95,salon:1.2,warehouse:.6};
    var OBJN={office:'офис',cafe:'кафе / ресторан',shop:'магазин',salon:'салон / клиника',warehouse:'склад / производство'};
    var MAT={work:1,mat:1.85};
    var OPT={demo:4500,elec:9000,vent:8000,cond:6500,scs:4000,fire:2500,project:6000};
    var WEEKS={cosmetic:[2,4],capital:[8,12],turnkey:[6,10],premium:[10,16],whitebox:[4,6]};
    var area=calc.querySelector('#c-area'), areaNum=calc.querySelector('#c-area-num'), tape=calc.querySelector('.tape');
    var baths=calc.querySelector('#c-baths');
    var fmt=new Intl.NumberFormat('ru-RU');
    function money(n){return fmt.format(Math.round(n/1000)*1000)+' ₸'}
    function val(name){var el=calc.querySelector('input[name='+name+']:checked');return el?el.value:null}
    function compute(){
      var a=Math.max(20,Math.min(10000,+areaNum.value||0));
      var type=val('type'), obj=val('obj'), mat=val('mat');
      var r=RATE[type], k=OBJ[obj]*MAT[mat];
      var lo=r[0]*a*k, hi=r[1]*a*k;
      var nb=+baths.value;
      var parts={work:(lo+hi)/2/MAT[mat],mat:(lo+hi)/2-(lo+hi)/2/MAT[mat],opt:0};
      var night=false;
      calc.querySelectorAll('input[name=opt]:checked').forEach(function(c){
        if(c.value==='night'){night=true;return}
        var add=OPT[c.value]*a*(obj==='warehouse'&&c.value!=='fire'?.7:1);
        lo+=add*.9; hi+=add*1.1; parts.opt+=add;
      });
      if(type!=='cosmetic' && type!=='whitebox'){lo+=nb*250000;hi+=nb*450000;parts.opt+=nb*350000}
      if(night){var nw=parts.work*.15;lo*=1.15;hi*=1.15;parts.work+=nw;parts.mat*=1.15;parts.opt*=1.15}
      var w=WEEKS[type], scale=Math.max(1,Math.pow(a/150,.45));
      var wk=[Math.max(1,Math.round(w[0]*scale)),Math.round(w[1]*scale)];
      var mid=(lo+hi)/2;
      calc.querySelector('[data-out=total]').textContent=money(mid);
      calc.querySelector('[data-out=range]').textContent='от '+money(lo)+' до '+money(hi);
      calc.querySelector('[data-out=m2]').textContent=money(mid/a);
      calc.querySelector('[data-out=weeks]').textContent=wk[0]+'–'+wk[1]+' нед.';
      var sum=parts.work+parts.mat+parts.opt||1;
      [['work',parts.work],['mat',parts.mat],['opt',parts.opt]].forEach(function(p){
        var bar=calc.querySelector('[data-bar='+p[0]+']'); if(!bar) return;
        bar.querySelector('i').style.setProperty('--w',(p[1]/sum*100).toFixed(1)+'%');
        bar.querySelector('b').textContent=money(p[1]);
      });
      var t=calc.querySelector('[data-out=total]'); if(!reduce){t.classList.remove('flash');void t.offsetWidth;t.classList.add('flash')}
      var label=calc.querySelector('input[name=type]:checked').parentNode.textContent.trim();
      var msg='Здравствуйте! Рассчитал ремонт на сайте: '+OBJN[obj]+', '+label.toLowerCase()+', '+a+' м², санузлов: '+nb+(night?', работы ночью':'')+'. Ориентировочно '+money(mid)+'. Хочу точную смету.';
      calc.querySelectorAll('[data-wa]').forEach(function(l){l.href='https://wa.me/'+WA+'?text='+encodeURIComponent(msg)});
      var hid=d.querySelector('#calc-summary'); if(hid) hid.value=msg;
    }
    function syncTape(v){var min=+area.min,max=+area.max;tape.style.setProperty('--fill',((Math.min(max,v)-min)/(max-min)*100)+'%');calc.querySelector('.tape__fill').style.width=((Math.min(max,v)-min)/(max-min)*100)+'%'}
    area.addEventListener('input',function(){areaNum.value=area.value;syncTape(area.value);compute()});
    areaNum.addEventListener('input',function(){var v=+areaNum.value||0;area.value=Math.min(+area.max,Math.max(+area.min,v));syncTape(v);compute()});
    calc.querySelectorAll('[data-step]').forEach(function(b){b.addEventListener('click',function(){var v=Math.max(0,Math.min(5,+baths.value+ +b.dataset.step));baths.value=v;baths.textContent=v;compute()})});
    calc.addEventListener('change',compute);
    syncTape(area.value); compute();
  }

  /* ---------- forms: validate, then hand off to WhatsApp ---------- */
  d.querySelectorAll('form[data-lead]').forEach(function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var ok=true;
      f.querySelectorAll('[required]').forEach(function(inp){
        var err=inp.parentNode.querySelector('.field__err');
        var bad=!inp.value.trim()||(inp.type==='tel'&&inp.value.replace(/\D/g,'').length<10);
        inp.setAttribute('aria-invalid',bad);
        if(err) err.textContent=bad?(inp.type==='tel'?'Укажите номер полностью, например +7 701 123 45 67':'Заполните это поле'):'';
        if(bad&&ok){inp.focus();ok=false}
      });
      if(!ok) return;
      var data=new FormData(f), txt='Заявка с сайта PARASAT: ';
      data.forEach(function(v,k){if(v) txt+=k+': '+v+'; '});
      f.classList.add('is-sent');
      var btn=f.querySelector('[type=submit]'); if(btn){btn.disabled=true;btn.textContent='Заявка отправлена'}
      window.open('https://wa.me/'+WA+'?text='+encodeURIComponent(txt),'_blank','noopener');
    });
  });
  /* phone mask (light) */
  d.querySelectorAll('input[type=tel]').forEach(function(i){
    i.addEventListener('focus',function(){if(!i.value) i.value='+7 '});
    i.addEventListener('input',function(){i.removeAttribute('aria-invalid');var e=i.parentNode.querySelector('.field__err');if(e)e.textContent=''});
  });
})();
