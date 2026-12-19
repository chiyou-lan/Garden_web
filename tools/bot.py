"""自動試玩機器人：從第一章玩到第十六章，輸出每章報告。
用法：python tools/bot.py [難度 easy|normal|hard] [魔王 blood|ice|bone]
環境變數 SKILL=novice|normal|pro（機器人強度，預設 normal）
需要：pip install playwright，並有 Chrome。"""
import json, os, re, sys, tempfile
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIFF = sys.argv[1] if len(sys.argv) > 1 else 'normal'
KING = sys.argv[2] if len(sys.argv) > 2 else 'blood'
SKILL = os.environ.get('SKILL', 'normal')
SK = {'novice': dict(think=8, bv=70, bw=1.6, lead=0, ir=0, iskip=2, br=140, low=.25, smart=0, noise=.9, side=0),
      'normal': dict(think=2, bv=120, bw=2.6, lead=0, ir=40, iskip=0, br=230, low=.4, smart=0, noise=0, side=2.5),
      'pro':    dict(think=1, bv=170, bw=3.6, lead=.3, ir=75, iskip=0, br=280, low=.5, smart=1, noise=0, side=5)}[SKILL]
CHROME = os.environ.get('CHROME', '/usr/bin/google-chrome')
src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
src = src.replace("\n{\n", "\n{window.__t=()=>({G,state,SV,play,update,keys,keyT,openPick,snapOf,testBuild,FOUNTAINS,WORLD,BOSS:()=>BOSS,setState:v=>state=v});\n", 1)
tmp = os.path.join(tempfile.gettempdir(), 'garden_bot.html'); open(tmp, 'w', encoding='utf-8').write(src)

BOT_JS = r"""
(async (ci,snap,maxT,S)=>{let nx=0,ny=0,nT=0;const W2=(__t().WORLD||2400)/2;let t=__t();t.play(ci,snap);t=__t();const G=t.G;let minHp=1,steer=0,deaths=0;
 const hyp=(x,y)=>Math.hypot(x,y);const FT=t.FOUNTAINS||[];
 function pick(){for(let g=0;g<8&&(G.picks>0||G.abil.length);g++){try{t.openPick()}catch(e){}const bs=[...document.querySelectorAll('#cards button')];if(!bs.length){G.picks=0;break}
   const pref=S.noise?bs[Math.floor(Math.random()*bs.length)]:(bs.find(b=>/融合|進化|紫金/.test(b.textContent))||(S.smart&&bs.find(b=>/Lv ?[5-9]|升級/.test(b.textContent)))||bs[0]);pref.click()}t.setState('play')}
 function drive(){const P=G.P;let vx=0,vy=0;const low=P.hp<P.max*S.low;
   let ne=null,nd=1e9;
   for(const e of G.es){if(e.dead||e.ally)continue;const dx=P.x-e.x,dy=P.y-e.y,dd=hyp(dx,dy)||1,d=dd-e.r;
     if(e.b&&S.side&&(e.aim>0||e.dash>0)&&dd<700){const px=-dy/dd,py=dx/dd,sg=(px*(P.x-W2)+py*(P.y-W2))>0?-1:1;vx+=px*S.side*sg+dx/dd*1.2;vy+=py*S.side*sg+dy/dd*1.2}
     if(e.b){const R=S.br;if(d<R){const w=3.5*(R-d)/R;vx+=dx/dd*w;vy+=dy/dd*w}}
     else{if(d<26){vx+=dx/dd*1.6;vy+=dy/dd*1.6}else if(low&&d<120){vx+=dx/dd*.8;vy+=dy/dd*.8}if(d<nd){nd=d;ne=e}}}
   for(const b of G.eb){const bx=b.x+(b.vx||0)*S.lead,by=b.y+(b.vy||0)*S.lead,dx=P.x-bx,dy=P.y-by,d=hyp(dx,dy)||1;if(d<S.bv){const w=S.bw*(S.bv-d)/S.bv;vx+=dx/d*w;vy+=dy/d*w}}
   for(const i of G.ice){if(S.iskip&&((i.x*7+i.y*3)|0)%S.iskip===0)continue;const dx=P.x-i.x,dy=P.y-i.y,d=hyp(dx,dy)||1;if(d<i.r+S.ir){vx+=dx/d*3;vy+=dy/d*3}}
   let tg=null;const X=G.rem.find(m=>m.tag==='X');
   if(X)tg=[X.x,X.y,4];
   else if(low&&FT.length){let b=FT[0];for(const f of FT)if(hyp(f[0]-P.x,f[1]-P.y)<hyp(b[0]-P.x,b[1]-P.y))b=f;tg=[b[0],b[1],2.2]}
   else{let best=null,bd=1e9;for(const m of G.rem){const d=hyp(m.x-P.x,m.y-P.y);if(d<bd){bd=d;best=m}}
     if(best&&bd<500)tg=[best.x,best.y,1.4];else if(ne)tg=[ne.x,ne.y,1]}
   if(tg){const dx=tg[0]-P.x,dy=tg[1]-P.y,d=hyp(dx,dy)||1;vx+=dx/d*tg[2];vy+=dy/d*tg[2]}
   if(S.noise){nT-=.05*S.think;if(nT<=0){nT=1.2;const a=Math.random()*6.283;nx=Math.cos(a);ny=Math.sin(a)}vx+=nx*S.noise;vy+=ny*S.noise}
   const W=t.WORLD||2400;const c=W/2;vx+=(c-P.x)/W*.8;vy+=(c-P.y)/W*.8;
   t.keys.clear();if(Math.abs(vx)>.12)t.keys.add(vx>0?'KeyD':'KeyA');if(Math.abs(vy)>.12)t.keys.add(vy>0?'KeyS':'KeyW');
   const now=performance.now();for(const k of t.keys)t.keyT[k]=now}
 for(let i=0;i<maxT/.05;i++){if(i%S.think===0)drive();try{t.update(.05)}catch(e){return {err:String(e)}}
   if(G.picks>0||G.abil.length)pick();minHp=Math.min(minHp,G.P.hp/G.P.max);
   if(G.P.hp<=0)return {dead:1,t:G.t,lv:G.lv,minHp,hit:G.dmgBy,last:G.lastHit,F:Object.keys(G.F).length,A:Object.keys(G.A||{}).length,core:G.core||0};
   if(G.clear||G.rem.length===0&&false)break}
 return {clear:!!G.clear,t:G.t,lv:G.lv,minHp,hit:G.dmgBy,F:Object.keys(G.F).length,A:Object.keys(G.A||{}).length,core:G.core||0,snap:t.snapOf(),boss:G.es.filter(e=>e.b&&!e.dead).map(e=>Math.round(e.hp))}
})
"""
rows = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME); pg = b.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:160])); pg.set_default_timeout(600000)
    pg.goto('file://' + tmp); pg.wait_for_timeout(500)
    pg.evaluate("(d)=>{localStorage.setItem('witherGarden.v2',JSON.stringify({diff:d,unlocked:16,kings:{ice:1,bone:1},seen:{a:1}}));}", DIFF); pg.reload(); pg.wait_for_timeout(500)
    pg.evaluate("(k)=>{const s=__t().SV;s.king=k;s.seen=new Proxy({},{get:()=>1})}", KING)
    snap = None
    for ci in range(int(os.environ.get('FROM','0')),int(os.environ.get('TO','16'))):
        tries = 0
        if os.environ.get('PRESET'): snap = pg.evaluate(f"__t().testBuild({ci})")
        while True:
            r = pg.evaluate(BOT_JS + f"({ci},{json.dumps(snap)},260,{json.dumps(SK)})")
            if 'err' in r: print('ERROR', ci + 1, r['err']); break
            if r.get('dead') and tries < 1: tries += 1; rows.append((ci + 1, '死亡(重試)', r)); continue
            break
        rows.append((ci + 1, '通關' if r.get('clear') else ('死亡' if r.get('dead') else '超時'), r))
        top = sorted((r.get('hit') or {}).items(), key=lambda x: -x[1])[:3]
        print(f"第{ci+1:>2}章 {rows[-1][1]:<4} Lv{r.get('lv'):>3}  {int(r.get('t',0))//60}:{int(r.get('t',0))%60:02d}  最低血量 {int(r.get('minHp',0)*100):>3}%  融合{r.get('F')} 詞條{r.get('A')} 核心{r.get('core')}  傷害：" + '、'.join(f"{k} {int(v)}" for k, v in top) + (f"  魔將剩血 {r.get('boss')}" if r.get('boss') else '') + (f"  擊倒：{r.get('last')}" if r.get('last') else ''), flush=True)
        if r.get('dead') or not r.get('clear'): 
            snap = snap  # 沒過關：用同一份能力繼續測下一章
        else: snap = r['snap']
    b.close()
print('頁面錯誤：', errs[:3] if errs else '無')
