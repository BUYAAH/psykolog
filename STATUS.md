# Status: julierahbekpsykolog.dk

_Last updated: 2026-12-04_

## Wishes for the site

### Technical
- **Framework:** Django 6.1, Python 3.13.
- **Apps:**
  - `account` holds only the custom user model.
  - `core` holds everything else.
- **Login:** users log in with email, not username. The admin is enough for now; no public login pages.
- **Language:** all page content is in Danish (`LANGUAGE_CODE = "da"`, `Europe/Copenhagen`).
- **Frontend:** Bootstrap 5 (CSS + JS) from CDN. htmx from CDN, but only where JavaScript is actually needed (commented out in `base.html` for now). Fonts from Google Fonts (Cormorant Garamond + Karla).
- **Configuration:** settings come from `.env` via python-dotenv. `.env` is never committed.
- **Database:** SQLite.
- **Hosting:** PythonAnywhere, on the custom domain `julierahbekpsykolog.dk`.
- **Source code:** GitHub, `BUYAAH/psykolog`.
- **Production security:** HTTPS redirect, secure cookies and HSTS, active only when `DEBUG=False`.

### Design
Three mockups are in `mocks/` (plain HTML, open directly in a browser).

| Mock | Feel | Colors | Fonts |
|------|------|--------|-------|
| `a-nordisk-ro.html` | Calm, Nordic, sage green | `#f6f4ef` bg, `#7d9480` sage | Cormorant Garamond + Karla |
| `b-varm-personlig.html` | Warm, personal, clay/sand | `#fbf6f0` bg, `#c46e4e` clay | DM Serif Display + DM Sans |
| `c-moderne-minimal.html` | Modern, minimal, navy accent | `#f4f3f0` bg, `#2f4a6b` accent | Instrument Serif + Inter |

**Chosen: Mock A (Nordisk ro).** Julie liked all three but mostly A. B and C are kept in `mocks/` in case she wants to borrow from them later.

Design decisions so far:
- **Personality first.** For a psychologist practice, who she is and how she looks matters most. So **Om mig comes right after the hero**, before Ydelser.
- **Section order:** Hero → Om mig → Ydelser → Klinikken → Priser → Kontakt → footer with Persondata.
- **Written in Bootstrap.** The developer knows Bootstrap well, so layout and components are Bootstrap classes (grid, navbar, cards, list-group, badges). Custom CSS is only for things Bootstrap can't do.
- **Theme by overriding Bootstrap's CSS variables** (`--bs-body-bg`, `--bs-body-font-family`, …) at the top of `static/css/style.css`, plus custom `btn-sage` and `btn-outline-sage` buttons.
- **Bootstrap JS stays.** The mobile burger menu (navbar collapse) and the dismissible messages in `base.html` need it.
- **Pulsing green dot** in front of "Under 2 ugers ventetid for nye klienter". It is turned off for visitors who prefer reduced motion.

### Content (consistent across the mocks)
- **Who:** Julie Rahbek, autoriseret psykolog.
  - Cand.psych., Aalborg Universitet, 2013.
  - Autoriseret af Psykolognævnet, 2016.
  - 10 years in the municipality, own practice since 2023.
- **Approach (mock C):** integrative, based on attachment theory and emotion-focused therapy (EFT), drawing on ACT and compassion-focused therapy.
- **Services and prices:**
  - Individuel terapi: 50 min, 1.100 kr.
  - Online terapi: 50 min, 1.100 kr. The video link is sent by email after booking.
  - Parterapi: 90 min, 1.700 kr.
  - Undersøgelser: mostly work-related.
- **Not accepted:** clients referred with a subsidy from sygesikringen. The site links to sundhed.dk instead.
- **Afbud (cancellations):** by 13:00 the day before, via SMS, phone or email. Late cancellations are charged in full.
- **Klinik:** Hækken 3, 9310 Vodskov (Vester Hassing), about 20 min from Aalborg. Bus 1 stops at the door. Free parking.
- **Kontakt:** 60 58 99 32 · julierahbekpsykolog@gmail.com
- **CVR:** 44205122
- **Footer promise:** "Ingen cookies" (no cookies).
- **Booking:** "Book tid" currently points to the contact section (phone or email). There is no online booking system.

## Current status

### Done
- [x] Django project (`config/`) with the `account` and `core` apps.
- [x] Custom `account.User` with email login and a `UserManager`, plus an adapted admin.
- [x] Initial migration created and applied. Superuser created.
- [x] Settings read from `.env`. `.env.example` is filled in for production.
- [x] Danish locale and time zone. `LocaleMiddleware` is on.
- [x] Production security settings in place. `check --deploy` shows only the expected HSTS warnings.
- [x] `templates/base.html` (`lang="da"`, Bootstrap + htmx CDN, CSRF header for htmx, messages).
- [x] `core` home view at `/` with a placeholder page.
- [x] `static/` folder, plus `STATIC_ROOT=staticfiles/` and `media/` for PythonAnywhere.
- [x] `requirements.txt`, `.gitignore`, `DEPLOY.md`.
- [x] Git initialized and pushed to GitHub (`main`).
- [x] Three mocks made from the old site's content. Mock A chosen.
- [x] **Home page built from Mock A** in Bootstrap, as a single page:
  - `core/templates/core/home.html` is the page.
  - `core/views.py` holds services, prices and experience tags as Python lists, so they can be edited without touching the HTML.
  - `static/css/style.css` holds the theme and a few custom touches: the arched portrait, equal-size photos, the pulsing dot and the sticky header.
- [x] Photos copied from the old site into `static/img/` (`portraet.jpg`, `terapilokale.jpg`, `ventevaerelse.jpg`, `klinikken.jpg`). They were resized to at most 1600 px (about 4 MB → 200–450 KB) and stripped of EXIF/GPS data.
- [x] Persondata text (from the old site) in a fold-out `<details>` in the footer.
- [x] Meta description on the home page.
- [x] **Content is editable in the admin** (`core/models.py`, `core/admin.py`):
  - `SiteSettings`, a single record called "Hjemmesidens tekster": hero, waiting-time notice, Om mig in her own words plus a quote, an optional link to her authorisation, price notes, contact info and phone hours.
  - Lists Julie can add to, reorder (`order`) and hide (`visible`): `Topic`, `Service`, `Price`, `Step` and `FAQ`.
  - Data migration `0002_initial_content` fills everything with the old site's text plus draft texts.
  - Tests in `core/tests.py` cover the page and the admin pages.
- [x] **New sections** based on comparing with other psychologist sites:
  - **Hvad kan jeg hjælpe med?** Topics in everyday language. (The tags under Om mig were removed, since they repeated this section.)
  - **Sådan foregår det:** three numbered steps.
  - **Spørgsmål og svar:** a Bootstrap accordion.
  - **Crisis box** in Kontakt (lægen, lægevagten, 112, Livslinien 70 201 201).
  - **Warning not to send sensitive health information** by mail or SMS.
  - **Sticky "Ring" button** on phones.
  - **Footer:** a complaints link to Styrelsen for Patientklager.
  - **Kontakt:** a "Find vej" link to Google Maps. It's a plain link, not an embedded map, so no cookies.
  - **Local SEO:** page title "Psykolog i Vodskov ved Aalborg" and schema.org `Psychologist` data (JSON-LD).
  - Dansk Psykolog Forening membership shown under Om mig.
- New page order: Hero → Om mig → Hvad kan jeg hjælpe med → Ydelser → Sådan foregår det → Klinikken → Priser → Spørgsmål → Kontakt.

### Next up
- [ ] **New photos (coming soon).** The only portrait from the old site is 337×600 px and looks soft at the new size. Since visuals matter so much, new photos will help a lot: 1–2 warm portraits, ideally one in the therapy room.
- [ ] **Julie rewrites the draft texts in her own words** (Admin → Hjemmesidens tekster and the lists). Drafts: the quote, all "Hvad kan jeg hjælpe med" topics, the three steps and all FAQ answers. Also check prices, waiting time, services and personal details.
- [ ] Julie fills in **phone hours** and the **link to her entry in the authorisation register**. Both are hidden until filled in.
- [ ] Double-check the crisis box's phone numbers and wording (Livslinien 70 201 201), and the Styrelsen for Patientklager link (stpk.dk).
- [ ] When the new photos arrive: put her photo in the hero.
- [ ] Create a **Google Business Profile** for the clinic. This is done outside the code.
- [ ] Look over the page in a browser at desktop and mobile widths. So far it has only been checked with `manage.py check` and a test render.

### Not started
- [ ] Decide whether the single page stays or is split into separate pages later.
- [ ] Remaining SEO basics: Open Graph, `robots.txt`, sitemap, favicon.
- [ ] Photo uploads in the admin (needs Pillow and media serving). For now, photos live in `static/img/`.
- [ ] Deploy to PythonAnywhere (see `DEPLOY.md`). The custom domain needs a paid plan.
- [ ] DNS for `julierahbekpsykolog.dk` and `www`, plus a Let's Encrypt certificate.
- [ ] Raise `SECURE_HSTS_SECONDS` to `31536000` once HTTPS is confirmed working.

## Open questions
1. ~~**Which mock?**~~ Settled: Mock A, with Om mig moved up.
2. ~~**Editable content?**~~ Settled: yes. Texts, prices, topics, steps and FAQ are edited in the admin.
3. **Contact form?** Is phone and email enough, or should there be a form? A form would need an email backend on PythonAnywhere, for example SMTP.
4. **Online booking?** Is it needed now or later? The mocks don't include it.
5. **"Ingen cookies" and GDPR:**
   - The mocks load Google Fonts and the site loads Bootstrap/htmx from CDNs. This sends visitors' IP addresses to third parties, which matters under GDPR.
   - Consider self-hosting the fonts, and possibly Bootstrap and htmx, in `static/`.
   - Django admin login sets cookies, but that only affects Julie.
6. ~~**Dansk Psykolog Forening?**~~ Settled: she is a member. It is shown in the Om mig facts row.
7. ~~**htmx?**~~ Settled: the script tag is commented out in `base.html` until a page needs it.
8. **Email address:** keep the Gmail address, or use one on the domain (e.g. `kontakt@julierahbekpsykolog.dk`)?
