// ─── Wrapped: your listening as a full-screen story (numbers from /api/music/wrapped) ───
(function () {
  var W = null;                                    // { el, data, period, i, slides, t0, left, timer, held }
  var DUR = 8000;
  var MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  function esc(s) { return escapeHtml(String(s == null ? '' : s)); }
  function num(n) { return Number(n || 0).toLocaleString(); }
  function plural(n, w) { return num(n) + ' ' + w + (n === 1 ? '' : 's'); }
  function day(s) { var p = s.split('-'); return +p[2] + ' ' + MONTHS[+p[1] - 1]; }
  function label(p) { return p === 'all' ? 'All time' : p.length === 4 ? p : MONTHS[+p.slice(5) - 1] + ' ' + p.slice(0, 4); }
  function hour(h) { return (h % 12 || 12) + (h < 12 ? ' am' : ' pm'); }
  function art(x, cls) {
    return '<span class="wr-art ' + (cls || '') + '">' + esc(((x.title || x.name || '?').charAt(0)).toUpperCase()) +
      (x.c ? '<img alt="" src="' + esc(mzCoverUrl(x.c, 320)) + '" onerror="this.remove()">' : '') + '</span>';
  }
  function list(items, sub) {
    return '<ol class="wr-list">' + items.map(function (x, i) {
      return '<li><i>' + (i + 1) + '</i>' + art(x, x.artist === undefined ? 'round' : '') + '<span><b>' + esc(x.title || x.name) + '</b><small>' + esc(sub(x)) + '</small></span></li>';
    }).join('') + '</ol>';
  }
  function bars(vals, names, hot) {
    var max = Math.max.apply(null, vals.concat(1));
    return '<div class="wr-bars">' + vals.map(function (v, i) {
      return '<span' + (i === hot ? ' class="hot"' : '') + '><i style="height:' + Math.max(2, v / max * 100) + '%"></i><small>' + esc(names[i]) + '</small></span>';
    }).join('') + '</div>';
  }
  function persona(h) { return h < 5 ? 'Certified night owl 🦉' : h < 11 ? 'Early bird 🌅' : h < 17 ? 'Daytime DJ ☀️' : h < 22 ? 'Evening unwinder 🌆' : 'Late-night listener 🌙'; }

  function build(d) {
    var s = [], when = label(d.period), top = d.topSongs[0], ar = d.topArtists[0];
    // every story has a song: the one it is about where there is one, otherwise the next of your top songs not heard yet in this story
    var used = {};
    function add(hue, html, prefer) {
      var id = prefer && mz.byId.has(prefer) ? prefer : '';
      for (var k = 0; !id && k < d.topSongs.length; k++) if (!used[d.topSongs[k].id] && mz.byId.has(d.topSongs[k].id)) id = d.topSongs[k].id;
      if (!id) id = (d.topSongs[s.length % d.topSongs.length] || {}).id || '';
      used[id] = 1; s.push({ hue: hue, html: html, song: id });
    }
    function byArtist(a) {                                     // their most played song of yours
      var best = null;
      mz.byId.forEach(function (t) { if (mzCredits(t).some(function (c) { return c.id === a.id; }) && (!best || (t.pc || 0) > (best.pc || 0))) best = t; });
      return best && best.f;
    }
    function byAlbum(a) { var al = a && mz.albums.get(a.id); return al && al.tracks.slice().sort(function (x, y) { return (y.pc || 0) - (x.pc || 0); })[0].f; }
    add(285, '<p class="wr-kick">' + esc(day(d.from)) + ' – ' + esc(day(d.to)) + '</p><h1 class="wr-huge">Your<br>' + esc(when) + '<br>Wrapped</h1><p>Let’s see what you had on repeat.</p>');
    add(150, '<p>You listened for</p><h1 class="wr-num">' + num(d.minutes) + '</h1><h2>minutes</h2><p>That’s ' + (d.minutes >= 1440 ? (d.minutes / 1440).toFixed(1) + ' full days' : (d.minutes / 60).toFixed(1) + ' hours') + ' of music, across ' + plural(d.plays, 'play') + '.</p>');
    add(210, '<h1 class="wr-num">' + num(d.songs) + '</h1><h2>different songs</h2><p>from ' + plural(d.artists, 'artist') + ' and ' + plural(d.albums, 'album') + '.' + (d.newArtists ? ' ' + plural(d.newArtists, 'artist') + ' were new to you.' : '') + '</p><div class="wr-note"><small>It all started on ' + esc(day(d.first.date)) + ' with</small><b>' + esc(d.first.title) + '</b><small>' + esc(d.first.artist) + '</small></div>');
    add(20, '<p class="wr-kick">Your top song</p>' + art(top, 'big') + '<h2>' + esc(top.title) + '</h2><p>' + esc(top.artist) + '</p><p class="wr-note">You played it <b>' + plural(top.plays, 'time') + '</b></p>', top.id);
    add(330, '<h2>Your top songs</h2>' + list(d.topSongs.slice(0, 5), function (x) { return x.artist + ' · ' + plural(x.plays, 'play'); }));
    if (ar) {
      add(255, '<p class="wr-kick">Your top artist</p>' + art(ar, 'big round') + '<h2>' + esc(ar.name) + '</h2><p class="wr-note"><b>' + plural(ar.plays, 'play') + '</b></p>', byArtist(ar));
      add(190, '<h2>Your top artists</h2>' + list(d.topArtists, function (x) { return plural(x.plays, 'play'); }));
    }
    if (d.topAlbums.length) add(40, '<h2>Your top albums</h2>' + list(d.topAlbums, function (x) { return x.artist + ' · ' + plural(x.plays, 'play'); }), byAlbum(d.topAlbums[0]));
    if (d.topGenres.length) {
      var gmax = d.topGenres[0].plays;
      add(105, '<h2>Your top genres</h2><div class="wr-genres">' + d.topGenres.map(function (g, i) { return '<div style="--w:' + Math.round(g.plays / gmax * 100) + '%"><b>' + (i + 1) + '. ' + esc(g.name) + '</b><small>' + plural(g.plays, 'play') + '</small></div>'; }).join('') + '</div>');
    }
    add(235, '<p>You listen most around</p><h1 class="wr-num">' + hour(d.peakHour) + '</h1><h2>' + persona(d.peakHour) + '</h2>' + bars(d.hours, d.hours.map(function (_, h) { return h % 6 ? '' : hour(h).replace(' ', ''); }), d.peakHour));
    add(0, '<h2>On repeat</h2>' + art(d.repeat, 'big') + '<p><b>' + esc(d.repeat.title) + '</b><br>' + esc(d.repeat.artist) + '</p><p class="wr-note"><b>' + plural(d.repeat.plays, 'time') + '</b> in one day, ' + esc(day(d.repeat.date)) + '</p>', d.repeat.id);
    add(170, '<p>Your biggest day was</p><h1 class="wr-huge">' + esc(day(d.bigDay.date)) + '</h1><p>' + plural(d.bigDay.plays, 'song') + ' played.</p><div class="wr-note"><small>Longest streak</small><b>' + plural(d.streak, 'day') + ' in a row</b><small>Music on ' + plural(d.activeDays, 'day') + ' in total</small></div>');
    if (d.months.length > 1) {
      var best = 0; d.months.forEach(function (m, i) { if (m.minutes > d.months[best].minutes) best = i; });
      add(300, '<h2>Month by month</h2>' + bars(d.months.map(function (m) { return m.minutes; }), d.months.map(function (m) { return MONTHS[+m.month.slice(5) - 1].slice(0, 3); }), best) + '<p><b>' + MONTHS[+d.months[best].month.slice(5) - 1] + '</b> was your biggest, with ' + num(d.months[best].minutes) + ' minutes.</p>');
    }
    add(275, '<h2>' + esc(when) + ' in a nutshell</h2><div class="wr-sum">' + art(top, 'big') + '<div class="wr-cols"><div><small>Top artists</small>' + d.topArtists.map(function (a, i) { return '<b>' + (i + 1) + ' ' + esc(a.name) + '</b>'; }).join('') +
      '</div><div><small>Top songs</small>' + d.topSongs.slice(0, 5).map(function (x, i) { return '<b>' + (i + 1) + ' ' + esc(x.title) + '</b>'; }).join('') + '</div></div><div class="wr-cols"><div><small>Minutes</small><em>' + num(d.minutes) + '</em></div><div><small>Top genre</small><em>' + esc(d.topGenres[0] ? d.topGenres[0].name : '—') + '</em></div></div></div>' +
      '<div class="wr-btns"><button type="button" data-wr="play">▶ Play my top songs</button><button type="button" data-wr="list">Save as playlist</button><button type="button" data-wr="image">Save image</button></div>', top.id);
    return s;
  }

  function periodsHtml(d) {
    return '<div class="wr-periods">' + d.periods.map(function (p) { return '<button type="button" data-wr="period" data-v="' + p + '"' + (p === d.period ? ' class="on"' : '') + '>' + esc(label(p)) + '</button>'; }).join('') + '</div>';
  }
  // Its own audio element: the queue and position stay as they were, and nothing here counts as a play.
  function sound(id) {
    var a = W.audio; if (!a) return;
    var t = id && mz.byId.get(id);
    if (!t) { a.pause(); return; }
    if (W.song !== id) {
      W.song = id; clearInterval(W.fade); a.volume = 0;
      var from = Math.max(0, Math.min((t.d || 0) * 0.3, (t.d || 0) - 30));          // start a third in, past the intro
      a.src = mzStreamUrl(t) + (from ? '#t=' + Math.floor(from) : '');
      var want = mz.prefs.muted ? 0 : (mz.prefs.vol == null ? 1 : mz.prefs.vol), v = 0;
      W.fade = setInterval(function () { v = Math.min(want, v + want / 8 + 0.001); a.volume = Math.min(1, v); if (v >= want) clearInterval(W.fade); }, 60);
    }
    var p = a.play(); if (p && p.catch) p.catch(function () {});
    var now = W.el.querySelector('.wr-now'); if (now) now.textContent = '♪ ' + t.t + ' · ' + t.ar;
  }
  function show(i) {
    if (!W || !W.slides.length) return;
    W.i = Math.max(0, Math.min(W.slides.length - 1, i));
    var sl = W.slides[W.i], stage = W.el.querySelector('.wr-stage'), last = W.i === W.slides.length - 1;
    W.el.style.setProperty('--wr-h', sl.hue);
    stage.innerHTML = '<div class="wr-slide">' + sl.html + (W.i === 0 || last ? periodsHtml(W.data) : '') + '</div>';
    stage.scrollTop = 0;
    W.el.querySelector('.wr-now').textContent = '';
    sound(sl.song);
    W.el.querySelector('.wr-prog').innerHTML = W.slides.map(function (_, n) { return '<i class="' + (n < W.i ? 'done' : n === W.i ? 'now' : '') + '"><u></u></i>'; }).join('');
    W.left = DUR; run();
  }
  function stop() { if (!W) return; clearTimeout(W.timer); W.timer = 0; }
  function resumeSound() { if (W && W.song && W.audio.paused) { var p = W.audio.play(); if (p && p.catch) p.catch(function () {}); } }
  function run() {                                             // count down the slide; the summary at the end stays
    stop();
    var bar = W.el.querySelector('.wr-prog i.now u'); if (!bar) return;
    if (W.i === W.slides.length - 1) { bar.style.width = '100%'; return; }
    W.t0 = Date.now();
    bar.style.transition = 'none'; bar.style.width = (100 - W.left / DUR * 100) + '%'; void bar.offsetWidth;
    bar.style.transition = 'width ' + W.left + 'ms linear'; bar.style.width = '100%';
    W.timer = setTimeout(function () { show(W.i + 1); }, W.left);
  }
  function hold() {
    if (!W) return;
    W.audio.pause();
    if (!W.timer) return;
    var bar = W.el.querySelector('.wr-prog i.now u');
    W.left = Math.max(400, W.left - (Date.now() - W.t0)); stop();
    if (bar) { bar.style.transition = 'none'; bar.style.width = (100 - W.left / DUR * 100) + '%'; }
  }

  function load(period) {
    stop(); W.slides = []; W.song = ''; W.audio.pause(); W.el.querySelector('.wr-now').textContent = '';
    var stage = W.el.querySelector('.wr-stage'); stage.innerHTML = '<div class="wr-slide"><h2>Wrapping…</h2></div>'; W.el.querySelector('.wr-prog').innerHTML = '';
    var mine = W;
    fetch('/api/music/wrapped' + (period ? '?period=' + encodeURIComponent(period) : '')).then(function (r) { return r.json().then(function (d) { if (!r.ok) throw new Error(d.error || 'failed'); return d; }); }).then(function (d) {
      if (W !== mine) return;
      W.data = d;
      if (!d.plays) { stage.innerHTML = '<div class="wr-slide"><h2>Nothing played in ' + esc(label(d.period)) + '</h2>' + periodsHtml(d) + '</div>'; return; }
      W.slides = build(d); show(0);
    }).catch(function (e) { if (W === mine) stage.innerHTML = '<div class="wr-slide"><h2>Could not make your Wrapped</h2><p>' + esc(e.message) + '</p></div>'; });
  }

  function topTracks() { return W.data.topSongs.map(function (s) { return mz.byId.get(s.id); }).filter(Boolean); }
  function picture() {                                          // the summary as a 1080x1920 picture
    var d = W.data, c = document.createElement('canvas'), x = c.getContext('2d'); c.width = 1080; c.height = 1920;
    var g = x.createLinearGradient(0, 0, 1080, 1920); g.addColorStop(0, 'hsl(285,75%,38%)'); g.addColorStop(1, 'hsl(235,70%,12%)'); x.fillStyle = g; x.fillRect(0, 0, 1080, 1920);
    function text(s, px, y, size, weight, colour, max) {
      x.font = weight + ' ' + size + 'px system-ui, sans-serif'; x.fillStyle = colour || '#fff';
      s = String(s); if (max && x.measureText(s).width > max) { while (s.length > 1 && x.measureText(s + '…').width > max) s = s.slice(0, -1); s += '…'; }
      x.fillText(s, px, y);
    }
    function finish() {
      text(label(d.period) + ' Wrapped', 80, 160, 76, 800);
      text('TOP ARTISTS', 80, 1010, 34, 600, 'rgba(255,255,255,.65)'); text('TOP SONGS', 560, 1010, 34, 600, 'rgba(255,255,255,.65)');
      d.topArtists.forEach(function (a, i) { text((i + 1) + '  ' + a.name, 80, 1085 + i * 70, 40, 700, '#fff', 440); });
      d.topSongs.slice(0, 5).forEach(function (s, i) { text((i + 1) + '  ' + s.title, 560, 1085 + i * 70, 40, 700, '#fff', 440); });
      text('MINUTES', 80, 1540, 34, 600, 'rgba(255,255,255,.65)'); text(num(d.minutes), 80, 1630, 82, 800, '#fff', 440);
      text('TOP GENRE', 560, 1540, 34, 600, 'rgba(255,255,255,.65)'); text(d.topGenres[0] ? d.topGenres[0].name : '—', 560, 1630, 64, 800, '#fff', 440);
      text('recl/\\mr', 80, 1830, 40, 700, 'rgba(255,255,255,.7)');
      c.toBlob(function (b) {
        if (!b) { mzToast('Could not make the picture'); return; }
        var a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = 'wrapped-' + d.period + '.png'; document.body.appendChild(a); a.click(); a.remove();
        setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000); mzToast('Picture saved to your downloads');
      }, 'image/png');
    }
    var img = new Image(), top = d.topSongs[0];
    img.onload = function () { var s = Math.min(img.width, img.height); x.drawImage(img, (img.width - s) / 2, (img.height - s) / 2, s, s, 200, 230, 680, 680); finish(); };
    function letter() {                                         // no cover: a tile with the song's first letter
      x.fillStyle = 'rgba(255,255,255,.14)'; x.fillRect(200, 230, 680, 680);
      x.textAlign = 'center'; text((top.title || '?').charAt(0).toUpperCase(), 540, 660, 260, 800); x.textAlign = 'left'; finish();
    }
    img.onerror = letter;
    if (top.c) img.src = mzCoverUrl(top.c, 640); else letter();
  }

  window.mzWrappedClose = function () {
    if (!W) return;
    stop(); clearInterval(W.fade); W.audio.pause(); W.audio.removeAttribute('src'); W.audio.load();
    if (W.resume && musicAudio) { var p = musicAudio.play(); if (p && p.catch) p.catch(function () {}); }
    W.el.remove(); window.removeEventListener('keydown', onKey, true); window.removeEventListener('popstate', mzWrappedClose); W = null;
  };
  function onKey(e) {
    if (!W) return;
    e.stopPropagation();
    if (e.key === 'Escape') mzWrappedClose();
    else if (e.key === 'ArrowRight' || e.key === ' ') show(W.i + 1);
    else if (e.key === 'ArrowLeft') show(W.i - 1);
    else return;
    e.preventDefault();
  }
  window.mzWrappedOpen = function () {
    if (W) return;
    var el = document.createElement('div'); el.id = 'mz-wrapped'; el.className = 'wr'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', 'Your Wrapped');
    el.innerHTML = '<div class="wr-card"><div class="wr-prog"></div><button type="button" class="wr-x" data-wr="close" aria-label="Close">✕</button><div class="wr-stage"></div><div class="wr-foot"><span class="wr-now"></span><button type="button" data-wr="mute" aria-label="Mute">🔊</button></div></div>';
    document.body.appendChild(el);
    W = { el: el, slides: [], i: 0, timer: 0, left: DUR, audio: new Audio(), song: '', resume: false };
    if (musicAudio && !musicAudio.paused && !mz.remote) { W.resume = true; musicAudio.pause(); }       // what was playing carries on when you close
    var down = 0;
    el.addEventListener('pointerdown', function (e) { if (e.target.closest('button')) return; down = Date.now(); hold(); });
    el.addEventListener('pointercancel', function () { down = 0; if (W) { run(); resumeSound(); } });
    el.addEventListener('pointerup', function (e) {              // a tap: left third goes back, the rest goes on. Holding only pauses.
      if (!down || !W || e.target.closest('button')) return;
      var quick = Date.now() - down < 300; down = 0;
      if (!W.slides.length) return;
      if (!quick) { run(); resumeSound(); return; }
      var r = W.el.querySelector('.wr-card').getBoundingClientRect();
      var back = e.clientX - r.left < r.width / 3;
      if (!back && W.i === W.slides.length - 1) { resumeSound(); return; }
      show(W.i + (back ? -1 : 1));
    });
    el.addEventListener('click', function (e) {
      var b = e.target.closest('[data-wr]'); if (!b || !W) return;
      var a = b.dataset.wr;
      if (a === 'close') mzWrappedClose();
      else if (a === 'period') load(b.dataset.v);
      else if (a === 'mute') { W.audio.muted = !W.audio.muted; b.textContent = W.audio.muted ? '🔇' : '🔊'; b.setAttribute('aria-label', W.audio.muted ? 'Unmute' : 'Mute'); }
      else if (a === 'image') picture();
      else if (a === 'play') { var t = topTracks(); if (t.length) { W.resume = false; mzWrappedClose(); mzPlayList(t, 0); } }
      else if (a === 'list') {
        var ids = topTracks().map(function (x) { return x.f; }); if (!ids.length) return;
        b.disabled = true;
        fetch('/api/music/playlists', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ name: 'Wrapped ' + label(W.data.period), ids: ids }) })
          .then(function (r) { if (!r.ok) throw new Error(); b.textContent = '✓ Playlist saved'; mz.freshNext = true; loadMusic(); })
          .catch(function () { b.disabled = false; mzToast('Could not save the playlist'); });
      }
    });
    window.addEventListener('keydown', onKey, true);
    window.addEventListener('popstate', mzWrappedClose);          // the phone's Back button closes it
    load('');
  };
})();
