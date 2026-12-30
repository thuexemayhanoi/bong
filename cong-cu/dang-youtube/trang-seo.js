// Sửa SEO trên trang YouTube Studio đang mở. Dán cả tệp vào công cụ chạy lệnh của Chrome (Studio chặn eval).
// Mọi hàm đi từng video bằng chuyển trang trong Studio, không đụng ngày giờ đăng.
(() => {
const w = window; w.W = t => new Promise(r => setTimeout(r, t)); w.confirm = () => false;
w.HIEN = e => e && e.offsetParent !== null && e.getBoundingClientRect().height > 0;
w.nut = (re, root) => [...(root || document).querySelectorAll('ytcp-button,button,tp-yt-paper-button')].filter(e => HIEN(e) && re.test((e.innerText || '').trim()))[0];

// Mở trang sửa của một video (phim dài hoặc Shorts)
w.DI = async id => {
  if (!location.pathname.includes('/video/' + id + '/edit')) { history.pushState({}, '', '/video/' + id + '/edit'); dispatchEvent(new PopStateEvent('popstate', { state: {} })); }
  for (let k = 0; k < 60; k++) {
    await W(400);
    const L = [...document.querySelectorAll('ytcp-video-info a')].map(a => a.href || '');
    const ngan = L.some(h => h.includes('/shorts/' + id)), dai = L.some(h => h.includes('youtu.be/' + id));
    const t = document.querySelector('#title-textarea #textbox');
    if ((ngan || (dai && document.querySelector('#endscreen-editor-link'))) && t && t.innerText.trim()) { await W(900); return true; }
  }
  throw new Error('không mở được ' + id);
};
w.LUUTRANG = async () => {
  const s = nut(/^Lưu$/); for (let k = 0; k < 10 && s.getAttribute('aria-disabled') === 'true'; k++) await W(400);
  if (s.getAttribute('aria-disabled') === 'true') throw new Error('nút Lưu không bật');
  s.click(); for (let k = 0; k < 40; k++) { await W(500); if (s.getAttribute('aria-disabled') === 'true') { await W(700); return true; } }
  throw new Error('lưu chưa xong');
};
// Chọn thêm danh sách phát, không bỏ danh sách đang có
w.TICKDS = async tens => {
  let n = 0; const t = document.querySelector('ytcp-video-metadata-playlists ytcp-dropdown-trigger,ytcp-video-metadata-playlists ytcp-text-dropdown-trigger');
  t.scrollIntoView({ block: 'center' }); t.click(); await W(1500);
  const P = [...document.querySelectorAll('ytcp-playlist-dialog')].filter(e => e.querySelector('label')).sort((a, b) => b.getBoundingClientRect().height - a.getBoundingClientRect().height)[0];
  for (const x of tens) {
    let lb = null; for (let k = 0; k < 15 && !lb; k++) { lb = [...P.querySelectorAll('label')].find(e => e.innerText.trim().startsWith(x)); if (!lb) await W(500); }
    if (!lb) throw new Error('không thấy danh sách ' + x);
    const c = lb.querySelector('[role=checkbox]') || lb;
    if (c.getAttribute('aria-checked') !== 'true') { c.click(); await W(500); if (c.getAttribute('aria-checked') !== 'true') throw new Error('chưa chọn được ' + x); n++; }
  }
  nut(/^Xong$/, P).click(); await W(1000); return n;
};
// Chèn đoạn chữ vào mô tả, ngay trước câu "Giọng đọc trong phim"
w.CHENMOTA = async chen => {
  const e = document.querySelector('#description-textarea #textbox'), cu = e.innerText.replace(/\n+$/, '');
  if (cu.includes('playlist?list=')) return 0;
  const i = cu.indexOf('Giọng đọc trong phim'); if (i < 0) throw new Error('không thấy chỗ chèn');
  const moi = cu.slice(0, i) + chen + cu.slice(i), g = s => s.replace(/\s+/g, '');
  e.focus(); document.execCommand('selectAll'); document.execCommand('insertText', false, moi); await W(700);
  if (g(e.innerText) !== g(moi)) throw new Error('mô tả lệch'); return 1;
};
// Thêm thẻ từ khóa, giữ tổng dưới 470 ký tự
w.THEMTHE = async them => {
  const q = s => document.querySelector(s);
  if (!HIEN(q('#tags-container'))) { q('#toggle-button').click(); for (let k = 0; k < 20 && !HIEN(q('#tags-container')); k++) await W(300); await W(500); }
  const T = q('#tags-container'), co = [...T.querySelectorAll('ytcp-chip')].map(x => x.innerText.trim().toLowerCase()), n = co.length;
  const can = them.filter(x => !co.includes(x.toLowerCase())); if (!can.length || (co.join(',') + can.join(',')).length > 470) return 0;
  const ti = T.querySelector('input#text-input'); ti.scrollIntoView({ block: 'center' }); ti.focus(); document.execCommand('insertText', false, can.join(',') + ',');
  for (let k = 0; k < 20; k++) {
    await W(300); if (T.querySelectorAll('ytcp-chip').length === n + can.length) return can.length;
    if ((k === 1 || k === 9) && ti.value) for (const v of ['keydown', 'keypress', 'keyup']) ti.dispatchEvent(new KeyboardEvent(v, { key: 'Enter', code: 'Enter', keyCode: 13, which: 13, bubbles: true, composed: true }));
  }
  throw new Error('thiếu thẻ');
};
// Gắn 1 thẻ (Card) dẫn sang danh sách phát `ten` tại giây `sec`
w.PANEL = () => document.querySelector('ytve-info-cards-editor-options-panel');
w.GANTHE = async (id, sec, ten) => {
  await DI(id); document.querySelector('#info-cards-editor-link').click(); let tt = null;
  for (let k = 0; k < 50; k++) { await W(400); tt = [...document.querySelectorAll('ytve-info-cards-modal input,ytve-editor input')].find(e => HIEN(e) && /Dấu thời gian hiện tại/.test(e.getAttribute('aria-label') || '')); if (tt && HIEN(PANEL())) break; }
  if (!tt) throw new Error('không mở được mục Thẻ'); await W(1500);
  if (/Thẻ danh sách phát|Thẻ video/.test(PANEL().innerText)) { nut(/^Hủy thay đổi$/).click(); await W(1200); return 'đã có'; }
  const m = Math.floor(sec / 60), s = Math.floor(sec % 60), p = x => String(x).padStart(2, '0');
  tt.focus(); tt.select(); document.execCommand('insertText', false, p(m) + ':' + p(s) + ':00');
  for (const v of ['keydown', 'keypress', 'keyup']) tt.dispatchEvent(new KeyboardEvent(v, { key: 'Enter', code: 'Enter', keyCode: 13, which: 13, bubbles: true, composed: true }));
  tt.dispatchEvent(new Event('change', { bubbles: true })); tt.blur(); await W(1500);
  let r = [...document.querySelectorAll('ytve-info-cards-editor-default-options *')].filter(e => HIEN(e) && (e.innerText || '').trim() === 'Danh sách phát').pop(), b = null;
  for (let e = r, k = 0; e && k < 6 && !b; k++, e = e.parentElement) b = e.querySelector('ytcp-icon-button,ytcp-button,button'); (b || r).click();
  let c = null; for (let k = 0; k < 30 && !c; k++) { await W(400); c = [...document.querySelectorAll('ytcp-playlist-pick-dialog ytcp-entity-card')].find(e => HIEN(e) && e.innerText.trim().startsWith(ten)); }
  if (!c) throw new Error('không thấy danh sách phát'); await W(300); c.click(); let g = '';
  for (let k = 0; k < 20; k++) { await W(400); const i = [...PANEL().querySelectorAll('input')].find(e => HIEN(e) && /bắt đầu/.test(e.getAttribute('aria-label') || '')); if (i && PANEL().innerText.includes(ten)) { g = i.getAttribute('aria-label').replace(/^.*?: /, ''); break; } }
  if (!g.startsWith(m + ' phút ' + (s ? s + ' giây' : ''))) throw new Error('giờ thẻ sai: ' + g);
  [...document.querySelectorAll('ytcp-button')].filter(e => HIEN(e) && /^Lưu$/.test(e.innerText.trim()) && e.getBoundingClientRect().top < 100 && e.getBoundingClientRect().left < 1160)[0].click();
  for (let k = 0; k < 40; k++) { await W(400); if (!HIEN(PANEL())) return g; } throw new Error('lưu thẻ chưa xong');
};
// Ghi lại dữ liệu Studio tự tải khi mở trang danh sách: V[id] có title, description, tags, scheduledPublishingDetails…
w.V = w.V || {}; if (!w.HK) { w.HK = 1; const op = XMLHttpRequest.prototype.open; XMLHttpRequest.prototype.open = function (m, u, ...z) { this.addEventListener('load', () => { try { if (/(list|get)_creator_videos/.test(u)) { const j = typeof this.response === 'string' ? JSON.parse(this.response) : this.response; for (const v of j.videos || []) V[v.videoId] = Object.assign(V[v.videoId] || {}, v); } } catch (e) {} }); return op.call(this, m, u, ...z); }; }
})();
