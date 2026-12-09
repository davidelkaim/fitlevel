import os, json
OUT='/home/claude/flow/project'
os.makedirs(OUT,exist_ok=True)
BG='#0C111C';CARD='#111827';BD='#1E283A';IB='#2A3547';TX='#E8EDF5';MU='#94A0B3';LI='#C6F24E';TE='#2EE6A6'
GRAD='linear-gradient(120deg,#C6F24E,#2EE6A6)'
HD="font-family:'Bricolage Grotesque','Heebo',sans-serif"
def svg(d,w=20,extra=''):
    return f'<svg width="{w}" height="{w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" {extra}>{d}</svg>'
BACK=svg('<path d="M9 6l6 6-6 6"/>',22)
CHECK=svg('<path d="M5 12.5l4.5 4.5L19 7.5"/>',16)
EYE=svg('<path d="M2 12s3.6-6.5 10-6.5S22 12 22 12s-3.6 6.5-10 6.5S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',20)
ICON={
 'cal':svg('<circle cx="12" cy="5" r="2.2"/><path d="M12 8v6M7 9.5h10M9.5 21l2.5-7 2.5 7"/>',26),
 'gym':svg('<path d="M3 9.5v5M6 7v10M18 7v10M21 9.5v5M6 12h12"/>',26),
 'cf':svg('<circle cx="12" cy="14.5" r="6"/><path d="M9 8.5a3 3 0 016 0"/><path d="M10 14.5h4"/>',26),
 'mark':'<svg width="96" height="96" viewBox="0 0 96 96" aria-hidden="true"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C6F24E"/><stop offset="1" stop-color="#2EE6A6"/></linearGradient></defs><circle cx="48" cy="48" r="38" fill="none" stroke="url(#g)" stroke-width="8"/><rect x="31" y="52" width="9" height="14" rx="4.5" fill="#C6F24E"/><rect x="43.5" y="42" width="9" height="24" rx="4.5" fill="#9EF27A"/><rect x="56" y="30" width="9" height="36" rx="4.5" fill="#2EE6A6"/></svg>',
}

SHIELD="M60 12L99 27V62C99 87 83 103 60 114C37 103 21 87 21 62V27Z"
RK=[ # (g0,g1,g2,stroke,light,chev,extra)
 ("#F2B77C","#CD7F32","#6E3F14","#FFE0BC",1),("#FFFFFF","#C3CAD4","#5F6B7C","#FFFFFF",2),
 ("#FFF0A0","#F5C542","#8A5A00","#FFF9D6",3),("#D8FFF4","#4FE0B8","#0E6B5A","#FFFFFF",3),
 ("#D9E8FF","#5B8CFF","#2A2F9E","#FFFFFF",3),("#FFD3C4","#FF3B3B","#7A0A14","#FFE9E1",3)]
WING="M22 32C10 26-2 30-4 46C4 42 10 42 14 46C6 48 4 56 8 64C14 58 18 58 22 62Z"
WING2="M22 28C6 16-14 22-18 46C-8 40 2 42 8 48C-6 52-8 64 0 76C8 68 16 68 22 72Z"
def _chev(y,st,lt):
    return f'<path d="M41 {y+1} L60 {y-14} L79 {y+1}" fill="none" stroke="{st}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M41 {y} L60 {y-15} L79 {y}" fill="none" stroke="{lt}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
def _symbol(i):
    g0,g1,g2,lt,n=RK[i]; k=i+1
    out=f'<symbol id="rk{k}" viewBox="-20 -14 160 136">'
    wing=lambda p,f,s:f'<path d="{p}" fill="{f}" stroke="{s}" stroke-width="1.5" stroke-linejoin="round"/>'
    mir=lambda inner:f'<g transform="translate(120 0) scale(-1 1)">{inner}</g>'
    if k==3:
        arc='<path d="M24 100C6 86 4 54 20 34" fill="none" stroke="#F5C542" stroke-width="5" stroke-linecap="round" stroke-dasharray="7 5"/>'
        out+=arc+mir(arc)
    if k==6:
        out+=wing(WING2,f"url(#d6)",g2)+mir(wing(WING2,"url(#d6)",g2))
    if k>=4:
        w=wing(WING,f"url(#g{k})",g2)+f'<path d="M14 46C8 50 6 56 8 64" fill="none" stroke="{g2}" stroke-width="1.2" opacity=".6"/>'
        out+=w+mir(w)
    out+=f'<path d="{SHIELD}" fill="url(#d{k})" stroke="{g2}" stroke-width="2.5" stroke-linejoin="round"/>'
    tf='transform="translate(60 63) scale(.84) translate(-60 -63)"'
    out+=f'<path d="{SHIELD}" fill="url(#g{k})" {tf}/><path d="{SHIELD}" fill="url(#hl)" {tf}/>'
    base={1:[70],2:[63.5,76.5]}.get(n) or [57,70,83]
    for y in base: out+=_chev(y,g2,lt)
    if k==3: out+='<polygon points="60.0,-4.0 62.2,1.9 68.6,2.2 63.6,6.2 65.3,12.3 60.0,8.8 54.7,12.3 56.4,6.2 51.4,2.2 57.8,1.9" fill="#FFF9D6"/>'
    if k==4: out+='<polygon points="60.0,-9.0 63.0,-1.1 71.4,-0.7 64.8,4.6 67.1,12.7 60.0,8.0 52.9,12.7 55.2,4.6 48.6,-0.7 57.0,-1.1" fill="#FFFFFF"/>'
    if k==5: out+='<path d="M42 14L39 -2 51 7 60 -6 69 7 81 -2 78 14Z" fill="url(#g5)" stroke="#2A2F9E" stroke-width="2" stroke-linejoin="round"/><circle cx="60" cy="8" r="2.6" fill="#fff"/>'
    if k==6: out+='<path d="M36 17L30 -6 45 8 52 -10 60 5 68 -10 75 8 90 -6 84 17Z" fill="url(#flm)" stroke="#7A0A14" stroke-width="2" stroke-linejoin="round"/><path d="M46 14L45 4 53 10 60 0 67 10 75 4 74 14Z" fill="#FFE9B0" opacity=".85"/><polygon points="60,40 69,50 60,64 51,50" fill="#FFE9E1" stroke="#7A0A14" stroke-width="1.6" stroke-linejoin="round"/>'
    return out+'</symbol>'
def _grads():
    s=''
    for i,(g0,g1,g2,lt,n) in enumerate(RK):
        k=i+1
        s+=f'<linearGradient id="g{k}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{g0}"/><stop offset=".5" stop-color="{g1}"/><stop offset="1" stop-color="{g2}"/></linearGradient><linearGradient id="d{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{g1}"/><stop offset="1" stop-color="{g2}"/></linearGradient>'
    s+='<linearGradient id="hl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".7"/><stop offset=".45" stop-color="#fff" stop-opacity="0"/></linearGradient><linearGradient id="flm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD34D"/><stop offset=".5" stop-color="#FF5A1F"/><stop offset="1" stop-color="#C4121F"/></linearGradient>'
    return s
EMBDEFS='<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'+_grads()+''.join(_symbol(i) for i in range(6))+'</defs></svg>'
RCOL=['#CD7F32','#C3CAD4','#F5C542','#4FE0B8','#5B8CFF','#FF3B3B']
def emb(r,w=56):
    h=round(w*136/160)
    return f'<svg width="{w}" height="{h}" viewBox="0 0 160 136" aria-hidden="true" style="flex:none;filter:drop-shadow(0 0 8px {RCOL[r-1]}88)"><use href="#rk{r}" width="160" height="136"/></svg>'
def rank_of(l): return 6 if l>=10 else 5 if l==9 else (l+1)//2

def shell(inner,title):
    return f'''<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&amp;family=Figtree:wght@400;500;600;700&amp;family=Heebo:wght@400;500;700;800&amp;display=swap">
<style>
body{{margin:0}}
</style>
</helmet>
{EMBDEFS}
<div dir="rtl" style="width:390px;height:844px;box-sizing:border-box;display:flex;flex-direction:column;background:{BG};color:{TX};font-family:'Heebo','Figtree',system-ui,sans-serif;overflow:hidden;position:relative">
<div style="height:4px;background:{GRAD};flex:none"></div>
{inner}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":390,"height":844}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
def primary(t,off=False):
    if off: return f'<button style="height:54px;border:0;border-radius:14px;background:{BD};color:#7C889B;font-family:inherit;font-size:17px;font-weight:700;flex:none;width:100%">{t}</button>'
    return f'<button style="height:54px;border:0;border-radius:14px;background:{GRAD};color:#06210F;font-family:inherit;font-size:17px;font-weight:700;flex:none;width:100%">{t}</button>'
def secondary(t,soon=False):
    pill=f'<span style="font-size:11px;font-weight:600;background:{BD};color:#C2CBD9;border-radius:999px;padding:2px 8px;margin-inline-start:8px">בקרוב</span>' if soon else ''
    return f'<button style="height:54px;border:1px solid {IB};border-radius:14px;background:transparent;color:{TX};font-family:inherit;font-size:16px;font-weight:600;flex:none;width:100%;display:flex;align-items:center;justify-content:center">{t}{pill}</button>'
def field(label,val='',ph='',focus=False,ltr=False,icon=''):
    bd=f'1.5px solid {LI}' if focus else f'1px solid {IB}'
    d='direction:ltr;text-align:left;' if ltr else ''
    txt=f'<span style="{d}color:{TX if val else MU};font-size:16px;flex:1">{val or ph}</span>'
    return f'<div style="display:flex;flex-direction:column;gap:6px;flex:none"><label style="font-size:13px;color:{MU}">{label}</label><div style="height:54px;border:{bd};border-radius:14px;background:{CARD};display:flex;align-items:center;padding:0 16px;gap:10px">{txt}<span style="color:{MU};display:flex">{icon}</span></div></div>'
def top(step=None,total=6,back=True):
    segs=''
    if step:
        for i in range(total):
            c=GRAD if i<step else BD
            segs+=f'<span style="flex:1;height:4px;border-radius:2px;background:{c}"></span>'
    b=f'<button aria-label="חזרה" style="width:44px;height:44px;border:1px solid {BD};border-radius:12px;background:{CARD};color:{TX};display:flex;align-items:center;justify-content:center;flex:none;padding:0">{BACK}</button>' if back else '<span style="width:44px;flex:none"></span>'
    return f'<div style="display:flex;align-items:center;gap:14px;padding:14px 20px 0;flex:none">{b}<div style="flex:1;display:flex;gap:6px">{segs}</div><span style="font-size:13px;color:{MU};width:44px;text-align:center;flex:none">{(str(step)+"/"+str(total)) if step else ""}</span></div>'
def head(h,sub=''):
    s=f'<p style="margin:0;font-size:16px;line-height:1.5;color:{MU}">{sub}</p>' if sub else ''
    return f'<div style="display:flex;flex-direction:column;gap:8px;flex:none"><h1 style="margin:0;{HD};font-weight:800;font-size:30px;line-height:1.15;letter-spacing:-.01em">{h}</h1>{s}</div>'
def body(inner,gap=18,pad='22px 20px 20px'):
    return f'<div style="flex:1;min-height:0;display:flex;flex-direction:column;gap:{gap}px;padding:{pad}">{inner}</div>'
def option(title,desc='',sel=False,icon=''):
    bd=f'1.5px solid {LI}' if sel else f'1px solid {BD}'
    bgc='rgba(198,242,78,.08)' if sel else CARD
    ic=f'<span style="width:48px;height:48px;border-radius:12px;background:{BD};color:{LI if sel else TX};display:flex;align-items:center;justify-content:center;flex:none">{icon}</span>' if icon else ''
    d=f'<span style="font-size:14px;color:{MU};line-height:1.4">{desc}</span>' if desc else ''
    ck=f'<span style="width:26px;height:26px;border-radius:50%;background:{LI};color:#06210F;display:flex;align-items:center;justify-content:center;flex:none">{CHECK}</span>' if sel else f'<span style="width:26px;height:26px;border-radius:50%;border:1.5px solid {IB};flex:none"></span>'
    return f'<div style="display:flex;align-items:center;gap:14px;border:{bd};background:{bgc};border-radius:16px;padding:14px 16px;flex:none">{ic}<div style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="font-size:17px;font-weight:700">{title}</span>{d}</div>{ck}</div>'
def checkrow(t,on=False):
    box=f'<span style="width:24px;height:24px;border-radius:7px;background:{LI};color:#06210F;display:flex;align-items:center;justify-content:center;flex:none">{CHECK}</span>' if on else f'<span style="width:24px;height:24px;border-radius:7px;border:1.5px solid {IB};flex:none"></span>'
    return f'<div style="display:flex;align-items:flex-start;gap:12px;flex:none">{box}<span style="font-size:14px;line-height:1.5;color:#C2CBD9">{t}</span></div>'
def divider(t='או'):
    return f'<div style="display:flex;align-items:center;gap:12px;flex:none"><span style="flex:1;height:1px;background:{BD}"></span><span style="font-size:13px;color:{MU}">{t}</span><span style="flex:1;height:1px;background:{BD}"></span></div>'
def link(t,c=LI):
    return f'<span style="color:{c};font-weight:700">{t}</span>'
boards={}
# 1 welcome
boards['FlowWelcome']=('1 - Welcome',shell(f'''<div style="flex:1;min-height:0;display:flex;flex-direction:column;padding:0 24px 20px">
<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;text-align:center">
{ICON['mark']}
<div style="display:flex;flex-direction:column;gap:12px;align-items:center"><span style="{HD};font-weight:800;font-size:40px;letter-spacing:-.02em;line-height:1" dir="ltr">FitLevel</span>
<h1 style="margin:0;font-size:24px;line-height:1.3;font-weight:700;max-width:300px">אימונים שמתאימים לך, ומתקדמים איתך</h1>
<p style="margin:0;font-size:16px;line-height:1.5;color:{MU};max-width:300px">תוכנית אישית, רמות שעולות לבד, ודרגות שמראות כמה התקדמת.</p></div></div>
<div style="display:flex;flex-direction:column;gap:12px;flex:none">{primary('הרשמה')}{secondary('התחברות')}<button style="height:44px;border:0;background:transparent;color:{MU};font-family:inherit;font-size:15px;font-weight:600">להמשיך בלי חשבון</button></div>
<p style="margin:8px 0 0;font-size:12px;line-height:1.5;color:{MU};text-align:center;flex:none">בלי חשבון אפשר להתאמן ולראות התקדמות. הקהילה זמינה למשתמשים רשומים בלבד.</p>
</div>''','FitLevel Welcome'))
# 2 signup
boards['FlowSignup']=('2 - Sign up',shell(top()+body(f'''{head('יצירת חשבון','חשבון אחד לכל האפליקציה. ההתקדמות נשמרת, והקהילה נפתחת.')}
{field('אימייל','david@email.com','',True,True)}
{field('סיסמה','','לפחות 8 תווים',False,False,EYE)}
{checkrow('קראתי ואני מסכים ל'+link('תנאי השימוש')+' ול'+link('מדיניות הפרטיות'),True)}
{primary('יצירת חשבון')}
{divider()}
<div style="display:flex;gap:10px;flex:none"><div style="flex:1">{secondary('Google',True)}</div><div style="flex:1">{secondary('Apple',True)}</div></div>
<div style="flex:1"></div>
<p style="margin:0;text-align:center;font-size:15px;color:{MU};flex:none">כבר יש לך חשבון? {link('התחברות')}</p>''',16),'FitLevel Sign up'))
# 3 login
boards['FlowLogin']=('3 - Sign in',shell(top()+body(f'''{head('ברוכים השבים','התחברו כדי להמשיך מאיפה שעצרתם.')}
{field('אימייל','david@email.com','',False,True)}
{field('סיסמה','••••••••','',True,False,EYE)}
<div style="flex:none"><span style="font-size:14px;color:{LI};font-weight:600">שכחתי סיסמה</span></div>
{primary('התחברות')}
{divider()}
<div style="display:flex;gap:10px;flex:none"><div style="flex:1">{secondary('Google',True)}</div><div style="flex:1">{secondary('Apple',True)}</div></div>
<div style="flex:1"></div>
<p style="margin:0;text-align:center;font-size:15px;color:{MU};flex:none">אין לך חשבון? {link('הרשמה')}</p>''',16),'FitLevel Sign in'))
# setup steps
def step(n,h,sub,content,btn='המשך',off=False):
    return shell(top(n,8)+body(head(h,sub)+content+'<div style="flex:1"></div>'+primary(btn,off),18),'FitLevel Setup '+str(n))
boards['FlowName']=('4 - Setup: name',step(1,'איך קוראים לך?','כך נפנה אליך באפליקציה.',field('שם','דוד','',True)+f'<p style="margin:0;font-size:13px;color:{MU}">זה גם השם שיוצג בקהילה. אפשר לשנות אותו אחר כך.</p>'))
boards['FlowAge']=('5 - Setup: birth year',step(2,'באיזו שנה נולדת?','נתאים את הרמות והאימונים לגיל שלך.',field('שנת לידה','1996','',True,True)+f'<p style="margin:0;font-size:13px;color:{MU}">הקהילה פתוחה מגיל 13.</p>'))
boards['FlowAgeMinor']=('5b - Setup: under 16',step(2,'באיזו שנה נולדת?','נתאים את הרמות והאימונים לגיל שלך.',field('שנת לידה','2012','',True,True)+f'''<div style="border:1px solid {BD};background:{CARD};border-radius:16px;padding:16px;display:flex;flex-direction:column;gap:12px;flex:none"><span style="font-size:16px;font-weight:700">מתחת לגיל 16 צריך אישור הורה</span><span style="font-size:14px;line-height:1.5;color:{MU}">אנחנו שומרים על הפרטיות שלך. ההורה צריך לדעת שאתה משתמש באפליקציה.</span>{checkrow('ההורה שלי יודע ומסכים שאשתמש באפליקציה',False)}</div>''',off=True))
boards['FlowGender']=('4 - Setup: gender',step(3,'מה המין שלך?','נתאים את הדוגמאות והתמונות באפליקציה.',option('גבר','',True)+option('אישה','',False)))
boards['FlowTrack']=('6 - Setup: track',step(5,'איזה אימון מתאים לך?','אפשר לעבור בין המסלולים בכל רגע.',option('קליסטניקס','אימון עם משקל הגוף, בלי ציוד',True,ICON['cal'])+option('חדר כושר','משקולות ומכונות',False,ICON['gym'])+option('קרוספיט','אימונים מעורבים ועצימים',False,ICON['cf'])))
def opt2(t,d,sel=False): return option(t,d,sel)
goals=[('בניית כוח','לעלות רמה בתרגילים הקשים',False),('בניית שריר','נפח ומסה לכל הגוף',False),('ירידה במשקל','אימונים אינטנסיביים ושריפת קלוריות',False),('כושר כללי','תוכנית מאוזנת לכל הגוף',True),('סיבולת','יותר חזרות ופחות מנוחה',False),('גמישות וניידות','תנועה חופשית ופחות כאבים',False)]
boards['FlowGoal']=('7 - Setup: goal',shell(top(6,8)+body(head('מה המטרה שלך?','בחרו את העיקרית. אפשר לשנות אותה אחר כך.')+''.join(option(*g) for g in goals)+'<div style="flex:1"></div>'+primary('המשך'),10),'FitLevel Setup 5'))
days=''.join(f'<span style="flex:1;height:58px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:20px;font-weight:800;{HD};'+(f'background:{GRAD};color:#06210F' if d==4 else f'border:1px solid {BD};background:{CARD};color:{TX}')+f'">{d}</span>' for d in [2,3,4,5,6])
boards['FlowDays']=('8 - Setup: days',step(7,'כמה ימים בשבוע?','בחרו כמה ימים אתם רוצים להתאמן.',f'<div style="display:flex;gap:8px;flex:none">{days}</div><p style="margin:0;font-size:13px;color:{MU}">4 ימים הם איזון טוב בין התקדמות להתאוששות. אפשר לשנות בכל שלב.</p>','המשך'))
heard=[('אינסטגרם או טיקטוק',False),('חבר או משפחה',True),('יוטיוב',False),('חיפוש בגוגל',False),('חנות האפליקציות',False),('אחר',False)]
def hrow(t,sel):
    bd=f'1.5px solid {LI}' if sel else f'1px solid {BD}'; bgc='rgba(198,242,78,.08)' if sel else CARD
    ck=f'<span style="width:26px;height:26px;border-radius:50%;background:{LI};color:#06210F;display:flex;align-items:center;justify-content:center;flex:none">{CHECK}</span>' if sel else f'<span style="width:26px;height:26px;border-radius:50%;border:1.5px solid {IB};flex:none"></span>'
    return f'<div style="display:flex;align-items:center;gap:14px;border:{bd};background:{bgc};border-radius:16px;padding:0 16px;height:58px;flex:none"><span style="flex:1;font-size:17px;font-weight:600">{t}</span>{ck}</div>'
boards['FlowHeard']=('5 - Setup: how did you hear',shell(top(4,8)+body(head('איך שמעת עלינו?','זה עוזר לנו להבין איך להגיע לעוד אנשים.')+''.join(hrow(*h) for h in heard)+'<div style="flex:1"></div>'+primary('המשך')+f'<button style="height:36px;border:0;background:transparent;color:{MU};font-family:inherit;font-size:14px;font-weight:600;flex:none">דלג</button>',10),'FitLevel Setup 7'))
def erow(t,lv,sel):
    bd=f'1.5px solid {LI}' if sel else f'1px solid {BD}'; bgc='rgba(198,242,78,.08)' if sel else CARD
    ck=f'<span style="width:24px;height:24px;border-radius:7px;background:{LI};color:#06210F;display:flex;align-items:center;justify-content:center;flex:none">{CHECK}</span>' if sel else f'<span style="width:24px;height:24px;border-radius:7px;border:1.5px solid {IB};flex:none"></span>'
    return f'<div style="display:flex;align-items:center;gap:12px;border:{bd};background:{bgc};border-radius:14px;padding:0 14px;height:56px;flex:none">{ck}<span style="flex:1;font-size:16px;font-weight:600">{t}</span><span style="font-size:13px;color:{MU}">{lv}</span></div>'
boards['FlowPick']=('9 - Setup: exercise choice',shell(top(8,8)+body(head('איך תרצו לבחור תרגילים?','אפשר לשנות את זה בכל שלב.')+option('האפליקציה תבחר בשבילי','לפי המסלול, המטרה והרמה שלך. מומלץ למי שמתחיל.',True)+option('אני רוצה לבחור בעצמי','בחרו את התרגילים לכל קבוצת שרירים.',False)+'<div style="flex:1"></div>'+primary('יצירת התוכנית'),14),'FitLevel Setup 8'))
tabs=''.join(f'<span style="padding:7px 14px;border-radius:999px;font-size:14px;font-weight:600;'+(f'background:{GRAD};color:#06210F' if i==0 else f'border:1px solid {BD};background:{CARD};color:#C2CBD9')+f'">{t}</span>' for i,t in enumerate(['דחיפה','משיכה','רגליים','ליבה']))
boards['FlowPickManual']=('9b - Setup: choose exercises',shell(top(8,8)+body(head('בחרו תרגילים','לפחות 2 מכל קבוצה. אפשר גם לחפש תרגיל.')+field('','','חיפוש תרגיל',False,False,svg('<circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4-4"/>',20))+f'<div style="display:flex;gap:8px;flex:none">{tabs}</div>'+erow('שכיבות סמיכה','רמות 1-8',True)+erow('מקבילים','רמות 2-8',True)+erow('שכיבות סמיכה על ברכיים','רמות 1-3',False)+erow('שכיבות יהלום','רמות 3-8',False)+'<div style="flex:1"></div>'+f'<span style="text-align:center;font-size:13px;color:{MU};flex:none">נבחרו 2 מתוך 4 בדחיפה</span>'+primary('יצירת התוכנית'),10,'18px 20px 16px'),'FitLevel Setup 8b'))
def grp(t): return f'<span style="font-size:13px;color:{MU};flex:none;margin-top:4px">{t}</span>'
boards['FlowPickSearch']=('9c - Setup: exercise search',shell(top(8,8)+body(head('בחרו תרגילים')+field('','מת','',True,False,svg('<circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4-4"/>',20))+grp('משיכה')+erow('מתח','רמות 1-8',True)+erow('מתח לסנטר','רמות 2-8',False)+erow('מתח רחב','רמות 3-8',False)+grp('דחיפה')+erow('מתח על מקבילים','רמות 4-8',False)+'<div style="flex:1"></div>'+f'<span style="text-align:center;font-size:13px;color:{MU};flex:none">נבחרו 3 תרגילים</span>'+primary('יצירת התוכנית'),10,'18px 20px 16px'),'FitLevel Setup 8c'))
def brow(t,st):
    if st=='d': ic=f'<span style="width:26px;height:26px;border-radius:50%;background:{LI};color:#06210F;display:flex;align-items:center;justify-content:center;flex:none">{CHECK}</span>'; c=TX
    elif st=='c': ic=f'<span style="width:26px;height:26px;border-radius:50%;border:2.5px solid {BD};border-top-color:{LI};flex:none"></span>'; c=TX
    else: ic=f'<span style="width:26px;height:26px;border-radius:50%;border:1.5px solid {IB};flex:none"></span>'; c=MU
    return f'<div style="display:flex;align-items:center;gap:14px;font-size:17px;font-weight:600;color:{c}">{ic}{t}</div>'
boards['FlowBuilding']=('10 - Building your plan',shell(f'''<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:28px;padding:0 32px"><span style="width:84px;height:84px;border-radius:50%;border:6px solid {BD};border-top-color:{LI};border-right-color:{TE}"></span><h1 style="margin:0;{HD};font-weight:800;font-size:28px;text-align:center;line-height:1.2">בונים את התוכנית שלך</h1><div style="display:flex;flex-direction:column;gap:16px;align-self:stretch">{brow('מתאימים את הרמה שלך','d')}{brow('בוחרים תרגילים למסלול','d')}{brow('מסדרים את ארבעת ימי האימון','c')}{brow('מכינים את השבוע הראשון','o')}</div></div>''','FitLevel Building'))
# plan ready
def row(day,name,lv):
    return f'<div style="display:flex;align-items:center;gap:12px;padding:10px 0;border-top:1px solid {BD}"><span style="width:44px;font-size:14px;color:{MU}">{day}</span><span style="flex:1;font-size:16px;font-weight:600">{name}</span><span style="font-size:13px;color:{MU}">רמה {lv}</span></div>'
boards['FlowPlan']=('11 - Plan ready',shell(f'''<div style="flex:1;min-height:0;display:flex;flex-direction:column;gap:16px;padding:28px 20px 20px">
<div style="display:flex;flex-direction:column;gap:8px;flex:none"><span style="width:40px;height:40px;border-radius:50%;background:{GRAD};color:#06210F;display:flex;align-items:center;justify-content:center">{svg('<path d="M5 12.5l4.5 4.5L19 7.5"/>',22)}</span><h1 style="margin:0;{HD};font-weight:800;font-size:30px;line-height:1.15">התוכנית שלך מוכנה, דוד</h1><p style="margin:0;font-size:16px;line-height:1.5;color:{MU}">קליסטניקס, כושר כללי, 4 ימים בשבוע.</p></div>
<div style="border:1px solid {BD};background:{CARD};border-radius:18px;padding:6px 16px 8px;flex:none"><span style="display:block;font-size:13px;color:{MU};padding:10px 0 8px">השבוע הראשון</span>{row('יום א׳','דחיפה ובטן',3)}{row('יום ג׳','משיכה ורגליים',3)}{row('יום ה׳','גוף מלא',3)}{row('יום ו׳','ליבה וגמישות',2)}</div>
<div style="border:1px solid {BD};background:{CARD};border-radius:16px;padding:14px 16px;display:flex;gap:12px;align-items:flex-start;flex:none"><span style="color:{LI};display:flex;flex:none;margin-top:2px">{svg('<path d="M4 17l5-5 4 4 7-8"/><path d="M15 8h5v5"/>',22)}</span><span style="font-size:14px;line-height:1.5;color:#C2CBD9">הרמות והדרגות עולות לפי הביצועים שלך באימונים.</span></div>
<div style="flex:1"></div>
{primary('בואו נתחיל')}
<button style="height:44px;border:0;background:transparent;color:{MU};font-family:inherit;font-size:14px;font-weight:600;flex:none">רוצים לשמור את ההתקדמות? <span style="color:{LI}">יצירת חשבון</span></button>
</div>''','FitLevel Plan ready'))
order=['FlowWelcome','FlowSignup','FlowLogin','FlowName','FlowAge','FlowAgeMinor','FlowGender','FlowHeard','FlowTrack','FlowGoal','FlowDays','FlowPick','FlowPickManual','FlowPickSearch','FlowBuilding','FlowPlan']
pos={}
for i,k in enumerate(order):
    pos[k]=(i*470,4300) if i<6 else ((i-6)*470,5264)
canvas_boards={k+'.dc.html':{"x":pos[k][0],"y":pos[k][1],"w":390,"h":844,"title":"Flow "+boards[k][0]} for k in order}
for k in order: open(f'{OUT}/{k}.dc.html','w').write(boards[k][1])
json.dump({"boards":canvas_boards,"order":[k+'.dc.html' for k in order]},open('/home/claude/flow/new_boards.json','w'),ensure_ascii=False,indent=1)
print(len(order),'boards')
