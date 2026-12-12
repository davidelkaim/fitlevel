import { createClient } from "npm:@supabase/supabase-js@2";
import webpush from "npm:web-push@3.6.7";

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type, x-cron-key",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const SITE = "https://curious-travesseiro-eaff99.netlify.app";
const BODY: Record<string, string> = {
  he: "הגיע הזמן להתאמן. אימון קצר היום עדיף על שום אימון.",
  en: "Time to train. A short workout today beats none.",
  es: "Hora de entrenar. Un entrenamiento corto hoy es mejor que ninguno.",
  fr: "C'est l'heure de t'entraîner. Une séance courte vaut mieux que rien.",
  ru: "Время тренироваться. Короткая тренировка лучше, чем никакой.",
  ar: "حان وقت التمرين. تمرين قصير اليوم أفضل من لا شيء.",
};
const WD: Record<string, number> = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 };

const j = (o: unknown, s = 200) =>
  new Response(JSON.stringify(o), { status: s, headers: { ...CORS, "Content-Type": "application/json" } });

function localParts(d: Date, tz: string) {
  try {
    const f = new Intl.DateTimeFormat("en-US", {
      timeZone: tz, hourCycle: "h23", hour: "numeric", weekday: "short", year: "numeric", month: "2-digit", day: "2-digit",
    });
    const p: Record<string, string> = {};
    for (const x of f.formatToParts(d)) p[x.type] = x.value;
    return { hour: Number(p.hour) % 24, dow: WD[p.weekday] ?? 0, date: `${p.year}-${p.month}-${p.day}` };
  } catch {
    return null;
  }
}

async function getConfig(admin: any) {
  let { data: c } = await admin.from("push_config").select("*").eq("id", 1).maybeSingle();
  if (!c) {
    await admin.from("push_config").insert({ id: 1 });
    c = (await admin.from("push_config").select("*").eq("id", 1).maybeSingle()).data;
  }
  if (c && !c.public_key) {
    const k = webpush.generateVAPIDKeys();
    await admin.from("push_config").update({ public_key: k.publicKey, private_key: k.privateKey }).eq("id", 1).is("public_key", null);
    c = (await admin.from("push_config").select("*").eq("id", 1).maybeSingle()).data;
  }
  return c;
}

async function sendOne(sub: any, lang: string) {
  const payload = JSON.stringify({ title: "FitLevel", body: BODY[lang] || BODY.he, url: "/" });
  return webpush.sendNotification(
    { endpoint: sub.endpoint, keys: { p256dh: sub.p256dh, auth: sub.auth } },
    payload,
    { TTL: 3600 },
  );
}

Deno.serve(async (req: Request) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  try {
    if (req.method !== "POST") return j({ error: "method" }, 405);
    let b: any = {};
    try { b = await req.json(); } catch { /* empty */ }
    const admin = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
    const cfg = await getConfig(admin);
    if (!cfg?.public_key) return j({ error: "config" }, 500);
    const action = String(b?.action || "");

    if (action === "key") return j({ key: cfg.public_key });

    webpush.setVapidDetails(SITE, cfg.public_key, cfg.private_key);

    if (action === "test") {
      const jwt = (req.headers.get("Authorization") || "").replace(/^Bearer\s+/i, "");
      const { data: u } = await admin.auth.getUser(jwt);
      if (!u?.user) return j({ error: "auth" }, 401);
      const { data: subs } = await admin.from("push_subs").select("*").eq("user_id", u.user.id);
      let sent = 0;
      for (const s of subs || []) {
        try { await sendOne(s, s.lang); sent++; }
        catch (e: any) {
          if (e?.statusCode === 404 || e?.statusCode === 410) await admin.from("push_subs").delete().eq("user_id", s.user_id).eq("endpoint", s.endpoint);
          else console.error("push_test_error", e?.statusCode, String(e?.body || e).slice(0, 200));
        }
      }
      return j({ sent, devices: (subs || []).length });
    }

    if (action === "send") {
      if (req.headers.get("x-cron-key") !== cfg.cron_key) return j({ error: "auth" }, 401);
      const { data: subs } = await admin.from("push_subs").select("*").eq("enabled", true);
      const ids = [...new Set((subs || []).map((s: any) => s.user_id))];
      const states: Record<string, any> = {};
      if (ids.length) {
        const { data: st } = await admin.from("app_state").select("user_id,state").in("user_id", ids);
        for (const r of st || []) states[r.user_id] = r.state;
      }
      const now = new Date();
      let sent = 0, skipped = 0, failed = 0;
      for (const s of subs || []) {
        const lp = localParts(now, s.tz);
        if (!lp || lp.hour !== s.hour || !(s.dow || []).includes(lp.dow) || s.last_sent === lp.date) continue;
        const hist = (states[s.user_id]?.hist || []) as any[];
        const trainedToday = hist.some((h) => {
          const d = new Date(h?.d);
          const x = isNaN(d.getTime()) ? null : localParts(d, s.tz);
          return x && x.date === lp.date;
        });
        const mark = () => admin.from("push_subs").update({ last_sent: lp.date }).eq("user_id", s.user_id).eq("endpoint", s.endpoint);
        if (trainedToday) { skipped++; await mark(); continue; }
        try { await sendOne(s, s.lang); sent++; await mark(); }
        catch (e: any) {
          failed++;
          if (e?.statusCode === 404 || e?.statusCode === 410) await admin.from("push_subs").delete().eq("user_id", s.user_id).eq("endpoint", s.endpoint);
          else console.error("push_send_error", e?.statusCode, String(e?.body || e).slice(0, 200));
        }
      }
      return j({ sent, skipped, failed });
    }
    return j({ error: "bad" }, 400);
  } catch (e) {
    console.error("push_server_error", String(e).slice(0, 300));
    return j({ error: "server" }, 500);
  }
});
