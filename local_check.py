#!/usr/bin/env python3
"""하늘렌트카 배포본 — 로컬 사전 점검(폰트 CDN · 이미지 lazy · 오버플로 · 콘솔)."""
import json, os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
URL = 'file://' + os.path.join(HERE, 'index.html')

MODS = lambda url: 1 if ('cdn.jsdelivr.net' in url and url.endswith('.woff2')) else 0

with sync_playwright() as pw:
    b = pw.chromium.launch()
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, locale='ko-KR',
                        user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1')
    page = ctx.new_page()
    errors, fontreq, fonts = [], [], []
    page.on('console', lambda m: errors.append('console: ' + m.text) if m.type == 'error' else None)
    page.on('pageerror', lambda e: errors.append('pageerror: %s' % e))
    page.on('requestfailed', lambda r: errors.append('reqfail: %s %s' % (r.url[-70:], r.failure)))
    def on_resp(r):
        if '.woff2' in r.url and 'jsdelivr' in r.url:
            fontreq.append((r.status, r.url.rsplit('/', 1)[-1]))
    page.on('response', on_resp)
    page.goto(URL, wait_until='load')
    page.wait_for_timeout(2500)
    out = {}
    out['font_family'] = page.evaluate("getComputedStyle(document.querySelector('.hero h1')).fontFamily")
    out['font_loaded'] = page.evaluate("() => { for (const f of document.fonts) { if (f.status === 'loaded') return true; } return false; }")
    out['font_requests'] = fontreq[:6]
    out['font_count'] = len(fontreq)
    # 실제 렌더 폰트가 Pretendard인지: canvas 폭 비교
    out['pretendard_active'] = page.evaluate("""() => {
        const c = document.createElement('canvas').getContext('2d');
        const s = '가나다라마바사아자차ㅋㅋ 테스트 ABC 123';
        c.font = '700 24px "Pretendard Variable"';
        const a = c.measureText(s).width;
        c.font = '700 24px "Pretendard"';
        const b = c.measureText(s).width;
        return {pvar: a, p: b};
    }""")
    # 모든 섹션 스크롤해서 lazy 이미지 로드
    page.evaluate("""async () => {
        const h = document.documentElement.scrollHeight;
        for (let y = 0; y < h; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); }
        window.scrollTo(0, h);
    }""")
    page.wait_for_timeout(2000)
    out['images'] = page.evaluate("""() => {
        const imgs = [...document.images];
        return {total: imgs.length, broken: imgs.filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src),
                lazy: imgs.filter(i => i.loading === 'lazy').length};
    }""")
    out['overflow'] = page.evaluate("""() => {
        const vw = window.innerWidth; let n = 0; const items = [];
        for (const el of document.querySelectorAll('body *')) {
            const r = el.getBoundingClientRect();
            if (!r.width || !r.height) continue;
            if (getComputedStyle(el).position === 'fixed') continue;
            if (r.right > vw + 1 || r.left < -1) { items.push(el.className); n++; }
        }
        return {vw, docW: document.documentElement.scrollWidth, count: n, items: items.slice(0, 5)};
    }""")
    out['console_errors'] = errors
    out['title'] = page.title()
    print(json.dumps(out, ensure_ascii=False, indent=2))
    ctx.close(); b.close()
