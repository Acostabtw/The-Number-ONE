"use strict";

const WHATSAPP_NUMBER = "584128655141";
const CART_KEY = "tno-cart-v1";
const WISHLIST_KEY = "tno-wishlist-v1";

// --- Configuración Precios & Tasa BCV (como en William's Bistro) ---
const JSON_URL = "data/precios.json";
const BCV_API = "https://ve.dolarapi.com/v1/dolares";
const BCV_TTL = 12 * 60 * 60 * 1000; // 12 horas
const FALLBACK_TASA = 894.8876;       // Fallback base inicial

let currentBcvRate = FALLBACK_TASA;
let bcvRateSource = "json";
let bcvFallbackJson = FALLBACK_TASA;

function formatUSD(value) {
  return "$" + Number(value).toLocaleString("en-US", {
    minimumFractionDigits: Number.isInteger(value) ? 0 : 2,
    maximumFractionDigits: 2
  });
}

function formatBs(amount) {
  return "Bs " + Math.round(amount).toLocaleString("es-VE");
}

function fmtTasa(n) {
  return Number(n).toLocaleString("es-VE", { minimumFractionDigits: 2, maximumFractionDigits: 4 });
}

function fmtEdad(ts) {
  if (!ts) return "—";
  const min = Math.floor((Date.now() - ts) / 60000);
  if (min < 1) return "hace <1 min";
  if (min < 60) return "hace " + min + " min";
  const h = Math.floor(min / 60);
  return "hace " + h + "h " + (min % 60) + "m";
}

function escapeHtml(s) {
  return String(s).replace(/[&<>"']/g, function (c) {
    return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
  });
}

function cacheSet(key, val) {
  try { localStorage.setItem(key, JSON.stringify(val)); } catch (e) {}
}

function cacheGet(key) {
  try { return JSON.parse(localStorage.getItem(key) || "null"); } catch { return null; }
}

async function getBcvRateInfo() {
  const cached = cacheGet("tno_bcv_rate");
  if (cached?.rate && (Date.now() - cached.ts) < BCV_TTL) {
    return { rate: cached.rate, source: "cache" };
  }

  try {
    const res = await fetch(BCV_API, { cache: "no-store" });
    if (res.ok) {
      const data = await res.json();
      const oficial = data.find(
        (d) => d.fuente === "oficial" && typeof d.promedio === "number"
      );
      if (oficial?.promedio) {
        const rate = oficial.promedio;
        const now = Date.now();
        cacheSet("tno_bcv_rate", { rate, ts: now });
        cacheSet("tno_bcv_fresh", { rate, ts: now });
        return { rate, source: "api" };
      }
    }
  } catch (err) {
    console.warn("[app.js] BCV API falló, usando fallback:", err);
  }

  const fresh = cacheGet("tno_bcv_fresh");
  if (fresh?.rate) return { rate: fresh.rate, source: "fresh" };
  return { rate: bcvFallbackJson, source: "json" };
}

const categoryNames = {
  smartphones: "Smartphones",
  audio: "Audio",
  carga: "Carga rápida",
  electrodomesticos: "Línea blanca"
};

const categoryIcons = {
  smartphones: "smartphone",
  audio: "headphones",
  carga: "bolt",
  electrodomesticos: "fridge"
};

let products = [
  {
    id: "iphone-15",
    name: "iPhone 15 Pro Max",
    brand: "Apple",
    category: "smartphones",
    price: 1199,
    oldPrice: 1299,
    badge: "Top ventas",
    rating: 4.9,
    reviews: 42,
    spec: "256 GB · Titanio natural",
    image: "assets/15prom.jfif",
    description: "El iPhone más avanzado, con chasis de titanio, chip A17 Pro y un sistema de cámara que lleva tus fotos a otro nivel.",
    features: ["Chip A17 Pro", "Cámara principal de 48 MP", "Pantalla Super Retina XDR de 6.7\"", "Titanio de grado aeroespacial"]
  },
  {
    id: "huawei-nova-y73",
    name: "Huawei Nova Y73",
    brand: "Huawei",
    category: "smartphones",
    price: 329,
    oldPrice: 359,
    badge: "Nuevo",
    rating: 4.8,
    reviews: 28,
    spec: "256 GB · 8 GB RAM",
    image: "assets/huawei.webp",
    description: "Diseño ligero, batería de larga duración y una cámara lista para capturar cada detalle de tu día.",
    features: ["Cámara de 50 MP", "Batería de 6.000 mAh", "Carga rápida de 40W", "Pantalla FullView de 6.7\""]
  },
  {
    id: "infinix-note-40",
    name: "Infinix Note 40 Pro",
    brand: "Infinix",
    category: "smartphones",
    price: 289,
    oldPrice: 329,
    badge: "Oferta",
    rating: 4.7,
    reviews: 31,
    spec: "256 GB · Carga 70W",
    image: "assets/note40pro.webp",
    description: "Potencia, pantalla fluida y carga rápida para quienes no se detienen. Una combinación difícil de superar.",
    features: ["Carga inalámbrica de 20W", "Cámara de 108 MP", "Pantalla AMOLED de 120 Hz", "Sonido firmado por JBL"]
  },
  {
    id: "honor-magic-6",
    name: "Honor Magic 6 Lite",
    brand: "Honor",
    category: "smartphones",
    price: 219,
    oldPrice: null,
    badge: "Recomendado",
    rating: 4.8,
    reviews: 19,
    spec: "256 GB · Pantalla OLED",
    image: "assets/honorlite6.jfif",
    description: "Elegancia, autonomía y una pantalla OLED de gran calidad para disfrutar contenido en todo momento.",
    features: ["Pantalla OLED curva", "Cámara de 108 MP", "Batería de 5.300 mAh", "Carga rápida de 35W"]
  },
  {
    id: "xrooc-powerbank",
    name: "Power Bank X-Rooc 20.000 mAh",
    brand: "X-Rooc",
    category: "carga",
    price: 45,
    oldPrice: 59,
    badge: "Oferta",
    rating: 4.9,
    reviews: 67,
    spec: "PD 22.5W · Blanco",
    image: "assets/PBXCROOC.jfif",
    description: "Energía portátil para cargar tu teléfono varias veces sin depender de un tomacorriente. Compacto, seguro y confiable.",
    features: ["Capacidad de 20.000 mAh", "Carga rápida PD de 22.5W", "Pantalla indicadora de batería", "Protección contra sobrecarga"]
  },
  {
    id: "earbuds-1hora",
    name: "Auriculares 1Hora TWS",
    brand: "1Hora",
    category: "audio",
    price: 34,
    oldPrice: 39,
    badge: "Nuevo",
    rating: 4.8,
    reviews: 36,
    spec: "Bluetooth 5.3 · Blanco",
    image: "assets/auriculares1horaTWS.jfif",
    description: "Sonido inalámbrico, estuche compacto y la libertad de moverte sin cables. Perfectos para música, llamadas y gaming.",
    features: ["Bluetooth 5.3", "Estuche de carga portátil", "Controles táctiles", "Micrófono integrado"]
  },
  {
    id: "frigilux-fridge",
    name: "Nevera Frigilux 320L",
    brand: "Frigilux",
    category: "electrodomesticos",
    price: 749,
    oldPrice: 829,
    badge: "Línea blanca",
    rating: 4.9,
    reviews: 18,
    spec: "No Frost · 2 puertas",
    image: "assets/neveraFrigilux.png",
    description: "Espacio, eficiencia y tecnología No Frost para conservar tus alimentos frescos por más tiempo.",
    features: ["Capacidad de 320 litros", "Tecnología No Frost", "Diseño de dos puertas", "Bajo consumo energético"]
  },
  {
    id: "blender-pedestal",
    name: "Batidora de Pedestal Frigilux 5L",
    brand: "Frigilux",
    category: "electrodomesticos",
    price: 89,
    oldPrice: 109,
    badge: "Oferta",
    rating: 4.8,
    reviews: 27,
    spec: "5 L · 6 velocidades",
    image: "assets/batidoraFrigilux5.jfif",
    description: "Prepara mezclas perfectas con la potencia y comodidad de una batidora de pedestal pensada para tu cocina.",
    features: ["Tazón de 5 litros", "Seis velocidades", "Movimiento planetario", "Diseño estable y compacto"]
  },
  {
    id: "airfryer",
    name: "Freidora de Aire Frigilux 5.5L",
    brand: "Frigilux",
    category: "electrodomesticos",
    price: 99,
    oldPrice: 119,
    badge: "Nuevo",
    rating: 4.7,
    reviews: 15,
    spec: "5.5 L · 1700W",
    image: "assets/freidoraFrigilux5.5.webp",
    description: "Cocina más ligero, rápido y sin complicaciones con una freidora de aire amplia para toda la familia.",
    features: ["Capacidad de 5.5 litros", "Potencia de 1700W", "Control de temperatura", "Cesta antiadherente"]
  }
];

let productMap = new Map(products.map((product) => [product.id, product]));
let categoryCounts = products.reduce((counts, product) => {
  counts[product.category] = (counts[product.category] || 0) + 1;
  return counts;
}, {});

const state = {
  filter: "all",
  sort: "featured",
  quickViewId: null,
  quickViewQty: 1
};

const storage = {
  get(key, fallback) {
    try {
      const value = localStorage.getItem(key);
      return value ? JSON.parse(value) : fallback;
    } catch {
      return fallback;
    }
  },
  set(key, value) {
    try {
      localStorage.setItem(key, JSON.stringify(value));
    } catch {
      return false;
    }
    return true;
  }
};

const cart = new Map();
const wishlist = new Set(storage.get(WISHLIST_KEY, []));

const productGrid = document.getElementById("productGrid");
const filterPills = document.getElementById("filterPills");
const sortSelect = document.getElementById("sortSelect");
const cartBadge = document.getElementById("cartBadge");
const cartDialog = document.getElementById("cartDialog");
const cartItems = document.getElementById("cartItems");
const cartSubtotal = document.getElementById("cartSubtotal");
const cartPanelCount = document.getElementById("cartPanelCount");
const cartFooter = cartDialog.querySelector(".cart-footer");
const checkoutButton = document.getElementById("checkoutButton");
const searchDialog = document.getElementById("searchDialog");
const searchInput = document.getElementById("searchInput");
const searchResults = document.getElementById("searchResults");
const searchTitle = document.getElementById("searchTitle");
const productDialog = document.getElementById("productDialog");
const toastStack = document.getElementById("toastStack");
const menuToggle = document.getElementById("menuToggle");
const mobilePanel = document.getElementById("mobilePanel");
const siteHeader = document.getElementById("siteHeader");
const scrollProgress = document.getElementById("scrollProgress");
const contactForm = document.getElementById("contactForm");

function normalize(text) {
  return String(text)
    .toLowerCase()
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "");
}

function formatMoney(value) {
  return formatUSD(value);
}

function iconMarkup(name, extraClass = "") {
  return `<svg class="icon ${extraClass}" aria-hidden="true"><use href="#i-${name}"></use></svg>`;
}

function imageFallback(img) {
  const holder = img.closest(".product-media, .quick-media, .cart-item-image, .search-result-photo");
  img.hidden = true;

  if (!holder || holder.classList.contains("media-missing")) return;

  holder.classList.add("media-missing");

  const fallback = document.createElement("div");
  fallback.className = "media-fallback";
  fallback.setAttribute("aria-hidden", "true");
  fallback.innerHTML = `${iconMarkup(holder.dataset.icon || "spark")}<span>${holder.dataset.label || "Foto próximamente"}</span>`;
  holder.appendChild(fallback);
}

function watchImageErrors() {
  document.addEventListener(
    "error",
    (event) => {
      if (event.target instanceof HTMLImageElement) imageFallback(event.target);
    },
    true
  );
}

function fallbackBrokenImages(root) {
  root.querySelectorAll("img").forEach((img) => {
    if (img.complete && img.naturalWidth === 0) imageFallback(img);
  });
}

function restoreCart() {
  const stored = storage.get(CART_KEY, []);
  if (!Array.isArray(stored)) return;

  stored.forEach((item) => {
    if (!item || !productMap.has(item.id)) return;
    const quantity = Math.max(1, Math.min(99, Number(item.qty) || 1));
    cart.set(item.id, quantity);
  });
}

function saveCart() {
  storage.set(CART_KEY, [...cart.entries()].map(([id, qty]) => ({ id, qty })));
}

function cartQuantityTotal() {
  return [...cart.values()].reduce((total, quantity) => total + quantity, 0);
}

function cartSubtotalValue() {
  return [...cart.entries()].reduce((total, [id, quantity]) => {
    const product = productMap.get(id);
    return product ? total + product.price * quantity : total;
  }, 0);
}

function productCard(product, index) {
  const isWishlisted = wishlist.has(product.id);
  const oldPrice = product.oldPrice ? `<s>${formatMoney(product.oldPrice)}</s>` : "";
  const savings = product.oldPrice ? `<small>Ahorras ${formatMoney(product.oldPrice - product.price)}</small>` : "";
  const badgeClass = product.oldPrice ? "product-badge product-badge--sale" : "product-badge";
  const bsValue = product.price * currentBcvRate;

  return `
    <article class="product-card" data-product-id="${product.id}" style="animation-delay:${index * 35}ms">
      <div class="product-media" data-icon="${categoryIcons[product.category] || "spark"}" data-label="Foto próximamente">
        ${product.badge ? `<span class="${badgeClass}">${product.badge}</span>` : ""}
        <button class="wishlist-button ${isWishlisted ? "is-active" : ""}" type="button" data-wishlist="${product.id}" aria-label="${isWishlisted ? "Quitar de favoritos" : "Agregar a favoritos"}: ${product.name}" aria-pressed="${isWishlisted}">
          ${iconMarkup("heart")}
        </button>
        <button class="product-open" type="button" data-open-product="${product.id}" aria-label="Ver detalles de ${product.name}">
          <img src="${product.image}" alt="${product.name}" width="600" height="600" loading="lazy" decoding="async">
          <span class="quick-view-pill">Vista rápida</span>
        </button>
      </div>
      <div class="product-info">
        <div class="product-meta">
          <span class="product-brand">${product.brand}</span>
          <span class="product-rating">${iconMarkup("star", "icon-fill")} ${product.rating.toFixed(1)}</span>
        </div>
        <h3 class="product-name">${product.name}</h3>
        <p class="product-spec">${product.spec}</p>
        <div class="product-bottom">
          <div class="product-price">
            <div class="price-dual">
              <strong class="price-usd">${formatMoney(product.price)}</strong>
              <span class="price-bs">${formatBs(bsValue)}</span>
            </div>
            ${oldPrice}
            ${savings}
          </div>
          <button class="add-to-cart" type="button" data-add-to-cart="${product.id}" aria-label="Agregar ${product.name} al carrito">
            ${iconMarkup("plus")}
          </button>
        </div>
      </div>
    </article>
  `;
}

function getVisibleProducts() {
  let visible = products.filter((product) => state.filter === "all" || product.category === state.filter);

  if (state.sort === "price-asc") {
    visible = visible.sort((a, b) => a.price - b.price);
  } else if (state.sort === "price-desc") {
    visible = visible.sort((a, b) => b.price - a.price);
  } else if (state.sort === "name") {
    visible = visible.sort((a, b) => a.name.localeCompare(b.name, "es"));
  }

  return visible;
}

function renderProducts() {
  const visible = getVisibleProducts();

  if (!visible.length) {
    productGrid.innerHTML = `
      <div class="product-empty">
        ${iconMarkup("search")}
        <h3>No hay productos en esta categoría</h3>
        <p>Prueba con otro filtro o consúltanos por WhatsApp.</p>
      </div>
    `;
    return;
  }

  productGrid.innerHTML = visible.map(productCard).join("");
  fallbackBrokenImages(productGrid);
}

function setFilter(filter, shouldScroll = false) {
  if (filter !== "all" && !categoryNames[filter]) return;
  state.filter = filter;

  filterPills.querySelectorAll(".filter-pill").forEach((pill) => {
    const active = pill.dataset.filter === filter;
    pill.classList.toggle("is-active", active);
    pill.setAttribute("aria-pressed", String(active));
  });

  renderProducts();

  if (shouldScroll) {
    document.getElementById("productos").scrollIntoView({ behavior: "smooth", block: "start" });
  }
}

function showToast(message, icon = "check") {
  const toast = document.createElement("div");
  toast.className = "toast";
  toast.innerHTML = `${iconMarkup(icon)}<span>${message}</span>`;
  toastStack.append(toast);

  window.setTimeout(() => {
    toast.classList.add("is-leaving");
    window.setTimeout(() => toast.remove(), 250);
  }, 3200);
}

function updateCartBadge() {
  const quantity = cartQuantityTotal();
  cartBadge.textContent = String(quantity);
  cartBadge.classList.toggle("is-visible", quantity > 0);
  document.getElementById("cartTrigger").setAttribute(
    "aria-label",
    quantity > 0 ? `Abrir carrito de compras, ${quantity} ${quantity === 1 ? "producto" : "productos"}` : "Abrir carrito de compras"
  );

  cartBadge.animate(
    [
      { transform: "scale(1)" },
      { transform: "scale(1.3)" },
      { transform: "scale(1)" }
    ],
    { duration: 280, easing: "ease-out" }
  );
}

function cartItemMarkup(product, quantity) {
  const lineUsd = product.price * quantity;
  const lineBs = lineUsd * currentBcvRate;

  return `
    <div class="cart-item" data-cart-item="${product.id}">
      <div class="cart-item-image" data-icon="${categoryIcons[product.category] || "spark"}" data-label="Sin foto">
        <img src="${product.image}" alt="${product.name}" width="75" height="75" loading="lazy">
      </div>
      <div class="cart-item-info">
        <div class="cart-item-top">
          <div>
            <p class="cart-item-name">${product.name}</p>
            <p class="cart-item-spec">${product.spec}</p>
          </div>
          <button class="cart-item-remove" type="button" data-remove-item="${product.id}" aria-label="Eliminar ${product.name} del carrito">
            ${iconMarkup("trash")}
          </button>
        </div>
        <div class="cart-item-controls">
          <div class="cart-quantity">
            <button type="button" data-cart-minus="${product.id}" aria-label="Disminuir cantidad de ${product.name}">${iconMarkup("minus")}</button>
            <span>${quantity}</span>
            <button type="button" data-cart-plus="${product.id}" aria-label="Aumentar cantidad de ${product.name}">${iconMarkup("plus")}</button>
          </div>
          <div class="cart-item-price-block">
            <span class="cart-item-price">${formatMoney(lineUsd)}</span>
            <span class="cart-item-price-bs">${formatBs(lineBs)}</span>
          </div>
        </div>
      </div>
    </div>
  `;
}

function checkoutLink() {
  if (!cart.size) return `https://wa.me/${WHATSAPP_NUMBER}`;

  const lines = [...cart.entries()].map(([id, quantity]) => {
    const product = productMap.get(id);
    const lineUsd = product.price * quantity;
    const lineBs = lineUsd * currentBcvRate;
    return `• ${quantity} x ${product.name} — ${formatMoney(lineUsd)} (${formatBs(lineBs)})`;
  });

  const totalUsd = cartSubtotalValue();
  const totalBs = totalUsd * currentBcvRate;

  const message = [
    "Hola, The Number One Maturín 👋.",
    "Quiero confirmar este pedido desde la web:",
    "",
    ...lines,
    "",
    `Total de referencia: ${formatMoney(totalUsd)} / ${formatBs(totalBs)}`,
    `Tasa BCV del día: ${fmtTasa(currentBcvRate)} Bs/$`,
    "",
    "¿Me confirman disponibilidad, forma de pago y entrega?"
  ].join("\n");

  return `https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(message)}`;
}

function renderCart() {
  const isEmpty = cart.size === 0;
  const items = [...cart.entries()].map(([id, quantity]) => {
    const product = productMap.get(id);
    return product ? cartItemMarkup(product, quantity) : "";
  }).join("");

  const subtotalUsd = cartSubtotalValue();
  const subtotalBs = subtotalUsd * currentBcvRate;

  cartPanelCount.textContent = `(${cartQuantityTotal()})`;
  cartSubtotal.innerHTML = `<strong>${formatMoney(subtotalUsd)}</strong><span class="subtotal-bs">${formatBs(subtotalBs)}</span>`;
  cartFooter.hidden = isEmpty;
  checkoutButton.href = checkoutLink();
  updateCartBadge();
  saveCart();

  if (isEmpty) {
    cartItems.innerHTML = `
      <div class="cart-empty">
        <span class="cart-empty-icon">${iconMarkup("bag")}</span>
        <h3>Tu carrito está esperando</h3>
        <p>Explora el catálogo y agrega esos productos que ya tienes en mente.</p>
        <button type="button" data-cart-shop>Ver productos</button>
      </div>
    `;
    return;
  }

  cartItems.innerHTML = items;
}

function addToCart(id, quantity = 1, notify = true) {
  const product = productMap.get(id);
  if (!product) return;

  const nextQuantity = Math.min(99, (cart.get(id) || 0) + quantity);
  cart.set(id, nextQuantity);
  renderCart();

  if (notify) {
    showToast(`${product.name} se agregó al carrito.`, "bag");
  }
}

function changeCartQuantity(id, delta) {
  if (!cart.has(id)) return;
  const next = cart.get(id) + delta;

  if (next <= 0) {
    cart.delete(id);
  } else {
    cart.set(id, Math.min(99, next));
  }

  renderCart();
}

function removeCartItem(id) {
  const product = productMap.get(id);
  cart.delete(id);
  renderCart();
  if (product) showToast(`${product.name} se quitó del carrito.`, "trash");
}

function toggleWishlist(id) {
  const product = productMap.get(id);
  if (!product) return;

  const isNowWishlisted = !wishlist.has(id);
  if (isNowWishlisted) {
    wishlist.add(id);
  } else {
    wishlist.delete(id);
  }

  storage.set(WISHLIST_KEY, [...wishlist]);
  document.querySelectorAll(`[data-wishlist="${id}"]`).forEach((button) => {
    button.classList.toggle("is-active", isNowWishlisted);
    button.setAttribute("aria-pressed", String(isNowWishlisted));
    button.setAttribute("aria-label", `${isNowWishlisted ? "Quitar de favoritos" : "Agregar a favoritos"}: ${product.name}`);
  });

  showToast(isNowWishlisted ? `${product.name} guardado en favoritos.` : `${product.name} se quitó de favoritos.`, "heart");
}

function openDialog(dialog) {
  if (!dialog || dialog.open) return;
  if (mobilePanel.classList.contains("is-open")) toggleMobileMenu(false);
  dialog.showModal();
  document.body.classList.add("dialog-open");
}

function closeDialog(dialog) {
  if (dialog && dialog.open) dialog.close();
}

function openCart() {
  renderCart();
  openDialog(cartDialog);
}

function openSearch() {
  openDialog(searchDialog);
  searchInput.value = "";
  renderSearchResults("");
  window.setTimeout(() => searchInput.focus(), 60);
}

function openProduct(id) {
  const product = productMap.get(id);
  if (!product) return;

  state.quickViewId = id;
  state.quickViewQty = 1;

  const quickMedia = productDialog.querySelector(".quick-media");
  quickMedia.classList.remove("media-missing");
  quickMedia.dataset.icon = categoryIcons[product.category] || "spark";
  quickMedia.querySelector(".media-fallback")?.remove();

  const quickImage = document.getElementById("quickViewImage");
  quickImage.hidden = false;
  quickImage.src = product.image;
  quickImage.alt = product.name;
  document.getElementById("quickViewBadge").textContent = product.badge || categoryNames[product.category];
  document.getElementById("quickViewCategory").textContent = `${categoryNames[product.category]} · ${product.brand}`;
  document.getElementById("quickViewName").textContent = product.name;
  document.getElementById("quickViewRating").textContent = product.rating.toFixed(1);
  document.getElementById("quickViewReviews").textContent = `(${product.reviews} reseñas)`;
  document.getElementById("quickViewDescription").textContent = product.description;
  document.getElementById("quickViewFeatures").innerHTML = product.features.map((feature) => `<li>${feature}</li>`).join("");
  const bsPrice = product.price * currentBcvRate;
  const quickPriceEl = document.getElementById("quickViewPrice");
  if (quickPriceEl) {
    quickPriceEl.innerHTML = `<strong>${formatMoney(product.price)}</strong><span class="quick-price-bs">${formatBs(bsPrice)}</span>`;
  }
  const oldPrice = document.getElementById("quickViewOldPrice");
  if (oldPrice) {
    oldPrice.textContent = product.oldPrice ? formatMoney(product.oldPrice) : "";
    oldPrice.hidden = !product.oldPrice;
  }
  document.getElementById("quickViewQty").textContent = "1";

  const quickWhatsApp = document.getElementById("quickViewWhatsApp");
  const message = `Hola, quiero consultar por el ${product.name} (${formatMoney(product.price)} / ${formatBs(bsPrice)} a tasa BCV). ¿Está disponible?`;
  quickWhatsApp.href = `https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(message)}`;

  productDialog.querySelector(".quick-view").scrollTop = 0;
  openDialog(productDialog);
}

function searchProducts(query) {
  const normalized = normalize(query.trim());
  if (!normalized) return products.filter((product) => ["iphone-15", "huawei-nova-y73", "xrooc-powerbank", "frigilux-fridge"].includes(product.id));

  return products.filter((product) => {
    const haystack = normalize([
      product.name,
      product.brand,
      categoryNames[product.category],
      product.spec,
      product.description
    ].join(" "));
    return normalized.split(/\s+/).every((word) => haystack.includes(word));
  });
}

function renderSearchResults(query) {
  const results = searchProducts(query);
  const hasQuery = query.trim().length > 0;

  searchTitle.textContent = hasQuery ? `${results.length} ${results.length === 1 ? "resultado" : "resultados"}` : "Los más buscados";

  if (!results.length) {
    searchResults.innerHTML = `<div class="search-empty">No encontramos productos con esa búsqueda. Prueba con otra palabra o escríbenos por WhatsApp.</div>`;
    return;
  }

  searchResults.innerHTML = results.map((product) => {
    const bs = product.price * currentBcvRate;
    return `
      <button class="search-result" type="button" data-search-result="${product.id}">
        <span class="search-result-photo" data-icon="${categoryIcons[product.category] || "spark"}" data-label="Sin foto">
          <img src="${product.image}" alt="" width="45" height="45" loading="lazy">
        </span>
        <div>
          <strong>${product.name}</strong>
          <span>${categoryNames[product.category]} · ${product.spec}</span>
        </div>
        <div class="search-result-price">
          <b>${formatMoney(product.price)}</b>
          <small>${formatBs(bs)}</small>
        </div>
      </button>
    `;
  }).join("");

  fallbackBrokenImages(searchResults);
}

function openSearchProduct(id) {
  closeDialog(searchDialog);
  window.setTimeout(() => openProduct(id), 80);
}

function toggleMobileMenu(force, restoreFocus = false) {
  const isOpen = typeof force === "boolean" ? force : !mobilePanel.classList.contains("is-open");
  mobilePanel.classList.toggle("is-open", isOpen);
  mobilePanel.inert = !isOpen;
  menuToggle.classList.toggle("is-open", isOpen);
  menuToggle.setAttribute("aria-expanded", String(isOpen));
  menuToggle.setAttribute("aria-label", isOpen ? "Cerrar menú" : "Abrir menú");
  document.body.classList.toggle("menu-open", isOpen);

  if (isOpen) {
    window.setTimeout(() => {
      if (mobilePanel.classList.contains("is-open")) {
        mobilePanel.querySelector("a")?.focus();
      }
    }, 80);
  } else if (restoreFocus) {
    menuToggle.focus();
  }
}

function updateScrollUI() {
  const scrollTop = window.scrollY;
  const maxScroll = document.documentElement.scrollHeight - window.innerHeight;
  const progress = maxScroll > 0 ? Math.min(100, (scrollTop / maxScroll) * 100) : 0;

  siteHeader.classList.toggle("is-scrolled", scrollTop > 20);
  scrollProgress.style.width = `${progress}%`;

  const sectionIds = ["inicio", "nosotros", "categorias", "productos", "sucursales", "contacto"];
  let activeSection = "inicio";

  sectionIds.forEach((id) => {
    const section = document.getElementById(id);
    if (section && scrollTop >= section.offsetTop - 160) activeSection = id;
  });

  document.querySelectorAll(".nav-link").forEach((link) => {
    link.classList.toggle("is-active", link.getAttribute("href") === `#${activeSection}`);
    if (link.getAttribute("href") === `#${activeSection}`) {
      link.setAttribute("aria-current", "page");
    } else {
      link.removeAttribute("aria-current");
    }
  });
}

function setupReveal() {
  const elements = document.querySelectorAll(".reveal");
  if (!("IntersectionObserver" in window)) {
    elements.forEach((element) => element.classList.add("is-visible"));
    return;
  }

  const observer = new IntersectionObserver((entries, currentObserver) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      entry.target.classList.add("is-visible");
      currentObserver.unobserve(entry.target);
    });
  }, { threshold: 0.08, rootMargin: "0px 0px -40px 0px" });

  elements.forEach((element) => observer.observe(element));
}

function setupCountdown() {
  const fields = {
    days: document.querySelector('[data-countdown="days"]'),
    hours: document.querySelector('[data-countdown="hours"]'),
    minutes: document.querySelector('[data-countdown="minutes"]'),
    seconds: document.querySelector('[data-countdown="seconds"]')
  };

  if (!fields.days) return;

  const now = new Date();
  const end = new Date(now);
  const daysUntilSunday = (7 - now.getDay()) % 7;
  end.setDate(now.getDate() + daysUntilSunday);
  end.setHours(23, 59, 59, 999);
  if (end.getTime() <= now.getTime()) end.setDate(end.getDate() + 7);

  const update = () => {
    const distance = Math.max(0, end.getTime() - Date.now());
    const days = Math.floor(distance / 86400000);
    const hours = Math.floor((distance % 86400000) / 3600000);
    const minutes = Math.floor((distance % 3600000) / 60000);
    const seconds = Math.floor((distance % 60000) / 1000);

    fields.days.textContent = String(days).padStart(2, "0");
    fields.hours.textContent = String(hours).padStart(2, "0");
    fields.minutes.textContent = String(minutes).padStart(2, "0");
    fields.seconds.textContent = String(seconds).padStart(2, "0");
  };

  update();
  window.setInterval(update, 1000);
}

function buildContactMessage() {
  const name = contactForm.elements.name.value.trim();
  const phone = contactForm.elements.phone.value.trim();
  const interest = contactForm.elements.interest.value;
  const message = contactForm.elements.message.value.trim();

  return [
    "Hola, The Number One Maturín 👋.",
    `Mi nombre es ${name}.`,
    `Mi WhatsApp es ${phone}.`,
    `Estoy interesado(a) en: ${interest}.`,
    message ? `Detalle: ${message}` : "",
    "¿Me pueden ayudar con disponibilidad y opciones?"
  ].filter(Boolean).join("\n");
}

document.addEventListener("click", (event) => {
  const openProductButton = event.target.closest("[data-open-product]");
  if (openProductButton) {
    openProduct(openProductButton.dataset.openProduct);
    return;
  }

  const addButton = event.target.closest("[data-add-to-cart]");
  if (addButton) {
    addToCart(addButton.dataset.addToCart);
    addButton.classList.add("is-added");
    window.setTimeout(() => addButton.classList.remove("is-added"), 900);
    return;
  }

  const offerAdd = event.target.closest("[data-add-product]");
  if (offerAdd) {
    addToCart(offerAdd.dataset.addProduct);
    return;
  }

  const wishlistButton = event.target.closest("[data-wishlist]");
  if (wishlistButton) {
    toggleWishlist(wishlistButton.dataset.wishlist);
    return;
  }

  const cartPlus = event.target.closest("[data-cart-plus]");
  if (cartPlus) {
    changeCartQuantity(cartPlus.dataset.cartPlus, 1);
    return;
  }

  const cartMinus = event.target.closest("[data-cart-minus]");
  if (cartMinus) {
    changeCartQuantity(cartMinus.dataset.cartMinus, -1);
    return;
  }

  const remove = event.target.closest("[data-remove-item]");
  if (remove) {
    removeCartItem(remove.dataset.removeItem);
    return;
  }

  const shopFromCart = event.target.closest("[data-cart-shop]");
  if (shopFromCart) {
    closeDialog(cartDialog);
    document.getElementById("productos").scrollIntoView({ behavior: "smooth", block: "start" });
    return;
  }

  const closeCartButton = event.target.closest("[data-close-cart]");
  if (closeCartButton) {
    closeDialog(cartDialog);
    return;
  }

  const closeSearchButton = event.target.closest("[data-close-search]");
  if (closeSearchButton) {
    closeDialog(searchDialog);
    return;
  }

  const closeProductButton = event.target.closest("[data-close-product]");
  if (closeProductButton) {
    closeDialog(productDialog);
    return;
  }
});

filterPills.addEventListener("click", (event) => {
  const pill = event.target.closest("[data-filter]");
  if (!pill) return;
  setFilter(pill.dataset.filter);
});

sortSelect.addEventListener("change", () => {
  state.sort = sortSelect.value;
  renderProducts();
});

document.querySelectorAll("[data-category-link]").forEach((link) => {
  link.addEventListener("click", (event) => {
    event.preventDefault();
    setFilter(link.dataset.categoryLink, true);
  });
});

document.getElementById("searchTrigger").addEventListener("click", openSearch);
document.getElementById("cartTrigger").addEventListener("click", openCart);

searchInput.addEventListener("input", () => renderSearchResults(searchInput.value));

document.getElementById("searchTags").addEventListener("click", (event) => {
  const tag = event.target.closest("[data-search-tag]");
  if (!tag) return;
  searchInput.value = tag.dataset.searchTag;
  renderSearchResults(searchInput.value);
  searchInput.focus();
});

searchResults.addEventListener("click", (event) => {
  const result = event.target.closest("[data-search-result]");
  if (!result) return;
  openSearchProduct(result.dataset.searchResult);
});

document.getElementById("quickViewAdd").addEventListener("click", () => {
  if (!state.quickViewId) return;
  addToCart(state.quickViewId, state.quickViewQty);
  closeDialog(productDialog);
});

document.querySelector("[data-qv-plus]").addEventListener("click", () => {
  state.quickViewQty = Math.min(99, state.quickViewQty + 1);
  document.getElementById("quickViewQty").textContent = String(state.quickViewQty);
});

document.querySelector("[data-qv-minus]").addEventListener("click", () => {
  state.quickViewQty = Math.max(1, state.quickViewQty - 1);
  document.getElementById("quickViewQty").textContent = String(state.quickViewQty);
});

menuToggle.addEventListener("click", () => toggleMobileMenu());

mobilePanel.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => toggleMobileMenu(false));
});

document.addEventListener("keydown", (event) => {
  const isTyping = /^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName);
  if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") {
    event.preventDefault();
    openSearch();
  } else if (event.key === "/" && !isTyping && !document.querySelector("dialog[open]")) {
    event.preventDefault();
    openSearch();
  }

  if (event.key === "Escape" && mobilePanel.classList.contains("is-open")) {
    toggleMobileMenu(false, true);
  }

  if (event.key === "Tab" && mobilePanel.classList.contains("is-open")) {
    const focusables = [...siteHeader.querySelectorAll("a[href], button:not([disabled])")]
      .filter((element) => !element.inert && element.getClientRects().length > 0);
    const first = focusables[0];
    const last = focusables[focusables.length - 1];

    if (!focusables.length) return;
    if (event.shiftKey && (document.activeElement === first || !siteHeader.contains(document.activeElement))) {
      event.preventDefault();
      last.focus();
    } else if (!event.shiftKey && (document.activeElement === last || !siteHeader.contains(document.activeElement))) {
      event.preventDefault();
      first.focus();
    }
  }
});

[cartDialog, searchDialog, productDialog].forEach((dialog) => {
  dialog.addEventListener("click", (event) => {
    if (event.target === dialog) closeDialog(dialog);
  });

  dialog.addEventListener("close", () => {
    if (!document.querySelector("dialog[open]")) {
      document.body.classList.remove("dialog-open");
    }
  });
});

contactForm.addEventListener("submit", (event) => {
  event.preventDefault();

  if (!contactForm.checkValidity()) {
    contactForm.reportValidity();
    return;
  }

  const message = buildContactMessage();
  const url = `https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(message)}`;
  window.open(url, "_blank", "noopener");
  showToast("Tu mensaje está listo en WhatsApp.", "whatsapp");
  contactForm.reset();
});

window.addEventListener("scroll", updateScrollUI, { passive: true });
window.addEventListener("resize", () => {
  if (window.innerWidth > 980 && mobilePanel.classList.contains("is-open")) toggleMobileMenu(false);
  updateScrollUI();
}, { passive: true });

function updateOfferPrice() {
  const offerPriceEl = document.querySelector(".offer-price");
  if (!offerPriceEl) return;
  const product = productMap.get("xrooc-powerbank");
  const usd = product ? product.price : 45;
  const oldUsd = product ? product.oldPrice : 59;
  const bs = usd * currentBcvRate;
  const savings = oldUsd ? oldUsd - usd : 14;

  offerPriceEl.innerHTML = `
    <div class="price-dual">
      <strong class="price-usd">${formatMoney(usd)}</strong>
      <span class="price-bs">${formatBs(bs)}</span>
    </div>
    ${oldUsd ? `<s>${formatMoney(oldUsd)}</s>` : ""}
    <span>Ahorras ${formatMoney(savings)}</span>
  `;
}

function updateRateBadge() {
  const badge = document.getElementById("bcvRateBadge");
  if (!badge) return;
  badge.innerHTML = `
    <span class="bcv-badge-dot"></span>
    <span class="bcv-badge-text">Tasa oficial BCV del día: <strong>${fmtTasa(currentBcvRate)} Bs/$</strong></span>
  `;
}

// --- Widget de debug (abrir index.html?debug=1) igual que William's Bistro ---
const DEBUG_QUERY = new URLSearchParams(window.location.search).get("debug") === "1";

function renderDebugWidget({ tasa, source, fallbackJson }) {
  if (!DEBUG_QUERY) return;

  const cached = cacheGet("tno_bcv_rate");
  const fresh = cacheGet("tno_bcv_fresh");

  const srcLabel = {
    api: "🟢 API en vivo",
    cache: "🟡 Cache 12h",
    fresh: "🟠 Fallback vivo",
    json: "🔴 Fallback JSON"
  }[source] || source;

  let widget = document.getElementById("tno-debug");
  if (!widget) {
    widget = document.createElement("div");
    widget.id = "tno-debug";
    widget.style.cssText = [
      "position:fixed", "left:14px", "bottom:14px", "z-index:9999",
      "background:rgba(7,12,17,0.96)", "border:1px solid rgba(13,185,242,0.4)",
      "border-radius:12px", "padding:12px 14px", "width:280px",
      "font:12px/1.5 'Manrope', sans-serif", "color:#f4f7f9",
      "box-shadow:0 10px 30px rgba(0,0,0,0.65)", "backdrop-filter:blur(6px)"
    ].join(";");
    document.body.appendChild(widget);
  }

  widget.innerHTML =
    '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px">' +
      '<strong style="color:#0db9f2;font-size:12px;letter-spacing:.05em">💵 TASA BCV · DEBUG</strong>' +
      '<button id="tno-debug-close" aria-label="Cerrar" style="background:none;border:none;color:#98a2a8;cursor:pointer;font-size:14px;line-height:1">✕</button>' +
    '</div>' +
    '<div style="display:flex;justify-content:space-between;padding:4px 0;border-bottom:1px dashed rgba(13,185,242,.25)">' +
      '<span style="color:#98a2a8">En uso ahora</span>' +
      '<strong style="color:#0db9f2">' + fmtTasa(tasa) + ' Bs/$</strong>' +
    '</div>' +
    '<div style="display:flex;justify-content:space-between;padding:4px 0;border-bottom:1px dashed rgba(13,185,242,.25)">' +
      '<span style="color:#98a2a8">Fuente</span><span>' + escapeHtml(srcLabel) + '</span>' +
    '</div>' +
    '<div style="display:flex;justify-content:space-between;padding:4px 0;border-bottom:1px dashed rgba(13,185,242,.25)">' +
      '<span style="color:#98a2a8">Cache 12h</span>' +
      '<span>' + (cached?.rate ? fmtTasa(cached.rate) + ' <small style="color:#6f7d85">(' + fmtEdad(cached.ts) + ')</small>' : '<span style="color:#6f7d85">vacía</span>') + '</span>' +
    '</div>' +
    '<div style="display:flex;justify-content:space-between;padding:4px 0;border-bottom:1px dashed rgba(13,185,242,.25)">' +
      '<span style="color:#98a2a8">Fallback vivo</span>' +
      '<span>' + (fresh?.rate ? fmtTasa(fresh.rate) + ' <small style="color:#6f7d85">(' + fmtEdad(fresh.ts) + ')</small>' : '<span style="color:#6f7d85">vacío</span>') + '</span>' +
    '</div>' +
    '<div style="display:flex;justify-content:space-between;padding:4px 0">' +
      '<span style="color:#98a2a8">Fallback JSON</span><span>' + fmtTasa(fallbackJson) + ' Bs/$</span>' +
    '</div>' +
    '<button id="tno-debug-refresh" style="margin-top:8px;width:100%;padding:6px 0;background:linear-gradient(135deg,#0db9f2,#22d3ee);color:#070c11;border:none;border-radius:6px;font-weight:700;cursor:pointer;font-size:12px">⟳ Refrescar tasa</button>';

  document.getElementById("tno-debug-close")?.addEventListener("click", () => widget.remove());
  document.getElementById("tno-debug-refresh")?.addEventListener("click", async () => {
    localStorage.removeItem("tno_bcv_rate");
    localStorage.removeItem("tno_bcv_fresh");
    await initPreciosYRate();
  });
}

async function initPreciosYRate() {
  try {
    const resp = await fetch(JSON_URL);
    if (resp.ok) {
      const data = await resp.json();
      if (Array.isArray(data?.items) && data.items.length) {
        products = data.items;
        productMap = new Map(products.map((p) => [p.id, p]));
        categoryCounts = products.reduce((counts, p) => {
          counts[p.category] = (counts[p.category] || 0) + 1;
          return counts;
        }, {});
      }
      if (data?.metadata?.bs_rate) {
        bcvFallbackJson = data.metadata.bs_rate;
      }
    }
  } catch (err) {
    console.warn("[app.js] No se pudo leer precios.json, usando catálogo base:", err);
  }

  const { rate, source } = await getBcvRateInfo();
  currentBcvRate = rate;
  bcvRateSource = source;

  window.TNO_BCV_RATE = currentBcvRate;
  window.TNO_REFRESH_BCV = async function () {
    localStorage.removeItem("tno_bcv_rate");
    await initPreciosYRate();
  };

  updateRateBadge();
  updateOfferPrice();
  renderProducts();
  renderCart();
  renderDebugWidget({ tasa: currentBcvRate, source: bcvRateSource, fallbackJson: bcvFallbackJson });
}

document.getElementById("currentYear").textContent = String(new Date().getFullYear());

restoreCart();
watchImageErrors();
setFilter("all");
renderCart();
setupReveal();
setupCountdown();
updateScrollUI();

// Inicializa tasa y precios dinámicos
initPreciosYRate();
