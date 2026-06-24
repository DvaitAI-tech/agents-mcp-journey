-- learning_modules — mutable progress for the 6-month Agents & MCP curriculum.
-- Static module metadata (titles, tracks, labs) lives in src/lib/constants.ts.
-- This table only stores the changing bits: status + progress %, keyed by slug.
--
-- Run this once in the Supabase SQL editor (Dashboard → SQL → New query → Run).

create table if not exists public.learning_modules (
  slug        text primary key,
  status      text not null default 'locked' check (status in ('locked','active','done')),
  progress    int  not null default 0 check (progress between 0 and 100),
  checklist   jsonb not null default '{}'::jsonb,   -- { itemId: true } for ticked lab items
  updated_at  timestamptz not null default now()
);

-- If the table already exists from an earlier run, add the column:
alter table public.learning_modules
  add column if not exists checklist jsonb not null default '{}'::jsonb;

-- Seed one row per module. M1 starts active. Safe to re-run (no-op if present).
insert into public.learning_modules (slug, status, progress) values
  ('m1', 'active', 0),
  ('m2', 'locked', 0),
  ('m3', 'locked', 0),
  ('m4', 'locked', 0),
  ('m5', 'locked', 0),
  ('m6', 'locked', 0)
on conflict (slug) do nothing;

-- Keep updated_at fresh on upserts.
create or replace function public.touch_learning_modules()
returns trigger language plpgsql as $$
begin new.updated_at = now(); return new; end; $$;

drop trigger if exists trg_touch_learning_modules on public.learning_modules;
create trigger trg_touch_learning_modules
  before update on public.learning_modules
  for each row execute function public.touch_learning_modules();

-- Row Level Security: this is a single-user personal dashboard that reads/writes
-- with the anon key (same as the existing tasks/habits/goal_progress tables).
-- Allow anon full access to this table to match that setup.
alter table public.learning_modules enable row level security;

drop policy if exists "anon all on learning_modules" on public.learning_modules;
create policy "anon all on learning_modules"
  on public.learning_modules
  for all
  to anon
  using (true)
  with check (true);
