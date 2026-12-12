-- Applied to the Supabase project as migration "v18_community_size_and_push".
-- Also applied separately: select cron.schedule('push-reminders','*/15 * * * *', <net.http_post to the push function with the x-cron-key header>);
create extension if not exists pg_net with schema extensions;
create extension if not exists pg_cron;

create or replace function public.community_size() returns integer
language sql stable security definer set search_path = public as $$
  select count(*)::int from public.profiles where not banned
$$;
revoke all on function public.community_size() from public, anon;
grant execute on function public.community_size() to authenticated;

create table if not exists public.push_subs (
  user_id uuid not null references auth.users(id) on delete cascade,
  endpoint text not null,
  p256dh text not null,
  auth text not null,
  tz text not null default 'Asia/Jerusalem',
  hour integer not null default 18 check (hour between 0 and 23),
  dow integer[] not null default '{0,2,4}',
  lang text not null default 'he',
  enabled boolean not null default true,
  last_sent date,
  created_at timestamptz not null default now(),
  primary key (user_id, endpoint)
);
alter table public.push_subs enable row level security;
create policy push_subs_select on public.push_subs for select to authenticated using (user_id = auth.uid());
create policy push_subs_insert on public.push_subs for insert to authenticated with check (user_id = auth.uid());
create policy push_subs_update on public.push_subs for update to authenticated using (user_id = auth.uid()) with check (user_id = auth.uid());
create policy push_subs_delete on public.push_subs for delete to authenticated using (user_id = auth.uid());

create table if not exists public.push_config (
  id integer primary key default 1 check (id = 1),
  public_key text,
  private_key text,
  cron_key text not null default gen_random_uuid()::text,
  created_at timestamptz not null default now()
);
alter table public.push_config enable row level security;
insert into public.push_config (id) values (1) on conflict do nothing;
revoke all on public.push_config from anon, authenticated;
