-- =========================================================
-- V23: Hair layer XP costs (Avatar-10)
-- =========================================================
-- Adds the 20 hair_* keys (sheet: /media/avatar_hair.png) to the server-side
-- cost function. Hair is rendered behind the face layer. No schema changes;
-- purchase_avatar_item() / unlocked_avatar_items work for any recognized key.
-- NOT YET APPLIED to Supabase (MCP sign-in unavailable). Run in SQL editor.
-- This replaces get_avatar_item_cost; it contains every key from v20.
-- =========================================================

create or replace function public.get_avatar_item_cost(p_item_key text)
returns int
language sql
immutable
security definer
set search_path = public
as $$
  select case p_item_key
    when 'head_basic'          then 0
    when 'head_flat_top'       then 0
    when 'head_widows_peak'    then 50
    when 'head_crew'           then 50
    when 'head_bun'            then 75
    when 'head_bob'            then 75
    when 'head_long'           then 100
    when 'head_side_part'      then 100
    when 'head_wavy'           then 125
    when 'head_spiky'          then 125
    when 'head_afro'           then 300
    when 'head_pigtails'       then 150
    when 'head_full_beard'     then 175
    when 'head_goatee'         then 150
    when 'head_mohawk'         then 225
    when 'head_hat'            then 200
    when 'head_hood'           then 250
    when 'head_helmet'         then 275
    when 'head_cap'            then 175
    when 'head_flat_top_beard' then 300
    when 'acc_none'            then 0
    when 'acc_cap'             then 50
    when 'acc_party_hat'       then 50
    when 'acc_headband'        then 50
    when 'acc_beanie'          then 50
    when 'acc_bow'             then 50
    when 'acc_bandana'         then 50
    when 'acc_earmuffs'        then 50
    when 'acc_graduation'      then 100
    when 'acc_cowboy'          then 100
    when 'acc_sombrero'        then 100
    when 'acc_chef_hat'        then 100
    when 'acc_bunny_ears'      then 100
    when 'acc_tophat'          then 150
    when 'acc_laurel'          then 150
    when 'acc_antlers'         then 150
    when 'acc_viking'          then 200
    when 'acc_witch_hat'       then 200
    when 'acc_crown'           then 300
    when 'acc_tiara'           then 300
    when 'hair_none'            then 0
    when 'hair_short'           then 0
    when 'hair_buzz'            then 0
    when 'hair_bob'             then 50
    when 'hair_long'            then 50
    when 'hair_ponytail'        then 50
    when 'hair_braids'          then 75
    when 'hair_afro'            then 200
    when 'hair_curly'           then 100
    when 'hair_spiky'           then 100
    when 'hair_mohawk'          then 150
    when 'hair_bun'             then 75
    when 'hair_pigtails'        then 75
    when 'hair_topknot'         then 75
    when 'hair_bangs'           then 50
    when 'hair_sidepart'        then 50
    when 'hair_pompadour'       then 100
    when 'hair_wild'            then 150
    when 'hair_bowl'            then 50
    when 'hair_cloud'           then 250
    else null  -- invalid / unknown item
  end;
$$;

grant execute on function public.get_avatar_item_cost(text) to authenticated, anon;
