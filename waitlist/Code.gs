/**
 * Moongarden waitlist: receives the site form and appends a row to this Sheet.
 * Setup: Extensions > Apps Script in the Sheet, paste this, Deploy > New deployment >
 * Web app, Execute as: Me, Who has access: Anyone. Copy the /exec URL to the site.
 */
const SHEET_NAME = 'Waitlist';

function doPost(e) {
  const p = (e && e.parameter) || {};
  const email = String(p.email || '').trim().toLowerCase();
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || email.length > 254) return out_('invalid');
  if (p.company_site) return out_('ok'); // bot trap

  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const ss = SpreadsheetApp.getActiveSpreadsheet();
    let sh = ss.getSheetByName(SHEET_NAME);
    if (!sh) {
      sh = ss.insertSheet(SHEET_NAME);
      sh.appendRow(['Time', 'Email', 'Language', 'Page', 'Referrer']);
      sh.setFrozenRows(1);
    }
    const last = sh.getLastRow();
    const existing = last > 1 ? sh.getRange(2, 2, last - 1, 1).getValues().flat() : [];
    if (existing.indexOf(email) === -1) {
      sh.appendRow([new Date(), email, clip_(p.lang, 8), clip_(p.page, 200), clip_(p.ref, 300)]);
    }
  } finally {
    lock.releaseLock();
  }
  return out_('ok');
}

function doGet() { return out_('Moongarden waitlist endpoint'); }

function clip_(v, n) {
  // Leading = + - @ would make Sheets read the value as a formula.
  return String(v || '').slice(0, n).replace(/^[=+\-@]/, "'$&");
}
function out_(msg) { return ContentService.createTextOutput(msg); }
