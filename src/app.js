(function(){
  "use strict";
  var $ = function(s, r){ return (r || document).querySelector(s); };
  var $$ = function(s, r){ return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---------- Review notes on or off ---------- */
  var toggle = $("#notesToggle");
  toggle.addEventListener("click", function(){
    var off = document.body.classList.toggle("notes-off");
    toggle.setAttribute("aria-pressed", String(!off));
    toggle.textContent = "Review notes: " + (off ? "off" : "on");
  });

  /* ---------- Toast for actions the mock does not perform ---------- */
  var toast = $("#toast"), toastTimer;
  function say(msg){
    toast.textContent = msg;
    toast.classList.add("on");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function(){ toast.classList.remove("on"); }, 4500);
  }

  /* ---------- Page list ---------- */
  var dlg = $("#sitemap");
  $("#pagesBtn").addEventListener("click", function(){
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute("open", "");
  });
  $("#pagesClose").addEventListener("click", function(){ dlg.close ? dlg.close() : dlg.removeAttribute("open"); });
  dlg.addEventListener("click", function(e){ if (e.target === dlg && dlg.close) dlg.close(); });

  /* ---------- Router: every page is a .view in this one file ---------- */
  var views = {};
  $$(".view").forEach(function(v){ views[v.getAttribute("data-route")] = v; });
  var current = "home";
  var flow = { resize: function(){} };

  function parse(hash){
    var m = /^#\/([^:]*)(?::(.+))?$/.exec(hash || "");
    return m ? { route: m[1].replace(/\/$/, "") || "home", anchor: m[2] } : null;
  }
  function show(route, anchor, push){
    if (!views[route]) route = "home";
    var changed = route !== current;
    Object.keys(views).forEach(function(k){ views[k].hidden = k !== route; });
    current = route;
    var v = views[route];
    document.title = v.getAttribute("data-title");
    var section = v.getAttribute("data-section");
    $$(".site-nav a").forEach(function(a){
      if (section && a.getAttribute("data-nav") === section) a.setAttribute("aria-current", "page");
      else a.removeAttribute("aria-current");
    });
    $("#tplName").textContent = v.getAttribute("data-template");
    if (push){
      try { history.pushState(null, "", "#/" + (route === "home" ? "" : route) + (anchor ? ":" + anchor : "")); } catch (err) {}
    }
    if (route === "home") flow.resize();
    var target = anchor && document.getElementById(anchor);
    if (target) target.scrollIntoView({ behavior: changed ? "auto" : "smooth", block: "start" });
    else window.scrollTo(0, 0);
    if (changed){
      var h = $("h1", v);
      if (h){ h.setAttribute("tabindex", "-1"); h.focus({ preventScroll: true }); }
    }
  }
  document.addEventListener("click", function(e){
    var mock = e.target.closest("[data-mock]");
    if (mock){ e.preventDefault(); say(mock.getAttribute("data-mock")); return; }
    if (e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var a = e.target.closest('a[href^="#/"]');
    if (!a) return;
    var r = parse(a.getAttribute("href"));
    if (!r) return;
    e.preventDefault();
    if (dlg.open && dlg.close) dlg.close();
    show(r.route, r.anchor, true);
  });
  window.addEventListener("popstate", function(){
    var r = parse(location.hash) || { route: "home" };
    show(r.route, r.anchor, false);
  });

  /* ---------- Pillar filters (one per grid). "run" items sit under all three pillars. ---------- */
  $$(".filter-scope").forEach(function(scope){
    var buttons = $$(".filters button", scope), cards = $$("[data-theme]", scope);
    buttons.forEach(function(b){
      b.addEventListener("click", function(){
        var theme = b.getAttribute("data-filter");
        buttons.forEach(function(x){ x.setAttribute("aria-pressed", String(x === b)); });
        cards.forEach(function(c){
          var t = c.getAttribute("data-theme");
          c.hidden = !(theme === "all" || t === theme || t === "run");
        });
      });
    });
  });

  /* ---------- Role tabs: click, or arrow keys along the tab list ---------- */
  $$("[data-tabs]").forEach(function(box){
    var tabs = $$('[role="tab"]', box);
    function pick(tab, focus){
      tabs.forEach(function(t){
        var on = t === tab;
        t.setAttribute("aria-selected", String(on));
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
      });
      if (focus) tab.focus();
    }
    tabs.forEach(function(tab, i){
      tab.addEventListener("click", function(){ pick(tab, false); });
      tab.addEventListener("keydown", function(e){
        var n = tabs.length, to = -1;
        if (e.key === "ArrowRight" || e.key === "ArrowDown") to = (i + 1) % n;
        else if (e.key === "ArrowLeft" || e.key === "ArrowUp") to = (i + n - 1) % n;
        else if (e.key === "Home") to = 0;
        else if (e.key === "End") to = n - 1;
        if (to < 0) return;
        e.preventDefault();
        pick(tabs[to], true);
      });
    });
  });

  /* ---------- Forms: mock validation, nothing is sent ---------- */
  $$("form[data-form]").forEach(function(form){
    form.addEventListener("submit", function(e){
      e.preventDefault();
      var ok = true, first = null;
      $$("[required]", form).forEach(function(el){
        var err = document.getElementById(el.id + "-err");
        var val = el.value.trim();
        var bad = !val || (el.type === "email" && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(val));
        el.setAttribute("aria-invalid", String(bad));
        if (err) err.textContent = bad ? el.getAttribute("data-err") : "";
        if (bad){ ok = false; first = first || el; }
      });
      if (!ok){ first.focus(); return; }
      var name = $('[name="firstname"]', form).value.trim();
      var next = form.getAttribute("data-next");
      if (next){ form.reset(); show(next, null, true); return; }
      var box = document.createElement("div");
      box.className = "thanks";
      box.setAttribute("role", "status");
      var h = document.createElement("h3"); h.textContent = "Thanks, " + name + ".";
      var p = document.createElement("p"); p.textContent = form.getAttribute("data-thanks") + " This is a mock, so nothing was sent or stored.";
      var back = document.createElement("a"); back.className = "link-arrow"; back.href = "#/foundation"; back.textContent = "Explore the foundation";
      box.appendChild(h); box.appendChild(p); box.appendChild(back);
      form.replaceWith(box);
    });
  });

  /* ---------- Home hero flow lines: NTT DATA blue running into ServiceNow green ---------- */
  (function(){
    var canvas = $("#flow");
    if (!canvas) return;
    var ctx = canvas.getContext("2d");
    var lines = [], seed = 11, phase = 0, raf = 0, visible = false, w = 0, h = 0;
    function rnd(){ seed = (seed * 16807) % 2147483647; return seed / 2147483647; }
    for (var i = 0; i < 64; i++){
      lines.push({ y: .3 + rnd() * .95, amp: 14 + rnd() * 80, f: .55 + rnd() * 1.5, ph: rnd() * 6.283, rise: .2 + rnd() * .6, a: .05 + rnd() * .24, sp: .4 + rnd() * .9 });
    }
    function size(){
      var r = canvas.getBoundingClientRect(), d = Math.min(window.devicePixelRatio || 1, 2);
      w = r.width; h = r.height;
      if (!w || !h) return;
      canvas.width = Math.round(w * d); canvas.height = Math.round(h * d);
      ctx.setTransform(d, 0, 0, d, 0, 0);
    }
    function draw(){
      if (!w || !h) return;
      ctx.clearRect(0, 0, w, h);
      var g = ctx.createLinearGradient(0, 0, w, 0);
      g.addColorStop(0, "#0072BC"); g.addColorStop(.55, "#19A3FC"); g.addColorStop(1, "#62D84E");
      ctx.strokeStyle = g; ctx.lineWidth = 1.1;
      for (var k = 0; k < lines.length; k++){
        var L = lines[k];
        ctx.globalAlpha = L.a;
        ctx.beginPath();
        for (var x = -10; x <= w + 10; x += 8){
          var t = x / w;
          var y = h * L.y - h * L.rise * t * t + Math.sin(t * L.f * 6.283 + L.ph + phase * L.sp) * L.amp * (.25 + t);
          if (x === -10) ctx.moveTo(x, y); else ctx.lineTo(x, y);
        }
        ctx.stroke();
      }
      ctx.globalAlpha = 1;
    }
    function tick(){ phase += .004; draw(); raf = visible ? requestAnimationFrame(tick) : 0; }
    flow.resize = function(){ size(); draw(); };
    flow.resize();
    var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (!still && "IntersectionObserver" in window){
      new IntersectionObserver(function(en){
        visible = en[0].isIntersecting;
        if (visible && !raf) raf = requestAnimationFrame(tick);
      }).observe(canvas);
    }
    var to;
    window.addEventListener("resize", function(){ clearTimeout(to); to = setTimeout(flow.resize, 150); });
  })();

  /* ---------- Open on the page named in the address, if any ---------- */
  var first = parse(location.hash);
  if (first) show(first.route, first.anchor, false);
})();
