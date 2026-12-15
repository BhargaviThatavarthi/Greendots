// GreenDots Construction: small, dependency-free site behaviour (all pages)
(function () {
  "use strict";

  var WHATSAPP_NUMBER = "919884343988";
  var EMAIL = "w2.krishnarealtors@gmail.com";
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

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
    document.querySelectorAll(".gallery").forEach(function (g) {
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
  /* ---------- Our Verticals: pinned scroll scene ---------- */
  document.querySelectorAll("[data-zetr]").forEach(function (scene) {
    var stage = scene.querySelector(".zetr-stage");
    var frames = Array.prototype.slice.call(scene.querySelectorAll(".zetr-frame"));
    var items = Array.prototype.slice.call(scene.querySelectorAll(".zetr-data li"));
    var labels = {};
    scene.querySelectorAll("[data-k]").forEach(function (el) { labels[el.getAttribute("data-k")] = el; });
    var bar = scene.querySelector(".zetr-bar");
    var count = scene.querySelector(".zetr-count b");
    var n = frames.length;
    var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var GLYPHS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789/#*+";
    var current = -1, ticking = false;

    function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
    function ease(t) { return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }

    // letters run through random glyphs, then settle from left to right
    function scramble(el, text) {
      clearInterval(el._zt);
      if (reduce) { el.textContent = text; return; }
      var frame = 0, total = 16;
      el.classList.add("is-scrambling");
      el._zt = setInterval(function () {
        frame++;
        var settled = Math.floor(text.length * frame / total);
        var out = "";
        for (var i = 0; i < text.length; i++) {
          var ch = text.charAt(i);
          out += (i < settled || ch === " " || ch === "·") ? ch : GLYPHS.charAt(Math.floor(Math.random() * GLYPHS.length));
        }
        el.textContent = out;
        if (frame >= total) { clearInterval(el._zt); el.textContent = text; el.classList.remove("is-scrambling"); }
      }, 34);
    }

    function setLabels(i) {
      if (i === current) return;
      current = i;
      var d = items[i].dataset;
      scramble(labels.title, d.title);
      scramble(labels.names, d.names);
      scramble(labels.desc, d.desc);
      scramble(labels.cat, d.cat);
      if (count) count.textContent = (i < 9 ? "0" : "") + (i + 1);
    }

    function render() {
      ticking = false;
      var r = scene.getBoundingClientRect();
      var run = scene.offsetHeight - stage.offsetHeight;
      var p = run > 0 ? clamp(-r.top / run, 0, 1) : 0;
      var f = p * (n - 1);
      var i = Math.min(Math.floor(f), n - 2);
      var t = f - i;
      // each project holds for a moment, then hands over to the next
      var q = i + ease(clamp((t - .3) / .7, 0, 1));
      var vh = window.innerHeight;

      frames.forEach(function (fr, k) {
        var d = q - k, tf, op = 1, fl = "none";
        if (d <= -1) { op = 0; tf = "translate(-50%, " + (-50 + 0) + "%) translateY(" + (.8 * vh) + "px) scale(.78)"; }
        else if (d < 0) {                       // entering from below, growing
          var u = d + 1;
          tf = "translate(-50%, -50%) translateY(" + ((1 - u) * .75 * vh) + "px) scale(" + (.78 + .22 * u) + ")";
        } else if (d < 1) {                     // zooming in and fading under the next one
          tf = "translate(-50%, -50%) translateY(" + (-d * .05 * vh) + "px) scale(" + (1 + .45 * d) + ")";
          fl = "brightness(" + (1 - .6 * d) + ")";
          op = d > .75 ? 1 - (d - .75) / .25 : 1;
        } else { op = 0; tf = "translate(-50%, -50%) scale(1.45)"; }
        fr.style.transform = tf;
        fr.style.opacity = op;
        fr.style.filter = fl;
        fr.style.zIndex = 1 + k;
      });

      setLabels(clamp(Math.round(q), 0, n - 1));
      if (bar) bar.style.setProperty("--zp", (q / (n - 1)).toFixed(3));
    }

    function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(render); } }
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll);
    render();
  });

})();
