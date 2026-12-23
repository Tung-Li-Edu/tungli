import base64,io
from PIL import Image
from playwright.sync_api import sync_playwright as P
R=''  # 在 repo 根目錄執行：python3 tools/poster_public.py；改名單、名次就改下面 H 裡的 big()／sm()
b=lambda f:base64.b64encode(f).decode()
q=io.BytesIO();Image.open(R+'assets/results/wego-115-1-1-subjects.jpg').crop((1015,1601,1195,1781)).convert('L').resize((1080,1080),Image.LANCZOS).point(lambda v:255 if v>128 else 0).save(q,'PNG')
logo=b(open(R+'assets/logo-mark.png','rb').read())
def big(n,s,r,sc):
    return f'<div class="card big"><div class="t"><b>{n}</b><i>{s}</i><em>班排第 <u>{r}</u> 名</em></div><div class="sc">'+''.join(f'<div><span>{a}</span><strong>{v}<small>分</small></strong></div>' for a,v in sc)+'</div></div>'
def sm(n,s,r,x=''):
    return f'<div class="card sm"><i>{s}</i><b>{n}</b><em>班排第 <u>{r}</u> 名</em>'+(f'<p>{x}</p>' if x else '')+'</div>'
H=f'''<meta charset=utf8><style>*{{box-sizing:border-box;margin:0;padding:0}}i,em,u{{font-style:normal;text-decoration:none}}
body{{width:1080px;height:1080px;background:radial-gradient(ellipse at 50% 0,#FBE9D3 0,#FBF4EA 34%,#F4EADB 100%);font-family:"Noto Sans TC","Noto Sans CJK TC",sans-serif;color:#3B2A20;padding:38px 48px;position:relative}}
.fr{{position:absolute;inset:16px;border:1px solid #EBC9B6}}.sf,h1,b,strong{{font-family:"Noto Serif TC","Noto Serif CJK TC",serif}}
.hd{{display:flex;align-items:center;gap:14px}}.lg{{width:68px;height:68px;border-radius:50%;border:2px solid #C8643B;background:#fff;display:grid;place-items:center}}.lg img{{width:42px}}
.hd b{{font-size:25px;font-weight:900;display:block;line-height:1.3}}.hd small{{color:#C8643B;font-weight:700;font-size:15px;letter-spacing:.08em}}.tag{{margin-left:auto;border:1.5px solid #D9A24A;background:#FFF6DF;color:#B8801F;border-radius:99px;padding:7px 20px;font-weight:700;font-size:18px}}
.ti{{text-align:center;margin:32px 0 30px}}.ti small{{color:#C8643B;font-weight:700;letter-spacing:.18em;font-size:16px}}h1{{font-size:64px;font-weight:900;letter-spacing:.06em;line-height:1.25;color:#6B2A18}}.ti p{{font-size:21px;font-weight:700;color:#6B5747;letter-spacing:.06em}}
h2{{font-size:20px;color:#A84E2A;display:flex;align-items:center;gap:14px;margin:0 0 16px}}h2:after{{content:"";flex:1;height:1px;background:#E0BFA8}}
.g2{{display:grid;grid-template-columns:3fr 2fr;gap:18px;margin-bottom:38px}}.g4{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}}
.card{{background:#FFFDF9;border:1px solid #E7D8C3;border-radius:16px;box-shadow:0 10px 24px -16px rgba(90,50,20,.45)}}
.big{{padding:20px 22px}}.t{{display:flex;align-items:center;border-bottom:1px solid #E7D8C3;padding-bottom:12px;margin-bottom:14px;gap:12px}}.t b{{font-size:34px;font-weight:900}}.t i{{font-size:16px;color:#6B5747;font-weight:700;line-height:1.3}}
em{{background:#3B2A20;color:#FBD88C;border-radius:99px;padding:6px 16px;font-weight:700;font-size:17px;white-space:nowrap}}em u{{font-size:22px}}.t em{{margin-left:auto}}
.sc{{display:flex;gap:12px}}.sc div{{flex:1;text-align:center;background:#FBF6EE;border:1px solid #E7D8C3;border-radius:10px;padding:10px 0 8px}}.sc span{{display:block;font-weight:700;color:#6B5747;font-size:17px;letter-spacing:.2em;text-indent:.2em}}.sc strong{{font-size:46px;line-height:1.2;color:#B4481F}}.sc small{{font-size:14px;margin-left:2px;color:#3B2A20}}
.sm{{padding:18px 10px;text-align:center;height:206px;display:flex;flex-direction:column;align-items:center;justify-content:center}}.sm i{{font-size:16px;font-weight:700;color:#6B5747}}.sm b{{font-size:32px;font-weight:900;margin:2px 0 8px}}.sm p{{margin-top:9px;font-weight:700;color:#B4481F;font-size:17px;border:1.5px solid #D9A24A;background:#FFF6DF;border-radius:99px;padding:1px 14px}}
.ft{{position:absolute;left:48px;right:48px;bottom:34px;height:122px;background:#3B2A20;border-radius:14px;color:#fff;display:flex;align-items:center;padding:0 25px}}.ft .a span{{background:#CF6B40;border-radius:6px;font-weight:700;font-size:20px;padding:5px 15px;margin-right:14px}}.ft .a strong{{font-family:"Noto Sans TC","Noto Sans CJK TC";font-size:30px;letter-spacing:.03em}}.ft .a p{{font-size:17px;color:#E9DCCB;margin-top:8px}}.ft .l{{margin-left:auto;text-align:right;margin-right:13px;font-weight:700;font-size:15px;color:#E9DCCB}}.ft .l b{{font-family:inherit;color:#FBD06B;font-size:19px}}.ft img{{width:104px;background:#fff;border:2px solid #D9A24A;border-radius:8px;padding:3px}}</style>
<div class=fr></div><div class=hd><div class=lg><img src="data:image/png;base64,{logo}"></div><div><b>東立文理補習班</b><small>內湖最有溫度的補習班</small></div><div class=tag>115 學年度第 1 學期</div></div>
<div class=ti><small>HONOR ROLL ・ 優異表現</small><h1>公立國中榮譽榜</h1><p>跟緊學校進度・段考班排穩穩向前</p></div>
<h2>第二次段考</h2><div class=g2>{big("羅○惟","內湖國中<br>八年級",3,[("數學",86),("英文",94),("理化",92)])}{big("李○展","三民國中<br>八年級",4,[("數學",96)])}</div>
<h2>第一次段考</h2><div class=g4>{sm("羅○惟","內湖國中 八年級",2,"數學 100 分")}{sm("李○展","三民國中 八年級",4)}{sm("楊○毅","三民國中 八年級",4)}{sm("費○橋","木柵國中 九年級",5)}</div>
<div class=ft><div class=a><span>歡迎預約試聽</span><strong>02-2627-1757</strong><p>臺北市內湖區文德路240號2樓</p></div><div class=l><b>加官方 LINE</b><br>立即預約試聽<br>專人回覆</div><img src="data:image/png;base64,{b(q.getvalue())}"></div>'''
with P() as p:
    g=p.chromium.launch(executable_path='/usr/bin/google-chrome').new_page(viewport={'width':1080,'height':1080},device_scale_factor=1.5)
    g.set_content(H);g.wait_for_timeout(500);g.screenshot(path='/tmp/pub.png')
Image.open('/tmp/pub.png').convert('RGB').save(R+'assets/results/public-115-1.jpg',quality=90)
