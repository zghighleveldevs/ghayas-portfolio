/* Booking popup: opens your GoHighLevel booking calendar in a modal on any page.
   Any link with data-cal (or to the booking widget URL) opens it. */
(function () {
  const URL_BASE = "https://api.leadconnectorhq.com/widget/booking/Km0nlAk8Qe2W4bS4EdKs";
  const dlg = document.createElement("dialog");
  dlg.className = "cal";
  dlg.setAttribute("aria-label", "Book a free discovery call");
  dlg.innerHTML = `
    <div class="cal-card">
      <div class="cal-head">
        <span class="cal-ic"><svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18"/></svg></span>
        <div><strong>Free Discovery Call</strong><small>30 minutes · GoHighLevel, ads &amp; automation</small></div>
        <button type="button" class="cal-x" aria-label="Close"><svg class="i" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
      </div>
      <div class="cal-body">
        <div class="cal-loading"><span></span>Loading available times…</div>
        <iframe id="Km0nlAk8Qe2W4bS4EdKs_popup" title="Book a call with Ghayas Ahmed" loading="lazy" allow="payment" scrolling="yes"></iframe>
      </div>
      <a class="cal-alt" href="${URL_BASE}" target="_blank" rel="noopener">Calendar not loading? Open it in a new tab</a>
    </div>`;
  document.body.appendChild(dlg);
  const frame = dlg.querySelector("iframe"), loading = dlg.querySelector(".cal-loading");
  frame.addEventListener("load", () => { if (frame.src) loading.hidden = true; });
  function open(e) {
    if (!dlg.showModal) return;              // very old browsers: follow the link
    e && e.preventDefault();
    if (!frame.src) frame.src = URL_BASE;
    document.querySelector(".mnav.open") && document.getElementById("burger")?.click();
    dlg.showModal(); document.body.classList.add("svm-open");
  }
  const close = () => dlg.close();
  dlg.querySelector(".cal-x").addEventListener("click", close);
  dlg.addEventListener("click", e => { if (e.target === dlg) close(); });
  dlg.addEventListener("close", () => document.body.classList.remove("svm-open"));
  document.addEventListener("click", e => {
    const a = e.target.closest("[data-cal], a[href^='https://api.leadconnectorhq.com/widget/booking/Km0nlAk8Qe2W4bS4EdKs']");
    if (a && !a.classList.contains("cal-alt")) open(e);
  });
  window.zgOpenCalendar = open;
})();
