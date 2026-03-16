/* ── Device ID ── */
let deviceId = localStorage.getItem("swipestyle_device_id");
if (!deviceId) {
  deviceId = "dev_" + Math.random().toString(36).slice(2) + Date.now().toString(36);
  localStorage.setItem("swipestyle_device_id", deviceId);
}

/* ── State ── */
let feedQueue = [];
let isFetching = false;
let isAnimating = false;

const stack = document.getElementById("card-stack");
const emptyState = document.getElementById("empty-state");

/* ── API helpers ── */
async function apiFeed(limit = 10) {
  const res = await fetch(`/api/feed?device_id=${deviceId}&limit=${limit}`);
  return res.json();
}

async function apiSwipe(productId, direction) {
  await fetch("/api/swipe", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ device_id: deviceId, product_id: productId, direction }),
  });
}

async function apiStats() {
  const res = await fetch(`/api/stats?device_id=${deviceId}`);
  return res.json();
}

/* ── Badge update ── */
async function updateBadges() {
  try {
    const stats = await apiStats();
    const cartBadge = document.getElementById("badge-cart");
    const wishBadge = document.getElementById("badge-wish");
    if (cartBadge) {
      cartBadge.textContent = stats.cart_count || "";
      cartBadge.classList.toggle("visible", stats.cart_count > 0);
    }
    if (wishBadge) {
      wishBadge.textContent = stats.wishlist_count || "";
      wishBadge.classList.toggle("visible", stats.wishlist_count > 0);
    }
  } catch (_) {}
}

/* ── Build card DOM ── */
function buildCard(product) {
  const card = document.createElement("div");
  card.className = "card";
  card.dataset.productId = product.id;

  const img = document.createElement("img");
  img.src = product.image_url || product.thumbnail || "";
  img.alt = product.title;
  img.loading = "lazy";

  const overlayRight = document.createElement("div");
  overlayRight.className = "overlay overlay-right";
  overlayRight.textContent = "❤️";

  const overlayLeft = document.createElement("div");
  overlayLeft.className = "overlay overlay-left";
  overlayLeft.textContent = "✕";

  const overlayUp = document.createElement("div");
  overlayUp.className = "overlay overlay-up";
  overlayUp.textContent = "🛒";

  const info = document.createElement("div");
  info.className = "card-info";
  info.innerHTML = `
    <div class="card-title">${escapeHtml(product.title)}</div>
    <div class="card-price">$${formatPrice(product.price)}</div>
  `;

  card.appendChild(img);
  card.appendChild(overlayRight);
  card.appendChild(overlayLeft);
  card.appendChild(overlayUp);
  card.appendChild(info);

  attachSwipeHandlers(card);
  return card;
}

function escapeHtml(str) {
  return String(str || "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function formatPrice(price) {
  return Number(price).toLocaleString("es-AR", { minimumFractionDigits: 0 });
}

/* ── Render stack ── */
function renderStack() {
  // Remove all existing cards
  while (stack.firstChild) stack.removeChild(stack.firstChild);

  if (feedQueue.length === 0) {
    emptyState && (emptyState.style.display = "flex");
    return;
  }
  emptyState && (emptyState.style.display = "none");

  // Show up to 3 cards (top-most last so it's on top in DOM)
  const visible = feedQueue.slice(0, 3).reverse();
  visible.forEach(p => stack.appendChild(buildCard(p)));
}

/* ── Fetch more ── */
async function maybeFetch() {
  if (isFetching || feedQueue.length >= 5) return;
  isFetching = true;
  try {
    const more = await apiFeed(10);
    if (more.length > 0) {
      const existingIds = new Set(feedQueue.map(p => p.id));
      const fresh = more.filter(p => !existingIds.has(p.id));
      feedQueue.push(...fresh);
      renderStack();
    }
  } catch (e) {
    console.error("Feed fetch failed", e);
  } finally {
    isFetching = false;
  }
}

/* ── Swipe logic ── */
const SWIPE_THRESHOLD_H = 80;
const SWIPE_THRESHOLD_V = -80;

function attachSwipeHandlers(card) {
  let startX = 0, startY = 0;
  let currentX = 0, currentY = 0;
  let dragging = false;

  function onStart(x, y) {
    if (isAnimating) return;
    startX = x; startY = y;
    currentX = 0; currentY = 0;
    dragging = true;
    card.style.transition = "none";
  }

  function onMove(x, y) {
    if (!dragging) return;
    currentX = x - startX;
    currentY = y - startY;

    card.style.transform = `translate(${currentX}px, ${currentY}px) rotate(${currentX * 0.04}deg)`;

    // Overlays
    const rOverlay = card.querySelector(".overlay-right");
    const lOverlay = card.querySelector(".overlay-left");
    const uOverlay = card.querySelector(".overlay-up");

    const isUp = currentY < SWIPE_THRESHOLD_V && Math.abs(currentY) > Math.abs(currentX);
    const isRight = currentX > 40 && !isUp;
    const isLeft = currentX < -40 && !isUp;

    rOverlay.style.opacity = isRight ? Math.min(1, (currentX - 40) / 80) : 0;
    lOverlay.style.opacity = isLeft ? Math.min(1, (-currentX - 40) / 80) : 0;
    uOverlay.style.opacity = isUp ? Math.min(1, (-currentY - 40) / 80) : 0;
  }

  function onEnd() {
    if (!dragging) return;
    dragging = false;

    const isUp = currentY < SWIPE_THRESHOLD_V && Math.abs(currentY) > Math.abs(currentX);

    if (isUp) {
      triggerSwipe(card, "up");
    } else if (currentX > SWIPE_THRESHOLD_H) {
      triggerSwipe(card, "right");
    } else if (currentX < -SWIPE_THRESHOLD_H) {
      triggerSwipe(card, "left");
    } else {
      // Snap back
      card.style.transition = "transform 0.35s cubic-bezier(.25,.46,.45,.94)";
      card.style.transform = "";
      card.querySelectorAll(".overlay").forEach(o => o.style.opacity = 0);
    }
  }

  // Touch
  card.addEventListener("touchstart", e => {
    const t = e.touches[0];
    onStart(t.clientX, t.clientY);
  }, { passive: true });

  card.addEventListener("touchmove", e => {
    const t = e.touches[0];
    onMove(t.clientX, t.clientY);
    e.preventDefault();
  }, { passive: false });

  card.addEventListener("touchend", onEnd);

  // Mouse
  card.addEventListener("mousedown", e => onStart(e.clientX, e.clientY));
  window.addEventListener("mousemove", e => { if (dragging) onMove(e.clientX, e.clientY); });
  window.addEventListener("mouseup", () => { if (dragging) onEnd(); });
}

function triggerSwipe(card, direction) {
  if (isAnimating) return;
  isAnimating = true;

  const productId = parseInt(card.dataset.productId, 10);

  // Animate out
  const exitX = direction === "right" ? 500 : direction === "left" ? -500 : 0;
  const exitY = direction === "up" ? -700 : 0;
  const exitRotate = direction === "right" ? 25 : direction === "left" ? -25 : 0;

  card.style.transition = "transform 0.4s ease, opacity 0.4s ease";
  card.style.transform = `translate(${exitX}px, ${exitY}px) rotate(${exitRotate}deg)`;
  card.style.opacity = "0";

  // Record swipe, update UI
  apiSwipe(productId, direction).catch(console.error);

  setTimeout(() => {
    feedQueue.shift();
    renderStack();
    updateBadges();
    isAnimating = false;

    if (feedQueue.length < 3) maybeFetch();
  }, 380);
}

/* ── Button swipes (accessible) ── */
window.swipeAction = function(direction) {
  const topCard = stack.querySelector(".card:last-child");
  if (topCard && !isAnimating) triggerSwipe(topCard, direction);
};

/* ── Init ── */
(async () => {
  await maybeFetch();
  await updateBadges();
})();
