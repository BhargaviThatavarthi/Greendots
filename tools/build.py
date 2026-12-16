"""Builds the single-page GreenDots site (index.html).

Each original greendots.in page becomes one section of the page.

Run from the project folder:   python tools/build.py

All wording is taken from the original https://greendots.in/ pages.
Edit the text here, then run the script again to regenerate the pages.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://greendots.in/"
PHONE_DISPLAY = "+91 988 43 43 988"
PHONE_TEL = "+919884343988"
EMAIL = "w2.krishnarealtors@gmail.com"
ADDRESS = "#10 - ECR, Pakkamudianpet, Puducherry - 605008"

ICONS = {
    "building": '<path d="M3 21h18M5 21V8l7-5 7 5v13M9 21v-6h6v6"/>',
    "pencil": '<path d="M3 21l3-1 12-12-2-2L4 18zM14 6l2 2M15 3l6 6"/>',
    "compass": '<path d="M12 3v3M7 21l5-15 5 15M8.5 16h7"/>',
    "sofa": '<path d="M4 18v-5a3 3 0 013-3h10a3 3 0 013 3v5M2 18h20M6 18v2M18 18v2M7 10V6h10v4"/>',
    "bulb": '<path d="M9 18h6M10 21h4M12 3a6 6 0 00-4 10.5c.7.7 1 1.5 1 2.5h6c0-1 .3-1.8 1-2.5A6 6 0 0012 3z"/>',
    "star": '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
    "handshake": '<path d="M8 12h8M7 7l-4 5 4 5M17 7l4 5-4 5"/>',
    "grid": '<path d="M4 4h16v16H4zM4 10h16M10 10v10"/>',
    "hammer": '<path d="M14 7l3-3 3 3-3 3M17 4v6M4 20l9-9M3 14l7 7"/>',
    "plan": '<path d="M3 5h18v14H3zM3 10h8v9M11 5v5"/>',
    "user": '<path d="M12 12a4 4 0 100-8 4 4 0 000 8zM4 21a8 8 0 0116 0"/>',
    "clock": '<path d="M12 21a9 9 0 100-18 9 9 0 000 18zM12 7v5l3 3"/>',
    "pin": '<path d="M12 21s-7-6.2-7-12a7 7 0 0114 0c0 5.8-7 12-7 12zM12 11a2 2 0 100-4 2 2 0 000 4z"/>',
    "car": '<path d="M5 16h14M3 16v-4l2-5h14l2 5v4M7 16v2M17 16v2M6.5 12h.01M17.5 12h.01"/>',
    "hotel": '<path d="M3 21V9l9-6 9 6v12M9 21v-5h6v5M8 11h.01M12 11h.01M16 11h.01"/>',
    "cart": '<path d="M3 4h2l2.4 11h10.2L20 8H6.2M9 20h.01M17 20h.01"/>',
    "film": '<path d="M4 4h16v16H4zM4 9h16M4 15h16M9 4v16M15 4v16"/>',
    "home": '<path d="M3 11l9-7 9 7M5 10v10h14V10"/>',
    "ball": '<path d="M12 21a9 9 0 100-18 9 9 0 000 18zM3.5 9h17M3.5 15h17M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
    "ship": '<path d="M3 17l2 3h14l2-3M5 17V11h14v6M9 11V6h6v5M12 3v3"/>',
    "check": '<path d="M5 12l5 5L20 7"/>',
    "headset": '<path d="M4 14v-2a8 8 0 0116 0v2M4 14h3v6H5a1 1 0 01-1-1zM20 14h-3v6h2a1 1 0 001-1z"/>',
    "award": '<path d="M12 15a6 6 0 100-12 6 6 0 000 12zM8.5 13.5L7 21l5-3 5 3-1.5-7.5"/>',
}


def icon(name):
    return f'<svg viewBox="0 0 24 24">{ICONS[name]}</svg>'


# ------------------------------------------------------------------ shared parts
def head(title, description, path, preload=None):
    pre = f'\n  <link rel="preload" as="image" href="{preload}" />' if preload else ""
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <script>document.documentElement.classList.add("js");if(window.Element&&Element.prototype.animate&&!matchMedia("(prefers-reduced-motion: reduce)").matches)document.documentElement.classList.add("logo-intro")</script>
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{title}</title>
  <meta name="description" content="{description}" />
  <meta name="theme-color" content="#14532d" />
  <link rel="canonical" href="{SITE}{path}" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{description}" />
  <meta property="og:url" content="{SITE}{path}" />
  <meta property="og:image" content="{SITE}images/projects/rainbow-nagar-hero.jpg" />
  <link rel="icon" type="image/png" href="images/logo/favicon.png" />{pre}
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Manrope:wght@600;700;800&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="css/styles.css?v=11" />
  <link rel="stylesheet" href="css/animations.css?v=10" />
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "GeneralContractor",
    "name": "GreenDots Construction",
    "url": "{SITE}",
    "telephone": "{PHONE_TEL}",
    "email": "{EMAIL}",
    "address": {{ "@type": "PostalAddress", "streetAddress": "#10, ECR, Pakkamudianpet", "addressLocality": "Puducherry", "postalCode": "605008", "addressCountry": "IN" }},
    "openingHoursSpecification": [
      {{ "@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "09:00", "closes": "20:00" }},
      {{ "@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "10:00", "closes": "16:00" }}
    ]
  }}
  </script>
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
'''


def header(active):
    def cls(key):
        return ' class="active" aria-current="page"' if key == active else ""

    def sub_active(keys):
        return " active" if active in keys else ""

    return f'''
  <header class="site-header" id="top">
    <div class="container header-inner">
      <a href="index.html" class="brand" aria-label="GreenDots Construction home">
        <img src="images/logo/logo-top.png" alt="GreenDots Construction" />
      </a>

      <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu">
        <span></span><span></span><span></span>
      </button>

      <nav id="site-nav" class="site-nav" aria-label="Main">
        <a href="#home">Home</a>
        <a href="#about">About Us</a>
        <a href="#services">Services</a>
        <a href="#projects">Projects</a>
        <a href="#contact" class="btn btn-sm btn-primary">Get a quote</a>
      </nav>
    </div>
  </header>

  <main id="main">
'''


FOOTER = f'''  </main>

  <footer class="site-footer">
    <div class="container footer-inner footer-4">
      <div>
        <a href="index.html" class="brand">
          <img src="images/logo/logo-footer.png" alt="GreenDots Construction" loading="lazy" />
        </a>
        <p>We specialize in creating high-quality, modern apartments tailored to your lifestyle. With a focus on sustainability and innovation, we are dedicated to building homes that stand the test of time.</p>
      </div>
      <div>
        <h3>Get in touch</h3>
        <span>{ADDRESS}</span>
        <span>Call us : <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></span>
        <span>Email us : <a href="mailto:{EMAIL}">{EMAIL}</a></span>
      </div>
      <div>
        <h3>Business Hours</h3>
        <span>Monday to Friday : 9 am to 8 pm</span>
        <span>Saturday : 10 am to 4 pm</span>
        <span>Sunday : Closed</span>
        <span class="hl">Support Hours in 24/7 Everyday</span>
      </div>
      <div>
        <h3>Quick links</h3>
        <a href="aboutus.html">The Company</a>
        <a href="ourvertical.html">Our verticals</a>
        <a href="service_main.html">Services</a>
        <a href="rainbow-site.html">Rainbow Nagar Apartment</a>
        <a href="contact.html">Contact us</a>
      </div>
      <div class="footer-map">
        <h3>Find us</h3>
        <iframe class="map" title="GreenDots Construction on Google Maps"
          src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d15613.70725663606!2d79.79137569665907!3d11.94492343958133!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3a53616d0df2d9e5%3A0x3e6ab8d7eef38555!2sVignesh%20Nissan!5e0!3m2!1sen!2sin!4v1722862891926!5m2!1sen!2sin"
          loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
      </div>
    </div>
    <div class="container footer-bottom">
      <span>Copyright © Vignesh Groups</span>
      <span>Designed &amp; Maintained By <a href="https://www.dzyteservices.com/" target="_blank" rel="noopener">DZYTE services</a></span>
    </div>
  </footer>

  <div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Photo viewer" hidden>
    <button type="button" class="lb-close" aria-label="Close">×</button>
    <button type="button" class="lb-prev" aria-label="Previous photo">‹</button>
    <figure>
      <img alt="" />
      <figcaption></figcaption>
    </figure>
    <button type="button" class="lb-next" aria-label="Next photo">›</button>
  </div>

  <script src="js/animations.js?v=7" defer></script>
  <script src="js/main.js?v=8" defer></script>
</body>
</html>
'''

VIDEO = '''<video class="hero-bg" autoplay muted loop playsinline preload="auto"
        poster="video/greendots-hero-wide-poster.jpg" aria-hidden="true" tabindex="-1">
        <source src="video/greendots-hero-wide.mp4" type="video/mp4" />
      </video>
      <div class="hero-shade" aria-hidden="true"></div>'''


def banner_video(name):
    return f'''<video class="hero-bg" autoplay muted loop playsinline preload="auto"
        poster="video/{name}-poster.jpg" aria-hidden="true" tabindex="-1">
        <source src="video/{name}.mp4" type="video/mp4" />
      </video>
      <div class="hero-shade" aria-hidden="true"></div>'''


# project pages that open with their own video in the banner (same size as the others)
PROJECT_VIDEOS = {"resort": "greendots-resort", "petrol": "greendots-petrol"}


def banner(title, crumb, video=None, extra_class=""):
    return f'''    <section class="page-banner hero-video{extra_class}">
      {video or VIDEO}
      <div class="container">
        <h1>{title}</h1>
        <nav class="breadcrumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span>{crumb}</span></nav>
      </div>
    </section>
'''


def form(button_label, heading_html, intro=""):
    intro_html = f"\n          <p>{intro}</p>" if intro else ""
    return f'''        <form class="contact-form enquiry-form reveal" novalidate>
          {heading_html}{intro_html}
          <div class="field">
            <label for="name">Your Name</label>
            <input id="name" name="name" type="text" autocomplete="name" required />
          </div>
          <div class="field-row">
            <div class="field">
              <label for="email">Email</label>
              <input id="email" name="email" type="email" autocomplete="email" />
            </div>
            <div class="field">
              <label for="phone">Contact Number</label>
              <input id="phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required />
            </div>
          </div>
          <div class="field">
            <label for="message">Message</label>
            <textarea id="message" name="message" rows="3" placeholder="Enter your message here"></textarea>
          </div>
          <div class="form-actions">
            <button type="submit" value="whatsapp" class="btn btn-primary">{button_label}</button>
            <button type="submit" value="email" class="btn btn-ghost">Send by email</button>
          </div>
          <p class="form-note" role="status" aria-live="polite"></p>
        </form>
'''


def gallery(items, name):
    btns = "\n".join(
        f'            <button type="button"><img src="{src}" alt="{alt}" loading="lazy" /></button>' for src, alt in items)
    return f'''<div class="gallery" data-gallery="{name}">
{btns}
          </div>'''


def details(rows):
    cells = "\n".join(f'''          <div class="detail reveal">
            <div class="icon" aria-hidden="true">{icon(ic)}</div>
            <span>{label}</span>
            <strong>{value}</strong>
          </div>''' for ic, label, value in rows)
    return f'''        <div class="details">
{cells}
        </div>'''


def stars():
    return '<div class="stars" aria-label="5 out of 5 stars">★★★★★</div>'


PAGES = {}


def write(name, html):
    PAGES[name] = html



# ------------------------------------------------------------------ process stepper (4 services)
# Line-art illustrations: gold strokes with blue accents, drawn for GreenDots.
_G, _B, _BF = "#c49a3c", "#3d5f94", "rgba(61,95,148,.12)"
ART = {
    # architect at a drafting table sketching a house
    "architecture": f"""<svg viewBox="0 0 220 160" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <path d="M8 150h204" stroke="{_G}" stroke-width="2"/>
      <rect x="14" y="22" width="44" height="58" rx="2" fill="{_BF}" stroke="{_B}" stroke-width="1.8"/>
      <path d="M22 72V46l14-10 14 10v26M22 72h28M31 72V60h10v12M26 50h20" stroke="{_B}" stroke-width="1.4"/>
      <path d="M20 30h32" stroke="{_B}" stroke-width="1" opacity=".5"/>
      <path d="M54 100l78-18 10 22-78 18z" fill="{_BF}" stroke="{_B}" stroke-width="2"/>
      <path d="M74 106l18-5 2 8-18 5zM82 102l4-9 9 5M98 98l16-4 2 7-16 4z" stroke="{_B}" stroke-width="1.3"/>
      <path d="M66 120l-4 30M134 104l4 46M98 113v37" stroke="{_G}" stroke-width="2"/>
      <path d="M120 48l18-14 10 8M148 42l8 2-4 8-8-2z" stroke="{_G}" stroke-width="1.8"/>
      <path d="M144 52l-14 26" stroke="{_G}" stroke-width="1" stroke-dasharray="2 3"/>
      <circle cx="176" cy="58" r="11" fill="#fff" stroke="{_G}" stroke-width="2"/>
      <path d="M165 56c0-9 7-14 13-13 7 1 10 6 9 11-3-3-8-5-13-4-4 1-7 3-9 6z" fill="{_B}" stroke="{_B}" stroke-width="1.2"/>
      <path d="M162 74c4-3 22-3 27 2l4 46h-36z" fill="#fff" stroke="{_G}" stroke-width="2"/>
      <path d="M164 82l-22 14 -6 -2M190 84l2 26" stroke="{_G}" stroke-width="2"/>
      <path d="M136 94l-8 6" stroke="{_B}" stroke-width="2.4"/>
      <path d="M160 122l-2 28M186 122l2 28" stroke="{_G}" stroke-width="2"/>
    </svg>""",
    # designer with colour swatches in a styled living room
    "interior": f"""<svg viewBox="0 0 220 160" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <path d="M8 150h204" stroke="{_G}" stroke-width="2"/>
      <rect x="36" y="18" width="40" height="30" rx="2" fill="{_BF}" stroke="{_B}" stroke-width="1.8"/>
      <path d="M41 42l9-11 7 7 6-5 9 9" stroke="{_B}" stroke-width="1.4"/>
      <rect x="84" y="24" width="22" height="22" rx="2" stroke="{_G}" stroke-width="1.6"/>
      <circle cx="95" cy="35" r="5" stroke="{_G}" stroke-width="1.4"/>
      <ellipse cx="72" cy="146" rx="62" ry="5" fill="{_BF}" stroke="{_B}" stroke-width="1.2"/>
      <path d="M26 120V100a10 10 0 0 1 10-10h76a10 10 0 0 1 10 10v20" fill="{_BF}" stroke="{_B}" stroke-width="2"/>
      <path d="M18 120h112v-14a7 7 0 0 0-14 0v6H32v-6a7 7 0 0 0-14 0z" fill="#fff" stroke="{_G}" stroke-width="2"/>
      <path d="M26 120v18M122 120v18M74 100v12" stroke="{_G}" stroke-width="2"/>
      <path d="M40 100l10 10M96 100l10 10" stroke="{_B}" stroke-width="1.2"/>
      <path d="M8 150c0-12 2-20 8-26M16 124c-8-2-10-10-8-18 8 2 10 10 8 18zM16 124c4-8 12-8 18-6-2 8-10 10-18 6zM12 136c-6 0-10-4-10-10 6 0 10 4 10 10z" stroke="{_B}" stroke-width="1.5"/>
      <path d="M140 150V70M130 70h20l-5-18h-10z" stroke="{_G}" stroke-width="2"/>
      <path d="M134 150h12" stroke="{_G}" stroke-width="2"/>
      <circle cx="184" cy="54" r="10" fill="#fff" stroke="{_G}" stroke-width="2"/>
      <path d="M174 54c-1-9 6-14 12-13 8 1 10 8 8 13l-2-6c-4 2-10 2-14-1-2 3-3 5-4 7z" fill="{_B}" stroke="{_B}" stroke-width="1.2"/>
      <path d="M194 52c4 6 4 14 0 18" stroke="{_B}" stroke-width="3"/>
      <path d="M170 70c4-3 24-3 28 2l3 46h-34z" fill="#fff" stroke="{_G}" stroke-width="2"/>
      <path d="M172 78l-12 18" stroke="{_G}" stroke-width="2"/>
      <path d="M160 96l-14-12" stroke="{_G}" stroke-width="2"/>
      <path d="M146 84l-2-16 6-1 2 16zM146 84l4-15 6 2-4 15zM146 84l8-13 5 3-8 13z" stroke="{_B}" stroke-width="1.4"/>
      <path d="M144 68l6-1" stroke="{_G}" stroke-width="3"/><path d="M152 70l5 2" stroke="{_B}" stroke-width="3"/><path d="M158 74l4 4" stroke="#6aa06a" stroke-width="3"/>
      <path d="M196 76l4 30M172 118l-2 32M196 118l2 32" stroke="{_G}" stroke-width="2"/>
    </svg>""",
    # two people at a table discussing a growth chart on a laptop
    "consulting": f"""<svg viewBox="0 0 220 160" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <path d="M8 150h204" stroke="{_G}" stroke-width="2"/>
      <path d="M78 14h64a6 6 0 0 1 6 6v34a6 6 0 0 1-6 6h-24l-8 9-8-9H78a6 6 0 0 1-6-6V20a6 6 0 0 1 6-6z" fill="{_BF}" stroke="{_B}" stroke-width="1.8"/>
      <path d="M86 50V40M98 50V32M110 50V36M122 50V24M134 50V30" stroke="{_B}" stroke-width="4"/>
      <path d="M84 36l12-8 12 4 14-12 12 6" stroke="{_G}" stroke-width="1.6"/>
      <path d="M40 106h140" stroke="{_G}" stroke-width="2.4"/>
      <path d="M56 106l-6 44M164 106l6 44" stroke="{_G}" stroke-width="2"/>
      <path d="M90 104l4-24h34l4 24z" fill="{_BF}" stroke="{_B}" stroke-width="1.8"/>
      <path d="M100 98l8-8 6 4 8-8" stroke="{_B}" stroke-width="1.4"/>
      <path d="M84 104h54" stroke="{_B}" stroke-width="2"/>
      <rect x="146" y="96" width="12" height="10" rx="2" stroke="{_G}" stroke-width="1.6"/>
      <path d="M158 99c4 0 4 5 0 5" stroke="{_G}" stroke-width="1.4"/>
      <circle cx="36" cy="66" r="10" fill="#fff" stroke="{_G}" stroke-width="2"/>
      <path d="M26 64c0-8 6-12 11-11 7 1 9 6 9 9-4-3-9-4-14-2-3 1-5 2-6 4z" fill="{_B}" stroke="{_B}" stroke-width="1.2"/>
      <path d="M22 84c4-4 22-4 28 0l6 22H18z" fill="#fff" stroke="{_G}" stroke-width="2"/>
      <path d="M46 90l22 12" stroke="{_G}" stroke-width="2"/>
      <path d="M24 106l-2 44M48 106l2 44" stroke="{_G}" stroke-width="2"/>
      <circle cx="184" cy="66" r="10" fill="#fff" stroke="{_G}" stroke-width="2"/>
      <path d="M174 66c-1-9 5-13 11-13 6 0 10 5 9 11l-2-5c-5 2-12 2-16-1z" fill="{_B}" stroke="{_B}" stroke-width="1.2"/>
      <path d="M170 84c4-4 22-4 28 0l4 22h-36z" fill="{_BF}" stroke="{_B}" stroke-width="2"/>
      <path d="M174 92l-20 6" stroke="{_B}" stroke-width="2"/>
      <path d="M172 106l-2 44M196 106l2 44" stroke="{_B}" stroke-width="2"/>
      <path d="M58 40a10 10 0 0 0-6 18c1 1 2 3 2 5h8c0-2 1-4 2-5a10 10 0 0 0-6-18zM54 68h8M48 38l-4-3M68 38l4-3" stroke="{_G}" stroke-width="1.6"/>
    </svg>""",
    # engineer with hard hat and tablet in front of a rising building and crane
    "special": f"""<svg viewBox="0 0 220 160" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <path d="M8 150h204" stroke="{_G}" stroke-width="2"/>
      <path d="M150 150V16M158 150V16M150 28l8 10M158 28l-8 10M150 52l8 10M158 52l-8 10M150 76l8 10M158 76l-8 10M150 100l8 10M158 100l-8 10M150 124l8 10M158 124l-8 10" stroke="{_G}" stroke-width="1.6"/>
      <path d="M60 16h150M196 16v8h10M154 8l-94 8M154 8l56 8" stroke="{_G}" stroke-width="2"/>
      <rect x="148" y="16" width="12" height="10" fill="#fff" stroke="{_G}" stroke-width="1.6"/>
      <path d="M86 16v30" stroke="{_B}" stroke-width="1.2"/>
      <path d="M76 46h20v8H76z" fill="{_BF}" stroke="{_B}" stroke-width="1.6"/>
      <path d="M60 150V62h76v88" stroke="{_B}" stroke-width="2"/>
      <path d="M60 128h76M60 106h76M60 84h76M79 62v88M98 62v88M117 62v88" stroke="{_B}" stroke-width="1.4"/>
      <path d="M60 128h76v22H60zM60 106h76v22H60z" fill="{_BF}"/>
      <path d="M66 112h8v10h-8zM85 112h8v10h-8zM104 112h8v10h-8zM123 112h8v10h-8zM66 134h8v10h-8zM123 134h8v10h-8z" stroke="{_B}" stroke-width="1.2"/>
      <path d="M60 62l-6-4M136 62l6-4" stroke="{_B}" stroke-width="1.4" stroke-dasharray="2 3"/>
      <circle cx="30" cy="78" r="10" fill="#fff" stroke="{_G}" stroke-width="2"/>
      <path d="M18 74c0-9 6-14 12-14s12 5 12 14z" fill="#f0c341" stroke="{_G}" stroke-width="2"/>
      <path d="M16 74h28" stroke="{_G}" stroke-width="2.4"/>
      <path d="M16 98c4-6 24-6 28 0l3 22H13z" fill="{_BF}" stroke="{_B}" stroke-width="2"/>
      <path d="M22 96v24M38 96v24" stroke="#f0c341" stroke-width="2"/>
      <path d="M42 104l12-8M18 104l-2 14" stroke="{_B}" stroke-width="2"/>
      <rect x="50" y="86" width="12" height="16" rx="2" transform="rotate(-20 56 94)" fill="#fff" stroke="{_G}" stroke-width="1.8"/>
      <path d="M20 120l-2 30M40 120l2 30" stroke="{_B}" stroke-width="2"/>
      <path d="M168 150h30l-4-10h-22zM176 140v-6h14v6" stroke="{_G}" stroke-width="1.6"/>
    </svg>""",
}

STEPS = [("architecture", "01", "Architecture", "Create your dream house with us"),
         ("interior", "02", "Interior Design", "A new touch is always welcome"),
         ("consulting", "03", "Consulting", "Fresh minds with creative ideas"),
         ("special", "04", "Special Projects", "We do best work to your projects")]


def process_stepper():
    arts = "\n".join(f'          <div class="process-art-item{" is-active" if i == 0 else ""}" data-step="{i}">{ART[key]}</div>'
                     for i, (key, _, _, _) in enumerate(STEPS))
    steps = "\n".join(f"""          <li class="process-step{" is-active" if i == 0 else ""}">
            <button type="button" class="process-dot" aria-label="{title}"{' aria-current="step"' if i == 0 else ""}>{num}</button>
            <h3>{title}</h3>
            <p>{text}</p>
          </li>""" for i, (_, num, title, text) in enumerate(STEPS))
    return f"""        <div class="process reveal" data-process>
          <div class="process-art" aria-hidden="true">
{arts}
          </div>
          <div class="process-track" aria-hidden="true"><span class="process-fill"></span></div>
          <ol class="process-steps">
{steps}
          </ol>
        </div>"""

# ------------------------------------------------------------------ HOME
home = head("GreenDots Construction",
            "Welcome to GreenDots Construction - We build your dream homes with quality and care.",
            "", "video/greendots-hero-wide-poster.jpg") + header("home") + f'''    <!-- Hero: the two messages from the original home-page slider -->
    <section class="hero hero-video">
      {VIDEO}
      <div class="container hero-inner">
        <div class="hero-copy reveal">
          <p class="eyebrow">GreenDots Construction</p>
          <div class="hero-texts">
            <div class="hero-text active">
              <h1>Building Your Dream Apartments with Precision and Care</h1>
              <p class="lead">GreenDots Construction - Committed to Delivering Quality &amp; Innovation in Every Project</p>
            </div>
            <div class="hero-text">
              <p class="h1">Transforming Spaces, Creating Value</p>
              <p class="lead">GreenDots Construction - Expertise in Apartment Living, Providing Comfortable Homes</p>
            </div>
          </div>
          <div class="hero-actions">
            <a href="contact.html" class="btn btn-primary">Contact Us</a>
            <a href="#projects" class="btn btn-ghost">View our projects</a>
          </div>
        </div>
      </div>
    </section>

    <div class="marquee" aria-hidden="true">
      <div class="marquee-track">
        <span>Construction of Apartment</span>
        <span>Design and build</span>
        <span>Architecture</span>
        <span>Interior Design</span>
        <span>Consulting</span>
        <span>Special Projects</span>
      </div>
    </div>

    <!-- Welcome + services -->
    <section class="section iso-bg" id="welcome">
      <canvas class="iso-field" aria-hidden="true"></canvas>
      <div class="container">
        <div class="section-head reveal">
          <p class="eyebrow">Welcome</p>
          <h2>Welcome to GreenDots</h2>
          <p>At GreenDots, we specialize in creating high-quality, modern apartments tailored to your lifestyle. With a focus on sustainability and innovation, we are dedicated to building homes that stand the test of time.</p>
        </div>

        <div class="cards cards-2 cards-compact">
          <article class="card card-photo reveal">
            <img class="card-img" src="images/services/apartment.jpg" alt="Apartment building facade" loading="lazy" />
            <div class="card-body">
              <div class="icon" aria-hidden="true">{icon("building")}</div>
              <h3>Construction of Apartment</h3>
              <p>GreenDots specializes in the construction of high-quality apartments that combine modern design with lasting durability. We build homes that offer comfort, style, and a strong sense of community.</p>
            </div>
          </article>
          <article class="card card-photo reveal">
            <img class="card-img" src="images/services/design-build.jpg" alt="Contemporary two-storey house" loading="lazy" />
            <div class="card-body">
              <div class="icon" aria-hidden="true">{icon("pencil")}</div>
              <h3>Design and build</h3>
              <p>GreenDots provides a comprehensive design and build service, bringing together creative vision and expert construction. We manage every detail from start to finish.</p>
            </div>
          </article>
        </div>

{process_stepper()}
      </div>
    </section>

    <!-- Feature works -->
    <section class="section section-tint dot-bg" id="projects">
      <canvas class="dot-field" aria-hidden="true"></canvas>
      <div class="container">
        <div class="section-head reveal">
          <p class="eyebrow">Our work</p>
          <h2>Feature works</h2>
          <p>Showcasing our projects across every discipline. Tap any image to enlarge.</p>
        </div>
      </div>

      <div class="fw-showcase reveal" data-fw>
        <div class="fw-stage" role="region" aria-roledescription="carousel" aria-label="Feature works by category">
          <!-- Intro fanned Polaroid cards (only the 4 original Feature Works images) -->
          <div class="fw-intro" aria-hidden="true">
            <span class="fw-intro-word">Feature Works</span>
            <div class="fw-fan">
              <figure class="fw-polaroid" style="--r:-12deg;--tx:-34%;--ty:4%;--d:.05s"><img src="images/projects/resort-entrance.jpg" alt="" loading="lazy" /></figure>
              <figure class="fw-polaroid" style="--r:10deg;--tx:34%;--ty:6%;--d:.12s"><img src="images/projects/resort-aerial.jpg" alt="" loading="lazy" /></figure>
              <figure class="fw-polaroid" style="--r:-5deg;--tx:-12%;--ty:-4%;--d:.18s"><img src="images/projects/rainbow-nagar-day.jpg" alt="" loading="lazy" /></figure>
              <figure class="fw-polaroid fw-polaroid-lead" style="--r:3deg;--tx:6%;--ty:0%;--d:.26s"><img src="images/projects/rainbow-nagar-night.jpg" alt="" /></figure>
            </div>
          </div>

          <!-- Full-bleed category slides (ONLY the exact matching images from greendots.in) -->
          <div class="fw-photos">
            <div class="fw-photo is-active" data-fw-slide="0">
              <div class="fw-cards" data-count="4" data-gallery="fw-all">
                <button type="button" class="fw-card"><img src="images/projects/resort-entrance.jpg" alt="Building, Construction &amp; Renovate: Resort entrance" /></button>
                <button type="button" class="fw-card"><img src="images/projects/resort-aerial.jpg" alt="Construction: Resort aerial view" /></button>
                <button type="button" class="fw-card"><img src="images/projects/rainbow-nagar-day.jpg" alt="Renovate: Rainbow Nagar Apartment, day view" /></button>
                <button type="button" class="fw-card"><img src="images/projects/rainbow-nagar-night.jpg" alt="Interior Design, Building &amp; Construction: Rainbow Nagar Apartment, evening view" /></button>
              </div>
            </div>
            <div class="fw-photo" data-fw-slide="1">
              <div class="fw-cards" data-count="1" data-gallery="fw-interior">
                <button type="button" class="fw-card"><img src="images/projects/rainbow-nagar-night.jpg" alt="Interior Design: Rainbow Nagar Apartment, evening view" loading="lazy" /></button>
              </div>
            </div>
            <div class="fw-photo" data-fw-slide="2">
              <div class="fw-cards" data-count="2" data-gallery="fw-building">
                <button type="button" class="fw-card"><img src="images/projects/resort-entrance.jpg" alt="Building: Resort entrance" loading="lazy" /></button>
                <button type="button" class="fw-card"><img src="images/projects/rainbow-nagar-night.jpg" alt="Building: Rainbow Nagar Apartment, evening view" loading="lazy" /></button>
              </div>
            </div>
            <div class="fw-photo" data-fw-slide="3">
              <div class="fw-cards" data-count="3" data-gallery="fw-construction">
                <button type="button" class="fw-card"><img src="images/projects/resort-entrance.jpg" alt="Construction: Resort entrance" loading="lazy" /></button>
                <button type="button" class="fw-card"><img src="images/projects/resort-aerial.jpg" alt="Construction: Resort aerial view" loading="lazy" /></button>
                <button type="button" class="fw-card"><img src="images/projects/rainbow-nagar-night.jpg" alt="Construction: Rainbow Nagar Apartment, evening view" loading="lazy" /></button>
              </div>
            </div>
            <div class="fw-photo" data-fw-slide="4">
              <div class="fw-cards" data-count="2" data-gallery="fw-renovate">
                <button type="button" class="fw-card"><img src="images/projects/resort-entrance.jpg" alt="Renovate: Resort entrance" loading="lazy" /></button>
                <button type="button" class="fw-card"><img src="images/projects/rainbow-nagar-day.jpg" alt="Renovate: Rainbow Nagar Apartment, day view" loading="lazy" /></button>
              </div>
            </div>
          </div>

          <!-- Vertical fluted-glass curtain overlay -->
          <div class="fw-flutes" aria-hidden="true"></div>
          <div class="fw-scrim" aria-hidden="true"></div>

          <!-- Right vertical elevator pill indicator -->
          <div class="fw-elevator" aria-label="Category quick selector">
            <button type="button" class="fw-elv is-active" data-fw-idx="0" aria-label="All Projects" title="All Projects"><span>01</span></button>
            <button type="button" class="fw-elv" data-fw-idx="1" aria-label="Interior Design" title="Interior Design"><span>02</span></button>
            <button type="button" class="fw-elv" data-fw-idx="2" aria-label="Building" title="Building"><span>03</span></button>
            <button type="button" class="fw-elv" data-fw-idx="3" aria-label="Construction" title="Construction"><span>04</span></button>
            <button type="button" class="fw-elv" data-fw-idx="4" aria-label="Renovate" title="Renovate"><span>05</span></button>
          </div>

          <!-- Bottom-left masked display title + subtitle -->
          <div class="fw-caption" aria-live="polite">
            <span class="fw-kicker"><span class="fw-kicker-text">01 · 4 Projects</span></span>
            <h3 class="fw-title"><span class="fw-title-text">All Projects</span></h3>
            <p class="fw-sub"><span class="fw-sub-text">Complete portfolio across residences, resorts, interiors &amp; renovations.</span></p>
          </div>
        </div>
      </div>

      <div class="container">
        <div class="projects">
          <a class="project reveal" href="rainbow-site.html">
            <div class="project-img">
              <img src="images/projects/rainbow-nagar-front.jpg" alt="Rainbow Nagar Apartment" loading="lazy" />
              <span class="tag">Apartments Building</span>
            </div>
            <div class="project-body">
              <h3>Rainbow Nagar Apartment</h3>
              <p>Rainbow Nagar, Puducherry · 18 Months</p>
            </div>
          </a>
          <a class="project reveal" href="resort.html">
            <div class="project-img">
              <img src="images/projects/resort-aerial.jpg" alt="Resort" loading="lazy" />
              <span class="tag">Resort Building</span>
            </div>
            <div class="project-body">
              <h3>Resort</h3>
              <p>Puducherry · 18 Months</p>
            </div>
          </a>
          <a class="project reveal" href="petrolbunk.html">
            <div class="project-img project-img-contain">
              <img src="images/projects/petrol-bunk.jpg" alt="Lawspet Petrol Bunk, coming soon" loading="lazy" />
              <span class="tag">Petrol Bunk</span>
            </div>
            <div class="project-body">
              <h3>Lawspet Petrol Bunk</h3>
              <p>Lawspet, Puducherry · 18 Months</p>
            </div>
          </a>
        </div>
      </div>
    </section>

    <!-- Why choose us -->
    <section class="section section-dark" id="why">
      <div class="container">
        <div class="why-grid">
          <div class="section-head reveal">
            <p class="eyebrow">Why GreenDots</p>
            <h2>Why choose us?</h2>
            <p>At GreenDots, we bring decades of experience and a commitment to quality in every project. Our focus on innovative design, timely delivery, and exceptional craftsmanship ensures that your vision becomes a reality. With a strong foundation in customer satisfaction, we build not just apartments, but trust and lasting relationships. Choose GreenDots for a seamless construction experience that exceeds your expectations.</p>
          </div>
          <ol class="why-points">
            <li class="reveal"><strong>We Are Good</strong></li>
            <li class="reveal"><strong>24/7 Support</strong></li>
            <li class="reveal"><strong>Awards Winning</strong></li>
          </ol>
        </div>
        <ul class="steps">
          <li class="reveal"><div class="icon" aria-hidden="true">{icon("building")}</div><h3>CONSTRUCTION</h3><p>Fresh minds with creative ideas</p></li>
          <li class="reveal"><div class="icon" aria-hidden="true">{icon("sofa")}</div><h3>Interior Design</h3><p>A new touch is always welcome</p></li>
          <li class="reveal"><div class="icon" aria-hidden="true">{icon("bulb")}</div><h3>Consulting</h3><p>Fresh minds with creative ideas</p></li>
          <li class="reveal"><div class="icon" aria-hidden="true">{icon("star")}</div><h3>Special Projects</h3><p>We do best work to your projects</p></li>
        </ul>
      </div>
    </section>

    <!-- Testimonials -->
    <section class="section" id="testimonials">
      <div class="container">
        <div class="section-head reveal">
          <p class="eyebrow">Testimonials</p>
          <h2>Words for our Client</h2>
        </div>
        <div class="quotes">
          <figure class="quote reveal">
            {stars()}
            <blockquote>“GreenDots turned our dream apartment into a reality. Their expertise in apartment construction is evident in every aspect of their work, from the planning stages to the final touches. The team was professional, efficient, and always responsive to our needs. We are incredibly happy with the outcome and would definitely choose GreenDots again for future projects”</blockquote>
            <figcaption>Vignesh agency</figcaption>
          </figure>
          <figure class="quote reveal">
            {stars()}
            <blockquote>“Choosing GreenDots for our apartment project was one of the best decisions we made. Their attention to detail and commitment to quality exceeded our expectations. The entire process was seamless, and the final result is a beautifully constructed apartment that perfectly matches our vision. We highly recommend GreenDots for any apartment construction needs.”</blockquote>
            <figcaption>JR cinemas</figcaption>
          </figure>
          <figure class="quote reveal">
            {stars()}
            <blockquote>“Working with GreenDots was an exceptional experience. From start to finish, their team demonstrated unparalleled expertise and dedication. They kept us informed throughout the construction process, ensuring that our apartment was built to the highest standards. The end result is beyond what we had imagined, and we couldn’t be more pleased.”</blockquote>
            <figcaption>Moteurx</figcaption>
          </figure>
        </div>
      </div>
    </section>

    <!-- Get in touch -->
    <section class="section section-tint" id="contact">
      <div class="container contact">
        <div class="contact-info reveal">
          <p class="eyebrow">Contact</p>
          <h2>Get in Touch</h2>
          <ul class="info-list">
            <li><strong>Address</strong><span>{ADDRESS}</span></li>
            <li><strong>Call us</strong><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
            <li><strong>Email us</strong><a href="mailto:{EMAIL}">{EMAIL}</a></li>
            <li><strong>Business Hours</strong><span>Monday to Friday : 9 am to 8 pm<br />Saturday : 10 am to 4 pm<br />Sunday : Closed<br />Support Hours in 24/7 Everyday</span></li>
          </ul>
        </div>
{form("Submit", "")}      </div>
    </section>
''' + FOOTER
write("index.html", home)

# ------------------------------------------------------------------ ABOUT (The Company)
about = head("About Us | GreenDots Construction",
             "At GreenDots, we are dedicated to transforming visions into reality of construction excellence.",
             "aboutus.html") + header("about") + banner("About Us", "About Us") + f'''

    <section class="section">
      <div class="container">
        <div class="pop-wrap" data-popseq>
          <div class="pop-stage">
          <article class="pop-card" id="why-card" style="--i:0">
            <div class="pop-body">
              <h3><mark class="hl">Why choose us</mark></h3>
              <p>With a strong foundation in customer satisfaction, we build not just apartments, but trust and lasting relationships. Choose GreenDots for a seamless construction experience that exceeds your expectations.</p>
            </div>
          </article>
          <article class="pop-card" id="mission-card" style="--i:1">
            <div class="pop-body">
              <h3><mark class="hl">Our mission</mark></h3>
              <p>At GreenDots, our mission is to create sustainable, high-quality living spaces that enhance the lives of our residents. We are dedicated to building with integrity, innovation, and a focus on environmental responsibility.</p>
            </div>
          </article>
          <article class="pop-card" id="vision-card" style="--i:2">
            <div class="pop-body">
              <h3><mark class="hl">Our vision</mark></h3>
              <p>Our vision at GreenDots is to be a leader in the construction industry, setting new standards for quality and sustainability. We aspire to build communities that inspire and endure, leaving a positive legacy for future generations.</p>
            </div>
          </article>
          </div>
          <div class="pop-nav" aria-label="Why choose us, our mission and our vision">
            <button type="button" class="pop-tab" data-go="0" aria-controls="why-card" aria-pressed="true">
              <span class="pop-tab-num">01</span><span class="pop-tab-label">Why choose us</span><i class="pop-tab-bar" aria-hidden="true"></i>
            </button>
            <button type="button" class="pop-tab" data-go="1" aria-controls="mission-card" aria-pressed="false">
              <span class="pop-tab-num">02</span><span class="pop-tab-label">Our mission</span><i class="pop-tab-bar" aria-hidden="true"></i>
            </button>
            <button type="button" class="pop-tab" data-go="2" aria-controls="vision-card" aria-pressed="false">
              <span class="pop-tab-num">03</span><span class="pop-tab-label">Our vision</span><i class="pop-tab-bar" aria-hidden="true"></i>
            </button>
          </div>
        </div>
      </div>
    </section>

''' + FOOTER
write("aboutus.html", about)

# ------------------------------------------------------------------ OUR VERTICALS
verticals = [
    ("car", "Automobile Industries", ["Vignesh Moteurx Pvt Ltd", "Vignesh Auto", "V One Moteurx"], ""),
    ("hotel", "Hospitality Industries", ["Zamindar Heritage Villa"], "Home Stay Villa"),
    ("cart", "Trading Industries", ["Vignesh Agency"], "Trading - Industrial &amp; Domestic sewing machines, imported Garments Machineries"),
    ("film", "Entertainment Industries", ["J R Cinemas"], "Twin Cinema theatre"),
    ("home", "Real Estate Industries", ["Krishna Realtors"], "Apartments Developers, Resorts, Real Estate"),
    ("ball", "Sports &amp; Recreation Industries", ["Aadukalam"], "Indoor Sports complex"),
    ("ship", "Import Industries", ["Western Motors"], "JACK - Imports - Garments Industrial Machines"),
]
def _grid(x0, y0, cols, rows, dx, dy, w, h, col):
    return "".join(f'<rect x="{x0 + c * dx}" y="{y0 + r * dy}" width="{w}" height="{h}" rx="1" stroke="{col}" stroke-width="1.2"/>'
                   for r in range(rows) for c in range(cols))


_SVG = '<svg viewBox="0 0 220 160" fill="none" stroke-linecap="round" stroke-linejoin="round">'
_SEATS = "".join(
    f'<path d="M{x - 15} 150v-22h30v22" fill="#fff" stroke="{_G}" stroke-width="1.6"/>'
    f'<circle cx="{x}" cy="122" r="7" fill="#fff" stroke="{_B}" stroke-width="1.8"/>'
    f'<path d="M{x - 11} 150c0-12 5-19 11-19s11 7 11 19" fill="#fff" stroke="{_B}" stroke-width="1.8"/>'
    for x in (60, 94, 128, 162))
_NET = "".join(f"M{x} 104v16" for x in range(62, 168, 10))
_BOX1 = "".join(f'<rect x="{x}" y="96" width="22" height="16" fill="{_BF if i % 2 else "#fff"}" stroke="{_B}" stroke-width="1.5"/>'
                for i, x in enumerate(range(32, 142, 22)))
_BOX2 = "".join(f'<rect x="{x}" y="80" width="22" height="16" fill="{"#fff" if i % 2 else _BF}" stroke="{_B}" stroke-width="1.5"/>'
                for i, x in enumerate(range(43, 121, 22)))
VART = {
    # car showroom with a car in front
    "car": f"""{_SVG}
      <path d="M8 150h204" stroke="{_G}" stroke-width="2"/>
      <path d="M20 150V48h124v102" fill="{_BF}" stroke="{_B}" stroke-width="1.8"/>
      <path d="M12 48h140l-8-16H20z" fill="#fff" stroke="{_G}" stroke-width="2"/>
      <path d="M52 40h56" stroke="{_G}" stroke-width="1.6"/>
      <path d="M20 66h124M62 66v84M102 66v84" stroke="{_B}" stroke-width="1.1" opacity=".55"/>
      <path d="M62 140v-12l12-5 16-15h42l16 14 16 4v14z" fill="#fff" stroke="{_G}" stroke-width="2"/>
      <path d="M94 110h14v12H80zM112 110h18l12 12h-30z" fill="{_BF}" stroke="{_B}" stroke-width="1.4"/>
      <path d="M168 130h5M66 130h4" stroke="{_G}" stroke-width="2"/>
      <circle cx="84" cy="141" r="9" fill="#fff" stroke="{_B}" stroke-width="2"/><circle cx="84" cy="141" r="3" stroke="{_B}" stroke-width="1.4"/>
      <circle cx="152" cy="141" r="9" fill="#fff" stroke="{_B}" stroke-width="2"/><circle cx="152" cy="141" r="3" stroke="{_B}" stroke-width="1.4"/>
      <path d="M196 150V76" stroke="{_G}" stroke-width="2"/>
      <circle cx="196" cy="64" r="12" fill="{_BF}" stroke="{_B}" stroke-width="1.8"/>
      <path d="M189 67h14M190 67l2-5h8l2 5" stroke="{_B}" stroke-width="1.3"/>
    </svg>""",
    # heritage villa with veranda and a palm
    "hotel": f"""{_SVG}
      <path d="M8 150h204" stroke="{_G}" stroke-width="2"/>
      <path d="M30 150V86h140v64" fill="{_BF}" stroke="{_B}" stroke-width="1.8"/>
      <path d="M16 88l84-42 84 42z" fill="#fff" stroke="{_G}" stroke-width="2"/>
      <path d="M58 74l42-21 42 21" stroke="{_G}" stroke-width="1.1" opacity=".6"/>
      <circle cx="100" cy="72" r="5" stroke="{_B}" stroke-width="1.4"/>
      <path d="M30 98h140" stroke="{_G}" stroke-width="2"/>
      <path d="M46 98v52M72 98v52M128 98v52M154 98v52" stroke="{_G}" stroke-width="2"/>
      <path d="M90 150v-28a10 10 0 0 1 20 0v28" fill="#fff" stroke="{_B}" stroke-width="1.6"/>
      <rect x="53" y="110" width="12" height="16" rx="1" stroke="{_B}" stroke-width="1.4"/>
      <rect x="135" y="110" width="12" height="16" rx="1" stroke="{_B}" stroke-width="1.4"/>
      <path d="M82 150h36M86 145h28" stroke="{_G}" stroke-width="1.4"/>
      <path d="M198 150c-3-22-1-42 4-56" stroke="{_B}" stroke-width="2"/>
      <path d="M202 94c-10-7-21-5-27 4M202 94c8-9 18-9 24-3M202 94c-5-10-2-19 6-23M202 94c2 9 8 14 14 17M202 94c-9 2-15 8-17 16" stroke="{_B}" stroke-width="1.6"/>
      <path d="M14 150v-20h10v20M12 130h14" stroke="{_G}" stroke-width="1.6"/>
    </svg>""",
    # sewing machine on a work table
    "cart": f"""{_SVG}
      <path d="M8 150h204" stroke="{_G}" stroke-width="2"/>
      <path d="M26 112h168" stroke="{_G}" stroke-width="2.2"/>
      <path d="M40 112v38M180 112v38M40 136h140" stroke="{_G}" stroke-width="1.6"/>
      <rect x="52" y="104" width="122" height="8" rx="1.5" fill="{_BF}" stroke="{_B}" stroke-width="1.6"/>
      <path d="M62 104V92h12V80h-6a6 6 0 0 1-6-6v-6a6 6 0 0 1 6-6h84a8 8 0 0 1 8 8v34h-28V84H82v20z" fill="#fff" stroke="{_B}" stroke-width="2"/>
      <path d="M68 92v11M63 101h11" stroke="{_G}" stroke-width="1.6"/>
      <circle cx="166" cy="78" r="9" fill="#fff" stroke="{_G}" stroke-width="2"/><circle cx="166" cy="78" r="3" stroke="{_G}" stroke-width="1.4"/>
      <path d="M112 62v-8" stroke="{_G}" stroke-width="1.6"/>
      <rect x="106" y="44" width="12" height="10" rx="2" fill="{_BF}" stroke="{_G}" stroke-width="1.6"/>
      <path d="M108 49c-16-8-34 0-38 13" stroke="{_G}" stroke-width="1" stroke-dasharray="2 3"/>
      <path d="M150 112c10 1 14 8 12 18-1 6 2 10 7 12" fill="{_BF}" stroke="{_B}" stroke-width="1.4"/>
      <path d="M190 104v-30h18v30z" fill="{_BF}" stroke="{_B}" stroke-width="1.4"/>
      <path d="M190 84h18M199 74v-8" stroke="{_B}" stroke-width="1.2"/>
    </svg>""",
    # cinema hall: screen, curtains, audience
    "film": f"""{_SVG}
      <path d="M8 150h204" stroke="{_G}" stroke-width="2"/>
      <rect x="40" y="22" width="140" height="76" rx="3" fill="{_BF}" stroke="{_B}" stroke-width="2"/>
      <path d="M54 88l24-24 18 15 20-22 36 31" stroke="{_B}" stroke-width="1.4"/>
      <circle cx="152" cy="42" r="7" stroke="{_G}" stroke-width="1.4"/>
      <path d="M30 16h14c-5 30-5 58 0 88H30zM190 16h-14c5 30 5 58 0 88h14z" fill="#fff" stroke="{_G}" stroke-width="2"/>
      <path d="M24 16h172" stroke="{_G}" stroke-width="2.6"/>
      {_SEATS}
    </svg>""",
    # apartments, a block and a house
    "home": f"""{_SVG}
      <path d="M8 150h204" stroke="{_G}" stroke-width="2"/>
      <rect x="24" y="30" width="62" height="120" fill="{_BF}" stroke="{_B}" stroke-width="2"/>
      <path d="M20 30h70" stroke="{_G}" stroke-width="2.2"/>
      {_grid(33, 40, 3, 5, 16, 20, 9, 11, _B)}
      <path d="M48 150v-14h14v14" stroke="{_G}" stroke-width="1.6"/>
      <rect x="96" y="66" width="52" height="84" fill="#fff" stroke="{_G}" stroke-width="2"/>
      <path d="M92 66h60" stroke="{_G}" stroke-width="2.2"/>
      {_grid(104, 76, 3, 3, 14, 20, 8, 11, _B)}
      <path d="M160 150v-30l22-16 22 16v30" fill="{_BF}" stroke="{_B}" stroke-width="1.8"/>
      <path d="M154 124l28-22 28 22" stroke="{_G}" stroke-width="2"/>
      <rect x="176" y="132" width="11" height="18" stroke="{_B}" stroke-width="1.4"/>
    </svg>""",
    # indoor sports complex: badminton court
    "ball": f"""{_SVG}
      <path d="M8 150h204" stroke="{_G}" stroke-width="2"/>
      <path d="M14 150V72c0-28 40-48 96-48s96 20 96 48v78" fill="{_BF}" stroke="{_G}" stroke-width="2"/>
      <path d="M32 66c22-28 134-28 156 0M60 40v26M110 30v36M160 40v26" stroke="{_G}" stroke-width="1" opacity=".5"/>
      <path d="M38 150l22-30h100l22 30z" fill="#fff" stroke="{_B}" stroke-width="1.4"/>
      <path d="M110 120v30M49 135h122" stroke="{_B}" stroke-width="1"/>
      <path d="M52 134v-30M168 134v-30" stroke="{_G}" stroke-width="2"/>
      <path d="M52 104h116v16H52z" fill="#fff" stroke="{_B}" stroke-width="1.3"/>
      <path d="{_NET}" stroke="{_B}" stroke-width=".7" opacity=".6"/>
      <ellipse cx="74" cy="76" rx="9" ry="12" transform="rotate(-30 74 76)" stroke="{_B}" stroke-width="1.8"/>
      <path d="M79 86l10 14" stroke="{_B}" stroke-width="2.4"/>
      <circle cx="132" cy="74" r="3.2" fill="{_G}" stroke="{_G}"/>
      <path d="M134 72l10-9M132 71l5-11M135 75l12-4" stroke="{_G}" stroke-width="1.3"/>
      <path d="M90 82c12-10 24-12 38-9" stroke="{_G}" stroke-width="1" stroke-dasharray="2 4"/>
    </svg>""",
    # cargo ship with containers at a port crane
    "ship": f"""{_SVG}
      <path d="M8 146c10-5 20 5 30 0s20 5 30 0 20 5 30 0 20 5 30 0 20 5 30 0 20 5 30 0" stroke="{_B}" stroke-width="1.6"/>
      <path d="M22 154c10-4 20 4 30 0s20 4 30 0 20 4 30 0 20 4 30 0" stroke="{_B}" stroke-width="1" opacity=".5"/>
      <path d="M18 112h156l-16 28H34z" fill="#fff" stroke="{_G}" stroke-width="2"/>
      {_BOX1}
      {_BOX2}
      <rect x="146" y="76" width="18" height="36" fill="#fff" stroke="{_G}" stroke-width="2"/>
      <path d="M150 86h10M150 94h10M152 76v-10h8v10" stroke="{_G}" stroke-width="1.6"/>
      <path d="M194 146V30M206 146V30M194 30h12M206 30h-60M156 30v24" stroke="{_G}" stroke-width="2"/>
      <path d="M194 50l12 14M206 64l-12 14M194 78l12 14M206 92l-12 14" stroke="{_G}" stroke-width="1.1"/>
      <rect x="150" y="54" width="12" height="8" fill="{_BF}" stroke="{_B}" stroke-width="1.4"/>
      <path d="M186 146h28" stroke="{_G}" stroke-width="2.2"/>
    </svg>""",
}
def verticals_section():
    tabs, panels = [], []
    for k, (ic, title, names, desc) in enumerate(verticals):
        on = k == 0
        tabs.append(f'''          <button class="verts-tab{" active" if on else ""}" type="button" role="tab" id="vert-tab-{k + 1}" aria-controls="vert-{k + 1}" aria-selected="{"true" if on else "false"}">
            <span class="verts-num" aria-hidden="true">{k + 1:02d}</span><span>{title}</span><i class="verts-progress" aria-hidden="true"></i>
          </button>''')
        companies = "".join(f"<li>{name}</li>" for name in names)
        about = f'\n              <p>{desc}</p>' if desc else ""
        panels.append(f'''          <article class="verts-panel{" active" if on else ""}" role="tabpanel" id="vert-{k + 1}" aria-labelledby="vert-tab-{k + 1}">
            <div class="verts-art" aria-hidden="true">{VART[ic]}</div>
            <div class="verts-info">
              <h3>{title}</h3>
              <ul>{companies}</ul>{about}
            </div>
          </article>''')
    tabs, panels = "\n".join(tabs), "\n".join(panels)
    return f'''    <section class="section verts" data-verts aria-labelledby="verts-heading">
      <div class="container">
        <div class="section-head reveal">
          <p class="eyebrow">Our Vertical</p>
          <h2 id="verts-heading">Our Verticals</h2>
        </div>
        <div class="verts-body reveal">
        <div class="verts-tabs" role="tablist" aria-label="Our verticals">
{tabs}
        </div>
        <div class="verts-stage">
{panels}
        </div>
        </div>
      </div>
    </section>
'''


vert = head("Our Verticals | GreenDots Construction",
            "The group of companies behind GreenDots: automobile, hospitality, trading, entertainment, real estate, sports and import industries.",
            "ourvertical.html") + header("verticals") + banner("About Us", "Our Vertical") + verticals_section() + FOOTER
write("ourvertical.html", vert)

# ------------------------------------------------------------------ SERVICES
svc = [
    ("images/services/joint-venture.jpg", "Joint Venture", "handshake", "JV Construction",
     "GreenDots partners with leading firms to execute Joint Venture (JV) Construction projects, combining expertise and resources to deliver high-quality builds that meet shared objectives. Our collaborative approach ensures seamless execution."),
    ("images/services/turnkey-contract.jpg", "Turnkey contract construction", "grid", "Turnkey Construction",
     "With our Turnkey Construction services, we manage the entire project lifecycle, from design to delivery, providing a hassle-free, ready-to-use solution. We handle every detail, ensuring your project is completed on time and within budget."),
    ("images/services/interior.jpg", "Modern interior", "sofa", "Interior Designs",
     "Our Interior Design services focus on creating functional and visually stunning spaces that reflect your vision. Whether it's residential or commercial, we blend creativity with practicality to enhance every corner of your environment."),
    ("images/services/renovation.jpg", "Kitchen renovation", "hammer", "Renovations",
     "GreenDots specializes in Renovations that revitalize and transform existing spaces, ensuring they meet modern standards and aesthetics. We provide tailored solutions to upgrade your property while maintaining its unique character."),
]
scards = "\n".join(f'''          <article class="card card-photo svc-card reveal" style="--i:{k}">
            <div class="svc-media">
              <img class="card-img" src="{img}" alt="{alt}" loading="lazy" />
              <span class="svc-num" aria-hidden="true">0{k + 1}</span>
            </div>
            <div class="card-body">
              <div class="icon" aria-hidden="true">{icon(ic).replace("<path ", '<path pathLength="1" ')}</div>
              <h3>{title}</h3>
              <p>{text}</p>
            </div>
          </article>''' for k, (img, alt, ic, title, text) in enumerate(svc))
services = head("Our Services | GreenDots Construction",
                "JV Construction, Turnkey Construction, Interior Designs and Renovations by GreenDots, Puducherry.",
                "service_main.html") + header("services") + banner("Our Services", "Services") + f'''
    <section class="section">
      <div class="container">
        <div class="section-head reveal">
          <p class="eyebrow">Our Services</p>
          <h2>GreenDots Services</h2>
          <p>At GreenDots, we offer a comprehensive range of construction and design services tailored to meet diverse project needs.</p>
        </div>
        <div class="cards cards-4 svc-grid" data-svc>
{scards}
        </div>
      </div>
    </section>
''' + FOOTER
write("service_main.html", services)


# ------------------------------------------------------------------ PROJECT PAGES
def project_page(file, key, title, h1, rows, body, extra, desc):
    return head(f"{title} | GreenDots Construction", desc, file) + header(key) + banner(title, f'<a href="index.html#projects">Projects</a><span aria-hidden="true">/</span><span>{title}</span>',
                                                                      banner_video(PROJECT_VIDEOS[key]) if key in PROJECT_VIDEOS else None) + f'''
    <section class="section">
      <div class="container">
        <div class="project-panel-bar"><a class="project-close" href="index.html#projects">← Back to Projects</a></div>
        <div class="section-head reveal">
          <p class="eyebrow">Project Details</p>
          <h2>{h1}</h2>
        </div>
{details(rows)}
{body}
      </div>
    </section>
{extra}''' + FOOTER


rainbow_timeline = f'''
    <section class="section section-tint" id="progress">
      <div class="container">
        <div class="section-head reveal">
          <p class="eyebrow">Rainbow Nagar Apartment</p>
          <h2>Site Construction Phase</h2>
          <p>Tap any photo to enlarge it.</p>
        </div>
        <ol class="timeline">
          <li class="reveal">
            <div class="timeline-meta">
              <span class="timeline-date">January 2025</span>
              <h3>Foundation of a building</h3>
              <p>Greendots completes the plinth level to establish a strong foundation, ensuring stability and load-bearing capacity for the structure.</p>
              <span class="status">Status: Completed</span>
            </div>
            {gallery([("images/journey/foundation-5.jpg", "Foundation of a building - Image 1"),
                      ("images/journey/foundation-3.jpg", "Foundation of a building - Image 2"),
                      ("images/journey/foundation-4.jpg", "Foundation of a building - Image 3"),
                      ("images/journey/foundation-2.jpg", "Foundation of a building - Image 4"),
                      ("images/journey/foundation-1.jpg", "Foundation of a building - Image 5")], "foundation")}
          </li>
          <li class="reveal">
            <div class="timeline-meta">
              <span class="timeline-date">August 2024</span>
              <h3>Borewell Drilling Process</h3>
              <p>Greendots starts borewell drilling to ensure a reliable, sustainable water source for the construction site.</p>
              <span class="status">Status: Completed</span>
            </div>
            {gallery([("images/journey/borewell-1.jpg", "Borewell Drilling Process - Image 1"),
                      ("images/journey/borewell-2.jpg", "Borewell Drilling Process - Image 2"),
                      ("images/journey/borewell-3.jpg", "Borewell Drilling Process - Image 3")], "borewell")}
          </li>
          <li class="reveal">
            <div class="timeline-meta">
              <span class="timeline-date">August 2024</span>
              <h3>Bhoomi Pooja</h3>
              <p>Bhoomi Pooja at Greendots marks the start of a new project, seeking blessings for success.</p>
              <span class="status">Status: Completed</span>
            </div>
            {gallery([("images/journey/bhoomi-pooja-3.jpg", "Bhoomi Pooja - Image 1"),
                      ("images/journey/bhoomi-pooja-4.jpg", "Bhoomi Pooja - Image 2"),
                      ("images/journey/bhoomi-pooja-1.jpg", "Bhoomi Pooja - Image 3"),
                      ("images/journey/bhoomi-pooja-2.jpg", "Bhoomi Pooja - Image 4"),
                      ("images/journey/bhoomi-pooja-5.jpg", "Bhoomi Pooja - Image 5"),
                      ("images/journey/bhoomi-pooja-6.jpg", "Bhoomi Pooja - Image 6")], "pooja")}
          </li>
        </ol>
      </div>
    </section>
'''

write("rainbow-site.html", project_page(
    "rainbow-site.html", "rainbow", "Rainbow Nagar Apartment", "Rainbow Nagar Apartment",
    [("building", "Project Name", "Apartments Building"), ("user", "Client Details", "Private party"),
     ("clock", "Project Duration", "18 Months"), ("pin", "Location", "Rainbow Nagar, Puducherry")],
    f'''        <div class="project-detail reveal">
          <div>
            <h3>Project Description</h3>
            <p>This 18-month apartment building project is located in the vibrant neighborhood of Rainbow Nagar, Puducherry. Designed to offer modern living spaces, the apartments are built with high-quality materials and attention to detail. The project caters to a private client, aiming to create comfortable, spacious homes with excellent amenities.</p>
            <p>Once completed, the development will enhance the area’s residential appeal, providing a premium lifestyle experience.</p>
          </div>
          {gallery([("images/projects/rainbow-nagar-hero.jpg", "Rainbow Nagar Apartment"),
                    ("images/projects/rainbow-nagar-front.jpg", "Rainbow Nagar Apartment - front elevation"),
                    ("images/projects/rainbow-nagar-day.jpg", "Rainbow Nagar Apartment - day view"),
                    ("images/projects/rainbow-nagar-night.jpg", "Rainbow Nagar Apartment - evening view")], "rainbow").replace('class="gallery"', 'class="gallery gallery-lead"')}
        </div>''',
    rainbow_timeline,
    "Rainbow Nagar Apartment by GreenDots: an 18-month apartment building project in Rainbow Nagar, Puducherry."))

write("resort.html", project_page(
    "resort.html", "resort", "Resort", "Resort",
    [("building", "Project Name", "Resort Building"), ("user", "Client Details", "Private party"),
     ("clock", "Project Duration", "18 Months"), ("pin", "Location", "Puducherry")],
    f'''        <div class="reveal">
          {gallery([("images/projects/resort-entrance.jpg", "Resort - entrance"),
                    ("images/projects/resort-aerial.jpg", "Resort - aerial view"),
                    ("images/projects/resort-roof-plan.jpg", "Resort - roof plan")], "resort").replace('class="gallery"', 'class="gallery gallery-lead"')}
        </div>''', "", "Resort Building project by GreenDots Construction, Puducherry."))

write("petrolbunk.html", project_page(
    "petrolbunk.html", "petrol", "Lawspet Petrol Bunk", "Lawspet Petrol Bunk",
    [("building", "Project Name", "Petrol Bunk"), ("user", "Client Details", "Private party"),
     ("clock", "Project Duration", "18 Months"), ("pin", "Location", "Lawspet, Puducherry")],
    '''        <div class="coming-soon reveal">
          <img src="images/projects/petrol-bunk.jpg" alt="Lawspet Petrol Bunk - coming soon" loading="lazy" />
        </div>''', "", "Lawspet Petrol Bunk project by GreenDots Construction, Lawspet, Puducherry."))

# ------------------------------------------------------------------ CONTACT
contact = head("Contact | GreenDots Construction",
               "Contact GreenDots Construction: #10 - ECR, Pakkamudianpet, Puducherry - 605008. Phone +91 988 43 43 988.",
               "contact.html") + header("contact") + banner("Contact", "Contact") + f'''
    <section class="section">
      <div class="container contact">
{form("SEND ME", '<h2 class="form-title">Keep in Touch</h2>', "We’re here to help you with any inquiries or project needs. Reach out to us today and let’s start building together.")}        <div class="contact-info reveal">
          <p class="eyebrow">Contact</p>
          <h2>Contact Us</h2>
          <ul class="info-list">
            <li><strong>Address</strong><span>{ADDRESS}</span></li>
            <li><strong>Phone</strong><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
            <li><strong>Email</strong><a href="mailto:{EMAIL}">{EMAIL}</a></li>
            <li><strong>Business Hours</strong><span>Monday to Friday : 9 am to 8 pm<br />Saturday : 10 am to 4 pm<br />Sunday : Closed<br />Support Hours in 24/7 Everyday</span></li>
            <li><strong>WhatsApp</strong><a href="https://wa.me/{PHONE_TEL[1:]}" target="_blank" rel="noopener">Chat with us</a></li>
          </ul>
        </div>
      </div>
    </section>
''' + FOOTER
write("contact.html", contact)


# ------------------------------------------------------------------ assemble one page
def body_of(name):
    html = PAGES[name]
    start = html.index("</section>", html.index('class="page-banner')) + len("</section>\n")
    return html[start:html.index(FOOTER)]


home = PAGES["index.html"]
main_start = home.index('<main id="main">\n') + len('<main id="main">\n')
home_body = home[main_start:home.index(FOOTER)]
part_intro = home_body[:home_body.index("    <!-- Feature works -->")]
part_projects = home_body[home_body.index("    <!-- Feature works -->"):home_body.index("    <!-- Why choose us -->")]
part_why = home_body[home_body.index("    <!-- Why choose us -->"):home_body.index("    <!-- Get in touch -->")]


def block(anchor, html, tint=None):
    if tint is not None:
        html = html.replace('<section class="section">', f'<section class="section{tint}">', 1)
    return f'    <div id="{anchor}" class="anchor-block">\n{html}    </div>\n'


page = (home[:main_start]
        + part_intro.replace('<section class="hero hero-video">', '<section class="hero hero-video" id="home">')
        + block("about", body_of("aboutus.html"))
        + block("verticals", body_of("ourvertical.html"))
        + block("services", body_of("service_main.html"))
        + part_projects.replace('id="projects"', 'id="feature-works"').replace("    <!-- Feature works -->\n", "    <!-- Projects -->\n    <div id=\"projects\" class=\"anchor-block\">\n", 1) + "    </div>\n"
        + part_why
        + block("contact", body_of("contact.html"), " section-tint")
        + FOOTER)

# every link that pointed to another page now jumps to its section on index.html (except dedicated project pages)
for old, new in (('href="index.html#projects"', 'href="#projects"'), ('href="index.html"', 'href="#home"'),
                 ('href="aboutus.html"', 'href="#about"'), ('href="ourvertical.html"', 'href="#verticals"'),
                 ('href="service_main.html"', 'href="#services"'), ('href="contact.html"', 'href="#contact"')):
    page = page.replace(old, new)
page = page.replace('<a href="#home" class="brand"', '<a href="#home" class="brand"')

(ROOT / "index.html").write_text(page, encoding="utf-8")
print("wrote index.html (single page)")

# Write dedicated project detail pages so clicking any project card opens its own page
for pname in ("rainbow-site.html", "resort.html", "petrolbunk.html"):
    sub = PAGES[pname]
    for old, new in (('href="#home"', 'href="index.html#home"'),
                     ('href="#about"', 'href="index.html#about"'),
                     ('href="#services"', 'href="index.html#services"'),
                     ('href="#projects"', 'href="index.html#projects" class="active" aria-current="page"'),
                     ('href="#contact"', 'href="index.html#contact"'),
                     ('href="aboutus.html"', 'href="index.html#about"'),
                     ('href="ourvertical.html"', 'href="index.html#verticals"'),
                     ('href="service_main.html"', 'href="index.html#services"'),
                     ('href="contact.html"', 'href="index.html#contact"')):
        sub = sub.replace(old, new)
    (ROOT / pname).write_text(sub, encoding="utf-8")
    print(f"wrote {pname}")
