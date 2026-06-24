-- learning_curriculum — the curriculum DEFINITION (synced from learning/curriculum.json).
-- This is a serving copy; the source of truth is the JSON file. Run learning/sync_curriculum.py
-- to (re)populate it. Your ticked PROGRESS lives separately in learning_modules.
--
-- Run this once in the Supabase SQL editor (Dashboard → SQL → New query → Run).

create table if not exists public.learning_curriculum (
  slug        text primary key,
  seq         int  not null default 0,
  num         text not null default '',
  month       int  not null default 0,
  track       text not null default '',
  title       text not null default '',
  summary     text not null default '',
  lab         text not null default '',
  items       jsonb not null default '[]'::jsonb,   -- [{id,label}] checklist items
  updated_at  timestamptz not null default now()
);

create or replace function public.touch_learning_curriculum()
returns trigger language plpgsql as $$
begin new.updated_at = now(); return new; end; $$;

drop trigger if exists trg_touch_learning_curriculum on public.learning_curriculum;
create trigger trg_touch_learning_curriculum
  before update on public.learning_curriculum
  for each row execute function public.touch_learning_curriculum();

-- Single-user personal dashboard: anon reads/writes (same as the other tables).
alter table public.learning_curriculum enable row level security;

drop policy if exists "anon all on learning_curriculum" on public.learning_curriculum;
create policy "anon all on learning_curriculum"
  on public.learning_curriculum
  for all
  to anon
  using (true)
  with check (true);
