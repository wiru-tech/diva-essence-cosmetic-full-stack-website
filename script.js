const products = [
  ...makeProducts("haircare", [
    ["Sunsilk Shampoo", "Shampoo", 850, 4.7, "Sale", "assets/user-images/images%20website__sunsilk%20shampo.jpg"],
    ["Tresemme Shampoo", "Shampoo", 1250, 4.8, "", "assets/user-images/images%20website__tresemme%20shampo.jpg"],
    ["Coconut Hair Oil", "Hair Oil", 650, 4.8, "Best Seller", "assets/user-images/images%20website__coconut%20oil%20haircare.jpg"],
  ]),
  ...makeProducts("skincare", [
    ["CeraVe Sunblock", "Sunblock", 4200, 4.8, "SPF", "assets/user-images/images%20website__cera%20ve%20sunblock.jpg"],
    ["Rivaj Sunblock", "Sunblock", 750, 4.6, "Sale", "assets/user-images/images%20website__rivaj%20sunblock.jpg"],
    ["Beauty of Joseon Skincare", "Skincare Set", 6200, 4.9, "Trending", "assets/user-images/images%20website__joseon%20skin%20care.jpg"],
    ["Aloe Vera Herbal Gel", "Aloe Gel", 550, 4.8, "", "assets/user-images/images%20website__herbal%20gel%20alo%20vera.jpg"],
    ["Face Serum Set", "Serum", 1850, 4.8, "Sale", "assets/user-images/images%20website__face%20serums.jpg"],
    ["Skincare Essentials Set", "Skincare Set", 3200, 4.7, "", "assets/user-images/images%20website__skin%20care%20items.jpg"],
    ["Cleansing Face Mask", "Face Mask", 950, 4.7, "", "assets/user-images/images%20website__face%20mask%20claning.jpg"],
    ["Mud Face Mask", "Face Mask", 850, 4.7, "Sale", "assets/user-images/images%20website__mud%20mask.jpg"],
    ["Peel-Off Face Mask", "Face Mask", 900, 4.8, "", "assets/user-images/images%20website__pell%20of%20face%20mask.jpg"],
    ["Lip Sleeping Mask", "Lip Care", 1450, 4.8, "", "assets/user-images/images%20website__lips%20mask.jpg"],
    ["Vaseline Lip Therapy", "Lip Care", 480, 4.7, "Sale", "assets/user-images/images%20website__vaseline%20for%20lips.jpg"],
  ]),
  ...makeProducts("makeup", [
    ["Miss Rose Beige 1 Foundation", "Foundation", 1850, 4.8, "Sale", "assets/user-images/images%20website__miss%20rose%20beige%201%20foundation.jpeg"],
    ["Miss Rose Natural Foundation", "Foundation", 1850, 4.7, "", "assets/user-images/images%20website__miss%20rose%20natural%20foundation.jpeg"],
    ["Natural Foundation", "Foundation", 1550, 4.6, "", "assets/user-images/images%20website__natural%20foundation.jpeg"],
    ["Beige 1 Foundation", "Foundation", 1600, 4.7, "", "assets/user-images/images%20website__beige%201%20foundation.jpeg"],
    ["Kashees Foundation", "Foundation", 3500, 4.8, "Best Seller", "assets/user-images/images%20website__kashees%20foundation.jpeg"],
    ["Kashees Natural Foundation", "Foundation", 3500, 4.8, "", "assets/user-images/images%20website__kahees%20foundation%20natural.jpeg"],
    ["MARS Foundation", "Foundation", 1950, 4.7, "Sale", "assets/user-images/images%20website__mars%20foundation.jpeg"],
    ["Miss Rose Matte Ivory Foundation", "Foundation", 1850, 4.8, "", "assets/user-images/images%20website__miss%20rose%20matte%20ovary.jpeg"],
    ["BB Cream", "BB Cream", 1250, 4.7, "Sale", "assets/user-images/images%20website__bb%20cream.jpeg"],
    ["Beige 1 BB Cream", "BB Cream", 1250, 4.7, "", "assets/user-images/images%20website__beige%201%20bb%20cream.jpeg"],
    ["Beige 2 BB Cream", "BB Cream", 1250, 4.7, "", "assets/user-images/images%20website__beige%202%20bb%20cream.jpeg"],
    ["Natural BB Cream", "BB Cream", 1250, 4.8, "", "assets/user-images/images%20website__natural%20bb%20cream.jpeg"],
    ["Liquid Concealer", "Concealer", 950, 4.6, "", "assets/user-images/images%20website__concealer%20liquid.jpeg"],
    ["Cossy Primer", "Primer", 1150, 4.7, "Sale", "assets/user-images/images%20website__cossy%20primer.jpeg"],
    ["Makeup Fixer", "Setting Spray", 1050, 4.7, "", "assets/user-images/images%20website__makeup%20fixer.jpeg"],
    ["MAC Red Lipstick", "Lipstick", 4200, 4.9, "", "assets/user-images/images%20website__mac%20red%20lispstick.jpeg"],
    ["MAC Red Matte Lipstick", "Lipstick", 4500, 4.9, "Sale", "assets/user-images/images%20website__mac%20red%20matte%20lipstick.jpeg"],
    ["MAC Maroon Lipstick", "Lipstick", 4200, 4.8, "", "assets/user-images/images%20website__mac%20mehroon%20lipstick.jpeg"],
    ["Rosy Pink Lipstick", "Lipstick", 850, 4.8, "", "assets/user-images/images%20website__rosy%20pink%20lipstick.jpeg"],
    ["Rosy Red Lipstick", "Lipstick", 850, 4.8, "Sale", "assets/user-images/images%20website__rosy%20red%20lipstick.jpeg"],
    ["Miss Rose Nude Pink Lipstick", "Lipstick", 950, 4.7, "", "assets/user-images/images%20website__miss%20rose%20nude%20pink%20lipstick.jpeg"],
    ["Miss Rose Skin Tone Lipstick", "Lipstick", 950, 4.7, "", "assets/user-images/images%20website__miss%20rose%20skin%20lipstick.jpeg"],
    ["Miss Rose Brown Matte Lipstick", "Lipstick", 950, 4.8, "Sale", "assets/user-images/images%20website__miss%20rose%20brown%20matte%20lipstick.jpeg"],
    ["Huda Brown Lipstick", "Lipstick", 5200, 4.8, "", "assets/user-images/images%20website__hudas%20brown%20lipstick.jpeg"],
    ["Huda Brown Shade Lipstick", "Lipstick", 5200, 4.8, "", "assets/user-images/images%20website__hudas%20brown%20shade%20lipstick.jpeg"],
    ["Huda Pink Fly Lipstick", "Lipstick", 5200, 4.8, "Sale", "assets/user-images/images%20website__hudas%20pink%20fly%20lipstick.jpeg"],
    ["Huda Skin Shade Lipstick", "Lipstick", 5200, 4.7, "", "assets/user-images/images%20website__hudas%20skin%20sade.jpeg"],
    ["MAC Pink Lip Gloss", "Lip Gloss", 3800, 4.8, "", "assets/user-images/images%20website__mac%20pink%20gloose.jpeg"],
    ["MAC Glossy Brown Lip Gloss", "Lip Gloss", 3800, 4.8, "Sale", "assets/user-images/images%20website__mac%20glossy%20brown%20gloose.jpeg"],
    ["Huda Red Berry Lip Gloss", "Lip Gloss", 4600, 4.9, "", "assets/user-images/images%20website__hudas%20red%20berry%20gloose.jpeg"],
    ["Huda Velvet Brown Lip Gloss", "Lip Gloss", 4600, 4.8, "Sale", "assets/user-images/images%20website__hudas%20velvet%20beown%20glosse.jpeg"],
    ["ELF Waterproof Liner", "Eyeliner", 1650, 4.7, "", "assets/user-images/images%20website__elf%20water%20proof%20liner.jpeg"],
    ["NYX Epic Ink Liner", "Eyeliner", 2100, 4.8, "Best Seller", "assets/user-images/images%20website__epic%20ink%20liner.jpeg"],
    ["L'Oreal Liner", "Eyeliner", 2200, 4.7, "", "assets/user-images/images%20website__loreal%20liner.jpeg"],
    ["MAC Eyeliner", "Eyeliner", 3900, 4.8, "", "assets/user-images/images%20website__mac%20eyeliner.jpeg"],
    ["Matte Eyeliner", "Eyeliner", 950, 4.7, "Sale", "assets/user-images/images%20website__matte%20eyeliner.jpeg"],
    ["High Volume Mascara", "Mascara", 1450, 4.8, "", "assets/user-images/images%20website__high%20maskra.jpeg"],
    ["MAC Lash Waterproof Mascara", "Mascara", 4300, 4.8, "Sale", "assets/user-images/images%20website__mac%20lash%20water%20proof.jpeg"],
    ["MARS Mascara", "Mascara", 1250, 4.7, "", "assets/user-images/images%20website__mars%20maskara.jpeg"],
    ["NARS Mascara", "Mascara", 6200, 4.8, "Premium", "assets/user-images/images%20website__nars%20maskara.jpeg"],
  ]),
  ...makeProducts("perfumes", [
    ["Dior Perfume", "Perfume", 28500, 4.9, "Premium", "assets/user-images/images%20website__dior%20perfume.jpg"],
    ["J. Perfumes", "Perfume", 4500, 4.7, "Sale", "assets/user-images/images%20website__j.%20perfumes.jpg"],
    ["Janan Intense Perfume", "Perfume", 5200, 4.8, "", "assets/user-images/images%20website__janan%20intense%20perfumes.jpg"],
    ["Janan J. Perfume", "Perfume", 4800, 4.8, "", "assets/user-images/images%20website__janan%20j.perfume.jpg"],
    ["Zara Perfume", "Perfume", 9800, 4.7, "Sale", "assets/user-images/images%20website__zara%20perfume.jpg"],
  ]),
];

let cart = JSON.parse(localStorage.getItem("divaCart") || "[]");
let appliedCoupon = JSON.parse(localStorage.getItem("divaCoupon") || "null");
let currentUser = JSON.parse(localStorage.getItem("divaUser") || "null");
let activeProductId = null;
let checkoutMode = "cart";
const ADMIN_CATALOG_KEY = "divaAdminCatalog";
const ADMIN_ORDERS_KEY = "divaOrders";
let catalogSignature = localStorage.getItem(ADMIN_CATALOG_KEY) || "[]";

function makeProducts(section, rows) {
  return rows.map(([name, category, price, rating, badge, image], index) => ({
    id: `${section}-${index + 1}`,
    section,
    name,
    category,
    price,
    rating,
    badge,
    image,
    description: `A refined ${category.toLowerCase()} essential from Diva Essence, created for a soft luxury ritual and an elevated everyday finish.`,
  }));
}

function money(value) {
  return new Intl.NumberFormat("en-PK", { style: "currency", currency: "PKR", maximumFractionDigits: 0 }).format(value);
}

function readOrders() {
  return JSON.parse(localStorage.getItem(ADMIN_ORDERS_KEY) || "[]");
}

function saveOrder(order) {
  const orders = readOrders();
  orders.unshift(order);
  localStorage.setItem(ADMIN_ORDERS_KEY, JSON.stringify(orders));
}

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

function applyAdminCatalog() {
  const saved = JSON.parse(localStorage.getItem(ADMIN_CATALOG_KEY) || "[]");
  saved.forEach((item, index) => {
    const name = item.name || "New Diva Product";
    if (item.deleted) {
      const deleteIndex = products.findIndex((product) => product.name.toLowerCase() === name.toLowerCase());
      if (deleteIndex >= 0) products.splice(deleteIndex, 1);
      return;
    }
    const section = item.section || sectionFromAdminCategory(item.adminCategory);
    const category = item.category || inferProductCategory(name, item.adminCategory);
    const existing = products.find((product) => product.name.toLowerCase() === name.toLowerCase());
    const productData = {
      section,
      name,
      category,
      price: Number(item.price) || 0,
      salePrice: item.salePrice ? Number(item.salePrice) : null,
      rating: Number(item.rating) || 4.8,
      badge: item.salePrice ? "Sale" : item.badge || "",
      image: item.image || "assets/user-images/images%20website__skin%20care%20items.jpg",
      description: item.description || `A refined ${category.toLowerCase()} essential from Diva Essence, updated from the admin catalog.`,
    };
    if (existing) {
      Object.assign(existing, productData);
    } else {
      products.push({ id: `admin-${slugify(name)}-${index + 1}`, ...productData });
    }
  });
}

const lipstickLibrary = {
  warm: [
    { product_name: "Diva Satin Lipstick", shade: "Warm Rosewood", tone: "warm", why: "Balances golden or peach undertones with a polished rosy finish." },
    { product_name: "Velvet Bloom Lip Color", shade: "Spiced Coral", tone: "warm", why: "Adds brightness without looking too sharp against warm skin." },
  ],
  cool: [
    { product_name: "Diva Satin Lipstick", shade: "Berry Mauve", tone: "cool", why: "Complements pink or rosy undertones and makes the lip color look fresh." },
    { product_name: "Velvet Bloom Lip Color", shade: "Soft Plum Rose", tone: "cool", why: "Gives definition while staying elegant for everyday makeup." },
  ],
  neutral: [
    { product_name: "Diva Satin Lipstick", shade: "Dusty Nude Rose", tone: "neutral", why: "Works with balanced undertones and softly enhances natural lip color." },
    { product_name: "Velvet Bloom Lip Color", shade: "Muted Tea Rose", tone: "neutral", why: "Keeps the look refined without pulling too orange or too blue." },
  ],
};

const foundationLibrary = {
  fair: {
    warm: ["Diva Skin Veil Foundation - Porcelain Warm 1W", "Luminous Silk Base - Fair Peach"],
    cool: ["Diva Skin Veil Foundation - Porcelain Rose 1C", "Luminous Silk Base - Fair Cool"],
    neutral: ["Diva Skin Veil Foundation - Porcelain Neutral 1N", "Luminous Silk Base - Fair Neutral"],
  },
  light: {
    warm: ["Diva Skin Veil Foundation - Light Golden 2W", "Soft Matte Base - Light Warm Beige"],
    cool: ["Diva Skin Veil Foundation - Light Rose 2C", "Soft Matte Base - Light Cool Beige"],
    neutral: ["Diva Skin Veil Foundation - Light Neutral 2N", "Soft Matte Base - Light Neutral"],
  },
  medium: {
    warm: ["Diva Skin Veil Foundation - Medium Honey 3W", "Soft Matte Base - Medium Golden"],
    cool: ["Diva Skin Veil Foundation - Medium Rose Beige 3C", "Soft Matte Base - Medium Cool"],
    neutral: ["Diva Skin Veil Foundation - Medium Neutral 3N", "Soft Matte Base - Medium Neutral"],
  },
  tan: {
    warm: ["Diva Skin Veil Foundation - Tan Caramel 4W", "Radiant Wear Base - Tan Golden"],
    cool: ["Diva Skin Veil Foundation - Tan Rose Brown 4C", "Radiant Wear Base - Tan Cool"],
    neutral: ["Diva Skin Veil Foundation - Tan Neutral 4N", "Radiant Wear Base - Tan Neutral"],
  },
  deep: {
    warm: ["Diva Skin Veil Foundation - Deep Amber 5W", "Radiant Wear Base - Deep Golden"],
    cool: ["Diva Skin Veil Foundation - Deep Espresso 5C", "Radiant Wear Base - Deep Cool"],
    neutral: ["Diva Skin Veil Foundation - Deep Neutral 5N", "Radiant Wear Base - Deep Neutral"],
  },
};

function averagePixels(imageData, step = 4) {
  const data = imageData.data;
  let r = 0;
  let g = 0;
  let b = 0;
  let count = 0;
  const stride = step * 4;
  for (let index = 0; index < data.length; index += stride) {
    const red = data[index];
    const green = data[index + 1];
    const blue = data[index + 2];
    if (red < 28 && green < 28 && blue < 28) continue;
    r += red;
    g += green;
    b += blue;
    count += 1;
  }
  return count ? { r: r / count, g: g / count, b: b / count } : { r: 0, g: 0, b: 0 };
}

function textureScore(imageData) {
  const data = imageData.data;
  let total = 0;
  let count = 0;
  for (let index = 0; index < data.length - 16; index += 24) {
    const current = (data[index] + data[index + 1] + data[index + 2]) / 3;
    const next = (data[index + 12] + data[index + 13] + data[index + 14]) / 3;
    total += Math.abs(current - next);
    count += 1;
  }
  return count ? total / count : 0;
}

function detectUndertone(color) {
  const warmth = color.r - color.b;
  if (warmth > 16) return "warm";
  if (warmth < -6) return "cool";
  return "neutral";
}

function detectSkinTone(color) {
  const brightness = color.r * 0.299 + color.g * 0.587 + color.b * 0.114;
  if (brightness > 202) return "fair";
  if (brightness > 172) return "light";
  if (brightness > 132) return "medium";
  if (brightness > 92) return "tan";
  return "deep";
}

function detectLipColor(color) {
  if (color.r > color.g + 24 && color.r > color.b + 14) return "rosy pink";
  if (color.b > color.g && color.r > color.g) return "berry mauve";
  if (color.r > 130 && color.g > 82) return "soft rose brown";
  return "muted natural";
}

function foundationFormula(skinType) {
  const formulas = {
    oily: "oil-control soft matte formula",
    dry: "hydrating satin formula",
    combination: "balanced natural-matte formula",
    normal: "lightweight radiant formula",
  };
  return formulas[skinType] || formulas.combination;
}

function coverageForTexture(texture) {
  if (texture > 26) return "medium to full coverage";
  if (texture > 15) return "medium coverage";
  return "light to medium coverage";
}

function buildMakeupRecommendation(analysis, intent, skinType) {
  const undertone = analysis.undertone;
  const includeLipstick = intent === "both" || intent === "lipstick";
  const includeFoundation = intent === "both" || intent === "foundation";
  const recommendations = {
    recommended_foundation: includeFoundation
      ? foundationLibrary[analysis.skinTone][undertone].map((shade) => ({
          product_name: shade.split(" - ")[0],
          shade_suggestion: shade.includes(" - ") ? shade.split(" - ")[1] : shade,
          skin_tone: analysis.skinTone,
          undertone,
          coverage_type: coverageForTexture(analysis.textureScore),
          formula: foundationFormula(skinType),
        }))
      : [],
    recommended_lipsticks: includeLipstick ? lipstickLibrary[undertone] : [],
    makeup_tips: [
      `Visible skin reads approximately ${analysis.skinTone} with a ${undertone} undertone.`,
      `Visible lip color looks ${analysis.lipColor}; choose ${undertone} shades for the most natural harmony.`,
      `For ${skinType} skin, prep with a ${skinType === "dry" ? "hydrating" : skinType === "oily" ? "shine-control" : "balanced"} primer before base makeup.`,
      "If the image is dim, filtered, or side-lit, upload a clearer front-facing daylight photo for a better match.",
    ],
    confidence_score: analysis.confidence,
  };
  return recommendations;
}

const FACE_MODEL_URL = "https://cdn.jsdelivr.net/npm/@vladmandic/face-api@1.7.15/model";
let faceModelsLoadPromise = null;

function ensureFaceModelsLoaded() {
  if (typeof faceapi === "undefined") {
    return Promise.reject(
      new Error("The face-detection tool couldn't load. Please check your internet connection and try again.")
    );
  }
  if (!faceModelsLoadPromise) {
    faceModelsLoadPromise = faceapi.nets.tinyFaceDetector.loadFromUri(FACE_MODEL_URL).catch((error) => {
      faceModelsLoadPromise = null;
      throw new Error("The face-detection tool couldn't load. Please check your internet connection and try again.");
    });
  }
  return faceModelsLoadPromise;
}

function loadImageFromFile(file) {
  return new Promise((resolve, reject) => {
    const image = new Image();
    image.onload = () => resolve(image);
    image.onerror = () => reject(new Error("Could not read this image. Please try another clear photo."));
    image.src = URL.createObjectURL(file);
  });
}

async function analyzeFaceImage(file, intent, skinType) {
  const image = await loadImageFromFile(file);

  if (image.naturalWidth < 220 || image.naturalHeight < 220) {
    URL.revokeObjectURL(image.src);
    return { error: "Image quality is low. Please upload a clearer, front-facing photo in natural light." };
  }

  await ensureFaceModelsLoaded();

  const detection = await faceapi.detectSingleFace(
    image,
    new faceapi.TinyFaceDetectorOptions({ inputSize: 320, scoreThreshold: 0.5 })
  );

  if (!detection || detection.score < 0.5) {
    URL.revokeObjectURL(image.src);
    return {
      error:
        "We couldn't detect a face in this photo. Please upload a clear, front-facing photo of a person's face — not a document, object, or blank image.",
    };
  }

  const box = detection.box;
  const padX = box.width * 0.08;
  const padY = box.height * 0.08;
  const sx = Math.max(0, box.x - padX);
  const sy = Math.max(0, box.y - padY);
  const sw = Math.min(image.naturalWidth - sx, box.width + padX * 2);
  const sh = Math.min(image.naturalHeight - sy, box.height + padY * 2);

  const canvas = document.createElement("canvas");
  canvas.width = 300;
  canvas.height = 300;
  const ctx = canvas.getContext("2d", { willReadFrequently: true });
  ctx.drawImage(image, sx, sy, sw, sh, 0, 0, canvas.width, canvas.height);

  // Sample the forehead/cheek area for skin tone (avoids hairline, eyes, mouth)
  const skinData = ctx.getImageData(90, 42, 120, 54);
  // Sample the mouth area for lip color
  const lipData = ctx.getImageData(105, 222, 90, 36);

  const skinColor = averagePixels(skinData, 6);
  const lipColor = averagePixels(lipData, 4);
  const texture = textureScore(skinData);
  const brightness = skinColor.r * 0.299 + skinColor.g * 0.587 + skinColor.b * 0.114;
  const goodResolution = image.naturalWidth >= 640 && image.naturalHeight >= 640;
  const confidenceScore = Math.min(0.97, detection.score * (goodResolution ? 1 : 0.9) * (brightness > 58 ? 1 : 0.9));
  const confidence = `${Math.round(confidenceScore * 100)}%`;

  const recommendation = buildMakeupRecommendation(
    {
      skinTone: detectSkinTone(skinColor),
      undertone: detectUndertone(skinColor),
      lipColor: detectLipColor(lipColor),
      textureScore: texture,
      confidence,
    },
    intent,
    skinType
  );
  URL.revokeObjectURL(image.src);
  return recommendation;
}

function renderFilters() {
  document.querySelectorAll("[data-filter-group]").forEach((group) => {
    const section = group.dataset.filterGroup;
    const categories = ["All", ...new Set(products.filter((item) => item.section === section).map((item) => item.category))];
    group.innerHTML = categories
      .map((category) => `<button class="filter-button ${category === "All" ? "active" : ""}" type="button" data-filter="${category}">${category}</button>`)
      .join("");
    group.addEventListener("click", (event) => {
      const button = event.target.closest("[data-filter]");
      if (!button) return;
      group.querySelectorAll(".filter-button").forEach((item) => item.classList.remove("active"));
      button.classList.add("active");
      renderProducts(section, button.dataset.filter);
    });
  });
}

function renderProducts(section, filter = "All") {
  const grid = document.querySelector(`[data-product-grid="${section}"]`);
  if (!grid) return;
  const list = products.filter((item) => item.section === section && (filter === "All" || item.category === filter));
  grid.innerHTML = list.map(productCard).join("");
}

function productCard(product) {
  const hasSale = product.salePrice && product.salePrice < product.price;
  const priceHtml = hasSale
    ? `<span class="price price-sale"><s>${money(product.price)}</s><b>${money(product.salePrice)}</b></span>`
    : `<span class="price">${money(product.price)}</span>`;
  return `
    <article class="product-card reveal" data-view-product="${product.id}" tabindex="0" role="button" aria-label="View ${product.name}">
      <div class="product-media">
        ${product.badge ? `<span class="badge">${product.badge}</span>` : ""}
        <img src="${product.image}" alt="${product.name}" loading="lazy" />
      </div>
      <div class="product-body">
        <span class="product-category">${product.category}</span>
        <div class="product-meta">
          <h3>${product.name}</h3>
          ${priceHtml}
        </div>
        <span class="rating">★ ${product.rating.toFixed(1)}</span>
        <div class="product-actions">
          <button class="button primary" type="button" data-add="${product.id}">Add to Cart</button>
          <button class="icon-button quick-button" type="button" data-quick="${product.id}" aria-label="View ${product.name}">View</button>
        </div>
      </div>
    </article>
  `;
}

function renderShowcase() {
  const showcase = document.querySelector("[data-showcase]");
  const featured = products.filter((item, index) => index % 4 === 0).slice(0, 8);
  const doubled = [...featured, ...featured];
  showcase.innerHTML = doubled
    .map(
      (item) => `
        <div class="ticker-item">
          <img src="${item.image}" alt="${item.name}" loading="lazy" />
          <div>
            <strong>${item.name}</strong>
            <span>${money(item.salePrice || item.price)} · ${item.category}</span>
          </div>
        </div>
      `
    )
    .join("");
}

function addToCart(id) {
  const product = products.find((item) => item.id === id);
  if (!product) return;
  const existing = cart.find((item) => item.id === id);
  if (existing) {
    existing.quantity += 1;
  } else {
    cart.push({ ...product, price: product.salePrice || product.price, quantity: 1 });
  }
  saveCart();
  renderCart();
  pulseCart();
  showToast("Added to Cart", `${product.name} has been added to your cart.`);
}

function updateQuantity(id, delta) {
  const item = cart.find((entry) => entry.id === id);
  if (!item) return;
  item.quantity += delta;
  if (item.quantity <= 0) {
    cart = cart.filter((entry) => entry.id !== id);
  }
  saveCart();
  renderCart();
}

function removeFromCart(id) {
  cart = cart.filter((entry) => entry.id !== id);
  saveCart();
  renderCart();
}

function completeOrder() {
  if (!cart.length) {
    showToast("Cart Empty", "Please add a product before completing your order.");
    return;
  }
  checkoutMode = "cart";
  document.querySelector(".cart-drawer").classList.remove("open");
  document.querySelector(".cart-drawer").setAttribute("aria-hidden", "true");
  const firstProduct = cart[0];
  openQuickView(firstProduct.id, "cart");
  showOrderForm("Enter your address to complete the full cart order.");
}

function showToast(title, message) {
  const toast = document.querySelector(".order-toast");
  toast.querySelector("strong").textContent = title;
  toast.querySelector("span").textContent = message;
  toast.classList.add("show");
  window.clearTimeout(showToast.toastTimer);
  showToast.toastTimer = window.setTimeout(() => toast.classList.remove("show"), 3200);
}

function saveCart() {
  localStorage.setItem("divaCart", JSON.stringify(cart));
}

function renderCart() {
  const count = cart.reduce((total, item) => total + item.quantity, 0);
  const subtotal = cart.reduce((sum, item) => sum + item.price * item.quantity, 0);
  const discountAmount = appliedCoupon ? Math.round(subtotal * (appliedCoupon.discount / 100)) : 0;
  const total = Math.max(subtotal - discountAmount, 0);
  document.querySelectorAll("[data-cart-count]").forEach((badge) => {
    badge.textContent = count;
  });
  const totalEl = document.querySelector("[data-cart-total]");
  totalEl.innerHTML = appliedCoupon
    ? `${money(total)}<span class="discount-line">${money(subtotal)} − ${appliedCoupon.discount}% (${appliedCoupon.code})</span>`
    : money(total);
  const list = document.querySelector("[data-cart-items]");
  const empty = document.querySelector("[data-cart-empty]");
  empty.classList.toggle("hidden", cart.length > 0);
  list.innerHTML = cart
    .map(
      (item) => `
        <article class="cart-item">
          <img src="${item.image}" alt="${item.name}" />
          <div>
            <h3>${item.name}</h3>
            <span>${money(item.price)}</span>
            <div class="qty-controls" aria-label="Quantity controls for ${item.name}">
              <button type="button" data-qty="${item.id}" data-delta="-1">−</button>
              <strong>${item.quantity}</strong>
              <button type="button" data-qty="${item.id}" data-delta="1">+</button>
            </div>
          </div>
          <button class="remove-item" type="button" data-remove="${item.id}" aria-label="Remove ${item.name}">×</button>
        </article>
      `
    )
    .join("");
}

function updateCouponUI() {
  const input = document.querySelector("[data-coupon-input]");
  const message = document.querySelector("[data-coupon-message]");
  if (!input || !message) return;
  if (appliedCoupon) {
    input.value = appliedCoupon.code;
    message.textContent = `Coupon "${appliedCoupon.code}" applied: ${appliedCoupon.discount}% off.`;
    message.className = "coupon-message success";
  } else {
    message.textContent = "";
    message.className = "coupon-message";
  }
}

function applyCoupon() {
  const input = document.querySelector("[data-coupon-input]");
  const message = document.querySelector("[data-coupon-message]");
  const code = input.value.trim();
  if (!code) {
    message.textContent = "Enter a coupon code.";
    message.className = "coupon-message error";
    return;
  }
  message.textContent = "Checking coupon…";
  message.className = "coupon-message";
  fetch("/api/validate-coupon/", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ code }),
  })
    .then((res) => res.json())
    .then((data) => {
      if (data.success) {
        appliedCoupon = { code: data.code, discount: data.discount_percentage };
        localStorage.setItem("divaCoupon", JSON.stringify(appliedCoupon));
        message.textContent = data.message;
        message.className = "coupon-message success";
      } else {
        appliedCoupon = null;
        localStorage.removeItem("divaCoupon");
        message.textContent = data.message || "Invalid coupon code.";
        message.className = "coupon-message error";
      }
      renderCart();
    })
    .catch(() => {
      message.textContent = "Could not verify coupon right now. Please try again.";
      message.className = "coupon-message error";
    });
}

function pulseCart() {
  document.querySelectorAll("[data-cart-count]").forEach((badge) => {
    badge.animate(
      [
        { transform: "scale(1)" },
        { transform: "scale(1.28)" },
        { transform: "scale(1)" },
      ],
      { duration: 360, easing: "ease-out" }
    );
  });
}

function setPage(page) {
  const target = document.querySelector(`[data-page-panel="${page}"]`) ? page : "home";
  document.querySelectorAll("[data-page-panel]").forEach((panel) => {
    panel.classList.toggle("active", panel.dataset.pagePanel === target);
  });
  document.querySelectorAll(".nav-link").forEach((link) => {
    link.classList.toggle("active", link.dataset.page === target);
  });
  document.querySelector(".nav-menu").classList.remove("open");
  window.scrollTo({ top: 0, behavior: "smooth" });
  revealVisible();
  if (target === "orders") {
    loadMyOrders();
  }
}

function loadMyOrders() {
  const loggedOut = document.querySelector("[data-orders-logged-out]");
  const loading = document.querySelector("[data-orders-loading]");
  const empty = document.querySelector("[data-orders-empty]");
  const list = document.querySelector("[data-my-orders-list]");
  if (!list) return;

  if (!currentUser) {
    loggedOut.hidden = false;
    loading.hidden = true;
    empty.hidden = true;
    list.innerHTML = "";
    return;
  }

  loggedOut.hidden = true;
  empty.hidden = true;
  loading.hidden = false;
  list.innerHTML = "";

  fetch("/api/my-orders/")
    .then((res) => res.json())
    .then((data) => {
      loading.hidden = true;
      if (!data.success || !data.orders || !data.orders.length) {
        empty.hidden = false;
        return;
      }
      const statusSteps = ["Pending", "Processing", "Shipped", "Delivered"];
      list.innerHTML = data.orders
        .map((order) => {
          const stepIndex = statusSteps.indexOf(order.status);
          const progress = statusSteps
            .map((_, i) => `<span class="${i <= stepIndex ? "filled" : ""}"></span>`)
            .join("");
          const itemsHtml = order.items
            .map(
              (item) =>
                `<div class="order-card-item-row"><span>${item.quantity} × ${item.name}</span><span>${money(item.price * item.quantity)}</span></div>`
            )
            .join("");
          const date = new Date(order.created_at).toLocaleDateString("en-GB", {
            day: "numeric",
            month: "short",
            year: "numeric",
          });
          return `
            <article class="order-card">
              <div class="order-card-head">
                <strong>${order.display_id}</strong>
                <time>${date}</time>
                <span class="order-status-badge ${order.status.toLowerCase()}">${order.status}</span>
              </div>
              <div class="order-card-items">${itemsHtml}</div>
              <div class="order-card-foot">
                <span>Total</span>
                <strong>${money(order.total_price)}</strong>
              </div>
              <div class="order-progress">${progress}</div>
            </article>
          `;
        })
        .join("");
    })
    .catch(() => {
      loading.hidden = true;
      empty.hidden = false;
      empty.textContent = "Could not load your orders right now. Please try again later.";
    });
}

function openQuickView(id, mode = "single") {
  const product = products.find((item) => item.id === id);
  if (!product) return;
  activeProductId = id;
  checkoutMode = mode;
  document.querySelector("[data-quick-image]").src = product.image;
  document.querySelector("[data-quick-image]").alt = product.name;
  document.querySelector("[data-quick-category]").textContent = product.category;
  document.querySelector("[data-quick-title]").textContent = product.name;
  document.querySelector("[data-quick-text]").textContent = product.description;
  const quickPrice = document.querySelector("[data-quick-price]");
  if (product.salePrice && product.salePrice < product.price) {
    quickPrice.innerHTML = `<s>${money(product.price)}</s> ${money(product.salePrice)}`;
  } else {
    quickPrice.textContent = money(product.price);
  }
  const orderForm = document.querySelector("[data-order-form]");
  orderForm.hidden = true;
  orderForm.reset();
  clearOrderFormErrors(orderForm);
  document.querySelector(".quick-view").classList.add("open");
  document.querySelector(".quick-view").setAttribute("aria-hidden", "false");
}

function showOrderForm(helperText) {
  const orderForm = document.querySelector("[data-order-form]");
  orderForm.hidden = false;
  const eyebrow = orderForm.querySelector(".eyebrow");
  if (eyebrow) eyebrow.textContent = helperText || "Delivery details";
  orderForm.querySelector("input, textarea").focus({ preventScroll: true });
}

const ORDER_FIELD_LABELS = {
  name: "Full name",
  phone: "Phone number",
  address: "Address",
};

const ORDER_VALIDATORS = {
  name: {
    validate: (value) => /^[A-Za-z][A-Za-z .'-]{1,59}$/.test(value.trim()),
    message: "Please enter a valid name using letters only (no numbers or symbols).",
  },
  phone: {
    validate: (value) => /^(\+92|0)?3\d{9}$/.test(value.trim().replace(/[\s-]/g, "")),
    message: "Please enter a valid Pakistani mobile number, e.g. 03xx xxxxxxx.",
  },
  address: {
    validate: (value) => value.trim().length >= 10 && /[A-Za-z]/.test(value.trim()),
    message: "Please enter a complete address, at least 10 characters, including street and city.",
  },
};

function setFieldError(field, errorEl, message) {
  field.classList.add("invalid");
  if (errorEl) {
    errorEl.textContent = message;
    errorEl.classList.add("show");
  }
}

function clearFieldError(field, errorEl) {
  field.classList.remove("invalid");
  if (errorEl) {
    errorEl.textContent = "";
    errorEl.classList.remove("show");
  }
}

function validateOrderField(form, fieldName) {
  const field = form.elements[fieldName];
  if (!field) return true;
  const errorEl = form.querySelector(`[data-error-for="${fieldName}"]`);
  const value = field.value || "";

  if (!value.trim()) {
    setFieldError(field, errorEl, `${ORDER_FIELD_LABELS[fieldName]} is required.`);
    return false;
  }

  const validator = ORDER_VALIDATORS[fieldName];
  if (validator && !validator.validate(value)) {
    setFieldError(field, errorEl, validator.message);
    return false;
  }

  clearFieldError(field, errorEl);
  return true;
}

function clearOrderFormErrors(form) {
  ["name", "phone", "address"].forEach((fieldName) => {
    const field = form.elements[fieldName];
    const errorEl = form.querySelector(`[data-error-for="${fieldName}"]`);
    if (field) clearFieldError(field, errorEl);
  });
}

function validateOrderForm(form) {
  let firstInvalidField = null;
  ["name", "phone", "address"].forEach((fieldName) => {
    const isValid = validateOrderField(form, fieldName);
    if (!isValid && !firstInvalidField) {
      firstInvalidField = form.elements[fieldName];
    }
  });
  if (firstInvalidField) {
    firstInvalidField.focus({ preventScroll: true });
    return false;
  }
  return true;
}

function initOrderFormValidation() {
  const form = document.querySelector("[data-order-form]");
  if (!form) return;
  ["name", "phone", "address"].forEach((fieldName) => {
    const field = form.elements[fieldName];
    if (!field) return;
    field.addEventListener("blur", () => validateOrderField(form, fieldName));
    field.addEventListener("input", () => {
      if (field.classList.contains("invalid")) validateOrderField(form, fieldName);
    });
  });
}

function submitOrder(event) {
  event.preventDefault();
  const form = event.currentTarget;
  if (!validateOrderForm(form)) return;
  const name = form.elements.name.value.trim();
  const phone = form.elements.phone.value.trim();
  const address = form.elements.address.value.trim();
  const product = products.find((item) => item.id === activeProductId);
  const orderItems = checkoutMode === "cart" ? [...cart] : product ? [{ ...product, price: product.salePrice || product.price, quantity: 1 }] : [];
  const subtotal = orderItems.reduce((sum, item) => sum + Number(item.price) * Number(item.quantity || 1), 0);
  const discountAmount = checkoutMode === "cart" && appliedCoupon ? Math.round(subtotal * (appliedCoupon.discount / 100)) : 0;
  const total = Math.max(subtotal - discountAmount, 0);
  saveOrder({
    id: `#DE-${Date.now().toString().slice(-6)}`,
    customer: name || "Website Customer",
    phone,
    address,
    payment: "COD",
    status: "Pending",
    total,
    couponCode: discountAmount ? appliedCoupon.code : "",
    discount: discountAmount,
    items: orderItems.map((item) => ({ name: item.name, quantity: item.quantity || 1, price: item.price })),
    createdAt: new Date().toISOString(),
  });
  if (checkoutMode === "cart") {
    cart = [];
    saveCart();
    appliedCoupon = null;
    localStorage.removeItem("divaCoupon");
    updateCouponUI();
    renderCart();
  }
  document.querySelector(".quick-view").classList.remove("open");
  document.querySelector(".quick-view").setAttribute("aria-hidden", "true");
  form.reset();
  clearOrderFormErrors(form);
  form.hidden = true;
  showToast("Order Confirmed", `Thank you ${name || "beauty lover"}. We will contact you for delivery confirmation.`);
}

function revealVisible() {
  document.querySelectorAll(".reveal").forEach((element) => {
    const rect = element.getBoundingClientRect();
    if (rect.top < window.innerHeight - 40) {
      element.classList.add("visible");
    }
  });
}

function initTheme() {
  const stored = localStorage.getItem("divaTheme");
  const preferredDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
  document.documentElement.dataset.theme = stored || (preferredDark ? "dark" : "light");
}

function toggleTheme() {
  const next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
  document.documentElement.dataset.theme = next;
  localStorage.setItem("divaTheme", next);
}

function updateLoginUI() {
  const label = document.querySelector("[data-login-label]");
  const message = document.querySelector("[data-login-message]");
  const form = document.querySelector("[data-login-form]");
  const logout = document.querySelector("[data-logout]");
  if (!label || !form) return;

  if (currentUser) {
    label.textContent = `Hi, ${currentUser.name}`;
    message.textContent = `Logged in as ${currentUser.email}`;
    logout.hidden = false;
    form.elements.name.value = currentUser.name;
    form.elements.email.value = currentUser.email;
    form.elements.password.value = "";
  } else {
    label.textContent = "Login";
    message.textContent = "Login to activate your Diva Essence account.";
    logout.hidden = true;
    form.reset();
  }
  if (document.querySelector("[data-my-orders-list]")) {
    loadMyOrders();
  }
}

function handleLogin(event) {
  event.preventDefault();
  const form = event.currentTarget;
  currentUser = {
    name: form.elements.name.value.trim(),
    email: form.elements.email.value.trim(),
  };
  localStorage.setItem("divaUser", JSON.stringify(currentUser));
  updateLoginUI();
  const toast = document.querySelector(".order-toast");
  toast.querySelector("strong").textContent = "Login Done";
  toast.querySelector("span").textContent = `Welcome back, ${currentUser.name}.`;
  toast.classList.add("show");
  window.clearTimeout(handleLogin.toastTimer);
  handleLogin.toastTimer = window.setTimeout(() => toast.classList.remove("show"), 3000);
}

function logoutUser() {
  currentUser = null;
  localStorage.removeItem("divaUser");
  updateLoginUI();
}

function renderMatchResult(state, payload) {
  const container = document.querySelector("[data-match-result]");
  if (!container) return;

  if (state === "placeholder") {
    container.innerHTML = `<p class="match-placeholder">Upload a face photo and press Analyze Image to see your personalized shade matches here.</p>`;
    return;
  }
  if (state === "loading") {
    container.innerHTML = `<p class="match-placeholder">Detecting your face and analyzing your photo… this may take a few seconds the first time.</p>`;
    return;
  }
  if (state === "error") {
    container.innerHTML = `<p class="match-error">${payload}</p>`;
    return;
  }

  const { recommended_foundation = [], recommended_lipsticks = [], makeup_tips = [], confidence_score = "" } = payload;

  const foundationHtml = recommended_foundation.length
    ? `
      <div class="match-group">
        <h4>Foundation matches</h4>
        <div class="match-cards">
          ${recommended_foundation
            .map(
              (item) => `
              <div class="match-card">
                <strong>${item.product_name}</strong>
                <span class="match-shade">${item.shade_suggestion}</span>
                <p>${item.coverage_type}, ${item.formula}</p>
              </div>
            `
            )
            .join("")}
        </div>
      </div>
    `
    : "";

  const lipstickHtml = recommended_lipsticks.length
    ? `
      <div class="match-group">
        <h4>Lipstick matches</h4>
        <div class="match-cards">
          ${recommended_lipsticks
            .map(
              (item) => `
              <div class="match-card">
                <strong>${item.product_name}</strong>
                <span class="match-shade">${item.shade}</span>
                <p>${item.why}</p>
              </div>
            `
            )
            .join("")}
        </div>
      </div>
    `
    : "";

  const tipsHtml = makeup_tips.length
    ? `
      <div class="match-group">
        <h4>Notes</h4>
        <ul class="match-tips">
          ${makeup_tips.map((tip) => `<li>${tip}</li>`).join("")}
        </ul>
      </div>
    `
    : "";

  container.innerHTML = `
    ${confidence_score ? `<div class="match-confidence">Match confidence: <strong>${confidence_score}</strong></div>` : ""}
    ${foundationHtml}
    ${lipstickHtml}
    ${tipsHtml}
  `;
}

function initBeautyMatch() {
  const form = document.querySelector("[data-match-form]");
  if (!form) return;
  const upload = form.querySelector("[data-face-upload]");
  const preview = form.querySelector("[data-face-preview]");
  const uploadLabel = form.querySelector("[data-upload-label]");

  upload.addEventListener("change", () => {
    const file = upload.files && upload.files[0];
    if (!file) return;
    if (!file.type.startsWith("image/")) {
      renderMatchResult("error", "Please upload an image file only.");
      upload.value = "";
      return;
    }
    const reader = new FileReader();
    reader.addEventListener("load", () => {
      preview.src = reader.result;
      preview.hidden = false;
      form.querySelector(".upload-card").classList.add("has-image");
      uploadLabel.textContent = "Photo selected";
      renderMatchResult("placeholder");
    });
    reader.readAsDataURL(file);
  });

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const file = upload.files && upload.files[0];
    if (!file) {
      renderMatchResult("error", "Please upload a clear front-facing face photo first.");
      return;
    }

    renderMatchResult("loading");
    const data = new FormData(form);
    try {
      const recommendation = await analyzeFaceImage(file, data.get("recommendation"), data.get("skinType"));
      if (recommendation.error) {
        renderMatchResult("error", recommendation.error);
        return;
      }
      renderMatchResult("result", recommendation);
    } catch (error) {
      renderMatchResult("error", error.message);
    }
  });
}

function getBotReply(text) {
  const q = text.toLowerCase();

  if (/\b(hi|hello|hey|salam|assalam)\b/.test(q)) {
    return "Hello! I'm the Diva Concierge 💜 Ask me about haircare, skincare, makeup, perfumes, shipping, coupons, or your order status.";
  }
  if (/order|track|status|delivery time|where.*(my|the) (order|package)/.test(q)) {
    return "You can track your order and see live status updates anytime under the \"My Orders\" tab in the menu (you'll need to be logged in with the account you ordered from).";
  }
  if (/coupon|discount code|promo/.test(q)) {
    return "Got a coupon code? Add it in the cart drawer under \"Coupon code\" and hit Apply — the discount reflects instantly on your total.";
  }
  if (/ship|deliver|how long|when.*arrive|dispatch/.test(q)) {
    return "We deliver across Pakistan via Cash on Delivery. Most orders arrive within 3–5 working days depending on your city.";
  }
  if (/return|exchange|refund|damaged|wrong (item|product|shade)/.test(q)) {
    return "We offer easy exchanges within a few days of delivery if a product arrives damaged or isn't the right shade — just reach out with your order number and we'll sort it out.";
  }
  if (/hair|shampoo|conditioner/.test(q)) {
    return "For haircare, our Tresemme and Sunsilk shampoos pair beautifully with the Coconut Hair Oil for a salon-soft finish. Want a recommendation based on your hair type?";
  }
  if (/skin|serum|sunblock|sunscreen|moistur|face mask/.test(q)) {
    return "For skincare, start with a sunblock (CeraVe or Rivaj) in the morning, and a Face Serum Set at night — a simple, effective ritual.";
  }
  if (/lipstick|makeup|foundation|bb cream|mascara|liner|concealer|primer/.test(q)) {
    return "For makeup, our Miss Rose and Huda lipstick shades are best-sellers — pair with a BB Cream and a MAC eyeliner for a complete luxury look.";
  }
  if (/perfume|scent|fragrance/.test(q)) {
    return "For fragrance, Dior and Zara Perfume are our top picks — sophisticated and long-lasting for everyday wear.";
  }
  if (/price|cost|budget|cheap|expensive|afford/.test(q)) {
    return "We have options across every budget — tell me a category (haircare, skincare, makeup, or perfumes) and I'll point you to the best value picks.";
  }
  if (/human|agent|talk to (someone|a person)|real person|customer (service|support)/.test(q)) {
    return "Of course — you can reach our team directly at hello@divaessence.example and we'll get back to you personally.";
  }
  if (/thank/.test(q)) {
    return "You're always welcome! Happy to help you find your next favorite ritual. 💜";
  }
  if (/payment|cod|cash on delivery|card/.test(q)) {
    return "We currently accept Cash on Delivery (COD) on all orders across Pakistan — pay when your package arrives at your door.";
  }

  const fallback = [
    "I can help with product picks, order status, shipping, returns, or coupons — what would you like to know?",
    "Tell me a bit more — are you looking for haircare, skincare, makeup, or a fragrance recommendation?",
    "I'm not sure I caught that — try asking about a product category, your order status, or our return policy.",
  ];
  return fallback[Math.floor(Math.random() * fallback.length)];
}

function initChat() {
  const widget = document.querySelector(".chat-widget");
  const form = document.querySelector(".chat-form");
  const input = form.querySelector("input");
  const messages = document.querySelector(".chat-messages");
  document.querySelector(".chat-button").addEventListener("click", () => widget.classList.toggle("open"));
  document.querySelector(".chat-close").addEventListener("click", () => widget.classList.remove("open"));
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const text = input.value.trim();
    if (!text) return;
    messages.insertAdjacentHTML("beforeend", `<p class="user">${text}</p>`);
    input.value = "";
    messages.scrollTop = messages.scrollHeight;
    setTimeout(() => {
      messages.insertAdjacentHTML("beforeend", `<p class="bot">${getBotReply(text)}</p>`);
      messages.scrollTop = messages.scrollHeight;
    }, 450);
  });
}

function bindEvents() {
  document.addEventListener("click", (event) => {
    const link = event.target.closest("[data-page]");
    if (link) {
      event.preventDefault();
      const page = link.dataset.page;
      history.pushState(null, "", `#${page}`);
      setPage(page);
    }

    const addButton = event.target.closest("[data-add]");
    if (addButton) {
      event.stopPropagation();
      addToCart(addButton.dataset.add);
    }

    const quickButton = event.target.closest("[data-quick]");
    if (quickButton) {
      event.stopPropagation();
      openQuickView(quickButton.dataset.quick);
    }

    const productCard = event.target.closest("[data-view-product]");
    if (productCard && !event.target.closest("button")) {
      openQuickView(productCard.dataset.viewProduct);
    }

    const detailAdd = event.target.closest("[data-detail-add]");
    if (detailAdd && activeProductId) {
      addToCart(activeProductId);
    }

    const detailBuy = event.target.closest("[data-detail-buy]");
    if (detailBuy && activeProductId) {
      checkoutMode = "single";
      showOrderForm("Enter your address to buy this product now.");
    }

    const cartOpen = event.target.closest("[data-cart-open]");
    if (cartOpen) {
      document.querySelector(".cart-drawer").classList.add("open");
      document.querySelector(".cart-drawer").setAttribute("aria-hidden", "false");
    }

    const closeCart = event.target.closest("[data-cart-close]");
    if (closeCart || event.target.classList.contains("cart-drawer")) {
      document.querySelector(".cart-drawer").classList.remove("open");
      document.querySelector(".cart-drawer").setAttribute("aria-hidden", "true");
    }

    const closeQuick = event.target.closest(".quick-close");
    if (closeQuick || event.target.classList.contains("quick-view")) {
      document.querySelector(".quick-view").classList.remove("open");
      document.querySelector(".quick-view").setAttribute("aria-hidden", "true");
    }

    const qtyButton = event.target.closest("[data-qty]");
    if (qtyButton) updateQuantity(qtyButton.dataset.qty, Number(qtyButton.dataset.delta));

    const removeButton = event.target.closest("[data-remove]");
    if (removeButton) removeFromCart(removeButton.dataset.remove);
  });

  document.querySelector(".menu-toggle").addEventListener("click", () => {
    document.querySelector(".nav-menu").classList.toggle("open");
  });
  document.querySelector(".theme-toggle").addEventListener("click", toggleTheme);
  document.querySelector(".checkout-button").addEventListener("click", completeOrder);
  document.querySelector("[data-order-form]").addEventListener("submit", submitOrder);
  const couponButton = document.querySelector("[data-coupon-apply]");
  if (couponButton) couponButton.addEventListener("click", applyCoupon);
  const couponInput = document.querySelector("[data-coupon-input]");
  if (couponInput) {
    couponInput.addEventListener("keydown", (event) => {
      if (event.key === "Enter") {
        event.preventDefault();
        applyCoupon();
      }
    });
  }
  document.querySelector("[data-login-form]").addEventListener("submit", handleLogin);
  document.querySelector("[data-logout]").addEventListener("click", logoutUser);
  document.querySelector("[data-login-jump]").addEventListener("click", () => {
    document.querySelector(".site-footer").scrollIntoView({ behavior: "smooth", block: "center" });
    document.querySelector("[data-login-form] input").focus({ preventScroll: true });
  });
  window.addEventListener("popstate", () => setPage(location.hash.slice(1) || "home"));
  window.addEventListener("scroll", revealVisible, { passive: true });
  document.addEventListener("keydown", (event) => {
    if (event.key !== "Enter") return;
    const productCard = event.target.closest("[data-view-product]");
    if (productCard) openQuickView(productCard.dataset.viewProduct);
  });
}

function initParallax() {
  window.addEventListener(
    "scroll",
    () => {
      const stage = document.querySelector(".hero-stage");
      if (!stage) return;
      const offset = Math.min(window.scrollY * 0.08, 60);
      stage.style.transform = `translateY(${offset}px)`;
    },
    { passive: true }
  );
}

function init() {
  initTheme();
  applyAdminCatalog();
  renderFilters();
  ["haircare", "skincare", "makeup", "perfumes"].forEach((section) => renderProducts(section));
  renderShowcase();
  renderCart();
  updateCouponUI();
  bindEvents();
  updateLoginUI();
  initOrderFormValidation();
  initBeautyMatch();
  initChat();
  initParallax();
  setPage(location.hash.slice(1) || "home");
  window.addEventListener("focus", refreshIfAdminCatalogChanged);
  window.addEventListener("storage", (event) => {
    if (event.key === ADMIN_CATALOG_KEY) refreshIfAdminCatalogChanged();
  });
}

function refreshIfAdminCatalogChanged() {
  const nextSignature = localStorage.getItem(ADMIN_CATALOG_KEY) || "[]";
  if (nextSignature !== catalogSignature) {
    location.reload();
  }
}

init();
