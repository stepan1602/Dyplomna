const STORES = [
  { id:'Zara', name:'Zara' },
  { id:'H&M', name:'H&M' },
  { id:'Bershka', name:'Bershka' },
  { id:'Mango', name:'Mango' }
];

let ALL_PRODUCTS = [];
let currentCategory = 'all';
let currentSearch = '';
let currentStore = 'all';
let currentSort = 'price_asc';
let favorites = new Set();

async function loadProductsFromAPI() {
  try {
    const res = await fetch("https://fakestoreapi.com/products/category/women's clothing");
    const data = await res.json();

    ALL_PRODUCTS = data.map(item => ({
      id: item.id,
      name: item.title,
      store: STORES[Math.floor(Math.random()*STORES.length)].id,
      url: "#",
      price: Math.round(item.price * 40),
      oldPrice: Math.random() > 0.5 ? Math.round(item.price * 50) : null,
      emoji: "🧥",
      isNew: Math.random() > 0.5,
      discount: Math.random() > 0.5,
      desc: item.description
    }));

    applyFilters();
  } catch (e) {
    console.error("API error:", e);
  }
}

function renderProducts(products) {
  const grid = document.getElementById('productsGrid');
  document.getElementById('resultCount').textContent = products.length + ' товарів';

  if (!products.length) {
    grid.innerHTML = '<div class="empty-state"><h3>Нічого не знайдено</h3></div>';
    return;
  }

  grid.innerHTML = products.map(p => {
    const disc = p.oldPrice ? Math.round((1 - p.price / p.oldPrice) * 100) : 0;
    const isFav = favorites.has(p.id);

    return `
    <div class="product-card" onclick="openModal(${p.id})">
      <div>
        <div class="product-img-placeholder">${p.emoji}</div>
        ${disc ? `<div class="product-badge">-${disc}%</div>` : ''}
        <div class="fav-btn ${isFav ? 'active' : ''}" onclick="toggleFav(event, ${p.id})">
          ${isFav ? '❤️' : '🤍'}
        </div>
      </div>
      <div class="product-info">
        <div>${p.store}</div>
        <div>${p.name}</div>
        <div>${p.price} ₴</div>
      </div>
    </div>`;
  }).join('');
}

function applyFilters() {
  let filtered = ALL_PRODUCTS.filter(p => {
    return (currentCategory === 'all')
      && (!currentSearch || p.name.toLowerCase().includes(currentSearch.toLowerCase()))
      && (currentStore === 'all' || p.store === currentStore);
  });

  if (currentSort === 'price_asc') filtered.sort((a,b)=>a.price-b.price);
  if (currentSort === 'price_desc') filtered.sort((a,b)=>b.price-a.price);

  renderProducts(filtered);
}

function handleSearch() {
  currentSearch = document.getElementById('searchInput').value;
  applyFilters();
}

function handleSort() {
  currentSort = document.getElementById('sortSelect').value;
  applyFilters();
}

function handleStoreFilter() {
  currentStore = document.getElementById('storeSelect').value;
  applyFilters();
}

function openModal(id) {
  const p = ALL_PRODUCTS.find(x => x.id === id);
  const disc = p.oldPrice ? Math.round((1 - p.price / p.oldPrice) * 100) : 0;

  document.getElementById('modalBody').innerHTML = `
    <div class="modal-img-placeholder">${p.emoji}</div>
    <div>${p.store}</div>
    <div>${p.name}</div>
    <div>${p.price} ₴</div>
    ${disc ? `<div>-${disc}%</div>` : ''}
    <p>${p.desc}</p>
    <a href="${p.url}" target="_blank">Перейти</a>
  `;

  document.getElementById('modal').classList.add('open');
}

function toggleFav(e, id) {
  e.stopPropagation();
  if (favorites.has(id)) favorites.delete(id);
  else favorites.add(id);
  applyFilters();
}