/* 在自己的網站上執行：用你自己的瀏覽器逐頁讀取公開頁面，存成一個檔案給檢查工具使用。
   只讀取、不修改網站、不傳到任何地方。打包時會把 __UI__ 換成介面語言。 */
(async () => {
  const t = (zh, en) => '__UI__' === 'en-US' ? en : zh;
  if (!/^https?:$/.test(location.protocol)) { alert(t('請先打開你的網站首頁，再點這個書籤。', 'Open your website\u2019s home page first, then click this bookmark.')); return; }
  if (window.__seoCollectBusy) return;
  window.__seoCollectBusy = true;
  const MAX = 300, host = location.host.replace(/^www\./, '');
  const box = document.createElement('div');
  box.style.cssText = 'position:fixed;z-index:2147483647;right:20px;bottom:20px;max-width:340px;padding:18px 22px;background:#17585f;color:#fff;font:16px/1.6 sans-serif;border-radius:8px';
  document.body.append(box);
  const say = words => { box.textContent = words; };
  const files = {};
  const slim = h => h
    .replace(/<script\b(?![^>]*ld\+json)[^>]*>[\s\S]*?<\/script>/gi, '<script></script>')
    .replace(/<style\b[\s\S]*?<\/style>/gi, '')
    .replace(/<svg\b[\s\S]*?<\/svg>/gi, '')
    .replace(/<!--[\s\S]*?-->/g, '');
  const mine = u => { try { return new URL(u, location.origin).host.replace(/^www\./, '') === host; } catch (e) { return false; } };
  const file = /\.(pdf|jpe?g|png|gif|webp|svg|zip|docx?|xlsx?|pptx?|mp4|mp3|css|js|json|xml|gz|txt)$/i;
  const text = async r => {
    const b = await r.arrayBuffer();
    const head = new TextDecoder('latin1').decode(b.slice(0, 3000));
    const m = /charset=["']?([\w-]+)/i.exec(r.headers.get('content-type') || '') || /charset=["']?([\w-]+)/i.exec(head);
    try { return new TextDecoder(m ? m[1] : 'utf-8').decode(b); } catch (e) { return new TextDecoder().decode(b); }
  };
  const get = async (u, html) => {
    for (let n = 0; n < 2; n++) {
      try {
        const r = await fetch(u, { credentials: 'omit' });
        const body = r.ok ? await text(r) : '';
        files[u] = [r.status, html ? slim(body) : body];
        return body;
      } catch (e) { await new Promise(r => setTimeout(r, 1500)); }
    }
    files[u] = [0, ''];
    return '';
  };
  const wait = () => new Promise(r => setTimeout(r, 150));
  const site = location.origin, seen = new Set();
  say(t('正在找網站的頁面清單…', 'Looking for the list of pages…'));
  const robots = await get(site + '/robots.txt');
  let queue = [...robots.matchAll(/^\s*sitemap:\s*(\S+)/gim)].map(m => m[1]), pages = [];
  for (const start of [queue, ['/sitemap.xml', '/sitemap_index.xml', '/wp-sitemap.xml'].map(p => site + p)]) {
    queue = [...start];
    while (queue.length && seen.size < 40) {
      const u = queue.shift();
      if (seen.has(u)) continue;
      seen.add(u);
      const body = await get(u);
      const locs = [...body.matchAll(/<loc>\s*(?:<!\[CDATA\[)?([\s\S]*?)(?:\]\]>)?\s*<\/loc>/g)].map(m => m[1].replace(/&amp;/g, '&').trim());
      if (body.includes('<sitemapindex')) queue.push(...locs);
      else pages.push(...locs.filter(x => mine(x) && !file.test(new URL(x).pathname)));
    }
    if (pages.length) break;
  }
  const listed = pages.length > 0;
  let todo = listed ? [...new Set(pages)] : [site + '/'];
  if (todo.length > MAX) {
    const groups = new Map();
    for (const u of todo) {
      const parts = new URL(u).pathname.split('/').filter(Boolean), k = parts.length > 1 ? parts[0] : '';
      groups.set(k, [...(groups.get(k) || []), u]);
    }
    const out = todo.filter(u => new URL(u).pathname === '/').slice(0, 1);
    while (out.length < MAX) for (const g of groups.values()) {
      const u = g.shift();
      if (u && !out.includes(u) && out.length < MAX) out.push(u);
    }
    todo = out;
  }
  if (!todo.includes(site + '/')) todo.unshift(site + '/');
  const known = new Set(todo);
  let done = 0;
  const work = async () => {
    while (todo.length && done < MAX) {
      const u = todo.shift(), body = await get(u, true);
      done++;
      say(t(`正在讀取第 ${done} 頁${listed ? `／共 ${known.size} 頁` : ''}，請不要關掉這一頁。`, `Reading page ${done}${listed ? ` of ${known.size}` : ''}. Please keep this page open.`));
      if (!listed) {
        for (const a of new DOMParser().parseFromString(body, 'text/html').querySelectorAll('a[href]')) {
          let v; try { v = new URL(a.getAttribute('href'), u); } catch (e) { continue; }
          v.hash = '';
          if (!/^https?:$/.test(v.protocol) || !mine(v.href) || file.test(v.pathname) || known.has(v.href) || known.size >= MAX) continue;
          if (/(^\?|&)(sort|order|filter|utm_\w+|s|sid|session\w*|page|lang|return\w*|add-to-cart|replytocom)=|(&.*){3}/i.test(v.search)) continue;
          known.add(v.href); todo.push(v.href);
        }
      }
      await wait();
    }
  };
  if (listed) await Promise.all([work(), work(), work()]); else await work();
  const d = new Date(), two = n => String(n).padStart(2, '0');
  const out = { kind: 'seo-pages', site, date: `${d.getFullYear()}-${two(d.getMonth() + 1)}-${two(d.getDate())} ${two(d.getHours())}:${two(d.getMinutes())}`, files };
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([JSON.stringify(out)], { type: 'application/json' }));
  a.download = `seo-pages-${host.replace(':', '_')}.json`;
  a.click();
  say(t(`完成，讀了 ${done} 頁。檔案在「下載」資料夾。有其他語言的網站就到那邊再點一次，都好了再跟 AI 說「收集好了」。`, `Done. Read ${done} pages. The file is in your Downloads folder. If you have a website in another language, click again there. Then tell your AI “Collected”.`));
  window.__seoCollectBusy = false;
})();
