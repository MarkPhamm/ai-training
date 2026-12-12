# Regenerate the slide drawings. Run from a folder with: npm i roughjs@4.6.6 @fontsource/architects-daughter@5.0.13
# then: uv run --with playwright python /path/to/make_drawings.py [only-these-names]
import base64, sys
from playwright.sync_api import sync_playwright

W, H = 2000, 1000
REPO = __import__('os').path.dirname(__import__('os').path.abspath(__file__)) + '/'  # images are written next to this script
ONLY = sys.argv[1:]  # optional: render only these names

rough = open('node_modules/roughjs/bundled/rough.js').read()
font = base64.b64encode(open('node_modules/@fontsource/architects-daughter/files/architects-daughter-latin-400-normal.woff2', 'rb').read()).decode()

helpers = """
const svg=document.getElementById('s'); const rc=rough.svg(svg); let seed=7;
const INK='#111', BLUE='#2f6fdb', VIOLET='#7c3aed';
const O=(o={})=>Object.assign({stroke:INK,strokeWidth:3.2,roughness:1.6,bowing:1.2,seed:seed++},o);
const add=n=>{svg.appendChild(n);return n;};
const rect=(x,y,w,h,o)=>add(rc.rectangle(x,y,w,h,O(o)));
const ell=(cx,cy,w,h,o)=>add(rc.ellipse(cx,cy,w,h,O(o)));
const line=(x1,y1,x2,y2,o)=>add(rc.line(x1,y1,x2,y2,O(o)));
const curve=(pts,o)=>add(rc.curve(pts,O(o)));
const arrow=(pts,o={})=>{curve(pts,o);const c=o.stroke||INK;const [x2,y2]=pts[pts.length-1],[x1,y1]=pts[pts.length-2];const a=Math.atan2(y2-y1,x2-x1),L=26;
  add(rc.polygon([[x2,y2],[x2-L*Math.cos(a-0.45),y2-L*Math.sin(a-0.45)],[x2-L*Math.cos(a+0.45),y2-L*Math.sin(a+0.45)]],O({stroke:c,fill:c,fillStyle:'solid'})));};
const highlight=(x,y,w,h)=>{const g=add(rc.rectangle(x,y,w,h,O({stroke:'none',fill:VIOLET,fillStyle:'solid',roughness:2.2})));g.setAttribute('opacity','0.28');return g;};
const text=(s,x,y,size,anchor='middle',color=INK)=>{const t=document.createElementNS('http://www.w3.org/2000/svg','text');
  t.setAttribute('x',x);t.setAttribute('y',y);t.setAttribute('font-size',size);t.setAttribute('text-anchor',anchor);t.setAttribute('fill',color);t.textContent=s;svg.appendChild(t);};
const signature=()=>text('AE Handbook',W-60,H-40,34,'end','#666');
const hatch=(x,y,w,h)=>rect(x,y,w,h,{fill:INK,fillStyle:'hachure',hachureGap:14,strokeWidth:2.6});
function person(cx,gy,o={}){
  const s=o.s||1, look=(o.look||0)*8*s, P=(x,y)=>[cx+x*s,gy-y*s];
  const L=(a,b,w=3.2)=>line(...P(...a),...P(...b),{strokeWidth:w*s});
  const C=(pts,w=3.2)=>curve(pts.map(p=>P(...p)),{strokeWidth:w*s});
  for(let i=0;i<9;i++)line(...P(-75+i*17,-4),...P(-63+i*17,8),{strokeWidth:1.6,roughness:0.8});
  L([-14,285],[-34,20]); L([14,285],[36,20]);
  ell(...P(-48,12),46*s,20*s,{strokeWidth:2.6*s}); ell(...P(50,12),46*s,20*s,{strokeWidth:2.6*s});
  rect(...P(-22,500),44*s,215*s,{fill:'#fff',fillStyle:'solid',strokeWidth:3.2*s});
  L([0,500],[0,545]);
  const pose=o.pose||'rest';
  if(pose==='wave'){C([[-20,488],[-75,560],[-90,640]]);ell(...P(-92,655),24*s,24*s,{strokeWidth:2.4*s});}
  else {C([[-20,488],[-50,420],[-45,330]]);ell(...P(-44,318),24*s,26*s,{strokeWidth:2.4*s});}
  if(pose==='think'){C([[20,488],[70,470],[30,566]]);ell(...P(22,578),26*s,26*s,{strokeWidth:2.4*s});}
  else if(pose==='point'){const [tx,ty]=o.to||[cx+220*s,gy-560*s];const [sx,sy]=P(20,488);
    const hx=sx+(tx-sx)*0.85,hy=sy+(ty-sy)*0.85; curve([[sx,sy],[sx+(hx-sx)*0.5,sy+(hy-sy)*0.5-12*s],[hx,hy]],{strokeWidth:3.2*s});
    ell(hx,hy,24*s,22*s,{strokeWidth:2.4*s});line(hx,hy,hx+(tx-hx)*0.6,hy+(ty-hy)*0.6,{strokeWidth:2.6*s});}
  else {C([[20,488],[50,420],[45,330]]);ell(...P(44,318),24*s,26*s,{strokeWidth:2.4*s});}
  ell(...P(0,630),150*s,160*s,{fill:'#fff',fillStyle:'solid',strokeWidth:3.2*s});
  C([[-22,705],[-30,735],[-45,742]],2.6);C([[-5,708],[-2,745],[-15,760]],2.6);C([[12,706],[20,740],[38,748]],2.6);
  [-22,22].forEach(x=>ell(cx+x*s+look,gy-650*s,11*s,18*s,{fill:INK,fillStyle:'solid',strokeWidth:1.2}));
  const mood=o.mood||'neutral', my=gy-600*s;
  if(mood==='happy')curve([[cx-22*s+look,my],[cx+look,my+14*s],[cx+22*s+look,my]],{strokeWidth:2.4*s});
  else if(mood==='unsure'){curve([[cx-20*s+look,my+6*s],[cx+look,my-4*s],[cx+20*s+look,my+4*s]],{strokeWidth:2.4*s});
    line(cx-36*s+look,gy-674*s,cx-12*s+look,gy-684*s,{strokeWidth:2.2*s});line(cx+12*s+look,gy-684*s,cx+34*s+look,gy-674*s,{strokeWidth:2.2*s});}
  else line(cx-16*s+look,my,cx+16*s+look,my,{strokeWidth:2.4*s});
}
"""

D = {}

D['01-what-is-ai/ai-family'] = """
highlight(560,590,280,200);
ell(700,500,1150,900); text('artificial intelligence',700,150,58);
ell(700,590,780,640,{strokeWidth:2.8}); text('machine learning',700,360,54);
ell(700,700,400,330,{strokeWidth:2.8}); text('llms',700,725,72);
text('any "smart" task',1330,190,50,'start'); arrow([[1320,175],[1250,170],[1190,215]],{strokeWidth:2.2});
text('learns from examples',1330,430,50,'start'); arrow([[1320,415],[1200,405],[1095,440]],{strokeWidth:2.2});
text('chatgpt, claude, gemini',1330,720,50,'start'); arrow([[1320,705],[1060,690],[915,705]],{strokeWidth:2.4,stroke:BLUE});
signature();
"""

D['01-what-is-ai/rules-vs-examples'] = """
text('old software',490,90,58); rect(80,130,820,640);
['if "invoice"  →  finance','if "refund"  →  support','if "receipt"  →  finance'].forEach((s,i)=>text(s,130,250+i*100,46,'start'));
text('... 1,000 more rules',130,600,46,'start');
text('a person writes every rule',490,860,46);
text('ai',1500,90,58); rect(1080,130,840,640);
[['"invoice #204"','finance'],['"refund please"','support'],['"receipt attached"','finance'],['"item broken"','support']].forEach(([a,b],i)=>{text(a,1120,230+i*80,44,'start');text(b,1880,230+i*80,44,'end');});
arrow([[1500,540],[1515,580],[1500,630]],{stroke:BLUE,strokeWidth:2.6});
highlight(1320,650,360,110);
ell(1500,705,380,130); text('pattern',1500,725,58);
text('learns from examples',1500,860,46);
signature();
"""

D['02-llms/next-word'] = """
text('the cat sat on the',880,170,84); line(1260,182,1500,178,{strokeWidth:3.6});
const x0=560; const rows=[['mat',62],['sofa',21],['floor',12],['moon',1]];
highlight(x0-130,290,1170,110);
rows.forEach(([w,p],i)=>{const y=300+i*140; text(w,x0-40,y+65,60,'end'); hatch(x0,y,Math.max(p*16,14),90); text(p+'%',x0+Math.max(p*16,14)+30,y+65,56,'start');});
arrow([[1580,300],[1560,240],[1440,205]],{stroke:BLUE,strokeWidth:2.6});
text('picks a likely next word, again and again',1000,900,50);
signature();
"""

D['02-llms/chinese-room'] = """
rect(650,220,700,620);
text("doesn't speak chinese",1000,170,46);
arrow([[1000,185],[1050,240],[1020,300]],{stroke:BLUE,strokeWidth:2.4});
person(930,820,{pose:'think',mood:'neutral',s:0.62,look:1});
rect(1100,660,200,150,{fill:'#fff',fillStyle:'solid'}); text('rulebook',1200,750,42);
text('note in',330,410,46); rect(180,440,300,130); text('你好吗？',330,525,60);
arrow([[490,505],[570,490],[640,505]]);
highlight(1500,430,340,150);
text('fluent reply out',1670,410,46); rect(1520,440,300,130); text('我很好！',1670,525,60);
arrow([[1360,505],[1430,490],[1510,505]]);
text('fluent ≠ correct',1000,930,64);
signature();
"""

D['03-tokens/tokens'] = """
text('please summarise this meeting.',1000,160,76);
arrow([[1000,200],[1012,250],[1000,300]]);
const chips=[['please',260],['summ',220],['arise',220],['this',190],['meeting',300],['.',90]];
let x=297; const xs=[]; chips.forEach(([w,cw])=>{xs.push(x);x+=cw+25;});
highlight(xs[1]-12,345,220*2+25+24,160);
chips.forEach(([w,cw],i)=>{rect(xs[i],360,cw,130);text(w,xs[i]+cw/2,445,60);});
const mid=xs[1]+(220*2+25)/2;
arrow([[mid,600],[mid-25,560],[mid,510]],{stroke:BLUE,strokeWidth:2.6}); text('one word, two tokens',mid,650,50);
text('4 words → 6 tokens',1000,780,64);
text('rule of thumb: 100 tokens ≈ 75 words',1000,870,48);
text('(rough illustration)',1000,935,36,'middle','#666');
signature();
"""

D['03-tokens/brainpower'] = """
ell(500,270,720,230); text('what time is it in tokyo?',500,290,48);
text('≈ 10 tokens',500,480,46);
rect(1370,200,380,260,{fill:'#fff',fillStyle:'solid'}); rect(1350,180,380,260,{fill:'#fff',fillStyle:'solid'}); rect(1330,160,380,260,{fill:'#fff',fillStyle:'solid'});
text('20-page',1520,275,54); text('report',1520,345,54);
text('≈ 13,000 tokens',1540,530,46);
rect(250,580,500,110); hatch(250,580,40,110);
highlight(1270,570,460,130);
rect(1290,580,500,110); hatch(1290,580,440,110);
text('brainpower used',500,760,46); text('brainpower used',1540,760,46);
arrow([[820,640],[1000,600],[1240,640]],{stroke:BLUE,strokeWidth:2.6});
text('more tokens = more brainpower',1000,900,60);
signature();
"""

D['03-tokens/context-window'] = """
highlight(300,260,1060,340);
rect(330,320,280,270,{fill:'#fff',fillStyle:'solid'}); text('instructions',470,470,44);
rect(680,280,300,310,{fill:'#fff',fillStyle:'solid'}); text('chat so far',830,450,44);
rect(1050,330,280,260,{fill:'#fff',fillStyle:'solid'}); text('your file',1190,470,44);
hatch(230,600,1300,40); line(300,640,300,880,{strokeWidth:4}); line(1460,640,1460,880,{strokeWidth:4});
const a=0.45, cx=1690, cy=640; const pts=[[-130,-100],[130,-100],[130,100],[-130,100]].map(([x,y])=>[cx+x*Math.cos(a)-y*Math.sin(a),cy+x*Math.sin(a)+y*Math.cos(a)]);
add(rc.polygon(pts,O({fill:'#fff',fillStyle:'solid'})));
text('too much',cx,cy+15,44);
text('falls off',1700,400,46);
arrow([[1620,420],[1560,470],[1560,540]],{stroke:BLUE,strokeWidth:2.6});
text('everything claude can see at once',880,950,48);
signature();
"""

D['04-different-llms/llm-families'] = """
highlight(730,190,540,600);
const cards=[['openai','chatgpt','codex','coding agent'],['anthropic','claude','claude code','coding agent'],['google','gemini','in gmail, docs','inside google apps']];
cards.forEach(([co,a,b,bl],i)=>{const x=100+i*640, cx=x+260; rect(x,200,520,580);
  text(co,cx,280,48,'middle','#666'); text(a,cx,410,72); text('chat app',cx,490,44); text(b,cx,630,i==2?60:64); text(bl,cx,690,44);});
text('we use this',1000,120,50); arrow([[1000,135],[1025,165],[1000,195]],{stroke:BLUE,strokeWidth:2.6});
text('same idea underneath: predict the next token',1000,890,52);
signature();
"""

D['05-plans-and-limits/plans'] = """
highlight(545,455,410,410);
rect(140,650,380,200); text('free',330,730,64); text('try it out',330,800,42);
rect(560,470,380,380); text('pro',750,560,72); text('$20 / month',750,650,56); text('billed monthly',750,720,40,'middle','#666'); text('regular use',750,800,42);
rect(980,330,380,520); text('max / ultra',1170,420,60); text('heavy use',1170,490,42);
rect(1400,190,380,660); text('team /',1590,290,60); text('enterprise',1590,360,60); text('organisations',1590,430,42);
text('we pick this',300,470,50); arrow([[420,490],[500,470],[555,520]],{stroke:BLUE,strokeWidth:2.6});
text('prices change: check claude.com/pricing',1000,940,40,'middle','#666');
signature();
"""

D['05-plans-and-limits/budget'] = """
highlight(170,105,360,75);
text('5-hour tank',350,160,54); rect(200,200,300,520); hatch(200,450,300,270); text('refills every 5 hours',350,800,44);
text('weekly tank',850,160,54); rect(700,200,300,520); hatch(700,300,300,420); text('refills every week',850,800,44);
text('what drains it',1170,250,58,'start');
['– long chats','– big files','– bigger models','– deep thinking'].forEach((s,i)=>text(s,1170,360+i*90,50,'start'));
arrow([[1150,480],[1080,440],[1030,490]],{stroke:BLUE,strokeWidth:2.6});
text('hit a limit? wait, or pick a smaller model',1000,920,50);
signature();
"""

D['07-models-and-effort/school-levels'] = """
highlight(570,505,400,370);
const st=[['haiku','primary school','free + pro',660],['sonnet','high school','free + pro',520],['opus','college grad','pro',380],['fable','phd','pro + credits',240]];
st.forEach(([n,l,p,y],i)=>{const x=200+i*380, cx=x+190; rect(x,y,380,860-y); text(n,cx,y-30,64); text(l,cx,y+80,42); text(p,cx,y+140,38,'middle','#666');});
text('most everyday work',330,420,48); arrow([[430,445],[520,455],[600,540]],{stroke:BLUE,strokeWidth:2.6});
text('pick the smallest level that does the job',1000,950,48);
signature();
"""

D['07-models-and-effort/effort'] = """
highlight(420,725,290,150);
const pts=[]; for(let t=0;t<=12;t++){const a=Math.PI-Math.PI*t/12; pts.push([1000+420*Math.cos(a),700-420*Math.sin(a)]);}
curve(pts,{strokeWidth:4});
for(let t=0;t<=6;t++){const a=Math.PI-Math.PI*t/6; line(1000+380*Math.cos(a),700-380*Math.sin(a),1000+450*Math.cos(a),700-450*Math.sin(a),{strokeWidth:2.6});}
arrow([[1000,700],[860,615],[722,505]],{stroke:BLUE,strokeWidth:5});
ell(1000,700,44,44,{fill:INK,fillStyle:'solid'});
text('low',565,780,58); text('quick email',565,850,46);
text('high',1435,780,58); text('tricky analysis',1435,850,46);
text('more thinking: slower, uses budget faster',1000,960,48);
signature();
"""

D['08-working-with-files/files'] = """
['pdf','excel','csv','photo'].forEach((s,i)=>{rect(80,150+i*180,200,130); text(s,180,235+i*180,50);});
arrow([[300,500],[360,480],[430,500]]);
ell(640,500,400,260); text('claude',640,515,66);
arrow([[850,500],[905,480],[970,500]]);
const rows=[['desk a','250','280','+12%'],['chair b','120','130','+8%'],['lamp c','50','47','−6%'],['shelf d','200','210','+5%']];
highlight(1005,355,910,90);
rect(1000,250,920,500); line(1000,350,1920,350);
[['product',1030,'start'],['old',1420,'middle'],['new',1600,'middle'],['change',1790,'middle']].forEach(([h,x,an])=>text(h,x,318,46,an));
rows.forEach((r,i)=>{const y=415+i*100; text(r[0],1030,y,46,'start'); text(r[1],1420,y,46); text(r[2],1600,y,46); text(r[3],1790,y,46);});
ell(1790,400,170,85,{stroke:BLUE,strokeWidth:3});
text('spot-check a few rows',1460,840,50);
signature();
"""

D['09-projects-and-memory/whiteboard-note'] = """
rect(120,180,640,440,{strokeWidth:6}); text('(empty)',440,420,46,'middle','#999');
text('new chat',440,710,60); text('a clean whiteboard',440,780,44);
highlight(1195,155,690,510);
rect(1220,180,640,460);
text('handover note',1540,260,56);
['who: sales lead','tone: short, friendly','files: price list, faq','sign off: support team'].forEach((s,i)=>text(s,1260,340+i*80,44,'start'));
person(1000,880,{pose:'point',look:1,mood:'happy',s:0.55,to:[1210,420]});
text('project + memory',1540,730,60); text('claude reads it first',1540,800,44);
signature();
"""

D['10-skills/recipe-card'] = """
highlight(470,140,1060,110);
rect(450,120,1100,730);
text('skill: weekly sales report',1000,220,64);
line(480,270,1520,268,{strokeWidth:2.4});
text('steps',520,350,52,'start');
['1. read the sales file','2. compare with last week','3. write 3 takeaways + a table'].forEach((s,i)=>text(s,560,420+i*70,46,'start'));
text('rules',520,650,52,'start');
['– only numbers from the file','– one page, plain english'].forEach((s,i)=>text(s,560,720+i*70,46,'start'));
arrow([[1570,480],[1710,420],[1760,560]],{stroke:BLUE,strokeWidth:2.6}); text('every time',1760,630,50);
text('write it once',1000,940,56);
signature();
"""

D['11-responsible-use/check'] = """
highlight(175,320,380,65);
rect(150,180,420,560); text('draft',360,250,52);
text('q3 total: $12,400',190,365,42,'start');
line(190,440,520,440,{strokeWidth:2}); line(190,500,500,500,{strokeWidth:2}); line(190,560,470,560,{strokeWidth:2});
text('due: 15 nov',190,650,42,'start');
ell(365,352,420,95,{stroke:BLUE,strokeWidth:3});
arrow([[600,450],[680,420],[760,450]]);
person(1000,800,{pose:'think',mood:'unsure',look:-1,s:0.6});
text('check facts, numbers, names',1000,880,46);
arrow([[1230,450],[1310,420],[1390,450]]);
curve([[1460,430],[1530,530],[1720,280]],{strokeWidth:9});
text('you decide',1590,680,60);
text('never paste passwords or personal data',1000,960,44);
signature();
"""

D['06-ways-to-use-claude/claude-apps'] = """
const cw=340, gap=32, x0=86;
highlight(x0+3*(cw+gap)-12,690,2*cw+gap+24,80);
const cards=[['web chat','in any browser','free + pro'],['desktop app','mac, windows','free + pro'],['mobile app','ios, android','free + pro'],['claude code','terminal, vs code','pro'],['claude in chrome','acts on web pages','pro']];
cards.forEach(([n,sub,tag],i)=>{const x=x0+i*(cw+gap); rect(x,150,cw,500); text(n,x+cw/2,530,i==4?38:44); text(sub,x+cw/2,590,36,'middle','#444'); text(tag,x+cw/2,745,44);});
let x=x0; // 1 web: browser window
rect(x+40,200,260,190); line(x+40,240,x+300,240,{strokeWidth:2.4}); [0,1,2].forEach(k=>ell(x+65+k*25,220,12,12,{strokeWidth:2})); text('claude.ai',x+170,330,40);
x=x0+cw+gap; // 2 desktop: laptop
rect(x+65,200,210,150); add(rc.polygon([[x+40,360],[x+300,360],[x+320,395],[x+20,395]],O())); text('app',x+170,290,40);
x=x0+2*(cw+gap); // 3 mobile: phone
rect(x+120,180,100,210); rect(x+135,215,60,28,{strokeWidth:2}); rect(x+145,260,60,28,{strokeWidth:2}); rect(x+135,305,60,28,{strokeWidth:2}); line(x+155,370,x+185,370,{strokeWidth:2.4});
x=x0+3*(cw+gap); // 4 claude code: terminal
rect(x+40,200,260,190,{fill:INK,fillStyle:'solid'}); text('> claude',x+70,265,40,'start','#fff'); text('fix my script',x+70,320,30,'start','#ccc');
x=x0+4*(cw+gap); // 5 chrome: browser + side panel
rect(x+40,200,260,190); line(x+40,240,x+300,240,{strokeWidth:2.4}); rect(x+200,250,90,130,{strokeWidth:2.4}); text('claude',x+245,320,28);
line(x+60,270,x+170,270,{strokeWidth:2}); line(x+60,300,x+150,300,{strokeWidth:2}); line(x+60,330,x+170,330,{strokeWidth:2});
text('needs pro',x0+3*(cw+gap)+cw/2+90,840,46,'start');
arrow([[x0+3*(cw+gap)+cw/2+75,825],[x0+3*(cw+gap)+cw/2+20,815],[x0+3*(cw+gap)+cw/2,780]],{stroke:BLUE,strokeWidth:2.6});
text('one account, many doors',700,900,50);
signature();
"""

D['06-ways-to-use-claude/which-one'] = """
const rows=[['quick question on the go','mobile app'],['write, summarise, chat','web or desktop'],['work with files on your computer','desktop app'],['research and fill forms on websites','claude in chrome'],['build a tool, automate a folder','claude code']];
highlight(1320,255,470,95);
rows.forEach(([a,b],i)=>{const y=180+i*150; text(a,120,y,50,'start'); arrow([[1100,y-15],[1200,y-30],[1300,y-15]],{strokeWidth:2.4}); text(b,1340,y,56,'start');});
text('start here',1870,210,42); arrow([[1860,225],[1850,280],[1765,310]],{stroke:BLUE,strokeWidth:2.6});
signature();
"""

D['06-ways-to-use-claude/app-sidebar'] = """
const items=[['+ new','a blank chat','all plans'],['search','find old chats','all plans'],['projects','folder + background info','free: 5, pro'],['meetings','notes from your calls','team only'],['artifacts','docs and tools claude made','all plans'],['scheduled','runs a task on a timer','pro'],['explore','gallery of ready-made tools','team, beta'],['plugins','connect drive, slack, skills','all plans']];
highlight(140,272,540,80);
rect(120,50,580,900);
items.forEach(([n,d,t],i)=>{const y=125+i*105; text(n,180,y,52,'start'); arrow([[730,y-15],[800,y-28],[870,y-15]],{strokeWidth:2.2}); text(d,900,y,46,'start'); text(t,1940,y,38,'end','#666');});
signature();
"""

D['11-responsible-use/abstraction'] = """
const sq=(x,y,n)=>{rect(x,y,60,60,{strokeWidth:2.6}); text(n,x+30,y+44,38);};
// left: every step visible
text('every step visible',300,150,42); [1,2,3,4,5].forEach((n,i)=>sq(118+i*76,200,String(n)));
// middle: ai hides the middle, you own start and end
text('you own start and end',1000,150,42); sq(818,200,'1'); sq(818+4*76,200,'5');
rect(892,190,216,80,{fill:INK,fillStyle:'solid'}); text('ai',1000,245,44,'middle','#fff');
// right: everything hidden
text('all hidden',1700,150,42); rect(1518,190,364,80,{fill:INK,fillStyle:'solid'}); text('ai  ?',1700,245,44,'middle','#fff');
// the scale
text('more you',150,425,40,'start','#666'); text('more ai',1850,425,40,'end','#666');
line(150,480,1850,480,{strokeWidth:3.6}); [300,1000,1700].forEach(x=>line(x,455,x,505,{strokeWidth:3.2}));
highlight(720,545,560,300);
text('aim here',1070,405,44,'start'); arrow([[1060,395],[1020,415],[1005,452]],{stroke:BLUE,strokeWidth:2.6});
const cols=[[300,'do it all yourself',['+ you understand it','+ you control it','− slow']],
            [1000,'ai drafts, you steer',['+ fast','+ you still understand','+ you add the value']],
            [1700,'ai does it all',['+ fastest','− risky, you miss errors','− no value from you']]];
cols.forEach(([x,h,ls])=>{text(h,x,610,52); ls.forEach((l,i)=>text(l,x,690+i*60,42));});
signature();
"""

TPL_HEAD = ('<style>@font-face{font-family:hand;src:url(data:font/woff2;base64,' + font + ')}'
            'body{margin:0} svg{display:block;background:#fff} text{font-family:hand, sans-serif}</style>'
            '<svg id=s width=' + str(W) + ' height=' + str(H) + ' viewBox="0 0 ' + str(W) + ' ' + str(H) + '"></svg>'
            '<script>' + rough + '</script><script>const W=' + str(W) + ',H=' + str(H) + ';' + helpers)

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
    for name, js in D.items():
        if ONLY and name not in ONLY:
            continue
        pg = b.new_page(viewport={'width': W, 'height': H})
        pg.on('pageerror', lambda e, n=name: print('JS ERROR', n, e))
        pg.set_content(TPL_HEAD + js + '</script>')
        pg.wait_for_timeout(400)
        pg.screenshot(path=REPO + name + '.png')
        pg.close()
        print('saved', name)
    b.close()
