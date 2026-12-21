# Moongarden site

Static site for Moongarden (CREAM Works Oy). Source design: Design canvas board LandingV14.

- `index.html` is generated: `python3 tools/build.py canvas/LandingV14.dc.html index.html`
- Change domain and waitlist endpoint at the top of `tools/build.py`, then rebuild.
- `privacy/index.html`, `robots.txt`, `sitemap.xml` also name the domain (moongarden.works placeholder).
- Logo files and the eye-following `moongarden-logo.js` come from the logo work (project files `moongarden/logo/`).

## Waitlist: Google Sheet + Apps Script (about 5 minutes)

1. In CREAM's Google Drive, create a Sheet named "Moongarden waitlist".
2. Extensions > Apps Script. Replace the code with `waitlist/Code.gs`. Save.
3. Deploy > New deployment > type Web app. Execute as: Me. Who has access: Anyone. Deploy and allow access.
4. Copy the Web app URL (ends with `/exec`) into `WAITLIST_URL` in `tools/build.py` and rebuild.
5. Test: submit the form once; a row appears in the "Waitlist" tab.

Until the URL is set, the form opens an email to the fallback address.
Code changes need Deploy > Manage deployments > Edit > New version, or the URL keeps the old code.
