-- v22: Server-side enforcement — join_bingo_session requires a linked, active student profile.
-- STATUS: NOT YET APPLIED (Supabase MCP was unauthenticated when written). Apply in SQL editor.
-- Approach: keep the existing function body as an internal impl and wrap it with a guard,
-- so this works regardless of which earlier version (v3/v4) is currently live.
-- Idempotent: re-running does nothing if the impl already exists.

do $$
begin
  if not exists (
    select 1 from pg_proc p join pg_namespace n on n.oid = p.pronamespace
    where n.nspname = 'public' and p.proname = 'join_bingo_session_impl'
  ) then
    alter function public.join_bingo_session(text, text) rename to join_bingo_session_impl;
  end if;
end $$;

revoke all on function public.join_bingo_session_impl(text, text) from public, anon, authenticated;

create or replace function public.join_bingo_session(
  p_join_code text,
  p_client_token text
)
returns public.session_participants
language plpgsql
security definer
set search_path = public
as $$
begin
  if auth.uid() is null then
    raise exception 'Authentication required';
  end if;

  if not exists (
    select 1
    from public.student_auth_links sal
    join public.student_profiles sp on sp.id = sal.student_id
    join public.classes c on c.id = sp.class_id
    where sal.auth_user_id = auth.uid()
      and sp.status = 'active'
      and c.status = 'active'
  ) then
    raise exception 'Student login required to join';
  end if;

  return public.join_bingo_session_impl(p_join_code, p_client_token);
end;
$$;

grant execute on function public.join_bingo_session(text, text) to authenticated;
