// GreenDots Construction: small, dependency-free site behaviour (all pages)
(function () {
  "use strict";

  var WHATSAPP_NUMBER = "919884343988";
  var EMAIL = "w2.krishnarealtors@gmail.com";
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // ---------- Logo intro: the logo starts in the middle of the screen and
  //            glides to its place in the header while the cover fades ----------
  (function () {
    var root = document.documentElement;
    if (!root.classList.contains("logo-intro")) return;
    var logo = document.querySelector(".site-header .brand img");
    function finish() {
      root.classList.remove("logo-intro", "logo-intro-out");
      var f = document.querySelector(".logo-fly"); if (f) f.remove();
    }
    if (!logo) { finish(); return; }
    function run() {
      var r = logo.getBoundingClientRect();
      if (!r.width || !r.height) { finish(); return; }
      var big = Math.min(170, window.innerWidth * .32) / r.height;     // scale in the middle
      var dx = window.innerWidth / 2 - (r.left + r.width / 2);
      var dy = window.innerHeight / 2 - (r.top + r.height / 2);
      var fly = logo.cloneNode(false);
      fly.className = "logo-fly"; fly.alt = "";
      fly.style.cssText = "left:" + r.left + "px;top:" + r.top + "px;width:" + r.width + "px;height:" + r.height + "px";
      document.body.appendChild(fly);
      var mid = "translate(" + dx + "px," + dy + "px) scale(" + big + ")";
      var anim = fly.animate([
        { transform: "translate(" + dx + "px," + dy + "px) scale(" + big * .8 + ")", opacity: 0, offset: 0, easing: "cubic-bezier(.22,1,.36,1)" },
        { transform: mid, opacity: 1, offset: .28 },
        { transform: mid, opacity: 1, offset: .5, easing: "cubic-bezier(.65,0,.25,1)" },
        { transform: "none", opacity: 1, offset: 1 }
      ], { duration: 2100, fill: "both" });
      setTimeout(function () { root.classList.add("logo-intro-out"); }, 1100);   // cover fades while the logo flies
      anim.onfinish = finish;
    }
    if (logo.complete) run(); else { logo.addEventListener("load", run); logo.addEventListener("error", finish); }
    setTimeout(finish, 2800);   // safety net: never leave the cover up (the intro itself takes 2.1s)
  })();

  // ---------- Header shadow ----------
  var header = document.querySelector(".site-header");
  function onScroll() { header.classList.toggle("scrolled", window.scrollY > 8); }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // ---------- Mobile navigation + dropdowns ----------
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  function setNav(open) {
    nav.classList.toggle("open", open);
    toggle.setAttribute("aria-expanded", String(open));
    toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
  }
  toggle.addEventListener("click", function () { setNav(!nav.classList.contains("open")); });
  nav.addEventListener("click", function (e) {
    var a = e.target.closest("a");
    if (a && !a.classList.contains("sub-toggle")) setNav(false);
  });
  nav.querySelectorAll(".sub-toggle").forEach(function (btn) {
    btn.addEventListener("click", function (e) {
      e.preventDefault();
      var li = btn.closest(".has-sub");
      var open = !li.classList.contains("sub-open");
      nav.querySelectorAll(".has-sub").forEach(function (x) { x.classList.remove("sub-open"); x.querySelector(".sub-toggle").setAttribute("aria-expanded", "false"); });
      li.classList.toggle("sub-open", open);
      btn.setAttribute("aria-expanded", String(open));
    });
  });
  document.addEventListener("click", function (e) {
    if (!e.target.closest(".has-sub")) nav.querySelectorAll(".has-sub").forEach(function (x) { x.classList.remove("sub-open"); });
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { setNav(false); nav.querySelectorAll(".has-sub").forEach(function (x) { x.classList.remove("sub-open"); }); }
  });

  // ---------- Highlight the menu item for the section on screen ----------
  if ("IntersectionObserver" in window) {
    var navLinks = {};
    nav.querySelectorAll('a[href^="#"]:not(.btn)').forEach(function (a) { navLinks[a.getAttribute("href").slice(1)] = a; });
    // which menu item each section belongs to
    var owner = { home: "home", welcome: "home", about: "about", verticals: "about", services: "services",
                  projects: "projects", rainbow: "projects", resort: "projects", petrol: "projects",
                  why: "projects", testimonials: "projects", contact: "contact" };
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        var key = owner[e.target.id];
        Object.keys(navLinks).forEach(function (k) {
          var on = k === key;
          navLinks[k].classList.toggle("active", on);
          if (on) navLinks[k].setAttribute("aria-current", "true"); else navLinks[k].removeAttribute("aria-current");
        });
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    Object.keys(owner).forEach(function (id) { var el = document.getElementById(id); if (el) spy.observe(el); });
  }

  // ---------- Scroll reveal ----------
  if ("IntersectionObserver" in window) {
    var revealObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add("visible"); revealObs.unobserve(entry.target); }
      });
    }, { threshold: 0.12 });
    document.querySelectorAll(".reveal").forEach(function (el) { revealObs.observe(el); });
  } else {
    document.documentElement.classList.remove("js");
  }

  // ---------- Hero headline rotator (the two original slider messages) ----------
  var heroTexts = document.querySelectorAll(".hero-text");
  if (heroTexts.length > 1 && !reduceMotion) {
    var ht = 0;
    setInterval(function () {
      if (document.hidden) return;
      heroTexts[ht].classList.remove("active");
      ht = (ht + 1) % heroTexts.length;
      heroTexts[ht].classList.add("active");
      // replay the word-by-word headline animation
      var w = heroTexts[ht].querySelector(".words");
      if (w) { w.classList.remove("in"); void w.offsetWidth; w.classList.add("in"); }
    }, 7000);
  }

  // ---------- Photo slideshow ----------
  var slides = document.querySelectorAll(".hero-slides img");
  if (slides.length > 1 && !reduceMotion) {
    var current = 0;
    setInterval(function () {
      if (document.hidden) return;
      slides[current].classList.remove("active");
      current = (current + 1) % slides.length;
      slides[current].classList.add("active");
    }, 5000);
  }

  // ---------- Process stepper: auto-advances, click a dot to jump ----------
  document.querySelectorAll("[data-process]").forEach(function (proc) {
    var steps = proc.querySelectorAll(".process-step");
    var dots = proc.querySelectorAll(".process-dot");
    var arts = proc.querySelectorAll(".process-art-item");
    var art = proc.querySelector(".process-art");
    var track = proc.querySelector(".process-track");
    var active = 0, timer = null, paused = false;

    function centre(dot) {
      var r = dot.getBoundingClientRect(), pr = proc.getBoundingClientRect();
      return { x: r.left - pr.left + r.width / 2, y: r.top - pr.top + r.height / 2 };
    }
    function layout() {
      var a = centre(dots[0]), b = centre(dots[dots.length - 1]);
      var vertical = Math.abs(b.y - a.y) > Math.abs(b.x - a.x);
      track.style.left = (vertical ? a.x - 1 : a.x) + "px";
      track.style.top = (vertical ? a.y : a.y - 1) + "px";
      track.style.width = vertical ? "2px" : (b.x - a.x) + "px";
      track.style.height = vertical ? (b.y - a.y) + "px" : "2px";
      var c = centre(dots[active]);
      // centre the picture on its dot, but keep it inside the stepper
      var x = c.x - art.offsetWidth / 2;
      x = Math.max(0, Math.min(x, proc.clientWidth - art.offsetWidth));
      art.style.setProperty("--art-x", x + "px");
    }
    function show(i) {
      active = i;
      steps.forEach(function (s, k) {
        s.classList.toggle("is-active", k === i);
        s.classList.toggle("is-done", k < i);
        if (k === i) dots[k].setAttribute("aria-current", "step"); else dots[k].removeAttribute("aria-current");
      });
      arts.forEach(function (a, k) { a.classList.toggle("is-active", k === i); });
      track.style.setProperty("--p", steps.length > 1 ? i / (steps.length - 1) : 0);
      layout();
    }
    function start() {
      if (reduceMotion) return;
      clearInterval(timer);
      timer = setInterval(function () {
        if (!paused && !document.hidden) show((active + 1) % steps.length);
      }, 3200);
    }
    dots.forEach(function (d, k) { d.addEventListener("click", function () { show(k); start(); }); });
    proc.addEventListener("pointerenter", function () { paused = true; });
    proc.addEventListener("pointerleave", function () { paused = false; });
    window.addEventListener("resize", layout);
    show(0);
    // begin cycling once the stepper scrolls into view
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (e, o) {
        if (e[0].isIntersecting) { layout(); setTimeout(layout, 1200); start(); o.disconnect(); }
      }, { threshold: 0.4 }).observe(proc);
    } else { start(); }
  });

  // ---------- Tabs (About page: why choose us / mission / vision) ----------
  document.querySelectorAll(".tabs").forEach(function (tabs) {
    var btns = tabs.querySelectorAll('[role="tab"]');
    function select(btn) {
      btns.forEach(function (b) {
        var on = b === btn;
        b.setAttribute("aria-selected", String(on));
        b.tabIndex = on ? 0 : -1;
        document.getElementById(b.getAttribute("aria-controls")).hidden = !on;
      });
    }
    btns.forEach(function (b, i) {
      b.addEventListener("click", function () { select(b); });
      b.addEventListener("keydown", function (e) {
        var n = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
        if (n) { var t = btns[(i + n + btns.length) % btns.length]; select(t); t.focus(); }
      });
    });
  });

  // ---------- Galleries + lightbox ----------
  var lb = document.getElementById("lightbox");
  if (lb) {
    var lbImg = lb.querySelector("img");
    var lbCap = lb.querySelector("figcaption");
    var lbItems = [], lbIndex = 0, lbReturnFocus = null;
    var showItem = function (i) {
      lbIndex = (i + lbItems.length) % lbItems.length;
      lbImg.src = lbItems[lbIndex][0];
      lbImg.alt = lbItems[lbIndex][1];
      lbCap.textContent = lbItems[lbIndex][1] + "  (" + (lbIndex + 1) + " / " + lbItems.length + ")";
      var multi = lbItems.length > 1;
      lb.querySelector(".lb-prev").hidden = !multi;
      lb.querySelector(".lb-next").hidden = !multi;
    };
    var openLightbox = function (items, i) {
      lbItems = items; lbReturnFocus = document.activeElement;
      showItem(i);
      lb.hidden = false; document.body.classList.add("lb-open");
      lb.querySelector(".lb-close").focus();
    };
    var closeLightbox = function () {
      lb.hidden = true; document.body.classList.remove("lb-open");
      if (lbReturnFocus) lbReturnFocus.focus();
    };
    document.querySelectorAll(".gallery, .fw-cards").forEach(function (g) {
      var items = [];
      g.querySelectorAll("img").forEach(function (img, i) {
        items.push([img.getAttribute("data-full") || img.getAttribute("src"), img.alt]);
        img.closest("button").addEventListener("click", function () { openLightbox(items, i); });
      });
    });
    lb.querySelector(".lb-close").addEventListener("click", closeLightbox);
    lb.querySelector(".lb-prev").addEventListener("click", function () { showItem(lbIndex - 1); });
    lb.querySelector(".lb-next").addEventListener("click", function () { showItem(lbIndex + 1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) closeLightbox(); });
    document.addEventListener("keydown", function (e) {
      if (lb.hidden) return;
      if (e.key === "Escape") closeLightbox();
      else if (e.key === "ArrowLeft") showItem(lbIndex - 1);
      else if (e.key === "ArrowRight") showItem(lbIndex + 1);
      else if (e.key === "Tab") {
        var btns = Array.prototype.filter.call(lb.querySelectorAll("button"), function (b) { return !b.hidden; });
        var idx = btns.indexOf(document.activeElement);
        e.preventDefault();
        btns[(idx + (e.shiftKey ? -1 : 1) + btns.length) % btns.length].focus();
      }
    });
    var touchX = null;
    lb.addEventListener("touchstart", function (e) { touchX = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener("touchend", function (e) {
      if (touchX === null) return;
      var dx = e.changedTouches[0].clientX - touchX;
      if (Math.abs(dx) > 50) showItem(lbIndex + (dx < 0 ? 1 : -1));
      touchX = null;
    });
  }

  // ---------- Enquiry forms: send by WhatsApp or email ----------
  // There is no server here, so the enquiry opens in WhatsApp or the visitor's
  // email app, already filled in. To store enquiries, connect a form service.
  document.querySelectorAll(".enquiry-form").forEach(function (form) {
    var f = form.elements;
    var note = form.querySelector(".form-note");
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var channel = (e.submitter && e.submitter.value) || "whatsapp";
      var name = f.name.value.trim();
      var phone = f.phone.value.trim();
      var errors = [];
      f.name.classList.toggle("invalid", !name);
      if (!name) errors.push("your name");
      var phoneOk = /^[0-9+\s-]{10,15}$/.test(phone);
      f.phone.classList.toggle("invalid", !phoneOk);
      if (!phoneOk) errors.push("a valid contact number");
      if (errors.length) {
        note.textContent = "Please enter " + errors.join(" and ") + ".";
        note.className = "form-note error";
        return;
      }
      var lines = [
        "Hello GreenDots, I'd like to enquire about a project.",
        "Name: " + name,
        "Contact number: " + phone,
        f.email.value.trim() ? "Email: " + f.email.value.trim() : "",
        f.message.value.trim() ? "Message: " + f.message.value.trim() : ""
      ].filter(Boolean);
      var text = lines.join("\n");
      if (channel === "email") {
        window.location.href = "mailto:" + EMAIL + "?subject=" + encodeURIComponent("Enquiry from " + name) + "&body=" + encodeURIComponent(text);
        note.textContent = "Thank You. Your email app has opened with your message. Press Send to reach us.";
      } else {
        window.open("https://wa.me/" + WHATSAPP_NUMBER + "?text=" + encodeURIComponent(text), "_blank", "noopener");
        note.textContent = "Thank You. WhatsApp has opened with your message. Tap Send to reach us.";
      }
      note.className = "form-note";
      form.reset();
    });
  });
  /* ---------- Our Verticals: pick a company group, its drawing sketches itself ---------- */
  document.querySelectorAll("[data-verts]").forEach(function (root) {
    var list = root.querySelector(".verts-tabs");
    var tabs = Array.prototype.slice.call(root.querySelectorAll(".verts-tab"));
    var panels = Array.prototype.slice.call(root.querySelectorAll(".verts-panel"));
    var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var current = 0, started = false, onScreen = false, hovering = false, focused = false;

    // Prepare the drawings: every line gets length 1 and its own start time
    panels.forEach(function (panel) {
      var shapes = panel.querySelectorAll(".verts-art svg > *");
      var step = Math.min(0.09, 1.4 / shapes.length);
      shapes.forEach(function (el, i) {
        if (el.hasAttribute("stroke-dasharray")) el.classList.add("is-dashed");
        else el.setAttribute("pathLength", "1");
        el.style.setProperty("--d", (i * step).toFixed(2) + "s");
      });
    });

    function show(i) {
      current = (i + tabs.length) % tabs.length;
      tabs.forEach(function (tab, k) {
        var on = k === current;
        tab.classList.toggle("active", on);
        tab.setAttribute("aria-selected", on ? "true" : "false");
        tab.tabIndex = on ? 0 : -1;
        panels[k].classList.toggle("active", on);
        // the outgoing drawing stays complete while it fades away
        panels[k].classList.toggle("drawing", on);
      });
      // keep the active pill in view on small screens (scrolls the row, not the page)
      if (list.scrollWidth > list.clientWidth) {
        var tab = tabs[current];
        list.scrollTo({ left: tab.offsetLeft - (list.clientWidth - tab.offsetWidth) / 2, behavior: reduce ? "auto" : "smooth" });
      }
    }
    function updatePause() { root.classList.toggle("is-paused", !onScreen || hovering || focused); }
    function stopAuto() { root.classList.remove("is-auto"); }

    tabs.forEach(function (tab, i) {
      tab.tabIndex = i === 0 ? 0 : -1;
      // Once a visitor chooses for themselves, stop moving on automatically
      tab.addEventListener("click", function () { stopAuto(); if (i !== current) show(i); });
      tab.querySelector(".verts-progress").addEventListener("animationend", function () { show(current + 1); });
    });
    list.addEventListener("keydown", function (e) {
      var to = { ArrowDown: current + 1, ArrowRight: current + 1, ArrowUp: current - 1, ArrowLeft: current - 1, Home: 0, End: tabs.length - 1 }[e.key];
      if (to === undefined) return;
      e.preventDefault();
      stopAuto();
      show(to);
      tabs[current].focus();
    });

    var body = root.querySelector(".verts-body");
    body.addEventListener("pointerenter", function (e) { if (e.pointerType === "mouse") { hovering = true; updatePause(); } });
    body.addEventListener("pointerleave", function () { hovering = false; updatePause(); });
    list.addEventListener("focusin", function (e) { focused = e.target.matches(":focus-visible"); updatePause(); });
    list.addEventListener("focusout", function () { focused = false; updatePause(); });

    function enter() {
      if (started) return;
      started = true;
      if (!reduce) root.classList.add("is-auto");
      show(current);
    }
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (entries) {
        onScreen = entries[entries.length - 1].isIntersecting;
        updatePause();
        if (onScreen) enter();
      }, { threshold: 0.35 }).observe(body);
    } else { onScreen = true; enter(); }
  });

  /* ---------- Why choose us / mission / vision ----------
     One slot: each item pops up in turn (camera-iris intro on the photo, then
     the text), holds, and hands over to the next on its own, every 8s,
     while the section is on screen (the tabs can also jump straight to one). */
  document.querySelectorAll("[data-popseq]").forEach(function (wrap) {
    var cards = Array.prototype.slice.call(wrap.querySelectorAll(".pop-card"));
    var tabs = Array.prototype.slice.call(wrap.querySelectorAll(".pop-tab"));
    var CYCLE = 8000;                       // intro ~4s + time to read
    var current = -1, timer = null, startedAt = 0, remaining = CYCLE;
    var inView = false;
    wrap.style.setProperty("--cycle", CYCLE + "ms");

    function show(i) {
      i = (i + cards.length) % cards.length;
      if (i === current) return;
      var prev = cards[current];
      if (prev) {
        prev.classList.remove("is-active");
        setTimeout(function () {
          if (!prev.classList.contains("is-active")) prev.classList.remove("is-in", "iris-run");
        }, 550);
      }
      var card = cards[i];
      card.classList.remove("is-in", "iris-run");
      void card.offsetWidth;                // restart its animations from the start
      card.classList.add("is-active", "is-in", "iris-run");
      cards.forEach(function (c, k) { c.setAttribute("aria-hidden", k === i ? "false" : "true"); });
      tabs.forEach(function (t, k) { t.setAttribute("aria-pressed", k === i ? "true" : "false"); });
      current = i;
      remaining = CYCLE;
      schedule();
    }
    function schedule() {
      clearTimeout(timer); timer = null;
      if (!inView) return;
      startedAt = Date.now();
      timer = setTimeout(function () { show(current + 1); }, remaining);
    }
    function pause() {
      if (timer) { remaining = Math.max(400, remaining - (Date.now() - startedAt)); clearTimeout(timer); timer = null; }
      wrap.classList.add("is-paused");
    }
    function resume() {
      if (!inView) return;
      wrap.classList.remove("is-paused");
      schedule();
    }

    tabs.forEach(function (t) {
      t.addEventListener("click", function () { show(+t.getAttribute("data-go")); });
    });

    function enter() { inView = true; if (current < 0) show(0); else resume(); }
    function leave() { inView = false; pause(); }
    if (!("IntersectionObserver" in window)) { enter(); return; }
    new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) enter(); else leave(); });
    }, { threshold: .3 }).observe(wrap);
  });

  /* ---------- Services: spotlight follows the cursor ---------- */
  document.querySelectorAll("[data-svc] .svc-card").forEach(function (card) {
    card.addEventListener("pointermove", function (e) {
      var r = card.getBoundingClientRect();
      card.style.setProperty("--mx", (e.clientX - r.left) + "px");
      card.style.setProperty("--my", (e.clientY - r.top) + "px");
    });
  });

  /* ---------- Feature works: Limoncello Polaroid intro + continuous fluted-glass scroll ---------- */
  document.querySelectorAll("[data-fw]").forEach(function (root) {
    var slidesMeta = [
      { cat: "all", kicker: "01 \u00b7 4 Projects", title: "All Projects", sub: "Complete portfolio across residences, resorts, interiors & renovations." },
      { cat: "interior", kicker: "02 \u00b7 1 Project", title: "Interior Design", sub: "Warm architectural lighting and refined apartment living spaces." },
      { cat: "building", kicker: "03 \u00b7 2 Projects", title: "Building", sub: "Resort entrance and Rainbow Nagar Apartment evening architecture." },
      { cat: "construction", kicker: "04 \u00b7 3 Projects", title: "Construction", sub: "Resort and Rainbow Nagar residential builds executed end to end." },
      { cat: "renovate", kicker: "05 \u00b7 2 Projects", title: "Renovate", sub: "Resort entrance and Rainbow Nagar day elevation upgrades." }
    ];

    var photos = Array.prototype.slice.call(root.querySelectorAll(".fw-photo"));
    var flutesWrap = root.querySelector(".fw-flutes");
    var elvs = Array.prototype.slice.call(root.querySelectorAll(".fw-elv"));
    var caption = root.querySelector(".fw-caption");
    var kickerEl = root.querySelector(".fw-kicker-text");
    var titleEl = root.querySelector(".fw-title-text");
    var subEl = root.querySelector(".fw-sub-text");

    // Populate vertical fluted-glass ribs (28 columns) with center-out staggered delays
    var FLUTES = 28;
    var mid = (FLUTES - 1) / 2;
    if (flutesWrap && !flutesWrap.children.length) {
      for (var f = 0; f < FLUTES; f++) {
        var flute = document.createElement("span");
        flute.className = "fw-flute";
        var dist = Math.abs(f - mid);
        flute.style.setProperty("--fd-in", Math.round(dist * 14) + "ms");
        flute.style.setProperty("--fd-out", Math.round(dist * 18) + "ms");
        flutesWrap.appendChild(flute);
      }
    }

    var current = 0;
    var inView = false;
    var introDone = reduceMotion;
    var cycleTimer = null;
    var timers = [];

    function clearTimers() {
      while (timers.length) clearTimeout(timers.pop());
    }

    function syncControls(idx) {
      elvs.forEach(function (e, i) {
        e.classList.toggle("is-active", i === idx);
        e.setAttribute("aria-pressed", i === idx ? "true" : "false");
      });
    }

    function setCaption(idx, animate) {
      var meta = slidesMeta[idx];
      kickerEl.textContent = meta.kicker;
      titleEl.textContent = meta.title;
      subEl.textContent = meta.sub;
      if (animate) {
        caption.classList.remove("is-swapping");
        void caption.offsetWidth;
        caption.classList.add("is-swapping");
      }
    }

    function clearSlideClasses() {
      photos.forEach(function (p) {
        p.classList.remove("is-gliding-in", "is-gliding-out", "is-gliding-in-down", "is-gliding-out-down");
      });
    }

    function goTo(idx, wrapForward) {
      idx = (idx + photos.length) % photos.length;
      if (idx === current) return;
      var prev = current;
      var forward = wrapForward ? true : idx > prev;
      current = idx;
      syncControls(idx);

      if (reduceMotion) {
        photos.forEach(function (p, i) { p.classList.toggle("is-active", i === idx); });
        setCaption(idx, false);
        return;
      }

      clearTimers();
      clearSlideClasses();
      photos.forEach(function (p, i) { p.classList.toggle("is-active", i === prev); });

      // Phase 1: Vertical fluted-glass curtain sweeps across
      if (flutesWrap) flutesWrap.classList.add("is-curtain-on");

      // Phase 2: Behind the fluted glass, slides & title glide vertically like an elevator
      timers.push(setTimeout(function () {
        var outCls = forward ? "is-gliding-out" : "is-gliding-out-down";
        var inCls = forward ? "is-gliding-in" : "is-gliding-in-down";
        photos[prev].classList.remove("is-active");
        photos[prev].classList.add(outCls);
        photos[idx].classList.add(inCls);
        setCaption(idx, true);
      }, 220));

      // Phase 3: Flutes dissolve center-out to reveal the next category and its exact images
      timers.push(setTimeout(function () {
        if (flutesWrap) flutesWrap.classList.remove("is-curtain-on");
      }, 580));

      timers.push(setTimeout(function () {
        clearSlideClasses();
        photos.forEach(function (p, i) { p.classList.toggle("is-active", i === idx); });
      }, 980));
    }

    function schedule() {
      clearTimeout(cycleTimer);
      if (reduceMotion || !inView || !introDone) return;
      cycleTimer = setTimeout(function () {
        if (!document.hidden && !document.body.classList.contains("lb-open")) {
          goTo(current + 1, current === photos.length - 1);
        }
        schedule();
      }, 3800);
    }

    function jumpTo(idx) {
      goTo(idx, false);
      schedule();
    }

    elvs.forEach(function (el) {
      el.addEventListener("click", function () { jumpTo(+el.getAttribute("data-fw-idx")); });
    });

    function runIntro() {
      if (introDone) { schedule(); return; }
      root.classList.add("is-entered");
      setTimeout(function () { root.classList.add("is-expanding"); }, 950);
      setTimeout(function () {
        root.classList.add("is-intro-done");
        introDone = true;
        schedule();
      }, 1700);
    }

    syncControls(0);

    if (reduceMotion || !("IntersectionObserver" in window)) {
      root.classList.add("is-intro-done");
      introDone = true;
      return;
    }

    new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        inView = e.isIntersecting;
        if (inView) {
          if (!introDone) runIntro();
          else schedule();
        } else {
          clearTimeout(cycleTimer);
        }
      });
    }, { threshold: 0.28 }).observe(root);
  });

  /* ---------- Feature works: dot-grid background ----------
     A fine grid of faint dots. Dots swell and darken near the pointer, and a
     soft ring wave pulses out from a random spot every few seconds. */
  document.querySelectorAll(".dot-bg").forEach(function (sec) {
    var cv = sec.querySelector(".dot-field");
    if (!cv || !cv.getContext) return;
    var ctx = cv.getContext("2d");
    var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var GAP = 24, BASE = 1.1, GROW = 3.4, REACH = 150;
    var W = 0, H = 0, dpr = 1, mouse = null, ripples = [], raf = 0, visible = false, lastSpawn = 0;

    function size() {
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      W = sec.clientWidth; H = sec.clientHeight;
      cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      draw(performance.now());
    }
    function draw(now) {
      ctx.clearRect(0, 0, W, H);
      ripples = ripples.filter(function (r) { return now - r.t < 2600; });
      var ox = (W % GAP) / 2, oy = (H % GAP) / 2;
      for (var y = oy; y <= H; y += GAP) {
        for (var x = ox; x <= W; x += GAP) {
          var f = 0;
          if (mouse) {
            var dx = x - mouse.x, dy = y - mouse.y, d = Math.sqrt(dx * dx + dy * dy);
            if (d < REACH) f = 1 - d / REACH;
          }
          for (var i = 0; i < ripples.length; i++) {
            var rp = ripples[i], age = (now - rp.t) / 2600;
            var R = age * 360, rx = x - rp.x, ry = y - rp.y, rd = Math.sqrt(rx * rx + ry * ry);
            var band = Math.exp(-Math.pow((rd - R) / 26, 2)) * (1 - age);
            if (band > f) f = band;
          }
          var r = BASE + GROW * f * f;
          ctx.fillStyle = "rgba(22, 101, 52, " + (0.16 + 0.62 * f).toFixed(3) + ")";
          ctx.beginPath(); ctx.arc(x, y, r, 0, 6.2832); ctx.fill();
        }
      }
    }
    function loop(now) {
      raf = 0;
      if (!visible) return;
      if (!reduce && now - lastSpawn > 3200) {
        lastSpawn = now;
        ripples.push({ x: W * (.15 + Math.random() * .7), y: H * (.1 + Math.random() * .8), t: now });
      }
      draw(now);
      if (!reduce) raf = requestAnimationFrame(loop);
    }
    function kick() { if (!raf && visible) raf = requestAnimationFrame(loop); }

    sec.addEventListener("pointermove", function (e) {
      var r = sec.getBoundingClientRect();
      mouse = { x: e.clientX - r.left, y: e.clientY - r.top };
      kick();
    });
    sec.addEventListener("pointerleave", function () { mouse = null; kick(); });
    window.addEventListener("resize", size);
    if ("ResizeObserver" in window) new ResizeObserver(size).observe(sec);
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (es) {
        visible = es[0].isIntersecting;
        if (visible) kick(); else if (raf) { cancelAnimationFrame(raf); raf = 0; }
      }).observe(sec);
    } else { visible = true; }
    size(); kick();
  });

  /* ---------- Welcome: isometric tile field ----------
     Faint diamond tiles; patches rise into 3D blocks and settle back as a few
     slow "build zones" drift across the field. Tiles near the pointer rise too. */
  document.querySelectorAll(".iso-bg").forEach(function (sec) {
    var cv = sec.querySelector(".iso-field");
    if (!cv || !cv.getContext) return;
    var ctx = cv.getContext("2d");
    var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var TW = 52, TH = 26, LIFT = 15;               // tile width/height on screen, block height
    var W = 0, H = 0, dpr = 1, tiles = [], raf = 0, visible = false, mouse = null, t0 = performance.now();

    function hash(i, j) { var n = Math.sin(i * 127.1 + j * 311.7) * 43758.5453; return n - Math.floor(n); }

    function build() {
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      W = cv.clientWidth; H = cv.clientHeight;
      cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      tiles = [];
      var N = Math.ceil((W + H * 2) / TW) + 2;
      for (var i = -2; i < N; i++) {
        for (var j = -N; j < N; j++) {
          var x = W * .55 + (i - j) * TW / 2, y = -H * .35 + (i + j) * TH / 2;
          if (x < -TW || x > W + TW || y < -TH * 2 || y > H + TH) continue;
          // denser toward the right and top, scattered toward the left
          var bias = Math.min(1, Math.max(0, x / W * 1.3 - .1));
          var present = hash(i, j) < .12 + bias * .58;
          tiles.push({ i: i, j: j, x: x, y: y, present: present, v: 0, seed: hash(j, i) });
        }
      }
      tiles.sort(function (a, b) { return (a.i + a.j) - (b.i + b.j) || a.x - b.x; });
      frame(performance.now(), true);
    }

    // a few slow-moving zones (in tile coordinates) where blocks are "built"
    function zones(t) {
      var s = t / 1000, c = W * .55, list = [];
      var paths = [[.62, .35, .17, .13, .7], [.8, .62, .12, .19, .9], [.45, .7, .2, .1, .55]];
      for (var k = 0; k < paths.length; k++) {
        var p = paths[k];
        list.push({ x: W * (p[0] + p[2] * Math.sin(s * .21 * p[4] + k * 2.1)),
                    y: H * (p[1] + p[3] * Math.cos(s * .17 * p[4] + k * 1.3)),
                    r: 95 + 35 * Math.sin(s * .3 + k) });
      }
      if (mouse) list.push({ x: mouse.x, y: mouse.y, r: 80 });
      return list;
    }

    function block(x, y, v, alpha) {
      var hw = TW / 2, hh = TH / 2, lift = LIFT * v, ty = y - lift;
      ctx.lineWidth = 1;
      if (v > .02) {
        // left side
        ctx.beginPath(); ctx.moveTo(x - hw, ty); ctx.lineTo(x, ty + hh); ctx.lineTo(x, y + hh); ctx.lineTo(x - hw, y); ctx.closePath();
        ctx.fillStyle = "rgba(214, 228, 210," + alpha + ")"; ctx.fill();
        ctx.strokeStyle = "rgba(31, 74, 45," + (.55 * alpha) + ")"; ctx.stroke();
        // right side
        ctx.beginPath(); ctx.moveTo(x + hw, ty); ctx.lineTo(x, ty + hh); ctx.lineTo(x, y + hh); ctx.lineTo(x + hw, y); ctx.closePath();
        ctx.fillStyle = "rgba(236, 243, 232," + alpha + ")"; ctx.fill(); ctx.stroke();
      }
      // top face
      ctx.beginPath(); ctx.moveTo(x, ty - hh); ctx.lineTo(x + hw, ty); ctx.lineTo(x, ty + hh); ctx.lineTo(x - hw, ty); ctx.closePath();
      var g = Math.min(1, v);
      ctx.fillStyle = "rgba(" + Math.round(226 - 92 * g) + "," + Math.round(236 - 34 * g) + "," + Math.round(222 - 84 * g) + "," + alpha + ")";
      ctx.fill();
      ctx.strokeStyle = v > .02 ? "rgba(31, 74, 45," + (.6 * alpha) + ")" : "rgba(120, 150, 125," + (.35 * alpha) + ")";
      ctx.stroke();
    }

    function frame(now, still) {
      ctx.clearRect(0, 0, W, H);
      var zs = zones(reduce ? 0 : now - t0);
      for (var k = 0; k < tiles.length; k++) {
        var tl = tiles[k];
        if (!tl.present) {
          ctx.fillStyle = "rgba(90, 120, 95, .35)";
          ctx.beginPath(); ctx.arc(tl.x, tl.y, 1, 0, 6.2832); ctx.fill();
          continue;
        }
        var f = 0;
        for (var z = 0; z < zs.length; z++) {
          var dx = (tl.x - zs[z].x), dy = (tl.y - zs[z].y) * 1.7, d = Math.sqrt(dx * dx + dy * dy);
          var inf = 1 - d / zs[z].r; if (inf > f) f = inf;
        }
        var target = f > .12 + tl.seed * .25 ? 1 : 0;    // blocky: a tile is either up or down
        tl.v = still ? target : tl.v + (target - tl.v) * .12;
        block(tl.x, tl.y, tl.v, .3 + .7 * Math.min(1, tl.v + .1));
      }
    }

    function loop(now) {
      raf = 0;
      if (!visible) return;
      frame(now, reduce);
      if (!reduce) raf = requestAnimationFrame(loop);
    }
    function kick() { if (!raf && visible) raf = requestAnimationFrame(loop); }

    sec.addEventListener("pointermove", function (e) {
      var r = cv.getBoundingClientRect();
      var x = e.clientX - r.left, y = e.clientY - r.top;
      mouse = (x >= 0 && y >= 0 && x <= W && y <= H) ? { x: x, y: y } : null;
      kick();
    });
    sec.addEventListener("pointerleave", function () { mouse = null; kick(); });
    window.addEventListener("resize", build);
    if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (es) {
        visible = es[0].isIntersecting;
        if (visible) kick(); else if (raf) { cancelAnimationFrame(raf); raf = 0; }
      }).observe(sec);
    } else { visible = true; }
    build(); kick();
  });

})();
