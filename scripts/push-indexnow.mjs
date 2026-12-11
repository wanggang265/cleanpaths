#!/usr/bin/env node
/**
 * push-indexnow.mjs — cleanpaths.io IndexNow 推送
 *
 * 用法：
 *   node scripts/push-indexnow.mjs                 # 全量：读 out/sitemap.xml 推送全部 URL
 *   node scripts/push-indexnow.mjs url1 url2 ...   # 增量：推送指定 URL（扩页后用）
 *
 * 端点：默认 https://api.indexnow.org/indexnow（聚合端点，对 Bing/Yandex/Naver 同时生效）
 * 可用 env INDEXNOW_ENDPOINT 覆盖。
 * Key 从 docs/indexnow.env 的 INDEXNOW_KEY 读取。
 *
 * 验收口径：HTTP 200/202 = 受理。探针/排错见 skill bing-webmaster-indexnow-setup §3.4b。
 * 扩页 SOP：每次显式 deploy 后，对本批新增 URL 跑一次增量推送。
 */
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join, resolve } from 'node:path';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');

function loadKey() {
  const envText = readFileSync(join(ROOT, 'docs/indexnow.env'), 'utf8');
  const m = envText.match(/^INDEXNOW_KEY=([0-9a-f]{32})\s*$/m);
  if (!m) throw new Error('INDEXNOW_KEY not found or malformed in docs/indexnow.env');
  return m[1];
}

function sitemapUrls() {
  const xml = readFileSync(join(ROOT, 'out/sitemap.xml'), 'utf8');
  const urls = [...xml.matchAll(/<loc>\s*([^<]+?)\s*<\/loc>/g)].map(m => m[1]);
  if (!urls.length) throw new Error('no <loc> URLs found in out/sitemap.xml');
  return urls;
}

const KEY = loadKey();
const HOST = 'cleanpaths.io';
const ENDPOINT = process.env.INDEXNOW_ENDPOINT || 'https://api.indexnow.org/indexnow';
const KEY_LOCATION = `https://${HOST}/${KEY}.txt`;

const argUrls = process.argv.slice(2);
const urlList = argUrls.length ? argUrls : sitemapUrls();

const foreign = urlList.filter(u => !u.startsWith(`https://${HOST}/`));
if (foreign.length) {
  console.error(`ABORT: ${foreign.length} URL(s) not under https://${HOST}/ :`, foreign.slice(0, 3));
  process.exit(1);
}

const payload = { host: HOST, key: KEY, keyLocation: KEY_LOCATION, urlList };

try {
  const res = await fetch(ENDPOINT, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json; charset=utf-8' },
    body: JSON.stringify(payload),
  });
  const body = await res.text();
  console.log(JSON.stringify({
    endpoint: ENDPOINT,
    status: res.status,
    sent_urls: urlList.length,
    mode: argUrls.length ? 'incremental' : 'full-sitemap',
    response_text: body.slice(0, 200),
  }, null, 2));
  if (![200, 202].includes(res.status)) process.exit(2);
} catch (e) {
  console.error('PUSH FAILED:', e.message);
  process.exit(3);
}
