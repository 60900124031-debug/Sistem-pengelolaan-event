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

function tombol(label, aksi) {
  const b = buat("button", label);
  b.type = "button";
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
