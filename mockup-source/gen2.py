import json
exec(open('/home/claude/flow/gen.py').read().split('boards={}')[0])
I=lambda d,w=22:svg(d,w)
NAVI={'home':I('<path d="M4 11l8-7 8 7v9a1 1 0 01-1 1h-4v-6h-6v6H5a1 1 0 01-1-1z"/>'),
'lib':I('<path d="M3 9.5v5M6 7v10M18 7v10M21 9.5v5M6 12h12"/>'),
'prog':I('<path d="M4 18V9M10 18V5M16 18v-7M21 18H3"/>'),
'com':I('<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 5.2a3.2 3.2 0 010 5.6M18 14.4c1.8.8 3 2.6 3 5.6"/>'),
'me':I('<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-8 8-8s8 3.6 8 8"/>')}
def nav(on):
    items=[('home','בית'),('lib','תרגילים'),('prog','התקדמות'),('com','קהילה'),('me','פרופיל')]
    h=''
    for k,t in items:
        c=LI if k==on else MU
        h+=f'<span style="flex:1;display:flex;flex-direction:column;align-items:center;gap:4px;color:{c};font-size:11px;font-weight:600">{NAVI[k]}{t}</span>'
    return f'<div style="flex:none;display:flex;padding:10px 8px 18px;border-top:1px solid {BD};background:{CARD}">{h}</div>'
def page(inner,tab,title):
    return shell(f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;gap:14px;padding:20px 20px 12px;overflow:hidden">{inner}</div>{nav(tab)}',title)
def card(inner,pad='16px',extra=''):
    return f'<div style="border:1px solid {BD};background:{CARD};border-radius:18px;padding:{pad};flex:none;{extra}">{inner}</div>'
def pill(t,on=False):
    return f'<span style="padding:7px 14px;border-radius:999px;font-size:14px;font-weight:600;'+(f'background:{GRAD};color:#06210F' if on else f'border:1px solid {BD};background:{CARD};color:#C2CBD9')+f'">{t}</span>'
def h2(t,more=''):
    m=f'<span style="font-size:14px;color:{LI};font-weight:600">{more}</span>' if more else ''
    return f'<div style="display:flex;justify-content:space-between;align-items:center;flex:none"><span style="font-size:18px;font-weight:700">{t}</span>{m}</div>'
def bar(p,h=8):
    return f'<div style="height:{h}px;border-radius:{h}px;background:{BD};overflow:hidden;flex:none"><div style="width:{p}%;height:100%;background:{GRAD}"></div></div>'
def ex(n,name,det,done=False,cur=False):
    bd=f'1.5px solid {LI}' if cur else f'1px solid {BD}'
    ck=f'<span style="width:26px;height:26px;border-radius:50%;background:{LI};color:#06210F;display:flex;align-items:center;justify-content:center;flex:none">{CHECK}</span>' if done else f'<span style="width:26px;height:26px;border-radius:50%;border:1.5px solid {IB};flex:none;font-size:12px;color:{MU};display:flex;align-items:center;justify-content:center">{n}</span>'
    return f'<div style="display:flex;align-items:center;gap:12px;border:{bd};background:{CARD};border-radius:14px;padding:12px 14px;flex:none">{ck}<div style="flex:1;display:flex;flex-direction:column"><span style="font-size:16px;font-weight:600">{name}</span><span style="font-size:13px;color:{MU}">{det}</span></div></div>'
def lvl(g,n):
    return f'<div style="flex:1;border:1px solid {BD};background:{CARD};border-radius:14px;padding:10px 12px;display:flex;flex-direction:column;gap:2px"><span style="font-size:12px;color:{MU}">{g}</span><span style="{HD};font-weight:800;font-size:22px">{n}</span></div>'
def erow2(t,lv,sel):
    bd=f'1.5px solid {LI}' if sel else f'1px solid {BD}'; bgc='rgba(198,242,78,.08)' if sel else CARD
    return f'<div style="display:flex;align-items:center;gap:12px;border:{bd};background:{bgc};border-radius:14px;padding:0 14px;height:56px;flex:none"><span style="flex:1;font-size:16px;font-weight:600">{t}</span><span style="font-size:13px;color:{MU}">{lv}</span></div>'
def avp(t,s=44,badge=False):
    b=f'<span style="position:absolute;bottom:-2px;inset-inline-end:-2px;width:{s//3}px;height:{s//3}px;border-radius:50%;background:{LI};color:#06210F;display:flex;align-items:center;justify-content:center;font-size:{s//4}px;font-weight:800;border:2px solid {BG}">+</span>' if badge else ''
    return f'<span style="position:relative;width:{s}px;height:{s}px;border-radius:50%;background:linear-gradient(135deg,#2A3A55,#16233A);display:flex;align-items:center;justify-content:center;font-size:{int(s/2.4)}px;font-weight:800;flex:none">{t}{b}</span>'
import math
def lshape(idx,n,s=36):
    cx=cy=50
    def poly(k,ro,ri=None):
        pts=[]
        for i in range(k*(2 if ri else 1)):
            r=ro if (not ri or i%2==0) else ri
            a=-math.pi/2+i*(math.pi*2/(k*(2 if ri else 1)))
            pts.append(f'{cx+r*math.cos(a):.1f},{cy+r*math.sin(a):.1f}')
        return ' '.join(pts)
    shapes=[f'<circle cx="50" cy="50" r="44"/>',f'<polygon points="{poly(4,48)}"/>',f'<polygon points="{poly(6,46)}"/>',f'<polygon points="{poly(8,46)}"/>',f'<polygon points="{poly(8,48,36)}"/>',f'<polygon points="{poly(12,48,38)}"/>']
    return f'<svg width="{s}" height="{s}" viewBox="0 0 100 100" aria-hidden="true" style="flex:none"><defs><linearGradient id="lg{idx}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C6F24E"/><stop offset="1" stop-color="#2EE6A6"/></linearGradient></defs><g fill="#0C111C" stroke="url(#lg{idx})" stroke-width="6" stroke-linejoin="round">{shapes[idx]}</g><text x="50" y="50" text-anchor="middle" dominant-baseline="central" font-family="Bricolage Grotesque,Heebo,sans-serif" font-weight="800" font-size="{40 if n<10 else 32}" fill="#E8EDF5">{n}</text></svg>'
B={}
# H1 home
days=''.join(f'<span style="flex:1;display:flex;flex-direction:column;align-items:center;gap:6px;font-size:12px;color:{MU}">{d}<span style="width:30px;height:30px;border-radius:50%;display:flex;align-items:center;justify-content:center;'+(f'background:{LI};color:#06210F' if s=="d" else f'border:1.5px solid {LI};color:{LI}' if s=="t" else f'border:1px solid {IB}' if s=="o" else f'background:{BD}')+f'">'+(CHECK if s=="d" else '')+'</span></span>' for d,s in [('א','d'),('ב','r'),('ג','t'),('ד','r'),('ה','o'),('ו','o'),('ש','r')])
B['FlowHomeToday']=('11 - Home',page(f'''<div style="display:flex;justify-content:space-between;align-items:center;flex:none"><div style="display:flex;flex-direction:column"><span style="font-size:14px;color:{MU}">שלום דוד</span><span style="{HD};font-weight:800;font-size:28px">היום באימון</span></div><div style="display:flex;align-items:center;gap:6px">{emb(2,50)}<span style="font-size:14px;font-weight:700;color:#C3CAD4">מתקדם</span></div></div>
{card(f'<div style="display:flex;flex-direction:column;gap:12px"><div style="display:flex;justify-content:space-between"><span style="font-size:13px;color:{MU}">יום ג׳, אימון 2 מתוך 4</span><span style="font-size:13px;color:{MU}">כ-40 דקות</span></div><span style="{HD};font-weight:800;font-size:26px">משיכה ורגליים</span><span style="font-size:14px;color:{MU}">6 תרגילים, קליסטניקס</span>{primary("התחלת אימון")}</div>')}
{card(f'<div style="display:flex;gap:4px">{days}</div>','14px 10px')}
{h2('הרמות שלך')}
<div style="display:flex;gap:8px;flex:none">{lvl('דחיפה',4)}{lvl('משיכה',3)}{lvl('רגליים',3)}{lvl('ליבה',2)}</div>
{card(f'<div style="display:flex;flex-direction:column;gap:8px"><div style="display:flex;justify-content:space-between"><span style="font-size:14px;font-weight:600">לדרגה הבאה: מצוין</span><span style="font-size:13px;color:{MU}">62%</span></div>{bar(62)}</div>')}''','home','FitLevel Home'))
# H2 workout preview
B['FlowWorkoutPreview']=('12 - Workout preview',shell(top(back=True)+body(f'''{head('משיכה ורגליים','6 תרגילים, כ-40 דקות')}
<div style="display:flex;gap:8px;flex:none">{pill('חימום',True)}{pill('עיקרי')}{pill('מתיחות')}</div>
{ex(1,'חתירה עם משקל גוף','3 סדרות, 8 חזרות, רמה 3')}{ex(2,'סופרמן','3 סדרות, 12 חזרות')}{ex(3,'סקווט','3 סדרות, 15 חזרות, רמה 3')}{ex(4,'מבצע קדמי','3 סדרות, 10 לכל רגל')}{ex(5,'גשר ישבן','3 סדרות, 15 חזרות')}
<div style="flex:1"></div>{primary('התחלה')}<button style="height:40px;border:0;background:transparent;color:{MU};font-family:inherit;font-size:14px;font-weight:600">החלפת תרגיל</button>''',10,'18px 20px 16px'),'FitLevel Workout preview'))
# H3 in workout
sets=''.join(f'<div style="flex:1;height:64px;border-radius:14px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;'+(f'background:rgba(198,242,78,.12);border:1.5px solid {LI}' if s=='d' else f'border:1.5px solid {LI};background:{CARD}' if s=='c' else f'border:1px solid {BD};background:{CARD}')+f'"><span style="font-size:12px;color:{MU}">סדרה {i}</span><span style="font-size:18px;font-weight:800;color:{LI if s=="d" else TX}">'+('8' if s=='d' else '-')+'</span></div>' for i,s in [(1,'d'),(2,'c'),(3,'o')])
B['FlowWorkoutLive']=('13 - Exercise in progress',shell(f'''<div style="display:flex;align-items:center;gap:14px;padding:14px 20px 0;flex:none"><span style="font-size:15px;font-weight:600;color:{MU}">1 מתוך 6</span><div style="flex:1">{bar(17,4)}</div><span style="font-size:14px;color:{MU};font-weight:600">יציאה</span></div>'''+body(f'''<div style="flex:none;height:190px;border-radius:18px;background:{CARD};border:1px solid {BD};display:flex;align-items:center;justify-content:center;color:{MU};font-size:14px">הדגמת התרגיל</div>
{head('חתירה עם משקל גוף','רמה 3, 8 חזרות בכל סדרה')}
<div style="display:flex;gap:8px;flex:none">{sets}</div>
{card(f'<span style="font-size:14px;line-height:1.5;color:#C2CBD9">שמרו על גב ישר ומשכו את החזה אל הידיות.</span>','12px 14px')}
<div style="flex:1"></div>{primary('סיימתי סדרה 2')}<button style="height:40px;border:0;background:transparent;color:{MU};font-family:inherit;font-size:14px;font-weight:600">החלפת תרגיל</button>''',12,'16px 20px 14px'),'FitLevel Workout live'))
# H4 rest
B['FlowRest']=('14 - Rest',shell(f'''<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px;padding:20px;text-align:center"><span style="font-size:16px;color:{MU}">מנוחה</span><span style="{HD};font-weight:800;font-size:88px;line-height:1" dir="ltr">0:45</span><span style="font-size:16px;color:{MU}">הבא: סדרה 3, חתירה עם משקל גוף</span></div><div style="display:flex;flex-direction:column;gap:10px;padding:0 20px 20px;flex:none">{primary('דילוג על המנוחה')}{secondary('עוד 15 שניות')}</div>''','FitLevel Rest'))
# H5 feedback
def perf(n,reps,tgt):
    c=''.join(f'<span style="width:34px;height:30px;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:14px;font-weight:700;'+(f'background:rgba(198,242,78,.14);color:{LI}' if r>=tgt else f'background:{BD};color:#C2CBD9')+f'">{r}</span>' for r in reps)
    return f'<div style="display:flex;align-items:center;justify-content:space-between;border:1px solid {BD};background:{CARD};border-radius:14px;padding:11px 14px;flex:none"><div style="display:flex;flex-direction:column"><span style="font-size:15px;font-weight:600">{n}</span><span style="font-size:12px;color:{MU}">יעד: {tgt} חזרות</span></div><div style="display:flex;gap:6px">{c}</div></div>'
B['FlowFeedback']=('15 - Finish: summary',shell(top(back=False)+body(head('סיימתם את האימון','כך הלכו הסדרות. הרמה מתעדכנת לפי הביצועים שלכם.')+card('<div style="display:flex;justify-content:space-around;text-align:center">'+''.join(f'<div style="display:flex;flex-direction:column"><span style="{HD};font-weight:800;font-size:24px">{a}</span><span style="font-size:12px;color:{MU}">{b}</span></div>' for a,b in [('38','דקות'),('6','תרגילים'),('18','סדרות')])+'</div>')+perf('חתירה עם משקל גוף',[8,8,8],8)+perf('סופרמן',[12,12,10],12)+perf('סקווט',[15,15,15],15)+perf('מבצע קדמי',[10,9,8],10)+'<div style="flex:1"></div>'+primary('שמירה וסיום'),10,'22px 20px 20px'),'FitLevel Summary'))
# H6 result
B['FlowResult']=('16 - Finish: result',shell(f'''<div style="flex:1;min-height:0;display:flex;flex-direction:column;gap:16px;padding:28px 20px 20px"><span style="width:40px;height:40px;border-radius:50%;background:{GRAD};color:#06210F;display:flex;align-items:center;justify-content:center">{CHECK}</span>{head('אימון 2 הושלם','השלמתם את כל החזרות. כל הכבוד.')}
{card(f'<div style="display:flex;flex-direction:column;gap:12px"><span style="font-size:13px;color:{MU}">רמות שהשתנו, לפי הביצועים שלכם</span><div style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:17px;font-weight:700">משיכה</span><span style="font-size:17px;font-weight:700"><span style="color:{MU}">3</span> &nbsp;←&nbsp; <span style="color:{LI}">4</span></span></div></div>')}
{card(f'<div style="display:flex;flex-direction:column;gap:8px"><div style="display:flex;justify-content:space-between"><span style="font-size:14px;font-weight:600">לדרגה הבאה: מצוין</span><span style="font-size:13px;color:{MU}">+8%</span></div>{bar(70)}</div>')}
<div style="flex:1"></div>{primary('חזרה לבית')}{secondary('שיתוף בקהילה')}</div>''','FitLevel Result'))
# H7 progress
bars=''.join(f'<span style="flex:1;border-radius:6px 6px 0 0;background:{GRAD if h>0 else BD};height:{max(h,6)}px"></span>' for h in [40,0,64,52,0,80,70])
B['FlowProgress']=('17 - Progress',page(f'''{head('ההתקדמות שלך')}
<div style="display:flex;gap:8px;flex:none">{pill('שבוע',True)}{pill('חודש')}{pill('הכול')}</div>
{card(f'<div style="display:flex;flex-direction:column;gap:12px"><div style="display:flex;justify-content:space-between"><span style="font-size:14px;color:{MU}">אימונים בשבוע האחרון</span><span style="{HD};font-weight:800;font-size:22px">4</span></div><div style="display:flex;align-items:flex-end;gap:8px;height:84px">{bars}</div></div>')}
{h2('רמות')}
<div style="display:flex;gap:8px;flex:none">{lvl('דחיפה',4)}{lvl('משיכה',4)}{lvl('רגליים',3)}{lvl('ליבה',2)}</div>
{card(f'<div style="display:flex;flex-direction:column;gap:8px"><div style="display:flex;justify-content:space-between"><div style="display:flex;align-items:center;gap:8px">{emb(2,46)}<span style="font-size:15px;font-weight:700">מתקדם</span></div><span style="font-size:13px;color:{LI};font-weight:600">כל הדרגות</span></div>{bar(70)}<span style="font-size:13px;color:{MU}">עוד 3 אימונים ורמה אחת למצוין</span></div>')}
{h2('אימונים אחרונים','הכול')}
{ex(1,'משיכה ורגליים','היום, 38 דקות',True)}''','prog','FitLevel Progress'))
# H8 library
B['FlowLibrary']=('18 - Exercises',page(f'''{head('תרגילים')}
{field('','','חיפוש תרגיל')}
<div style="display:flex;gap:8px;flex:none;overflow:hidden">{pill('הכול',True)}{pill('דחיפה')}{pill('משיכה')}{pill('רגליים')}{pill('ליבה')}</div>
{ex('','שכיבות סמיכה','דחיפה, רמות 1-8')}{ex('','מתח','משיכה, רמות 1-8')}{ex('','סקווט','רגליים, רמות 1-8')}{ex('','פלאנק','ליבה, רמות 1-8')}{ex('','מקבילים','דחיפה, רמות 2-8')}{ex('','חתירה עם משקל גוף','משיכה, רמות 1-6')}''','lib','FitLevel Exercises'))
# H9 community gate (guest)
B['FlowComGuest']=('19 - Community, no account',page(f'''<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;text-align:center;padding:0 10px">{svg('<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 5.2a3.2 3.2 0 010 5.6M18 14.4c1.8.8 3 2.6 3 5.6"/>',56,'style="color:#C6F24E"')}<h1 style="margin:0;{HD};font-weight:800;font-size:26px">הקהילה של FitLevel</h1><p style="margin:0;font-size:16px;line-height:1.5;color:{MU}">שתפו אימונים, עקבו אחרי אחרים והתמיד ביחד. צריך חשבון כדי להצטרף.</p><div style="width:100%;display:flex;flex-direction:column;gap:10px;margin-top:8px">{primary('יצירת חשבון')}{secondary('התחברות')}</div></div>''','com','FitLevel Community guest'))
# H10 profile
def srow(t,v=''):
    vv=f'<span style="font-size:14px;color:{MU}">{v}</span>' if v else ''
    return f'<div style="display:flex;align-items:center;justify-content:space-between;padding:14px 0;border-top:1px solid {BD}"><span style="font-size:16px">{t}</span>{vv}</div>'
B['FlowProfile']=('25 - Profile and settings',page(f'''<div style="display:flex;align-items:center;gap:14px;flex:none">{avp("ד",64)}<div style="flex:1;display:flex;flex-direction:column"><span style="font-size:22px;font-weight:800">דוד</span><span style="font-size:14px;color:{MU}">דרגה: מתקדם, 12 אימונים</span></div>{emb(2,52)}<span style="font-size:14px;color:{LI};font-weight:600">עריכה</span></div>
{card(srow('התוכנית והתרגילים שלי','›')+srow('מאמן','›'),'0 16px 6px')}
{card(srow('מסלול','קליסטניקס')+srow('מטרה','כושר כללי')+srow('ימים בשבוע','4'),'0 16px 6px')}
{card(srow('חשבון','david@email.com')+srow('פרופיל פרטי','כבוי')+srow('שפה','עברית')+srow('משוב ותמיכה'),'0 16px 6px')}
<button style="height:44px;border:0;background:transparent;color:#FF6B6B;font-family:inherit;font-size:15px;font-weight:600;flex:none">התנתקות</button>''','me','FitLevel Profile'))
av=avp
def rk(t): return f'<span style="padding:3px 10px;border-radius:999px;border:1px solid {BD};font-size:12px;font-weight:700;color:{LI}">{t}</span>'
CAMI=svg('<path d="M4 8h3l1.5-2h7L17 8h3v11H4z"/><circle cx="12" cy="13" r="3.4"/>',30)
def photo(h,label='תמונה',r=0):
    return f'<div style="height:{h}px;border-radius:{r}px;background:linear-gradient(135deg,#1B2A3F,#0E1726);display:flex;align-items:center;justify-content:center;color:{MU};flex:none">{CAMI}</div>'
HEART=svg('<path d="M12 20s-7-4.4-7-10a4 4 0 017-2.6A4 4 0 0119 10c0 5.6-7 10-7 10z"/>',24)
CMT=svg('<path d="M4 5h16v11H9l-5 4z"/>',24)
SHR=svg('<path d="M4 12v7h16v-7M12 15V4M8 8l4-4 4 4"/>',24)
PLUS=svg('<path d="M12 5v14M5 12h14"/>',22)
def feedhead():
    return f'<div style="display:flex;justify-content:space-between;align-items:center;flex:none"><span style="{HD};font-weight:800;font-size:28px">קהילה</span><div style="display:flex;gap:8px"><span style="width:40px;height:40px;border:1px solid {BD};background:{CARD};border-radius:12px;display:flex;align-items:center;justify-content:center">{svg('<circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4-4"/>',20)}</span><span style="width:40px;height:40px;border-radius:12px;background:{GRAD};color:#06210F;display:flex;align-items:center;justify-content:center">{PLUS}</span></div></div><div style="display:flex;gap:8px;flex:none">{pill('עוקבים',True)}{pill('גילוי')}</div>'
def posthead():
    return f'<div style="display:flex;align-items:center;gap:10px">{avp('נ',40)}<div style="flex:1;display:flex;flex-direction:column"><span style="font-size:15px;font-weight:700">נועה</span><span style="font-size:12px;color:{MU}">לפני שעה</span></div><div style="display:flex;flex-direction:column;align-items:center">{emb(5,50)}<span style="font-size:11px;color:{MU}">רמה 9</span></div></div>'
def dots(on):
    return '<div style="display:flex;justify-content:center;gap:6px;flex:none">'+''.join(f'<span style="width:{18 if i==on else 6}px;height:6px;border-radius:3px;background:{LI if i==on else IB}"></span>' for i in range(3))+'</div>'
def postfoot():
    return f'<div style="display:flex;gap:16px;color:{TX}">{HEART}{CMT}{SHR}</div><span style="font-size:14px;font-weight:700">12 אהבו</span><span style="font-size:15px;line-height:1.4"><b>נועה</b> היום זה הרגיש טוב.</span><span style="font-size:13px;color:{MU}">הצגת כל 3 התגובות</span>'
B['FlowComFeed']=('21 - Community: feed',page(feedhead()+f'''<div style="display:flex;align-items:center;gap:10px;flex:none">{avp('ד',40)}<div style="flex:1;height:42px;border:1px solid {IB};border-radius:999px;display:flex;align-items:center;padding:0 16px;font-size:15px;color:{MU}">שתפו אימון, תמונה או סרטון</div><span style="color:{MU};display:flex">{CAMI}</span></div>
<div style="display:flex;flex-direction:column;gap:10px;flex:none;border-top:1px solid {BD};padding-top:14px">{posthead()}
<div style="position:relative;height:240px;border-radius:14px;background:linear-gradient(135deg,#1B2A3F,#0E1726);overflow:hidden;flex:none"><div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:{MU}">{CAMI}</div><span style="position:absolute;top:10px;inset-inline-end:10px;padding:3px 10px;border-radius:999px;background:rgba(6,10,18,.7);font-size:12px;font-weight:700">1/3</span><div style="position:absolute;inset-inline:0;bottom:0;padding:30px 14px 12px;background:linear-gradient(transparent,rgba(6,10,18,.92));display:flex;flex-direction:column;gap:6px"><span style="font-size:18px;font-weight:800">משיכה ורגליים</span><span style="font-size:13px;color:#C2CBD9">38 דקות, 6 תרגילים</span></div></div>
{dots(0)}{postfoot()}</div>''','com','FitLevel Community feed'))
def lrow(n,idx,l): return f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:1px">{emb(rank_of(l),44)}<span style="font-size:11px;color:{MU}">{n} {l}</span></div>'
FR=[
('trap',"M100 60 L90 62 C78 68 64 74 56 82 L74 86 C84 82 94 80 100 82 Z",'U'),
('delt',"M56 82 C44 84 36 94 34 110 C33 120 36 128 42 132 C46 120 52 106 62 96 L74 86 Z",'A'),
('chest',"M100 82 L74 86 C66 94 62 106 64 118 C70 128 84 132 100 130 Z",'U'),
('serr1',"M62 122 L72 124 L70 132 L61 130 Z",'U'),('serr2',"M64 135 L74 137 L72 145 L64 143 Z",'U'),('serr3',"M67 148 L77 150 L75 158 L68 156 Z",'U'),
('obl',"M77 140 L83 140 L84 206 C79 200 75 190 73 176 C71 162 73 150 77 140 Z",'C'),
('abs1',"M85 134 L99 134 L99 150 L86 150 Q83 142 85 134 Z",'C'),('abs2',"M85 153 L99 153 L99 168 L86 168 Q83 160 85 153 Z",'C'),
('abs3',"M86 171 L99 171 L99 186 L87 186 Q84 178 86 171 Z",'C'),('abs4',"M87 189 L99 189 L99 204 L88 204 Q85 196 87 189 Z",'C'),
('bicep',"M44 130 C38 146 34 164 34 182 L50 186 C54 168 55 150 52 130 Z",'A'),
('tricepo',"M38 124 C30 146 26 168 27 188 L34 186 C34 168 38 146 44 130 Z",'A'),
('fore',"M27 190 C20 208 14 234 10 262 L24 266 C30 242 42 216 52 190 Z",'A'),
('hand',"M8 262 L24 266 L27 284 L25 304 L22 292 L20 308 L17 294 L14 306 L12 290 L8 298 L6 280 Z",'H'),
('hip',"M100 206 L84 206 C74 212 70 226 72 240 L100 252 Z",'L'),
('quadr',"M100 250 C94 266 92 294 93 324 L100 324 Z",'L'),
('quadl',"M74 240 C64 266 64 304 76 334 L90 334 C88 300 90 266 96 252 Z",'L'),
('quadm',"M100 298 C95 310 94 326 98 342 L100 342 Z",'L'),
('knee',"M76 334 L100 334 L98 352 L80 352 Z",'F'),
('calf',"M78 350 C72 372 74 394 82 412 L96 412 C101 392 101 372 98 350 Z",'L'),
('foot',"M70 412 L98 412 L102 420 L64 420 Z",'F')]
BK=[
('trap',"M100 58 L88 62 C74 68 62 78 56 88 L72 112 L100 156 Z",'U'),
('rdelt',"M56 82 C44 84 36 94 34 110 C33 120 36 128 42 132 C46 120 52 106 62 96 L74 86 Z",'A'),
('infra',"M66 100 L90 108 L84 128 L70 124 Z",'U'),
('lat',"M64 128 L84 134 L98 158 L98 206 C86 204 76 192 72 176 C68 160 64 142 64 128 Z",'U'),
('lowb',"M88 208 L100 208 L100 242 L88 242 Z",'C'),
('tricep',"M44 128 C36 146 32 166 34 184 L50 186 C54 168 54 148 50 130 Z",'A'),
('fore',"M27 190 C20 208 14 234 10 262 L24 266 C30 242 42 216 52 190 Z",'A'),
('hand',"M8 262 L24 266 L27 284 L25 304 L22 292 L20 308 L17 294 L14 306 L12 290 L8 298 L6 280 Z",'H'),
('glute',"M74 246 C66 262 72 286 100 292 L100 246 Z",'L'),
('ham',"M76 296 C68 316 70 336 78 350 L98 350 C102 330 102 312 100 296 Z",'L'),
('calf',"M78 352 C72 372 74 394 82 412 L96 412 C101 392 101 372 98 352 Z",'L'),
('foot',"M70 412 L98 412 L102 420 L64 420 Z",'F')]
HOTF={'bicep','tricepo','fore','quadr','quadl','quadm','calf','abs1','abs2','abs3','abs4','obl'}
HOTB={'trap','lat','infra','rdelt','glute','ham','calf','tricep'}
def body_fig(back,female=False):
    L=BK if back else FR
    hot=HOTB if back else HOTF
    sc={'U':0.82,'A':0.82,'H':0.82,'C':0.88,'L':1.1,'F':1.1} if female else {}
    out=''
    for k,d,gp in L:
        s=sc.get(gp,1)
        if gp in('H','F'): f='#3C4A60'
        elif k in('hip','knee'): f='#33415A'
        else: f='url(#hotg)' if k in hot else '#56667F'
        for m in (0,1):
            t=f'translate(100 0) scale({s} 1) translate(-100 0)'
            if m: t='translate(200 0) scale(-1 1) '+t
            out+=f'<path d="{d}" fill="{f}" stroke="#0A0F1A" stroke-width="2.6" stroke-linejoin="round" transform="{t}"/>'
    head='<ellipse cx="100" cy="32" rx="16" ry="21" fill="#3C4A60" stroke="#0A0F1A" stroke-width="2.6"/><path d="M90 50 L110 50 L112 66 L88 66 Z" fill="#3C4A60"/>'
    if female: head='<circle cx="100" cy="8" r="9" fill="#1B2536" stroke="#0A0F1A" stroke-width="2.4"/>'+head.replace('rx="16" ry="21"','rx="14.5" ry="20"')
    return f'<div style="display:flex;flex-direction:column;align-items:center;gap:2px"><svg width="100" height="210" viewBox="0 0 200 420" aria-hidden="true"><defs><linearGradient id="hotg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C6F24E"/><stop offset="1" stop-color="#2EE6A6"/></linearGradient></defs>{head}{out}</svg><span style="font-size:11px;color:{MU}">{"גב" if back else "חזית"}</span></div>'
def exline(n,s,done=True):
    return f'<div style="display:flex;align-items:center;justify-content:space-between;padding:5px 0;border-top:1px solid {BD}"><span style="font-size:13px;font-weight:600">{n}</span><span style="font-size:12px;color:{LI};font-weight:700" dir="ltr">{s}</span></div>'
def stat(v,l): return f'<div style="flex:1;border:1px solid {BD};border-radius:10px;padding:6px 0;text-align:center;display:flex;flex-direction:column"><span style="{HD};font-weight:800;font-size:17px">{v}</span><span style="font-size:11px;color:{MU}">{l}</span></div>'
def mkslide(female):
    return f'''<div style="height:520px;border-radius:16px;background:linear-gradient(160deg,#131C2E,#0C111C);border:1px solid {BD};padding:14px;box-sizing:border-box;display:flex;flex-direction:column;gap:8px;flex:none;position:relative"><span style="position:absolute;top:12px;inset-inline-start:12px;padding:3px 10px;border-radius:999px;background:rgba(6,10,18,.7);font-size:12px;font-weight:700">3/3</span>
<div style="display:flex;flex-direction:column;gap:2px;margin-top:20px"><span style="{HD};font-weight:800;font-size:22px">משיכה ורגליים</span><span style="font-size:12px;color:{MU}">9.12, קליסטניקס, 38 דקות, 18 סדרות</span></div>
<div style="display:flex;justify-content:center;gap:20px;flex:none">{body_fig(False,female)}{body_fig(True,female)}</div>
<div style="flex:1;display:flex;flex-direction:column;min-height:0">{exline('חתירה עם משקל גוף','3x8')}{exline('סופרמן','3x12')}{exline('סקווט','3x15')}{exline('מבצע קדמי','3x10')}{exline('גשר ישבן','3x15')}</div>
<div style="display:flex;gap:4px;border-top:1px solid {BD};padding-top:6px">{lrow('דחיפה',1,4)}{lrow('משיכה',1,4)}{lrow('רגליים',1,3)}{lrow('ליבה',0,2)}</div></div>'''
slide=mkslide(False)
B['FlowComFeedB']=('22 - Community: post, workout slide',shell(f'''<div style="display:flex;align-items:center;gap:14px;padding:14px 20px 0;flex:none"><button aria-label="חזרה" style="width:44px;height:44px;border:1px solid {BD};border-radius:12px;background:{CARD};color:{TX};display:flex;align-items:center;justify-content:center;padding:0">{BACK}</button><span style="font-size:18px;font-weight:700">פוסט</span></div><div style="flex:1;min-height:0;display:flex;flex-direction:column;gap:10px;padding:14px 20px 12px">{posthead()}{slide}{dots(2)}<div style="display:flex;gap:16px;color:{TX}">{HEART}{CMT}{SHR}</div><span style="font-size:14px;font-weight:700">12 אהבו</span></div>{nav('com')}''','FitLevel Post'))
B['FlowComFeedF']=('22b - Community: workout slide, female',shell(f'''<div style="display:flex;align-items:center;gap:14px;padding:14px 20px 0;flex:none"><button aria-label="חזרה" style="width:44px;height:44px;border:1px solid {BD};border-radius:12px;background:{CARD};color:{TX};display:flex;align-items:center;justify-content:center;padding:0">{BACK}</button><span style="font-size:18px;font-weight:700">פוסט</span></div><div style="flex:1;min-height:0;display:flex;flex-direction:column;gap:10px;padding:14px 20px 12px">{posthead()}{mkslide(True)}{dots(2)}<div style="display:flex;gap:16px;color:{TX}">{HEART}{CMT}{SHR}</div><span style="font-size:14px;font-weight:700">12 אהבו</span></div>{nav('com')}''','FitLevel Post F'))
def gridt(): return f'<div style="flex:1;aspect-ratio:1;background:linear-gradient(135deg,#1B2A3F,#0E1726);border-radius:6px"></div>'
gr=''.join(f'<div style="display:flex;gap:4px;flex:none">{gridt()}{gridt()}{gridt()}</div>' for _ in range(2))
B['FlowComUser']=('23 - Community: user profile',page(f'''<div style="display:flex;justify-content:space-between;align-items:center;flex:none"><span style="width:40px;height:40px;border:1px solid {BD};background:{CARD};border-radius:12px;display:flex;align-items:center;justify-content:center;color:{TX}">{BACK}</span><span style="width:40px;height:40px;border:1px solid {BD};background:{CARD};border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:20px;color:{MU}">⋯</span></div>
<div style="display:flex;align-items:center;gap:16px;flex:none">{avp('נ',84)}<div style="flex:1;display:flex;justify-content:space-around;text-align:center">{''.join(f'<div style="display:flex;flex-direction:column"><span style="{HD};font-weight:800;font-size:20px">{a}</span><span style="font-size:12px;color:{MU}">{b}</span></div>' for a,b in [('34','פוסטים'),('124','עוקבים'),('98','עוקב')])}</div></div>
<div style="display:flex;flex-direction:column;gap:4px;flex:none"><div style="display:flex;align-items:center;gap:8px"><span style="font-size:20px;font-weight:800">נועה</span>{emb(5,46)}</div><span style="font-size:14px;line-height:1.5;color:#C2CBD9">מתאמנת קליסטניקס, מתח ועמידת ידיים.</span></div>
{primary('עקיבה')}
<div style="display:flex;flex-direction:column;gap:4px;flex:none;margin-top:4px">{gr}</div>''','com','FitLevel User profile'))
def thumb(inner,sel=False):
    bd=f'2px solid {LI}' if sel else f'1px solid {BD}'
    return f'<div style="width:74px;height:74px;border-radius:12px;border:{bd};background:linear-gradient(135deg,#1B2A3F,#0E1726);display:flex;align-items:center;justify-content:center;color:{MU};flex:none;font-size:11px;text-align:center;line-height:1.3">{inner}</div>'
PLAY=svg('<path d="M8 5l11 7-11 7z"/>',22)
B['FlowComShare']=('24 - Community: new post',shell(top()+body(head('פוסט חדש','אפשר להוסיף כמה תמונות וסרטונים.')+f'<div style="display:flex;gap:8px;flex:none">{thumb(CAMI,True)}{thumb(PLAY)}{thumb("שקופית<br>האימון")}{thumb(PLUS)}</div>'+f'<div style="height:170px;border-radius:16px;background:linear-gradient(135deg,#1B2A3F,#0E1726);display:flex;align-items:center;justify-content:center;color:{MU};flex:none">{CAMI}</div><div style="display:flex;gap:10px;flex:none"><div style="flex:1">{secondary("מצלמה")}</div><div style="flex:1">{secondary("גלריה")}</div></div>'+card(f'<div style="display:flex;align-items:center;gap:12px"><span style="width:24px;height:24px;border-radius:7px;background:{LI};color:#06210F;display:flex;align-items:center;justify-content:center;flex:none">{CHECK}</span><div style="flex:1;display:flex;flex-direction:column"><span style="font-size:15px;font-weight:600">להוסיף שקופית אימון</span><span style="font-size:13px;color:{MU}">התרגילים, החזרות והרמות שלך</span></div></div>','12px 14px')+field('כיתוב','','כמה מילים על האימון (אפשר לדלג)')+f'<span style="font-size:12px;color:{MU};line-height:1.5">תמונות וסרטונים נשמרים בלי מיקום. אפשר למחוק פוסט בכל רגע.</span><div style="flex:1"></div>'+primary('פרסום'),10,'18px 20px 16px'),'FitLevel New post'))
B['FlowComSetup']=('20 - Community: your profile',shell(top()+body(f'<div style="display:flex;flex-direction:column;gap:8px;flex:none"><h1 style="margin:0;{HD};font-weight:800;font-size:30px;line-height:1.15">הפרופיל שלך בקהילה</h1><p style="margin:0;font-size:16px;line-height:1.5;color:{MU}">כך אחרים יראו אותך.</p></div><div style="display:flex;flex-direction:column;align-items:center;gap:8px;flex:none">{avp('ד',104,True)}<span style="font-size:14px;color:{LI};font-weight:600">הוספת תמונת פרופיל</span></div>'+field('שם משתמש','דוד','',True)+field('קצת עליך','','לא חובה')+checkrow('פרופיל פרטי: רק עוקבים שאישרתי יראו את הפוסטים',False)+'<div style="flex:1"></div>'+primary('כניסה לקהילה'),14),'FitLevel Community setup'))
B['FlowEditProfile']=('26 - Edit profile',shell(top()+body(head('עריכת פרופיל')+f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px;flex:none">{avp('ד',104,True)}<span style="font-size:14px;color:{LI};font-weight:600">החלפת תמונה</span></div>'+field('שם','דוד','')+field('קצת עליך','מתאמן קליסטניקס כבר שנה','')+checkrow('פרופיל פרטי',False)+'<div style="flex:1"></div>'+primary('שמירה'),14),'FitLevel Edit profile'))
def prow(d,exs):
    return card(f'<div style="display:flex;flex-direction:column;gap:2px"><span style="font-size:13px;color:{MU}">{d}</span>'+''.join(f'<div style="display:flex;align-items:center;justify-content:space-between;padding:9px 0;border-top:1px solid {BD};margin-top:8px"><span style="font-size:15px;font-weight:600">{e}</span><span style="font-size:13px;color:{LI};font-weight:600">החלפה</span></div>' for e in exs)+'</div>','12px 16px')
B['FlowMyPlan']=('27 - My plan and exercises',shell(top()+body(head('התוכנית והתרגילים שלי')+f'<div style="display:flex;gap:8px;flex:none">{pill("האפליקציה בוחרת",True)}{pill("אני בוחר")}</div>'+f'<div style="display:flex;gap:8px;flex:none;overflow:hidden">{pill("א׳",True)}{pill("ג׳")}{pill("ה׳")}{pill("ו׳")}</div>'+prow('יום א׳: דחיפה ובטן',['שכיבות סמיכה','מקבילים','פלאנק','הרמות ברכיים'])+secondary('הוספת תרגיל')+'<div style="flex:1"></div>'+primary('שמירה'),12),'FitLevel My plan'))
B['FlowSwap']=('28 - Swap or add exercise',shell(top()+body(head('החלפת תרגיל','במקום: שכיבות סמיכה')+field('','','חיפוש תרגיל',False,False,svg('<circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4-4"/>',20))+f'<span style="font-size:13px;color:{MU};flex:none">מתאימים לרמה שלך</span>'+erow2('שכיבות סמיכה על ברכיים','רמות 1-3',False)+erow2('שכיבות יהלום','רמות 3-8',True)+erow2('שכיבות סמיכה בשיפוע','רמות 2-5',False)+erow2('עמידת ידיים בקיר','רמות 4-8',False)+'<div style="flex:1"></div>'+primary('החלפה'),10,'18px 20px 16px'),'FitLevel Swap'))
B['FlowCoach']=('29 - Coach',shell(top()+body(head('מאמן','שאלו על אימונים, תרגילים והתקדמות.')+f'<div style="align-self:flex-start;max-width:86%;border:1px solid {BD};background:{CARD};border-radius:16px;padding:12px 14px;font-size:15px;line-height:1.5;flex:none">שלום דוד. המשיכה שלך עלתה לרמה 4. רוצה טיפים לשיפור במתח?</div><div style="align-self:flex-end;max-width:86%;background:rgba(198,242,78,.12);border:1px solid {LI};border-radius:16px;padding:12px 14px;font-size:15px;flex:none">כן, איך מתקדמים?</div><div style="display:flex;gap:8px;flex-wrap:wrap;flex:none">{pill("להחליף תרגיל")}{pill("להוסיף תרגיל")}{pill("למה הרמה לא עלתה?")}</div><div style="flex:1"></div>'+field('','','כתבו שאלה'),12),'FitLevel Coach'))
def rrow(n,state,sub,r):
    st='' if state!='lock' else 'opacity:.4;filter:grayscale(.6)'
    ring=f'<span style="font-size:12px;font-weight:700;color:#06210F;background:{LI};border-radius:999px;padding:2px 9px;align-self:flex-start">הדרגה שלך</span>' if state=='cur' else ''
    return f'<div style="display:flex;align-items:center;gap:14px;padding:6px 0;border-top:1px solid {BD}"><span style="{st};display:flex">{emb(r,60)}</span><div style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="font-size:16px;font-weight:700;color:{TX if state!="lock" else MU}">{n}</span><span style="font-size:12px;color:{MU}">{sub}</span>{ring}</div></div>'
def crit(t,p,v): return f'<div style="display:flex;flex-direction:column;gap:6px"><div style="display:flex;justify-content:space-between"><span style="font-size:14px">{t}</span><span style="font-size:13px;color:{MU}">{v}</span></div>{bar(p,6)}</div>'
B['FlowRanks']=('30 - Ranks',shell(top()+body(head('הדרגות','הדרגה עולה לפי כמה התאמנת וכמה השתפרת.')+card(f'<div style="display:flex;flex-direction:column;gap:14px"><span style="font-size:13px;color:{MU}">כדי להגיע ל"מצוין"</span>'+crit('אימונים שהושלמו',60,'12 מתוך 20')+crit('רמות שעלו',50,'3 מתוך 6')+crit('שבועות רצופים',50,'2 מתוך 4')+'</div>')+card(rrow('מתחיל','done','רמות 1-2',1)+rrow('מתקדם','cur','רמות 3-4',2)+rrow('מצוין','lock','רמות 5-6',3)+rrow('עילית','lock','רמות 7-8',4)+rrow('אגדה','lock','רמה 9',5)+rrow('מיתי','lock','רמה 10',6),'2px 16px 2px')+'<div style="flex:1"></div>',10),'FitLevel Ranks'))

def body_big(female=False,w=170):
    h=round(w*2.1)
    sc={'U':0.82,'A':0.82,'H':0.82,'C':0.88,'L':1.1,'F':1.1} if female else {}
    out=''
    for k,d,gp in FR:
        s=sc.get(gp,1)
        if gp in('H','F'): f='#3C4A60'
        elif k in('hip','knee'): f='#33415A'
        else: f='url(#hotg2)' if k in HOTF else '#56667F'
        for m in (0,1):
            t=f'translate(100 0) scale({s} 1) translate(-100 0)'
            if m: t='translate(200 0) scale(-1 1) '+t
            out+=f'<path d="{d}" fill="{f}" stroke="#0A0F1A" stroke-width="2.4" stroke-linejoin="round" transform="{t}"/>'
    lines=["M100 128 C86 131 72 124 66 112","M52 98 C48 108 44 118 42 130","M92 52 L97 68","M100 74 C90 73 80 75 72 82","M84 206 C78 214 76 224 80 238","M86 254 C82 282 84 312 88 332","M99 256 L96 300","M86 362 C84 382 86 398 90 410","M60 90 C58 100 60 112 64 120","M75 150 L83 150","M76 168 L84 168","M77 186 L84 186"]
    ln=''
    for d in lines:
        for m in (0,1):
            t=f'translate(100 0) scale({sc.get("U",1)} 1) translate(-100 0)'
            if m: t='translate(200 0) scale(-1 1) '+t
            ln+=f'<path d="{d}" fill="none" stroke="#0A0F1A" stroke-width="1.4" stroke-linecap="round" opacity=".75" transform="{t}"/>'
    knee=''.join(f'<ellipse cx="{x}" cy="343" rx="9" ry="7.5" fill="#33415A" stroke="#0A0F1A" stroke-width="2"/>' for x in (88,112))
    head='<ellipse cx="100" cy="32" rx="16" ry="21" fill="#3C4A60" stroke="#0A0F1A" stroke-width="2.4"/><path d="M90 50 L110 50 L112 66 L88 66 Z" fill="#3C4A60"/>'
    if female: head='<circle cx="100" cy="8" r="9" fill="#1B2536" stroke="#0A0F1A" stroke-width="2.4"/>'+head
    return f'<svg width="{w}" height="{h}" viewBox="0 0 200 420" aria-hidden="true" style="flex:none;filter:drop-shadow(0 0 14px rgba(46,230,166,.18))"><defs><linearGradient id="hotg2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C6F24E"/><stop offset="1" stop-color="#2EE6A6"/></linearGradient></defs>{head}{out}{ln}{knee}</svg>'
slideC=f'''<div style="height:560px;border-radius:16px;background:linear-gradient(160deg,#131C2E,#0C111C);border:1px solid {BD};padding:14px;box-sizing:border-box;display:flex;flex-direction:column;gap:8px;flex:none;position:relative"><span style="position:absolute;top:12px;inset-inline-start:12px;padding:3px 10px;border-radius:999px;background:rgba(6,10,18,.7);font-size:12px;font-weight:700">3/3</span>
<div style="display:flex;flex-direction:column;gap:2px;margin-top:20px"><span style="{HD};font-weight:800;font-size:22px">משיכה ורגליים</span><span style="font-size:12px;color:{MU}">9.12, קליסטניקס, 38 דקות, 18 סדרות</span></div>
<div style="display:flex;gap:10px;flex:1;min-height:0"><div style="flex:1;display:flex;flex-direction:column;justify-content:center">{exline('חתירה עם משקל גוף','3x8')}{exline('סופרמן','3x12')}{exline('סקווט','3x15')}{exline('מבצע קדמי','3x10')}{exline('גשר ישבן','3x15')}</div>{body_big(False,176)}</div>
<div style="display:flex;gap:4px;border-top:1px solid {BD};padding-top:6px">{lrow('דחיפה',1,4)}{lrow('משיכה',1,4)}{lrow('רגליים',1,3)}{lrow('ליבה',0,2)}</div></div>'''
B['FlowComFeedC']=('22c - Community: workout slide, large body',shell(f'''<div style="display:flex;align-items:center;gap:14px;padding:14px 20px 0;flex:none"><button aria-label="חזרה" style="width:44px;height:44px;border:1px solid {BD};border-radius:12px;background:{CARD};color:{TX};display:flex;align-items:center;justify-content:center;padding:0">{BACK}</button><span style="font-size:18px;font-weight:700">פוסט</span></div><div style="flex:1;min-height:0;display:flex;flex-direction:column;gap:10px;padding:14px 20px 12px">{posthead()}{slideC}{dots(2)}<div style="display:flex;gap:16px;color:{TX}">{HEART}{CMT}{SHR}</div></div>{nav('com')}''','FitLevel Post C'))
order=['FlowHomeToday','FlowWorkoutPreview','FlowWorkoutLive','FlowRest','FlowFeedback','FlowResult','FlowProgress','FlowLibrary','FlowComGuest','FlowComSetup','FlowComFeed','FlowComFeedB','FlowComFeedF','FlowComUser','FlowComShare','FlowProfile','FlowEditProfile','FlowMyPlan','FlowSwap','FlowCoach','FlowRanks','FlowComFeedC']
cb={}
for i,k in enumerate(order):
    x,y=((i*470,6428) if i<5 else ((i-5)*470,7392))
    cb[k+'.dc.html']={"x":x,"y":y,"w":390,"h":844,"title":"Flow "+B[k][0]}
    open(f'{OUT}/{k}.dc.html','w').write(B[k][1])
json.dump({"boards":cb,"order":[k+'.dc.html' for k in order]},open('/home/claude/flow/new_boards2.json','w'),ensure_ascii=False,indent=1)
print(len(order))
