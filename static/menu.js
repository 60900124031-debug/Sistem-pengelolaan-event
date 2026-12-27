// Menu geser dari kiri untuk layar kecil. Dibungkus fungsi agar variabel tidak bentrok.
(() => {
  const nav = document.querySelector("nav");
  if (!nav) return;

  const gaya = document.createElement("style");
  gaya.textContent = `
    .tombol-laci, .latar-laci { display: none; }
    @media (max-width: 760px) {
      body { padding-top: 64px; }
      .tombol-laci { display: block; position: fixed; top: 10px; left: 10px; z-index: 10; font-size: 1.6rem; line-height: 1; padding: 6px 16px; }
      nav.laci { position: fixed; top: 0; bottom: 0; left: 0; width: 260px; max-width: 80%; margin: 0; padding: 20px 16px;
        flex-direction: column; flex-wrap: nowrap; z-index: 30; transform: translateX(-100%); visibility: hidden;
        transition: transform .25s, visibility .25s; }
      nav.laci::before { width: auto; padding: 0 12px 20px; }
      nav.laci.buka { transform: translateX(0); visibility: visible; }
      .latar-laci.buka { display: block; position: fixed; inset: 0; z-index: 20; background: rgba(0, 0, 0, .45); }
    }`;
  document.head.append(gaya);

  const tombol = document.createElement("button");
  tombol.type = "button";
  tombol.className = "tombol-laci";
  tombol.textContent = "⋮";
  tombol.setAttribute("aria-label", "Buka menu");

  const latar = document.createElement("div");
  latar.className = "latar-laci";

  const atur = (terbuka) => {
    nav.classList.toggle("buka", terbuka);
    latar.classList.toggle("buka", terbuka);
    tombol.setAttribute("aria-expanded", terbuka);
  };
  tombol.onclick = () => atur(true);
  latar.onclick = () => atur(false);
  document.addEventListener("keydown", (e) => e.key === "Escape" && atur(false));

  nav.classList.add("laci");
  document.body.append(tombol, latar);
  atur(false);
})();
