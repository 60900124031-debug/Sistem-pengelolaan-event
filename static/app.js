const el = (id) => document.getElementById(id);

async function api(url, method = "GET", body) {
  const respons = await fetch(url, {
    method,
    headers: body ? { "Content-Type": "application/json" } : {},
    body: body ? JSON.stringify(body) : undefined,
  });
  const data = respons.status === 204 ? null : await respons.json();
  if (!respons.ok) {
    const detail = Array.isArray(data.detail)
      ? data.detail.map((d) => `${d.loc.at(-1)} tidak valid`).join(", ")
      : data.detail;
    throw new Error(data.pesan || detail || "Terjadi kesalahan");
  }
  return data;
}

// textContent dipakai agar data pengguna tidak dijalankan sebagai HTML
function buat(tag, isi) {
  const elemen = document.createElement(tag);
  if (isi instanceof Node) elemen.append(isi);
  else elemen.textContent = isi;
  return elemen;
}

const IKON = {
  Detail: '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
  Ubah: '<path d="M4 20h4L19 9l-4-4L4 16v4z"/><path d="M13.5 6.5l4 4"/>',
  Hapus: '<path d="M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3"/>',
};

function beriIkon(elemen, label) {
  elemen.innerHTML = `<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${IKON[label]}</svg>`;
  elemen.className = `ikon ${label.toLowerCase()}`;
  elemen.title = label;
  elemen.setAttribute("aria-label", label);
}

function tombol(label, aksi) {
  const b = buat("button", label);
  b.type = "button";
  if (IKON[label]) beriIkon(b, label);
  b.onclick = () => jalankan(aksi);
  return b;
}

function isiTabel(id, baris) {
  el(id).replaceChildren(
    ...baris.map((kolom) => {
      const tr = document.createElement("tr");
      tr.append(...kolom.map((nilai) => buat("td", nilai)));
      return tr;
    })
  );
}

async function jalankan(aksi) {
  try {
    await aksi();
  } catch (error) {
    el("info").textContent = "Gagal: " + error.message;
  }
}

const nilaiForm = (form) => Object.fromEntries(new FormData(form));