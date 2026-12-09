/* ===== FitLevel onboarding v2 (welcome, auth, 8 steps, build, plan) ===== */
var OB={step:"welcome",msg:"",busy:false,terms:false,minor:false,mode:"auto",q:"",cat:"push",email:"",heard:"",by:"",goal:"g"};
var OBG=[["s","בניית כוח","לעלות רמה בתרגילים הקשים"],["m","בניית שריר","נפח ומסה לכל הגוף"],["l","ירידה במשקל","אימונים אינטנסיביים ושריפת קלוריות"],["g","כושר כללי","תוכנית מאוזנת לכל הגוף"],["e","סיבולת","יותר חזרות ופחות מנוחה"],["f","גמישות וניידות","תנועה חופשית ופחות כאבים"]];
var OBH=[["ig","אינסטגרם או טיקטוק"],["fr","חבר או משפחה"],["yt","יוטיוב"],["gg","חיפוש בגוגל"],["st","חנות האפליקציות"],["ot","אחר"]];
var OBSTEPS=["name","age","gender","heard","track","goal","days","pick"];
GOALS.m=["בניית שריר",0];GOALS.l=["ירידה במשקל",2];GOALS.f=["גמישות וניידות",0];
function obCss(){if($("obcss"))return;var s=document.createElement("style");s.id="obcss";s.textContent=
".ob{min-height:calc(100vh - 40px);display:flex;flex-direction:column;gap:14px}.ob h1{margin:6px 0 0}.ob .sp{flex:1}"+
".obt{display:flex;align-items:center;gap:12px;margin-bottom:4px}.obt button{background:none;border:0;color:var(--mut);font-size:22px;padding:6px;cursor:pointer}"+
".obp{flex:1;height:6px;border-radius:6px;background:var(--bd);overflow:hidden}.obp i{display:block;height:100%;background:var(--g);border-radius:6px;transition:width .3s}"+
".obo{display:flex;align-items:center;gap:12px;border:1.5px solid var(--bd);background:var(--card);border-radius:16px;padding:14px 16px;cursor:pointer;text-align:start;width:100%}"+
".obo.on{border-color:var(--ac);background:var(--ac2)}.obo b{display:block;font-size:17px}.obo span.d{display:block;color:var(--mut);font-size:13px;margin-top:2px}.obo .ck{width:24px;height:24px;border-radius:50%;border:1.5px solid var(--bd);flex:none;margin-inline-start:auto;display:flex;align-items:center;justify-content:center;font-size:14px}"+
".obo.on .ck{background:var(--ac);border-color:var(--ac);color:var(--acx)}.oberr{color:#ff6b6b;font-size:14px;min-height:18px}.obl{background:none;border:0;color:var(--ac);font-weight:700;cursor:pointer;padding:0}"+
".obgh{background:none;border:0;color:var(--mut);font-weight:600;padding:12px;cursor:pointer;width:100%}.obchk{display:flex;gap:10px;align-items:flex-start;font-size:14px;color:var(--mut);margin-top:6px}.obchk input{margin-top:3px;accent-color:var(--ac)}"+
".obd{display:flex;gap:8px}.obd div{flex:1;height:58px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:20px;font-weight:800;border:1px solid var(--bd);background:var(--card);cursor:pointer}.obd div.on{background:var(--g);color:var(--acx);border-color:transparent}"+
".obb{display:flex;align-items:center;gap:14px;font-size:17px;font-weight:600}.obb i{width:26px;height:26px;border-radius:50%;border:1.5px solid var(--bd);flex:none;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:14px}.obb.d i{background:var(--ac);border-color:var(--ac);color:var(--acx)}.obb.c i{border:2.5px solid var(--bd);border-top-color:var(--ac);animation:obs 1s linear infinite}.obb.o{color:var(--mut)}@keyframes obs{to{transform:rotate(360deg)}}"+
".obr{display:flex;align-items:center;gap:12px;padding:10px 0;border-top:1px solid var(--bd)}.obr span:first-child{width:52px;color:var(--mut);font-size:14px}.obr b{flex:1;font-weight:600}";
document.head.appendChild(s)}
function obGo(s){OB.step=s;OB.msg="";render()}
function obKeep(){var e;if(e=$("obnm"))D.name=e.value.trim();if(e=$("obby"))OB.by=e.value.trim();if(e=$("obem"))OB.email=e.value.trim()}
function obIdx(){return OBSTEPS.indexOf(OB.step)}
function obBack(){obKeep();var i=obIdx();if(i>0)obGo(OBSTEPS[i-1]);else obGo(OB.from||"welcome")}
function obTop(){var i=obIdx(),back=OB.step==="signup"||OB.step==="login"||i>=0;return '<div class="obt"><button onclick="obBack()" aria-label="חזרה">→</button>'+(i>=0?'<div class="obp"><i style="width:'+((i+1)/8*100)+'%"></i></div><span class="mut">'+(i+1)+'/8</span>':'')+'</div>'}
function obOpt(t,d,on,fn){return '<button class="obo'+(on?' on':'')+'" onclick="'+fn+'"><span><b>'+t+'</b>'+(d?'<span class="d">'+d+'</span>':'')+'</span><span class="ck">'+(on?'✓':'')+'</span></button>'}
function obNext(label,fn,off){return '<button class="btn" '+(off?'disabled style="opacity:.4"':'')+' onclick="'+fn+'">'+label+'</button>'}
function obHead(h,s){return '<h1>'+h+'</h1>'+(s?'<p class="mut" style="margin:0 0 6px">'+s+'</p>':'')}
function setup(){obCss();var f=OB.step;return '<div class="ob">'+(OB_VIEWS[f]||OB_VIEWS.welcome)()+'</div>'}
var OB_VIEWS={
welcome:function(){return '<div class="sp"></div><div style="text-align:center"><div style="font-size:64px">💪</div><h1 style="font-size:40px;margin:8px 0" dir="ltr">FitLevel</h1><h2 style="margin:6px 0 8px">אימונים שמתאימים לך, ומתקדמים איתך</h2><p class="mut">תוכנית אישית, רמות שעולות לבד, ודרגות שמראות כמה התקדמת.</p></div><div class="sp"></div>'+
 '<button class="btn" onclick="OB.from=\'welcome\';obGo(\'signup\')">הרשמה</button><button class="btn sec" style="margin-top:0" onclick="OB.from=\'welcome\';obGo(\'login\')">התחברות</button><button class="obgh" onclick="OB.guest=true;obGo(\'name\')">להמשיך בלי חשבון</button>'+
 '<p class="mut" style="font-size:12px;text-align:center;margin:0">בלי חשבון אפשר להתאמן ולראות התקדמות. הקהילה זמינה למשתמשים רשומים בלבד.</p>'+langPills(1)},
signup:function(){return obTop()+obHead('יצירת חשבון','חשבון אחד לכל האפליקציה. ההתקדמות נשמרת, והקהילה נפתחת.')+
 '<label>אימייל</label><input type="text" id="obem" dir="ltr" inputmode="email" autocomplete="email" value="'+esc(OB.email)+'">'+
 '<label>סיסמה</label><input type="password" id="obpw" autocomplete="new-password" placeholder="לפחות 8 תווים">'+
 '<label class="obchk"><input type="checkbox" id="obtm"'+(OB.terms?' checked':'')+'><span>קראתי ואני מסכים לתנאי השימוש ולמדיניות הפרטיות</span></label>'+
 '<div class="oberr" id="oberr">'+esc(OB.msg)+'</div>'+obNext('יצירת חשבון','obAuth(1)')+
 '<p class="mut" style="text-align:center;margin:6px 0">כבר יש לך חשבון? <button class="obl" onclick="obKeep();obGo(\'login\')">התחברות</button></p>'},
login:function(){return obTop()+obHead('ברוכים השבים','התחברו כדי להמשיך מאיפה שעצרתם.')+
 '<label>אימייל</label><input type="text" id="obem" dir="ltr" inputmode="email" autocomplete="email" value="'+esc(OB.email)+'">'+
 '<label>סיסמה</label><input type="password" id="obpw" autocomplete="current-password">'+
 '<div class="oberr" id="oberr">'+esc(OB.msg)+'</div>'+obNext('התחברות','obAuth(0)')+
 '<p class="mut" style="text-align:center;margin:6px 0">אין לך חשבון? <button class="obl" onclick="obKeep();obGo(\'signup\')">הרשמה</button></p>'},
name:function(){return obTop()+obHead('איך קוראים לך?','כך נפנה אליך באפליקציה.')+'<input type="text" id="obnm" value="'+esc(D.name)+'" placeholder="שם" maxlength="30"><p class="mut" style="font-size:13px">זה גם השם שיוצג בקהילה. אפשר לשנות אותו אחר כך.</p><div class="oberr">'+esc(OB.msg)+'</div><div class="sp"></div>'+obNext('המשך','obName()')},
age:function(){var y=+OB.by,A=y>1900?new Date().getFullYear()-y:null;return obTop()+obHead('באיזו שנה נולדת?','נתאים את הרמות והאימונים לגיל שלך.')+'<input type="number" id="obby" dir="ltr" inputmode="numeric" placeholder="1996" value="'+esc(OB.by)+'" oninput="obAgeLive()"><p class="mut" style="font-size:13px">הקהילה פתוחה מגיל 13. האפליקציה מגיל 12.</p>'+
 '<div class="card" id="obmin" style="display:'+(A&&A<16?'block':'none')+'"><b>מתחת לגיל 16 צריך אישור הורה</b><p class="mut" style="margin:4px 0">אנחנו שומרים על הפרטיות שלך. ההורה צריך לדעת שאתה משתמש באפליקציה.</p><label class="obchk"><input type="checkbox" id="obmn"'+(OB.minor?' checked':'')+'><span>ההורה שלי יודע ומסכים שאשתמש באפליקציה</span></label></div><div class="oberr" id="oberr">'+esc(OB.msg)+'</div><div class="sp"></div>'+obNext('המשך','obAge()')},
gender:function(){return obTop()+obHead('מה המין שלך?','נתאים את הדוגמאות והתמונות באפליקציה.')+obOpt('גבר','',D.g==="m","D.g=\'m\';render()")+obOpt('אישה','',D.g==="f","D.g=\'f\';render()")+'<div class="sp"></div>'+obNext('המשך',"obGo('heard')")},
heard:function(){return obTop()+obHead('איך שמעת עלינו?','זה עוזר לנו להבין איך להגיע לעוד אנשים.')+OBH.map(function(h){return obOpt(h[1],'',OB.heard===h[0],"OB.heard='"+h[0]+"';render()")}).join('')+'<div class="sp"></div>'+obNext('המשך',"obGo('track')")+'<button class="obgh" onclick="OB.heard=\'\';obGo(\'track\')">דלג</button>'},
track:function(){var d={cal:"אימון עם משקל הגוף, בלי ציוד",gym:"משקולות ומכונות",cf:"אימונים מעורבים ועצימים"};return obTop()+obHead('איזה אימון מתאים לך?','אפשר לעבור בין המסלולים בכל רגע.')+Object.keys(T).map(function(k){return obOpt(T[k].e+" "+T[k].n,d[k],D.tr===k,"D.tr='"+k+"';render()")}).join('')+'<div class="sp"></div>'+obNext('המשך',"obGo('goal')")},
goal:function(){return obTop()+obHead('מה המטרה שלך?','בחרו את העיקרית. אפשר לשנות אותה אחר כך.')+OBG.map(function(g){return obOpt(g[1],g[2],D.goal===g[0],"D.goal='"+g[0]+"';render()")}).join('')+'<div class="sp"></div>'+obNext('המשך',"obGo('days')")},
days:function(){return obTop()+obHead('כמה ימים בשבוע?','בחרו כמה ימים אתם רוצים להתאמן.')+'<div class="obd">'+[2,3,4,5,6].map(function(n){return '<div class="'+(D.days===n?'on':'')+'" onclick="D.days='+n+';render()">'+n+'</div>'}).join('')+'</div><p class="mut" style="font-size:13px">4 ימים הם איזון טוב בין התקדמות להתאוששות. אפשר לשנות בכל שלב.</p><div class="sp"></div>'+obNext('המשך',"obGo('pick')")},
pick:function(){var a=OB.mode==="auto";return obTop()+obHead('איך תרצו לבחור תרגילים?','אפשר לשנות את זה בכל שלב.')+obOpt('האפליקציה תבחר בשבילי','לפי המסלול, המטרה והרמה שלך. מומלץ למי שמתחיל.',a,"OB.mode='auto';render()")+obOpt('אני רוצה לבחור בעצמי','בחרו תרגילים נוספים לכל קבוצת שרירים, או חפשו תרגיל.',!a,"OB.mode='man';render()")+
 (a?'':obPickList())+'<div class="sp"></div>'+obNext('יצירת התוכנית','obBuild()')},
build:function(){var st=OB.bs||0,r=[["מתאימים את הרמה שלך"],["בוחרים תרגילים למסלול"],["מסדרים את "+D.days+" ימי האימון"],["מכינים את השבוע הראשון"]];return '<div class="sp"></div><div style="text-align:center"><div class="obb c" style="justify-content:center"><i style="width:64px;height:64px;border-width:6px"></i></div><h1 style="margin:18px 0">בונים את התוכנית שלך</h1></div><div style="display:flex;flex-direction:column;gap:16px;padding:0 10px">'+r.map(function(x,i){return '<div class="obb '+(i<st?'d':i===st?'c':'o')+'"><i>'+(i<st?'✓':'')+'</i>'+x[0]+'</div>'}).join('')+'</div><div class="sp"></div>'},
plan:function(){var t=T[S.tr],g=(OBG.filter(function(x){return x[0]===S.goal})[0]||[0,"כושר כללי"])[1],d0=S.done,rows="",L=["א׳","ב׳","ג׳","ד׳","ה׳","ו׳"];
 var dn=["יום א׳","יום ב׳","יום ג׳","יום ד׳","יום ה׳","יום ו׳"],pos={2:[0,3],3:[0,2,4],4:[0,1,3,4],5:[0,1,2,3,4],6:[0,1,2,3,4,5]}[S.days];
 for(var i=0;i<S.days;i++){S.done=i;var p=plan();rows+='<div class="obr"><span>'+dn[pos[i]]+'</span><b>'+p.lab+'</b><span class="mut">'+p.ex.length+' תרגילים</span></div>'}S.done=d0;
 return '<div class="sp" style="flex:.3"></div><div style="font-size:44px">✅</div><h1>התוכנית שלך מוכנה, '+esc(S.name||"")+'</h1><p class="mut" style="margin:0">'+t.n+', '+g+', '+S.days+' ימים בשבוע.</p><div class="card" style="margin:6px 0"><span class="mut">השבוע הראשון</span>'+rows+'</div><div class="card" style="display:flex;gap:10px;margin:0">📈<span class="mut">הרמות והדרגות עולות לפי הביצועים שלך באימונים.</span></div><div class="sp"></div>'+obNext('בואו נתחיל',"obFinish()")+(OB.guest?'<button class="obgh" onclick="OB.from=\'plan\';obGo(\'signup\')">רוצים לשמור את ההתקדמות? <span style="color:var(--ac)">יצירת חשבון</span></button>':'')}
};
function obPickList(){var q=(OB.q||"").trim(),cats=CATS.map(function(c){return '<div class="opt'+(OB.cat===c[0]?' on':'')+'" style="min-width:64px;padding:8px" onclick="obCat(\''+c[0]+'\')">'+c[1]+'</div>'}).join('');
 var pk=D.picks||[],ls=LIB.map(function(e,i){return[e,i]}).filter(function(x){return q?x[0][0].indexOf(q)>=0:x[0][1]===OB.cat});
 return '<input type="text" id="obq" placeholder="חיפוש תרגיל" value="'+esc(q)+'" oninput="obQ(this.value)"><div class="opts" style="gap:6px">'+cats+'</div><div id="oblist">'+obRows(ls,pk)+'</div><p class="mut" style="text-align:center;margin:4px 0">נבחרו '+pk.length+' תרגילים</p>'}
function obRows(ls,pk){if(!ls.length)return '<p class="mut">לא נמצא תרגיל כזה.</p>';return ls.map(function(x){var e=x[0],on=pk.indexOf(e[0])>=0;return '<button class="obo'+(on?' on':'')+'" style="margin-bottom:6px;padding:10px 14px" onclick="obTog('+x[1]+')"><span><b style="font-size:16px">'+esc(e[0])+'</b></span><span class="mut" style="font-size:13px;margin-inline-start:auto">רמה '+e[2]+'+</span><span class="ck" style="margin-inline-start:8px;border-radius:7px">'+(on?'✓':'')+'</span></button>'}).join('')}
function obCat(c){OB.cat=c;OB.q="";render()}
function obQ(v){OB.q=v;var q=v.trim(),pk=D.picks||[],ls=LIB.map(function(e,i){return[e,i]}).filter(function(x){return q?x[0][0].indexOf(q)>=0:x[0][1]===OB.cat});$("oblist").innerHTML=obRows(ls,pk)}
function obTog(i){var n=LIB[i][0],a=D.picks||[],k=a.indexOf(n);if(k>=0)a.splice(k,1);else a.push(n);D.picks=a;var q=(OB.q||"").trim(),ls=LIB.map(function(e,j){return[e,j]}).filter(function(x){return q?x[0][0].indexOf(q)>=0:x[0][1]===OB.cat});$("oblist").innerHTML=obRows(ls,a);var p=document.querySelector(".ob .mut[style*='center']");if(p)p.textContent="נבחרו "+a.length+" תרגילים"}
function obName(){obKeep();if(D.name.length<2){OB.msg="הזינו שם בן 2 תווים לפחות.";return render()}obGo("age")}
function obAgeLive(){var y=+$("obby").value,A=y>1900?new Date().getFullYear()-y:null,m=$("obmin");if(m)m.style.display=A&&A<16?"block":"none"}
function obAge(){obKeep();var y=+OB.by,Y=new Date().getFullYear(),A=Y-y;if(!(y>1900&&y<=Y)){OB.msg="הזינו שנת לידה תקינה, למשל 1996.";return render()}
 if(A<12){OB.msg="האפליקציה מיועדת מגיל 12 ומעלה.";return render()}
 var m=$("obmn");OB.minor=!!(m&&m.checked);if(A<16&&!OB.minor){OB.msg="צריך לאשר שההורה יודע ומסכים.";return render()}
 D.age=A;obGo("gender")}
async function obAuth(up){obKeep();var em=OB.email,pw=($("obpw")||{}).value||"",e=$("oberr");OB.terms=!!($("obtm")&&$("obtm").checked);
 var bad=function(m){OB.msg=m;if(e)e.textContent=m};
 if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em))return bad("הזינו כתובת אימייל תקינה.");
 if(up&&pw.length<8)return bad("הסיסמה צריכה להכיל לפחות 8 תווים.");if(!up&&!pw)return bad("הזינו סיסמה.");
 if(up&&!OB.terms)return bad("צריך לאשר את תנאי השימוש.");if(OB.busy)return;OB.busy=true;bad("מתחברים...");
 try{var c=await sbClient();if(!c)throw new Error("net");var r=up?await c.auth.signUp({email:em,password:pw}):await c.auth.signInWithPassword({email:em,password:pw});
  if(r.error){var m=(r.error.message||"").toLowerCase();OB.busy=false;return bad(m.indexOf("already")>=0?"האימייל כבר רשום. נסו להתחבר.":m.indexOf("invalid")>=0?"אימייל או סיסמה שגויים.":m.indexOf("confirm")>=0?"צריך לאשר את האימייל. בדקו את תיבת הדואר.":"לא הצלחנו כרגע. נסו שוב.")}
  OB.busy=false;OB.guest=false;OB.acct=em;OB.mailNote=up&&!(r.data&&r.data.session);
  if(OB.from==="plan"&&S){S.acct=em;save();return obFinish()}
  obGo(OB.from==="plan"?"plan":"name")}catch(x){OB.busy=false;bad("אין חיבור לשרת. בדקו את האינטרנט ונסו שוב.")}}
function obBuild(){obKeep();var age=+D.age,mx=cap(age),lv={push:1,pull:1,legs:1,core:1},zero={push:0,pull:0,legs:0,core:0};
 S={name:D.name,g:D.g,age:age,tr:D.tr,goal:D.goal,days:D.days,lv:lv,st:Object.assign({},zero),lo:Object.assign({},zero),done:0,hist:[],heard:OB.heard||"",acct:OB.acct||"",guest:!!OB.guest};
 if(OB.mode==="man"&&(D.picks||[]).length)S.picks=D.picks.slice();save();OB.bs=0;OB.step="build";render();
 var t=setInterval(function(){OB.bs++;if(OB.bs>=4){clearInterval(t);OB.step="plan";OB.bs=0}render()},750)}
function obFinish(){OB.step="done";view="home";render()}
