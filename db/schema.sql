-- 學員管理系統：資料表與權限規則（Supabase / Postgres）
-- 原則：學員只碰得到自己的資料；教練看得到全部；教練筆記只有教練看得到。

create table public.coaches (email text primary key);

create table public.students (
  id uuid primary key default gen_random_uuid(),
  user_id uuid unique references auth.users(id) on delete set null,
  email text,
  profile jsonb not null default '{}'::jsonb,          -- 學員自己填的基本資料
  updated_at timestamptz not null default now(),
  cleared text                                         -- 醫師同意日期＋當時的答案；教練寫，學員只能看
);
alter table public.students add column avoid text;     -- 要避免的動作；教練寫，學員只能看
create unique index students_email_key on public.students (lower(email)) where email is not null;

create table public.coach_records (                    -- 只有教練看得到：狀態、醫師同意日期、教練筆記
  student_id uuid primary key references public.students(id) on delete cascade,
  data jsonb not null default '{}'::jsonb
);
create table public.tests (                            -- 篩檢與測驗
  id uuid primary key default gen_random_uuid(),
  student_id uuid not null references public.students(id) on delete cascade,
  data jsonb not null
);
create table public.plans (                            -- 週期課表
  id uuid primary key default gen_random_uuid(),
  student_id uuid not null references public.students(id) on delete cascade,
  data jsonb not null
);
create table public.private_notes (                    -- 測驗與課表的教練備註，只有教練看得到
  ref_id uuid primary key,
  student_id uuid not null references public.students(id) on delete cascade,
  note text not null
);
create index on public.tests (student_id);
create index on public.plans (student_id);
create index on public.private_notes (student_id);

-- 判斷身分
create function public.is_coach() returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.coaches c
                 join auth.users u on lower(u.email) = lower(c.email)
                 where u.id = auth.uid() and u.email_confirmed_at is not null)
$$;
create function public.my_student_id() returns uuid
language sql stable security definer set search_path = '' as $$
  select id from public.students where user_id = auth.uid()
$$;

-- 學員第一次登入：教練先用同一個 Email 建過檔就接上，沒有就新開一筆
create function public.open_my_record() returns uuid
language plpgsql security definer set search_path = '' as $$
declare me uuid := auth.uid(); mail text; ok timestamptz; sid uuid;
begin
  if me is null then raise exception 'not signed in'; end if;
  select id into sid from public.students where user_id = me;
  if sid is not null then return sid; end if;
  select email, email_confirmed_at into mail, ok from auth.users where id = me;
  if ok is null then raise exception 'email not confirmed'; end if;
  update public.students set user_id = me where lower(email) = lower(mail) and user_id is null returning id into sid;
  if sid is null then
    insert into public.students (user_id, email) values (me, mail) returning id into sid;
  end if;
  return sid;
end $$;

-- 學員只能改 profile，不能改歸屬、Email，簽過的個資同意也不能改
create function public.save_my_profile(p jsonb) returns void
language plpgsql security definer set search_path = '' as $$
declare old text;
begin
  if auth.uid() is null then raise exception 'not signed in'; end if;
  if jsonb_typeof(p) is distinct from 'object' or pg_column_size(p) > 60000 then raise exception 'bad profile'; end if;
  select profile->>'consent' into old from public.students where user_id = auth.uid();
  if coalesce(old, '') <> '' then p := jsonb_set(p, '{consent}', to_jsonb(old)); end if;  -- 簽過的同意只有教練能動
  update public.students set profile = p, updated_at = now() where user_id = auth.uid();
  if not found then raise exception 'no record'; end if;
end $$;

-- 權限：全部先關，再開必要的
alter table public.coaches       enable row level security;
alter table public.students      enable row level security;
alter table public.coach_records enable row level security;
alter table public.tests         enable row level security;
alter table public.plans         enable row level security;
alter table public.private_notes enable row level security;

revoke all on public.coaches, public.students, public.coach_records, public.tests, public.plans, public.private_notes from anon, authenticated;
grant select, insert, update, delete on public.students, public.coach_records, public.tests, public.plans, public.private_notes to authenticated;

revoke execute on function public.is_coach(), public.my_student_id(), public.open_my_record(), public.save_my_profile(jsonb) from public, anon;
grant execute on function public.is_coach(), public.my_student_id(), public.open_my_record(), public.save_my_profile(jsonb) to authenticated;

create policy "教練可讀寫全部" on public.students      for all to authenticated using ((select public.is_coach())) with check ((select public.is_coach()));
create policy "教練可讀寫全部" on public.coach_records for all to authenticated using ((select public.is_coach())) with check ((select public.is_coach()));
create policy "教練可讀寫全部" on public.tests         for all to authenticated using ((select public.is_coach())) with check ((select public.is_coach()));
create policy "教練可讀寫全部" on public.plans         for all to authenticated using ((select public.is_coach())) with check ((select public.is_coach()));
create policy "教練可讀寫全部" on public.private_notes for all to authenticated using ((select public.is_coach())) with check ((select public.is_coach()));

create policy "學員只能看自己" on public.students for select to authenticated using (user_id = (select auth.uid()));
create policy "學員只能看自己" on public.tests    for select to authenticated using (student_id = (select public.my_student_id()));
create policy "學員只能看自己" on public.plans    for select to authenticated using (student_id = (select public.my_student_id()));
