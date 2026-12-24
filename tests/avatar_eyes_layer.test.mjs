import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';

const root = new URL('..', import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1');
const read = (p) => readFileSync(join(root, p), 'utf8');

const indexHtml = read('index.html');
const teacherHtml = read('apps/bingo/teacher.html');
const patchSql = read('supabase/sql/archive/Patches/supabase_bingo_v24_avatar_eyes_costs_patch.sql');
const freshSql = read('supabase/sql/supabase_bingo_fresh_install_v18.sql');

assert.ok(existsSync(join(root, 'media/avatar_eyes.png')), 'eyes sheet must exist');
assert.ok(existsSync(join(root, 'tools/generate_avatar_eyes.py')), 'eyes generator must exist');

const cat = indexHtml.match(/const EYES_CATALOGUE=\[([\s\S]*?)\];/);
assert.ok(cat, 'index.html must define EYES_CATALOGUE');
const items = {};
for (const m of cat[1].matchAll(/key:'(eyes_\w+)'[^}]*?col:(\d+),row:(\d+),xp:(\d+)/g)) {
  items[m[1]] = { col: +m[2], row: +m[3], xp: +m[4] };
}
assert.equal(Object.keys(items).length, 20, 'expected 20 eyes items');
assert.equal(items.eyes_none.xp, 0, 'eyes_none must be free');
const cells = new Set(Object.values(items).map((i) => `${i.col},${i.row}`));
assert.equal(cells.size, 20, 'every eyes item needs a unique sheet cell');

for (const [name, sql] of [['v24 patch', patchSql], ['fresh install', freshSql]]) {
  for (const [key, { xp }] of Object.entries(items)) {
    assert.match(sql, new RegExp(`when '${key}'\\s+then ${xp}\\b`), `${name} must price ${key} at ${xp}`);
  }
}
// patch must keep older keys so replacing the function does not break them
for (const k of ['head_basic', 'acc_crown', 'acc_none', 'hair_cloud']) assert.match(patchSql, new RegExp(`when '${k}'`), `v24 must keep ${k}`);

const teacherCat = teacherHtml.match(/const EYES_CATALOGUE_T=\[([\s\S]*?)\];/);
assert.ok(teacherCat, 'teacher.html must define EYES_CATALOGUE_T');
for (const [key, { col, row }] of Object.entries(items)) {
  assert.match(teacherCat[1], new RegExp(`key:'${key}',col:${col},row:${row}`), `teacher catalogue mismatch for ${key}`);
}

assert.match(indexHtml, /setShopTab\('eyes'\)/, 'shop needs a eyes tab');
assert.match(indexHtml, /\$\{hairLayer\}\$\{faceLayer\}\$\{eyesLayer\}\$\{accLayer\}/, 'eyes must render above face in index.html');
assert.match(teacherHtml, /\$\{hairLayer\}\$\{faceLayer\}\$\{eyesLayer\}\$\{accLayer\}/, 'eyes must render above face in teacher.html');
console.log('avatar_eyes_layer ok');
