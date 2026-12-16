/* Thank-you page: greet by name, embed the booking calendar inline (pre-filled) */
(function () {
  const q = new URLSearchParams(location.search);
  let lead = {};
  try { lead = JSON.parse(sessionStorage.getItem("zgLead") || "{}"); } catch {}
  const first = (q.get("name") || (lead.name || "").split(" ")[0] || "").trim().slice(0, 40);
  if (first) document.getElementById("tyName").textContent = ", " + first;

  const frame = document.getElementById("tyFrame"), loading = document.getElementById("tyLoading");
  const u = new URL("https://api.leadconnectorhq.com/widget/booking/Km0nlAk8Qe2W4bS4EdKs");
  if (lead.name) { const p = lead.name.trim().split(/\s+/); u.searchParams.set("first_name", p[0]); if (p.length > 1) u.searchParams.set("last_name", p.slice(1).join(" ")); }
  if (lead.email) u.searchParams.set("email", lead.email);
  frame.addEventListener("load", () => { loading.hidden = true; });
  frame.src = u.toString();
  const s = document.createElement("script"); s.src = "https://link.msgsndr.com/js/form_embed.js"; document.body.appendChild(s);
})();
