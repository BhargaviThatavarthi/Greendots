// GreenDots: Framer-style motion layer (no libraries).
// Runs before main.js; main.js adds the "visible" class to .reveal elements.
(function () {
  "use strict";

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  // Background video: pause it for visitors who prefer less motion, and
  // pause it while it is off screen to save battery.
  var heroVideo = document.querySelector(".hero-bg");
  if (heroVideo) {
    if (reduceMotion) {
      heroVideo.removeAttribute("autoplay");
      heroVideo.pause();
    } else if ("IntersectionObserver" in window) {
      new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (e.isIntersecting) { var p = heroVideo.play(); if (p && p.catch) p.catch(function () {}); }
          else heroVideo.pause();
        });
      }).observe(heroVideo);
    }
  }

  if (reduceMotion) { document.documentElement.classList.add("ready"); return; }

  var header = document.querySelector(".site-header");

  // ---------- 1. Split headlines into words for a word-by-word rise ----------
  document.querySelectorAll(".hero h1, .hero-text .h1, .page-banner h1, .section-head h2, .split-me").forEach(function (el) {
    var words = el.textContent.trim().split(/\s+/);
    el.setAttribute("aria-label", el.textContent.trim());
    el.textContent = "";
    words.forEach(function (word, i) {
      var outer = document.createElement("span");
      outer.className = "w";
      outer.setAttribute("aria-hidden", "true");
      var inner = document.createElement("span");
      inner.textContent = word;
      inner.style.setProperty("--i", i);
      outer.appendChild(inner);
      el.appendChild(outer);
      if (i < words.length - 1) el.appendChild(document.createTextNode(" "));
    });
    el.classList.add("words");
  });

  // ---------- 2. Stagger: siblings that reveal together get rising delays ----------
  var groups = new Map();
  document.querySelectorAll(".reveal").forEach(function (el) {
    var parent = el.parentElement;
    if (!groups.has(parent)) groups.set(parent, []);
    groups.get(parent).push(el);
  });
  groups.forEach(function (els) {
    els.forEach(function (el, i) { el.style.setProperty("--d", (i * 0.09).toFixed(2) + "s"); });
  });
  document.querySelectorAll(".gallery").forEach(function (g) {
    Array.prototype.forEach.call(g.children, function (b, i) { b.style.setProperty("--i", i); });
  });

  // ---------- 3. Trigger headline splits when they scroll into view ----------
  var splitObs = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) { e.target.classList.add("in"); splitObs.unobserve(e.target); }
    });
  }, { threshold: 0.3 });
  document.querySelectorAll(".words").forEach(function (el) { splitObs.observe(el); });

  // ---------- 4. Intro: header drops in once the page has loaded ----------
  requestAnimationFrame(function () {
    requestAnimationFrame(function () { document.documentElement.classList.add("ready"); });
  });

  // ---------- 5. Scroll-linked effects (one rAF loop) ----------
  var bar = document.createElement("div");
  bar.className = "scroll-progress";
  document.body.appendChild(bar);

  var heroSlides = document.querySelector(".hero-slides");
  var timeline = document.querySelector(".timeline");
  var nav = document.getElementById("site-nav");
  var lastY = window.scrollY, ticking = false;

  function update() {
    ticking = false;
    var y = window.scrollY;
    var vh = window.innerHeight;
    var max = document.documentElement.scrollHeight - vh;
    bar.style.setProperty("--progress", max > 0 ? (y / max).toFixed(4) : 0);

    // Hide header when scrolling down, show when scrolling up
    var goingDown = y > lastY;
    var menuOpen = nav && nav.classList.contains("open");
    header.classList.toggle("hide", goingDown && y > 400 && !menuOpen);
    lastY = y;

    // Background video drifts slower than the page (depth effect)
    if (heroVideo && y < vh * 1.2) heroVideo.style.transform = "translateY(" + (y * 0.35).toFixed(1) + "px) scale(" + (1 + y / vh * 0.08).toFixed(3) + ")";

    // Parallax inside the photo slideshow, relative to where it sits on screen
    if (heroSlides) {
      var sr = heroSlides.getBoundingClientRect();
      if (sr.bottom > 0 && sr.top < vh) {
        var off = (sr.top + sr.height / 2 - vh / 2) * -0.06;
        heroSlides.style.setProperty("--py", Math.max(-24, Math.min(24, off)).toFixed(1) + "px");
      }
    }

    // Timeline line grows as you scroll through it
    if (timeline) {
      var r = timeline.getBoundingClientRect();
      var p = (vh * 0.7 - r.top) / r.height;
      timeline.style.setProperty("--line", Math.min(Math.max(p, 0), 1).toFixed(3));
    }
  }
  window.addEventListener("scroll", function () {
    if (!ticking) { ticking = true; requestAnimationFrame(update); }
  }, { passive: true });
  window.addEventListener("resize", update);
  update();

  // ---------- 6. Hero slide progress dots (follow main.js slideshow) ----------
  var slides = document.querySelectorAll(".hero-slides img");
  if (slides.length > 1) {
    var dots = document.createElement("div");
    dots.className = "slide-dots";
    dots.setAttribute("aria-hidden", "true");
    slides.forEach(function () { dots.appendChild(document.createElement("span")); });
    heroSlides.parentNode.appendChild(dots);
    var syncDots = function () {
      slides.forEach(function (s, i) {
        var d = dots.children[i];
        d.classList.remove("on");
        if (s.classList.contains("active")) { void d.offsetWidth; d.classList.add("on"); }
      });
    };
    var mo = new MutationObserver(syncDots);
    slides.forEach(function (s) { mo.observe(s, { attributes: true, attributeFilter: ["class"] }); });
    syncDots();
  }

  // ---------- 7. Marquee: duplicate the items so the loop is seamless ----------
  document.querySelectorAll(".marquee-track").forEach(function (t) { t.innerHTML += t.innerHTML; });

  if (!finePointer) return; // the rest needs a mouse

  // ---------- 8. 3D tilt + glare on cards ----------
  document.querySelectorAll(".card, .project:not(.project-soon), .quote").forEach(function (el) {
    el.classList.add("tilt");
    var glare = document.createElement("span");
    glare.className = "glare";
    el.appendChild(glare);
    el.addEventListener("pointermove", function (e) {
      var r = el.getBoundingClientRect();
      var x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
      el.style.transition = "transform .15s ease-out";
      el.style.transform = "perspective(900px) rotateX(" + ((0.5 - y) * 8).toFixed(2) + "deg) rotateY(" + ((x - 0.5) * 8).toFixed(2) + "deg) translateY(-6px)";
      el.style.setProperty("--gx", (x * 100).toFixed(1) + "%");
      el.style.setProperty("--gy", (y * 100).toFixed(1) + "%");
    });
    el.addEventListener("pointerleave", function () {
      el.style.transition = "transform .7s cubic-bezier(.22,1,.36,1)";
      el.style.transform = "";
    });
  });

  // ---------- 9. Magnetic buttons ----------
  document.querySelectorAll(".hero .btn, .site-nav .btn, .contact-form .btn, .whatsapp-fab").forEach(function (el) {
    el.classList.add("magnetic");
    el.addEventListener("pointermove", function (e) {
      var r = el.getBoundingClientRect();
      var dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height / 2);
      el.style.transform = "translate(" + (dx * 0.25).toFixed(1) + "px," + (dy * 0.35).toFixed(1) + "px)";
    });
    el.addEventListener("pointerleave", function () { el.style.transform = ""; });
  });

  // ---------- 10. "View" cursor badge over photos ----------
  var badge = document.createElement("div");
  badge.className = "cursor-badge";
  badge.setAttribute("aria-hidden", "true");
  badge.textContent = "View";
  document.body.appendChild(badge);
  window.addEventListener("pointermove", function (e) {
    badge.style.setProperty("--cx", e.clientX + "px");
    badge.style.setProperty("--cy", e.clientY + "px");
  }, { passive: true });
  document.querySelectorAll("button.project, .gallery button").forEach(function (el) {
    el.classList.add("has-badge");
    el.addEventListener("pointerenter", function () { badge.classList.add("on"); });
    el.addEventListener("pointerleave", function () { badge.classList.remove("on"); });
    el.addEventListener("click", function () { badge.classList.remove("on"); });
  });
})();
