const ADMIN_CATALOG_KEY = "divaAdminCatalog";
const ADMIN_ORDERS_KEY = "divaOrders";

let products = [
  ["Sunsilk Shampoo", "Haircare", 850, 18, "/assets/products/sunsilk-shampoo.svg", 765, ""],
  ["Tresemme Shampoo", "Haircare", 1250, 18, "/assets/products/tresemme-shampoo.svg", "", ""],
  ["Coconut Hair Oil", "Haircare", 650, 18, "/assets/products/coconut-hair-oil.svg", "", ""],
  ["CeraVe Sunblock", "Skincare", 4200, 18, "/assets/products/cerave-sunblock.svg", "", ""],
  ["Rivaj Sunblock", "Skincare", 750, 18, "/assets/products/rivaj-sunblock.svg", 675, ""],
  ["Beauty of Joseon Skincare", "Skincare", 6200, 18, "/assets/products/beauty-of-joseon-skincare.svg", "", ""],
  ["Aloe Vera Herbal Gel", "Skincare", 550, 18, "/assets/products/aloe-vera-herbal-gel.svg", "", ""],
  ["Face Serum Set", "Skincare", 1850, 18, "/assets/products/face-serum-set.svg", 1665, ""],
  ["Skincare Essentials Set", "Skincare", 3200, 18, "/assets/products/skincare-essentials-set.svg", "", ""],
  ["Cleansing Face Mask", "Skincare", 950, 18, "/assets/products/cleansing-face-mask.svg", "", ""],
  ["Mud Face Mask", "Skincare", 850, 18, "/assets/products/mud-face-mask.svg", 765, ""],
  ["Peel-Off Face Mask", "Skincare", 900, 18, "/assets/products/peel-off-face-mask.svg", "", ""],
  ["Lip Sleeping Mask", "Skincare", 1450, 24, "/assets/products/lip-sleeping-mask.svg", "", ""],
  ["Vaseline Lip Therapy", "Skincare", 480, 24, "/assets/products/vaseline-lip-therapy.svg", 432, ""],
  ["Miss Rose Beige 1 Foundation", "Makeup", 1850, 18, "/assets/products/miss-rose-beige-1-foundation.svg", 1665, ""],
  ["Miss Rose Natural Foundation", "Makeup", 1850, 18, "/assets/products/miss-rose-natural-foundation.svg", "", ""],
  ["Natural Foundation", "Makeup", 1550, 18, "/assets/products/natural-foundation.svg", "", ""],
  ["Beige 1 Foundation", "Makeup", 1600, 18, "/assets/products/beige-1-foundation.svg", "", ""],
  ["Kashees Foundation", "Makeup", 3500, 18, "/assets/products/kashees-foundation.svg", "", ""],
  ["Kashees Natural Foundation", "Makeup", 3500, 18, "/assets/products/kashees-natural-foundation.svg", "", ""],
  ["MARS Foundation", "Makeup", 1950, 18, "/assets/products/mars-foundation.svg", 1755, ""],
  ["Miss Rose Matte Ivory Foundation", "Makeup", 1850, 18, "/assets/products/miss-rose-matte-ivory-foundation.svg", "", ""],
  ["BB Cream", "Makeup", 1250, 18, "/assets/products/bb-cream.svg", 1125, ""],
  ["Beige 1 BB Cream", "Makeup", 1250, 18, "/assets/products/beige-1-bb-cream.svg", "", ""],
  ["Beige 2 BB Cream", "Makeup", 1250, 18, "/assets/products/beige-2-bb-cream.svg", "", ""],
  ["Natural BB Cream", "Makeup", 1250, 18, "/assets/products/natural-bb-cream.svg", "", ""],
  ["Liquid Concealer", "Makeup", 950, 18, "/assets/products/liquid-concealer.svg", "", ""],
  ["Cossy Primer", "Makeup", 1150, 18, "/assets/products/cossy-primer.svg", 1035, ""],
  ["Makeup Fixer", "Makeup", 1050, 18, "/assets/products/makeup-fixer.svg", "", ""],
  ["MAC Red Lipstick", "Makeup", 4200, 24, "/assets/products/mac-red-lipstick.svg", "", ""],
  ["MAC Red Matte Lipstick", "Makeup", 4500, 24, "/assets/products/mac-red-matte-lipstick.svg", 4050, ""],
  ["MAC Maroon Lipstick", "Makeup", 4200, 24, "/assets/products/mac-maroon-lipstick.svg", "", ""],
  ["Rosy Pink Lipstick", "Makeup", 850, 24, "/assets/products/rosy-pink-lipstick.svg", "", ""],
  ["Rosy Red Lipstick", "Makeup", 850, 24, "/assets/products/rosy-red-lipstick.svg", 765, ""],
  ["Miss Rose Nude Pink Lipstick", "Makeup", 950, 24, "/assets/products/miss-rose-nude-pink-lipstick.svg", "", ""],
  ["Miss Rose Skin Tone Lipstick", "Makeup", 950, 24, "/assets/products/miss-rose-skin-tone-lipstick.svg", "", ""],
  ["Miss Rose Brown Matte Lipstick", "Makeup", 950, 24, "/assets/products/miss-rose-brown-matte-lipstick.svg", 855, ""],
  ["Huda Brown Lipstick", "Makeup", 5200, 24, "/assets/products/huda-brown-lipstick.svg", "", ""],
  ["Huda Brown Shade Lipstick", "Makeup", 5200, 24, "/assets/products/huda-brown-shade-lipstick.svg", "", ""],
  ["Huda Pink Fly Lipstick", "Makeup", 5200, 24, "/assets/products/huda-pink-fly-lipstick.svg", 4680, ""],
  ["Huda Skin Shade Lipstick", "Makeup", 5200, 24, "/assets/products/huda-skin-shade-lipstick.svg", "", ""],
  ["MAC Pink Lip Gloss", "Makeup", 3800, 24, "/assets/products/mac-pink-lip-gloss.svg", "", ""],
  ["MAC Glossy Brown Lip Gloss", "Makeup", 3800, 24, "/assets/products/mac-glossy-brown-lip-gloss.svg", 3420, ""],
  ["Huda Red Berry Lip Gloss", "Makeup", 4600, 24, "/assets/products/huda-red-berry-lip-gloss.svg", "", ""],
  ["Huda Velvet Brown Lip Gloss", "Makeup", 4600, 24, "/assets/products/huda-velvet-brown-lip-gloss.svg", 4140, ""],
  ["ELF Waterproof Liner", "Makeup", 1650, 18, "/assets/products/elf-waterproof-liner.svg", "", ""],
  ["NYX Epic Ink Liner", "Makeup", 2100, 18, "/assets/products/nyx-epic-ink-liner.svg", "", ""],
  ["L'Oreal Liner", "Makeup", 2200, 18, "/assets/products/l-oreal-liner.svg", "", ""],
  ["MAC Eyeliner", "Makeup", 3900, 18, "/assets/products/mac-eyeliner.svg", "", ""],
  ["Matte Eyeliner", "Makeup", 950, 18, "/assets/products/matte-eyeliner.svg", 855, ""],
  ["High Volume Mascara", "Makeup", 1450, 18, "/assets/products/high-volume-mascara.svg", "", ""],
  ["MAC Lash Waterproof Mascara", "Makeup", 4300, 18, "/assets/products/mac-lash-waterproof-mascara.svg", 3870, ""],
  ["MARS Mascara", "Makeup", 1250, 18, "/assets/products/mars-mascara.svg", "", ""],
  ["NARS Mascara", "Makeup", 6200, 18, "/assets/products/nars-mascara.svg", "", ""],
  ["Dior Perfume", "Perfumes", 28500, 10, "/assets/products/dior-perfume.svg", "", ""],
  ["J. Perfumes", "Perfumes", 4500, 10, "/assets/products/j-perfumes.svg", 4050, ""],
  ["Janan Intense Perfume", "Perfumes", 5200, 10, "/assets/products/janan-intense-perfume.svg", "", ""],
  ["Janan J. Perfume", "Perfumes", 4800, 10, "/assets/products/janan-j-perfume.svg", "", ""],
  ["Zara Perfume", "Perfumes", 9800, 10, "/assets/products/zara-perfume.svg", 8820, ""],
];

function slugify(value) {
  return value.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/(^-|-$)/g, "") || "product";
}

function sectionFromAdminCategory(category) {
  const key = String(category || "").toLowerCase();
  if (key.includes("hair")) return "haircare";
  if (key.includes("skin")) return "skincare";
  if (key.includes("perfume")) return "perfumes";
  return "makeup";
}

function inferProductCategory(name, fallback) {
  const text = String(name || "").toLowerCase();
  if (text.includes("foundation")) return "Foundation";
  if (text.includes("bb cream")) return "BB Cream";
  if (text.includes("concealer")) return "Concealer";
  if (text.includes("primer")) return "Primer";
  if (text.includes("fixer") || text.includes("setting")) return "Setting Spray";
  if (text.includes("lip gloss") || text.includes("gloss")) return "Lip Gloss";
  if (text.includes("lipstick")) return "Lipstick";
  if (text.includes("eyeliner") || text.includes("liner")) return "Eyeliner";
  if (text.includes("mascara")) return "Mascara";
  if (text.includes("sunblock")) return "Sunblock";
  if (text.includes("mask")) return "Face Mask";
  if (text.includes("serum")) return "Serum";
  if (text.includes("shampoo")) return "Shampoo";
  if (text.includes("perfume")) return "Perfume";
  return fallback || "Makeup";
}

function readAdminCatalog() {
  return JSON.parse(localStorage.getItem(ADMIN_CATALOG_KEY) || "[]");
}

function writeAdminCatalog(items) {
  localStorage.setItem(ADMIN_CATALOG_KEY, JSON.stringify(items));
}

function productToCatalogItem([name, adminCategory, price, stock, image, salePrice = "", description = ""]) {
  return {
    id: slugify(name),
    name,
    adminCategory,
    section: sectionFromAdminCategory(adminCategory),
    category: inferProductCategory(name, adminCategory),
    price: Number(price) || 0,
    salePrice: salePrice ? Number(salePrice) : null,
    stock: Number(stock) || 0,
    image,
    description,
    badge: salePrice ? "Sale" : "",
  };
}

function syncProductsFromCatalog() {
  const saved = readAdminCatalog();
  saved.forEach((item) => {
    if (item.deleted) {
      products = products.filter((product) => product[0].toLowerCase() !== item.name.toLowerCase());
      return;
    }
    const row = [
      item.name,
      item.adminCategory || item.category,
      Number(item.price) || 0,
      Number(item.stock) || 0,
      item.image || "/assets/products/skincare-essentials-set.svg",
      item.salePrice || "",
      item.description || "",
    ];
    const existingIndex = products.findIndex((product) => product[0].toLowerCase() === item.name.toLowerCase());
    if (existingIndex >= 0) products[existingIndex] = row;
    else products.unshift(row);
  });
}

const fallbackOrders = [
  ["#DE-1028", "Amara S.", "Paid", "Pending", "PKR 12,450"],
  ["#DE-1027", "Nadia K.", "Paid", "Shipped", "PKR 8,750"],
  ["#DE-1026", "Leah M.", "COD", "Delivered", "PKR 21,900"],
  ["#DE-1025", "Mira A.", "Refunded", "Cancelled", "PKR 4,850"],
  ["#DE-1024", "Sana R.", "Paid", "Delivered", "PKR 15,600"],
];
let orders = [];

const categories = [
  ["Haircare", "Shampoo and hair oil", 3, "/assets/products/tresemme-shampoo.svg"],
  ["Skincare", "Sunblock, masks, serums, lip care", 11, "/assets/products/skincare-essentials-set.svg"],
  ["Makeup", "Foundation, lipsticks, gloss, eyeliner, mascara", 40, "/assets/products/huda-pink-fly-lipstick.svg"],
  ["Perfumes", "Only uploaded perfume products", 5, "/assets/products/janan-intense-perfume.svg"],
];

const reviews = [
  ["Amara S.", "Diva Essence Parfum", "★★★★★", "Beautiful scent and premium packaging."],
  ["Nadia K.", "Cloud Rose Face Mask", "★★★★★", "My skin looks fresh and soft."],
  ["Leah M.", "Diva Satin Lipstick", "★★★★☆", "Elegant shade and smooth finish."],
];

const chats = [
  ["Sana R.", "Need help with perfume notes"],
  ["Mira A.", "Where is my order?"],
  ["Ayesha P.", "Can I exchange lipstick shade?"],
];

function money(value) {
  return new Intl.NumberFormat("en-PK", { style: "currency", currency: "PKR", maximumFractionDigits: 0 }).format(Number(value));
}

function readWebsiteOrders() {
  return JSON.parse(localStorage.getItem(ADMIN_ORDERS_KEY) || "[]");
}

function orderItemsText(items) {
  return (items || []).map((item) => `${item.quantity} × ${item.name}`).join(", ");
}

function escapeHtml(value) {
  return String(value ?? "").replace(/[&<>"']/g, (ch) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch]));
}

// Fallback used only if the server can't be reached: whatever the browser has cached.
function syncOrders() {
  const websiteOrders = readWebsiteOrders().map((order) => [
    order.id,
    order.customer,
    order.payment || "COD",
    order.status || "Pending",
    money(order.total || 0),
    order.phone || "",
    order.address || "",
    order.createdAt || "",
    orderItemsText(order.items),
  ]);
  const known = new Set(websiteOrders.map((row) => row[0]));
  orders = [...websiteOrders, ...fallbackOrders.filter((row) => !known.has(row[0]))];
}

let knownOrderIds = null;

// The database is the source of truth: pull the live list so orders confirmed on the site show up here.
function loadOrdersFromServer({ quiet = true } = {}) {
  const note = document.querySelector("[data-orders-live]");
  return fetch("/api/admin-orders/", { headers: { Accept: "application/json" }, credentials: "same-origin" })
    .then((res) => {
      if (!res.ok) throw new Error("HTTP " + res.status);
      return res.json();
    })
    .then((data) => {
      if (!data.success) throw new Error("bad response");
      const fresh = data.orders.map((o) => [
        o.display_id,
        o.customer,
        o.payment || "COD",
        o.status || "Pending",
        money(o.total || 0),
        o.phone || "",
        o.address || "",
        o.created_at || "",
        orderItemsText(o.items),
      ]);
      if (knownOrderIds) {
        const added = fresh.filter((row) => !knownOrderIds.has(row[0]));
        if (added.length) showToast(added.length === 1 ? `New order ${added[0][0]} from ${added[0][1]}` : `${added.length} new orders received`);
      }
      knownOrderIds = new Set(fresh.map((row) => row[0]));
      orders = fresh;
      localStorage.setItem(ADMIN_ORDERS_KEY, JSON.stringify(data.orders.map((o) => ({
        id: o.display_id, customer: o.customer, phone: o.phone, address: o.address, payment: o.payment,
        status: o.status, total: o.total, items: o.items, createdAt: o.created_at,
      }))));
      renderOrders();
      renderMetrics();
      if (note) note.textContent = `Live · ${orders.length} orders · updated ${new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}`;
    })
    .catch(() => {
      if (note) note.textContent = "Offline · showing saved orders. Check you are still logged in.";
      if (!quiet) showToast("Could not refresh orders from the server.");
    });
}

function showToast(text) {
  const toast = document.querySelector("[data-toast]");
  toast.textContent = text;
  toast.classList.add("show");
  window.clearTimeout(showToast.timer);
  showToast.timer = window.setTimeout(() => toast.classList.remove("show"), 2600);
}

function setSection(section) {
  const title = document.querySelector(`[data-section="${section}"] b`)?.textContent || "Dashboard Overview";
  document.querySelector("[data-page-title]").textContent = title;
  document.querySelectorAll("[data-panel]").forEach((panel) => panel.classList.toggle("active", panel.dataset.panel === section));
  document.querySelectorAll("[data-section]").forEach((button) => button.classList.toggle("active", button.dataset.section === section));
  if (window.innerWidth <= 860) document.querySelector(".sidebar").classList.remove("open");
}

function numberFromPKR(value) {
  return Number(String(value).replace(/[^\d]/g, "")) || 0;
}

function renderMetrics() {
  const totalRevenue = orders.reduce((sum, order) => sum + numberFromPKR(order[4]), 0);
  const lowStock = products.filter((item) => Number(item[3]) <= 12).length;
  const activeSales = products.filter((item) => item[5]).length;
  document.querySelector("[data-metric-orders]").textContent = orders.length;
  document.querySelector("[data-metric-revenue]").textContent = money(totalRevenue);
  document.querySelector("[data-metric-products]").textContent = products.length;
  document.querySelector("[data-metric-stock]").textContent = `${lowStock} low stock`;
  document.querySelector("[data-metric-sales]").textContent = activeSales;
}

function updateOrderStatus(displayId, newStatus) {
  const numericId = String(displayId).replace("#DE-", "").trim();
  if (!numericId || !/^\d+$/.test(numericId)) {
    showToast("This is a demo order and can't be updated.");
    return;
  }
  fetch("/api/update-order-status/", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ order_id: Number(numericId), status: newStatus }),
  })
    .then((res) => res.json())
    .then((data) => {
      if (data.success) {
        const orderRow = orders.find((row) => row[0] === displayId);
        if (orderRow) orderRow[3] = newStatus;
        renderOrders();
        renderMetrics();
        showToast(data.message || "Order status updated.");
      } else {
        showToast(data.message || "Could not update order status.");
      }
    })
    .catch(() => showToast("Could not reach the server. Please try again."));
}

function statusClass(status) {
  if (status === "Pending") return "pending";
  if (status === "Cancelled") return "cancelled";
  return "";
}

function renderOrders() {
  const statusOptions = ["Pending", "Processing", "Shipped", "Delivered"];
  const rows = orders
    .map(
      ([id, customer, payment, status, total, phone, address, createdAt, itemsText]) => `
        <tr>
          <td data-label="Order"><strong>${escapeHtml(id)}</strong>${createdAt ? `<br /><small>${escapeHtml(new Date(createdAt).toLocaleString("en-GB", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" }))}</small>` : ""}</td>
          <td data-label="Customer">${escapeHtml(customer)}${phone || address ? `<br /><small>${escapeHtml(phone)}${phone && address ? " · " : ""}${escapeHtml(address)}</small>` : ""}${itemsText ? `<br /><small class="order-items">${escapeHtml(itemsText)}</small>` : ""}</td>
          <td data-label="Payment">${escapeHtml(payment)}</td>
          <td data-label="Status"><span class="status ${statusClass(status)}">${escapeHtml(status)}</span></td>
          <td data-label="Total">${total}</td>
          <td data-label="Update">
            <div class="status-update-row">
              <select data-status-select="${id}">
                ${statusOptions.map((option) => `<option value="${option}" ${option === status ? "selected" : ""}>${option}</option>`).join("")}
              </select>
              <button type="button" class="text-btn" data-status-save="${id}">Update</button>
            </div>
          </td>
        </tr>
      `
    )
    .join("");
  document.querySelector("[data-orders-table]").innerHTML = rows;
  document.querySelector("[data-recent-orders]").innerHTML = orders
    .slice(0, 4)
    .map(
      ([id, customer, , status, total]) => `
        <tr>
          <td><strong>${id}</strong></td>
          <td>${customer}</td>
          <td><span class="status ${statusClass(status)}">${status}</span></td>
          <td>${total}</td>
        </tr>
      `
    )
    .join("");
}

function renderProducts(filter = "") {
  const visible = products.filter((item) => item.join(" ").toLowerCase().includes(filter.toLowerCase()));
  document.querySelector("[data-admin-products]").innerHTML = visible
    .map(
      ([name, category, price, stock, image, salePrice]) => `
        <article class="admin-product">
          <img src="${image}" alt="${name}" />
          <span>${category}</span>
          <h3>${name}</h3>
          <p>${salePrice ? `${money(salePrice)} sale · ` : ""}${money(price)} · ${stock} in stock</p>
          <div class="actions">
            <button type="button" data-edit="${name}">Edit</button>
            <button type="button" data-delete="${name}">Delete</button>
          </div>
        </article>
      `
    )
    .join("");
}

function renderOverviewLists() {
  document.querySelector("[data-best-sellers]").innerHTML = products
    .slice(0, 4)
    .map(
      ([name, category, price, , image, salePrice]) => `
        <div class="mini-row">
          <img src="${image}" alt="${name}" />
          <div><strong>${name}</strong><span>${category}</span></div>
          <b>${money(salePrice || price)}</b>
        </div>
      `
    )
    .join("");

  document.querySelector("[data-low-stock]").innerHTML = products
    .filter((item) => item[3] <= 12)
    .map(([name, category, , stock]) => `<div class="stock-row"><strong>${name}</strong><span>${category} · ${stock} left</span></div>`)
    .join("");
}

function renderCategories() {
  document.querySelector("[data-category-grid]").innerHTML = categories
    .map(
      ([name, text, score, image]) => `
        <article class="category-card">
          <img src="${image}" alt="${name}" />
          <h2>${name}</h2>
          <p>${text}</p>
          <div class="sort"><span style="--w: ${score}%"></span></div>
          <button type="button" data-manage-category="${name}">Manage ${name}</button>
        </article>
      `
    )
    .join("");
}

function renderReviews() {
  document.querySelector("[data-reviews]").innerHTML = reviews
    .map(
      ([name, product, stars, text]) => `
        <article class="review-card">
          <strong>${name}</strong>
          <span>${product}</span>
          <span class="stars">${stars}</span>
          <p>${text}</p>
          <button type="button" data-feature-review="${name}">Approve / Feature</button>
        </article>
      `
    )
    .join("");
}

function renderInventory() {
  document.querySelector("[data-inventory]").innerHTML = products
    .map(([name, category, , stock]) => {
      const width = Math.min(stock * 2.2, 100);
      return `
        <div class="inventory-row">
          <div><strong>${name}</strong><span>${category}</span></div>
          <b>${stock} units</b>
          <div class="inventory-meter"><span style="--w: ${width}%"></span></div>
        </div>
      `;
    })
    .join("");
}

function renderAnalytics() {
  document.querySelector("[data-progress]").innerHTML = categories
    .map(([name, , score]) => `<div class="progress-item"><strong>${name}</strong><div><span style="--w: ${score}%"></span></div></div>`)
    .join("");
  document.querySelector("[data-most-viewed]").innerHTML = products
    .slice(2)
    .map(
      ([name, category, price, , image, salePrice]) => `
        <div class="mini-row">
          <img src="${image}" alt="${name}" />
          <div><strong>${name}</strong><span>${category}</span></div>
          <b>${money(salePrice || price)}</b>
        </div>
      `
    )
    .join("");
}

function renderChat() {
  document.querySelector("[data-chat-list]").innerHTML = chats
    .map(([name, text], index) => `<button class="${index === 0 ? "active" : ""}" type="button"><strong>${name}</strong><br /><span>${text}</span></button>`)
    .join("");
  document.querySelector("[data-chat-bubbles]").innerHTML = `
    <div class="chat-bubble">Hi, I want a soft floral perfume for evening wear.</div>
    <div class="chat-bubble admin">Velvet Rose Elixir is a beautiful choice for a soft luxury scent.</div>
  `;
}

function updatePreview() {
  const form = document.querySelector("[data-product-form]");
  const preview = document.querySelector("[data-product-preview]");
  const name = form.elements.name.value || "Face Serum Set";
  const price = form.elements.price.value || 1850;
  const salePrice = form.elements.sale.value;
  const category = form.elements.category.value || "Skincare";
  const description = form.elements.description.value || "Elegant product preview updates as you manage your catalog.";
  preview.querySelector("span").textContent = category;
  preview.querySelector("h3").textContent = name;
  preview.querySelector("strong").textContent = salePrice ? `${money(salePrice)} sale` : money(price);
  preview.querySelector("p").textContent = description;
}

function refreshAdminViews() {
  renderMetrics();
  renderProducts();
  renderOverviewLists();
  renderCategories();
  renderAnalytics();
  renderSales();
}

function saveProductFromForm(form) {
  const name = form.elements.name.value.trim() || "New Diva Product";
  const adminCategory = form.elements.category.value;
  const existing = products.find((item) => item[0].toLowerCase() === name.toLowerCase());
  const image = existing?.[4] || document.querySelector("[data-product-preview] img").getAttribute("src") || "/assets/products/skincare-essentials-set.svg";
  const row = [
    name,
    adminCategory,
    Number(form.elements.price.value) || 0,
    Number(form.elements.stock.value) || 0,
    image,
    form.elements.sale.value ? Number(form.elements.sale.value) : "",
    form.elements.description.value.trim(),
  ];
  const productIndex = products.findIndex((item) => item[0].toLowerCase() === name.toLowerCase());
  if (productIndex >= 0) products[productIndex] = row;
  else products.unshift(row);

  const catalog = readAdminCatalog();
  const item = productToCatalogItem(row);
  const savedIndex = catalog.findIndex((entry) => entry.name.toLowerCase() === name.toLowerCase());
  if (savedIndex >= 0) catalog[savedIndex] = item;
  else catalog.unshift(item);
  writeAdminCatalog(catalog);
  refreshAdminViews();
  showToast("Product saved. Refresh website to see this change.");
}

function editProduct(name) {
  const product = products.find((item) => item[0] === name);
  if (!product) return;
  const form = document.querySelector("[data-product-form]");
  form.elements.name.value = product[0];
  form.elements.category.value = product[1];
  form.elements.price.value = product[2];
  form.elements.stock.value = product[3];
  form.elements.sale.value = product[5] || "";
  form.elements.description.value = product[6] || "";
  document.querySelector("[data-product-preview] img").src = product[4];
  updatePreview();
  setSection("products");
  form.scrollIntoView({ behavior: "smooth", block: "start" });
  showToast(`${name} loaded for editing. Change details and press Save Product.`);
}

function deleteProduct(name) {
  products = products.filter((item) => item[0] !== name);
  const catalog = readAdminCatalog().filter((item) => item.name !== name);
  catalog.unshift({ id: slugify(name), name, deleted: true });
  writeAdminCatalog(catalog);
  refreshAdminViews();
  showToast(`${name} deleted. Refresh website to see this change.`);
}

function renderSales() {
  const saleList = document.querySelector("[data-sale-list]");
  const saleProductsList = document.querySelector("[data-sale-products]");
  if (!saleList || !saleProductsList) return;
  const saleProducts = products.filter((item) => item[5]);
  saleList.innerHTML = saleProducts.length
    ? saleProducts
        .map(
          ([name, category, price, , image, salePrice]) => `
            <div class="mini-row">
              <img src="${image}" alt="${name}" />
              <div><strong>${name}</strong><span>${category}</span></div>
              <b>${money(salePrice)} <s>${money(price)}</s></b>
            </div>
          `
        )
        .join("")
    : `<div class="stock-row"><strong>No active sales</strong><span>Apply a discount to show sale prices on the website.</span></div>`;
  renderSaleProducts();
}

function renderSaleProducts(filter = "") {
  const saleProductsList = document.querySelector("[data-sale-products]");
  if (!saleProductsList) return;
  const visible = products.filter((item) => item.join(" ").toLowerCase().includes(filter.toLowerCase()));
  saleProductsList.innerHTML = visible
    .map(([name, category, price, stock, image, salePrice]) => {
      const currentPercent = salePrice ? Math.round((1 - Number(salePrice) / Number(price)) * 100) : "";
      return `
        <div class="sale-product-row">
          <img src="${image}" alt="${name}" />
          <div>
            <strong>${name}</strong>
            <span>${category} · ${stock} in stock</span>
          </div>
          <div class="sale-price-stack">
            <b>${salePrice ? money(salePrice) : money(price)}</b>
            ${salePrice ? `<s>${money(price)}</s>` : `<span>No sale</span>`}
          </div>
          <label>
            Discount %
            <input type="number" min="1" max="80" value="${currentPercent}" placeholder="15" data-sale-percent="${encodeURIComponent(name)}" />
          </label>
          <div class="sale-row-actions">
            <button type="button" data-apply-product-sale="${encodeURIComponent(name)}">Apply</button>
            <button type="button" data-clear-product-sale="${encodeURIComponent(name)}">Clear</button>
          </div>
        </div>
      `;
    })
    .join("");
}

function persistAllProducts() {
  const catalog = products.map((row) => productToCatalogItem(row));
  const deleted = readAdminCatalog().filter((item) => item.deleted);
  writeAdminCatalog([...catalog, ...deleted]);
}

function applySale(category, percent) {
  const normalized = String(category || "All").toLowerCase();
  const amount = Math.max(1, Math.min(Number(percent) || 0, 80));
  products = products.map((row) => {
    const matches = normalized === "all" || row[1].toLowerCase() === normalized;
    if (!matches) return row;
    const salePrice = Math.max(1, Math.round(Number(row[2]) * (1 - amount / 100)));
    return [row[0], row[1], row[2], row[3], row[4], salePrice, row[6] || ""];
  });
  persistAllProducts();
  refreshAdminViews();
  showToast(`${amount}% sale applied. Refresh website to see discounts.`);
}

function applyProductSale(name, percent) {
  const product = products.find((row) => row[0] === name);
  if (!product) return;
  const amount = Math.max(1, Math.min(Number(percent) || 0, 80));
  product[5] = Math.max(1, Math.round(Number(product[2]) * (1 - amount / 100)));
  product[6] = product[6] || "";
  persistAllProducts();
  refreshAdminViews();
  showToast(`${amount}% sale applied to ${name}. Refresh website to see it.`);
}

function clearProductSale(name) {
  const product = products.find((row) => row[0] === name);
  if (!product) return;
  product[5] = "";
  persistAllProducts();
  refreshAdminViews();
  showToast(`Sale removed from ${name}. Refresh website to update.`);
}

function clearSales() {
  products = products.map((row) => [row[0], row[1], row[2], row[3], row[4], "", row[6] || ""]);
  persistAllProducts();
  refreshAdminViews();
  showToast("All sale prices cleared. Refresh website to update.");
}

function bindEvents() {
  document.querySelector("[data-product-search]")?.addEventListener("input", (event) => renderProducts(event.target.value));
  document.querySelector("[data-product-form]")?.addEventListener("input", updatePreview);
  document.querySelector(".drop-zone input")?.addEventListener("change", (event) => {
    const file = event.target.files && event.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.addEventListener("load", () => {
      document.querySelector("[data-product-preview] img").src = reader.result;
    });
    reader.readAsDataURL(file);
  });
  document.querySelector("[data-product-form]")?.addEventListener("submit", (event) => {
    event.preventDefault();
    saveProductFromForm(event.currentTarget);
  });
  document.querySelector("[data-sale-form]")?.addEventListener("submit", (event) => {
    event.preventDefault();
    applySale(event.currentTarget.elements.category.value, event.currentTarget.elements.percent.value);
  });
  document.querySelector("[data-sale-search]")?.addEventListener("input", (event) => renderSaleProducts(event.target.value));
  document.querySelector("[data-chat-reply]")?.addEventListener("submit", (event) => {
    event.preventDefault();
    const input = event.currentTarget.querySelector("input");
    if (!input.value.trim()) return;
    document.querySelector("[data-chat-bubbles]").insertAdjacentHTML("beforeend", `<div class="chat-bubble admin">${input.value}</div>`);
    input.value = "";
  });
  document.addEventListener("click", (event) => {
    const sectionButton = event.target.closest("[data-section]");
    if (sectionButton) {
      setSection(sectionButton.dataset.section);
      return;
    }

    const jumpButton = event.target.closest("[data-section-jump]");
    if (jumpButton) {
      setSection(jumpButton.dataset.sectionJump);
      return;
    }

    if (event.target.closest("[data-collapse]")) {
      const sidebar = document.querySelector(".sidebar");
      if (window.innerWidth <= 860) sidebar.classList.toggle("open");
      else sidebar.classList.toggle("collapsed");
      return;
    }

    if (event.target.closest("[data-theme-toggle]")) {
      const next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
      document.documentElement.dataset.theme = next;
      localStorage.setItem("divaAdminTheme", next);
      return;
    }

    const editButton = event.target.closest("[data-edit]");
    if (editButton) {
      editProduct(editButton.dataset.edit);
      return;
    }

    const deleteButton = event.target.closest("[data-delete]");
    if (deleteButton) {
      deleteProduct(deleteButton.dataset.delete);
      return;
    }

    const statusSaveButton = event.target.closest("[data-status-save]");
    if (statusSaveButton) {
      const orderId = statusSaveButton.dataset.statusSave;
      const select = document.querySelector(`[data-status-select="${orderId}"]`);
      if (select) updateOrderStatus(orderId, select.value);
      return;
    }

    if (event.target.closest("[data-clear-sales]")) {
      clearSales();
      return;
    }

    const applyProductSaleButton = event.target.closest("[data-apply-product-sale]");
    if (applyProductSaleButton) {
      const name = decodeURIComponent(applyProductSaleButton.dataset.applyProductSale);
      const input = [...document.querySelectorAll("[data-sale-percent]")].find(
        (item) => item.dataset.salePercent === applyProductSaleButton.dataset.applyProductSale
      );
      applyProductSale(name, input?.value || 0);
      return;
    }

    const clearProductSaleButton = event.target.closest("[data-clear-product-sale]");
    if (clearProductSaleButton) {
      clearProductSale(decodeURIComponent(clearProductSaleButton.dataset.clearProductSale));
      return;
    }

    const categoryButton = event.target.closest("[data-manage-category]");
    if (categoryButton) {
      setSection("products");
      const search = document.querySelector("[data-product-search]");
      search.value = categoryButton.dataset.manageCategory;
      renderProducts(search.value);
      showToast(`${categoryButton.dataset.manageCategory} products filtered.`);
      return;
    }

    const customerButton = event.target.closest("[data-toggle-customer]");
    if (customerButton) return;

    const reviewButton = event.target.closest("[data-feature-review]");
    if (reviewButton) {
      reviewButton.textContent = "Featured";
      reviewButton.disabled = true;
      showToast(`${reviewButton.dataset.featureReview}'s review featured on dashboard.`);
      return;
    }

    if (event.target.closest("[data-invoice]")) showToast("Invoice download prepared.");
    if (event.target.closest("[data-auto-reply]")) showToast("Auto-reply enabled for support chat.");
    if (event.target.closest("[data-logout]")) showToast("Admin logged out from demo dashboard.");
  });
  document.querySelector("[data-chat-toggle]")?.addEventListener("click", () => document.querySelector(".floating-chat").classList.toggle("open"));
}

function init() {
  document.documentElement.dataset.theme = localStorage.getItem("divaAdminTheme") || "light";
  syncProductsFromCatalog();
  syncOrders();
  renderOrders();
  renderMetrics();
  renderProducts();
  renderOverviewLists();
  renderCategories();
  renderReviews();
  renderAnalytics();
  renderChat();
  renderSales();
  bindEvents();
  if (window.innerWidth > 860 && window.innerWidth <= 1180) document.querySelector(".sidebar").classList.add("collapsed");
  loadOrdersFromServer();
  window.setInterval(() => { if (!document.hidden) loadOrdersFromServer(); }, 10000);
  document.querySelector("[data-refresh-orders]")?.addEventListener("click", () => {
    loadOrdersFromServer({ quiet: false }).then(() => showToast("Orders refreshed."));
  });
  window.addEventListener("focus", () => loadOrdersFromServer());
  window.addEventListener("storage", (event) => {
    if (event.key === ADMIN_ORDERS_KEY) {
      syncOrders();
      renderOrders();
      renderMetrics();
    }
  });
}

init();
