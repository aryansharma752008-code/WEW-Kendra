const iconPaths = {
  home: '<path d="m3 10 9-7 9 7v10a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
  map: '<path d="m3 6 6-3 6 3 6-3v15l-6 3-6-3-6 3z"/><path d="M9 3v15m6-12v15"/>',
  bell: '<path d="M18 8a6 6 0 0 0-12 0c0 7-3 7-3 9h18c0-2-3-2-3-9"/><path d="M10 21h4"/>',
  report: '<path d="M12 9v4m0 4h.01"/><path d="m10.3 3.9-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.7-3.1l-8-14a2 2 0 0 0-3.4 0z"/>',
  chat: '<path d="M21 11.5a8.4 8.4 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.4 8.4 0 0 1-3.8-.9L3 21l1.9-5.7a8.4 8.4 0 0 1-.9-3.8A8.5 8.5 0 0 1 8.7 3.9a8.4 8.4 0 0 1 3.8-.9h.5a8.5 8.5 0 0 1 8 8z"/>',
  user: '<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
  admin: '<rect x="3" y="3" width="7" height="9" rx="1"/><rect x="14" y="3" width="7" height="5" rx="1"/><rect x="14" y="12" width="7" height="9" rx="1"/><rect x="3" y="16" width="7" height="5" rx="1"/>',
  pin: '<path d="M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.5"/>',
  rain: '<path d="M20 16.2A4.5 4.5 0 0 0 18 7.5h-1.3A7 7 0 1 0 4 13"/><path d="m8 16-1 2m6-2-1 2m6-2-1 2"/>',
  droplet: '<path d="M12 22a7 7 0 0 0 7-7c0-4-7-13-7-13S5 11 5 15a7 7 0 0 0 7 7z"/>',
  users: '<path d="M16 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="10" cy="7" r="4"/><path d="M20 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
  shield: '<path d="M12 22s8-4 8-11V5l-8-3-8 3v6c0 7 8 11 8 11z"/><path d="m9 12 2 2 4-4"/>',
  image: '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><path d="m21 15-5-5L5 21"/>',
  send: '<path d="m22 2-7 20-4-9-9-4z"/><path d="M22 2 11 13"/>',
  mic: '<rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 10v2a7 7 0 0 0 14 0v-2m-7 9v3m-4 0h8"/>',
  plus: '<path d="M12 5v14m-7-7h14"/>',
  chevron: '<path d="m9 18 6-6-6-6"/>',
  cloud: '<path d="M20 16.2A4.5 4.5 0 0 0 18 7.5h-1.3A7 7 0 1 0 4 13"/><path d="M12 13v8m-3-3 3 3 3-3"/>',
  thermometer: '<path d="M14 14.8V5a2 2 0 0 0-4 0v9.8a4 4 0 1 0 4 0Z"/>',
  wind: '<path d="M3 8h12a3 3 0 1 0-3-3"/><path d="M2 12h17a3 3 0 1 1-3 3"/><path d="M4 16h5a3 3 0 1 1-3 3"/>',
  clock: '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
  check: '<path d="m5 12 4 4L19 6"/>',
  search: '<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
  menu: '<path d="M4 6h16M4 12h16M4 18h16"/>',
  close: '<path d="m18 6-12 12M6 6l12 12"/>',
  activity: '<path d="M22 12h-4l-3 9L9 3l-3 9H2"/>',
  heart: '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1.1-1.1a5.5 5.5 0 0 0-7.8 7.8l1.1 1.1L12 21l7.8-7.5 1.1-1.1a5.5 5.5 0 0 0-.1-7.8z"/>',
  book: '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>',
  sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.93 4.93l1.42 1.42m11.3 11.3 1.42 1.42M2 12h2m16 0h2M4.93 19.07l1.42-1.42m11.3-11.3 1.42-1.42"/>'
};
const icon = (name, cls = '') => `<svg class="${cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${iconPaths[name] || iconPaths.activity}</svg>`;
const assistantIntroText = 'Ask a question to use the WEW Kendra backend assistant. A Gemini key is required for generated replies.';
const initialState = {
  view: 'overview',
  profile: { name: 'Aarav Sharma', email: 'aarav.demo@example.com', phone: '', emergency: '', language: 'en', city: 'Guwahati' },
  locations: [{ city: 'Guwahati', area: 'Assam', lat: 26.1445, lon: 91.7362 }],
  activeCity: 'Guwahati',
  notifications: [
    { id: 'n1', title: 'Rainfall watch · Guwahati', message: 'Demo forecast shows heavier showers this evening. Keep checking official local advisories.', severity: 'Watch', time: '11:40 AM', read: false },
    { id: 'n2', title: 'Waterlogging report · Beltola', message: 'A demo community report was logged for review. Avoid standing water where depth is unknown.', severity: 'Info', time: '10:15 AM', read: false },
    { id: 'n3', title: 'Preparedness reminder', message: 'Keep essential medicines, drinking water and important documents in a ready-to-carry bag.', severity: 'Tip', time: 'Yesterday', read: true }
  ],
  complaints: [
    { id: 'WK-24018', category: 'Blocked drainage', area: 'Six Mile, Guwahati', description: 'Demo report: drain blocked after heavy showers.', status: 'Under review', created: 'Today · 9:20 AM', files: [] },
    { id: 'WK-23974', category: 'Waterlogged roads', area: 'Beltola, Guwahati', description: 'Demo report: water pooling near the market crossing.', status: 'Assigned', created: 'Yesterday · 4:10 PM', files: [] }
  ],
  chat: [{ role: 'assistant', text: 'Namaste! I’m the WEW Kendra demo assistant. I can help you find preparedness tips, route a report, or explain a weather alert. My replies use demo rules, not a live AI model or official forecast.' }],
  notificationFilter: 'all',
  auth: true,
  chatSending: false,
  chatError: '',
  selectedLocation: null,
  liveWeather: null,
  weatherStatus: 'demo',
  scenario: 'moderate-rainfall',
  weatherError: '',
  locationSearch: { query: '', status: 'idle', results: [], error: '' },
  warningBundle: null
};
let agentCatalog = [];
let agentCatalogError = '';
const agentBusy = new Set();
const agentOutputs = {};
const agentPayloads = {};
const agentHistories = {};
let workflowBusy = false;
let workflowOutput = null;
initialState.chat = [{ role: 'system', text: assistantIntroText }];
const storageKey = 'wew-kendra-demo-v1';
const BACKEND_API_BASE = window.WEW_KENDRA_API_BASE || "";
const API_BASE = BACKEND_API_BASE;
const CHAT_API_BASE = BACKEND_API_BASE;
function loadState() {
  const raw = localStorage.getItem(storageKey);
  if (!raw) return structuredClone(initialState);
  try {
    const saved = JSON.parse(raw);
    return {
      ...structuredClone(initialState),
      ...saved,
      locationSearch: { ...structuredClone(initialState).locationSearch, ...(saved.locationSearch || {}) }
    };
  }
  catch (error) { console.error('Could not read the saved WEW Kendra demo state.', error); return structuredClone(initialState); }
}
let state = loadState();
if (state.chat?.[0]?.text?.includes('WEW Kendra demo assistant')) {
  state.chat = [{ role: 'system', text: assistantIntroText }];
}
function persist() { localStorage.setItem(storageKey, JSON.stringify(state)); }
let authToken = null;
let authUser = null;
let authMode = 'login';
let authMessage = '';
let authBusy = false;
let myReports = [];
let savedLocations = [];
let nearbyGroups = [];
let reportMessage = '';
let reportBusy = false;
let mapCategory = 'all';
let leafletMap = null;
let googleMap = null;
let googleMapMarkers = [];
let googleMapsApiPromise = null;
const reportCategories = ['urban_waterlogging','flooding','blocked_drainage','road_blockage_due_to_water','damaged_drainage_infrastructure','other'];
const categoryLabel = value => value.replaceAll('_', ' ');
const markerColors = { urban_waterlogging: '#538fbc', flooding: '#ca5c51', blocked_drainage: '#a87946', road_blockage_due_to_water: '#955b9e', damaged_drainage_infrastructure: '#ad8d3c', other: '#738478' };
async function loadMyReports() {
  if (!authToken) { myReports = []; return; }
  try {
    const response = await fetch(`${BACKEND_API_BASE}/api/reports`, { headers: { Authorization: `Bearer ${authToken}` } });
    if (response.status === 401) { authToken = null; authUser = null; myReports = []; reportMessage = 'Your session expired. Please sign in again.'; }
    else if (response.ok) myReports = await response.json();
    else reportMessage = 'Unable to load your reports.';
  } catch { reportMessage = 'Unable to load your reports.'; }
  if (state.view === 'report') render();
}
async function loadSavedLocations() {
  if (!authToken) { savedLocations = []; return; }
  try {
    const response = await fetch(`${BACKEND_API_BASE}/api/profile/locations`, {
      headers: { Authorization: `Bearer ${authToken}` }
    });
    const body = await response.json().catch(() => ({}));
    if (response.status === 401) {
      authToken = null;
      authUser = null;
      savedLocations = [];
      authMessage = 'Your session expired. Please sign in again.';
    } else if (response.ok && Array.isArray(body)) {
      savedLocations = body;
    } else {
      throw new Error(body.detail || `Unable to load saved locations (${response.status}).`);
    }
  } catch (error) {
    authMessage = error.message || 'Unable to load saved locations.';
  }
  if (state.view === 'profile') render();
}
async function loadNearby() {
  const location = state.selectedLocation;
  nearbyGroups = [];
  if (!location) return;
  try {
    const params = new URLSearchParams({ latitude: location.latitude, longitude: location.longitude, radius_km: '10' });
    const response = await fetch(`${BACKEND_API_BASE}/api/reports/public/nearby?${params}`);
    if (response.ok) nearbyGroups = (await response.json()).groups || [];
  } catch { nearbyGroups = []; }
  render();
}
const strings = {
  en: { overview: 'Overview', map: 'City map', alerts: 'Notifications', report: 'Report an issue', assistant: 'AI assistant', profile: 'My profile', admin: 'Admin dashboard', home: 'Home', citizenTools: 'CITIZEN TOOLS', platform: 'PLATFORM', help: 'Help & safety', helpText: 'For immediate danger, contact local emergency services. Demo information is not an official alert.', reports: 'Submit a report', ready: 'Be ready. Stay safe.', weather: 'Weather & risk', allAlerts: 'All notifications', greeting: 'Good morning', dashboard: 'Your neighbourhood at a glance', demoNote: 'Demo environment · Illustrative data only', save: 'Save changes', signOut: 'End demo session', noAlerts: 'No notifications in this view.', tracked: 'Tracked reports', locations: 'Saved locations', language: 'Language' },
  hi: { overview: 'अवलोकन', map: 'शहर का नक्शा', alerts: 'सूचनाएँ', report: 'समस्या की रिपोर्ट', assistant: 'AI सहायक', profile: 'मेरी प्रोफ़ाइल', admin: 'एडमिन डैशबोर्ड', home: 'होम', citizenTools: 'नागरिक सेवाएँ', platform: 'प्लेटफ़ॉर्म', help: 'सहायता और सुरक्षा', helpText: 'तत्काल खतरे में स्थानीय आपातकालीन सेवाओं से संपर्क करें। डेमो जानकारी आधिकारिक चेतावनी नहीं है।', reports: 'रिपोर्ट भेजें', ready: 'तैयार रहें। सुरक्षित रहें।', weather: 'मौसम और जोखिम', allAlerts: 'सभी सूचनाएँ', greeting: 'सुप्रभात', dashboard: 'आपके इलाके की जानकारी', demoNote: 'डेमो वातावरण · केवल उदाहरण डेटा', save: 'बदलाव सहेजें', signOut: 'डेमो सत्र समाप्त करें', noAlerts: 'इस दृश्य में कोई सूचना नहीं है।', tracked: 'रिपोर्ट की स्थिति', locations: 'सहेजे गए स्थान', language: 'भाषा' }
};
const t = key => strings[state.profile.language]?.[key] || strings.en[key] || key;
const navItems = [
  { id: 'overview', icon: 'home', label: 'overview' }, { id: 'map', icon: 'map', label: 'map' },
  { id: 'alerts', icon: 'bell', label: 'alerts' }, { id: 'report', icon: 'report', label: 'report' },
  { id: 'assistant', icon: 'chat', label: 'assistant' }, { id: 'agents', icon: 'activity', label: 'agents' },
  { id: 'profile', icon: 'user', label: 'profile' }, { id: 'admin', icon: 'admin', label: 'admin' }
];
const agents = [
  ['user','Citizen profile','Locations & preferences'], ['chat','Citizen assistant','Guidance & agent routing'],
  ['rain','Weather & flood','Demo risk summaries'], ['bell','Notifications','Alert history'],
  ['shield','Emergency resources','Preparedness guidance'], ['check','Report verification','Human-review queue'],
  ['heart','Medical help','General safety guidance'], ['users','Citizen chatbot','Multilingual support']
];
const cities = {
  Guwahati: { area: 'Assam', lat: 26.1445, lon: 91.7362, bbox: '91.68,26.10,91.79,26.19', rain: '18 mm', temp: '29°', risk: 'Moderate' },
  Mumbai: { area: 'Maharashtra', lat: 19.076, lon: 72.8777, bbox: '72.82,19.04,72.93,19.12', rain: '12 mm', temp: '31°', risk: 'Watch' },
  Delhi: { area: 'NCT Delhi', lat: 28.6139, lon: 77.209, bbox: '77.16,28.58,77.26,28.66', rain: '4 mm', temp: '34°', risk: 'Low' },
  Chennai: { area: 'Tamil Nadu', lat: 13.0827, lon: 80.2707, bbox: '80.22,13.04,80.33,13.13', rain: '22 mm', temp: '30°', risk: 'Watch' }
};
if (!state.selectedLocation) {
  state.selectedLocation = locationRecord({ name: 'Guwahati', state: 'Assam', latitude: 26.1445, longitude: 91.7362 });
  state.activeCity = 'Guwahati';
}
const bboxFor = (lat, lon) => `${(lon - 0.055).toFixed(4)},${(lat - 0.045).toFixed(4)},${(lon + 0.055).toFixed(4)},${(lat + 0.045).toFixed(4)}`;
function currentCity() {
  if (!state.selectedLocation) return cities[state.activeCity] || cities.Guwahati;
  return {
    area: state.selectedLocation.state || state.selectedLocation.admin1 || '',
    lat: state.selectedLocation.latitude,
    lon: state.selectedLocation.longitude,
    bbox: bboxFor(state.selectedLocation.latitude, state.selectedLocation.longitude),
    rain: 'Unavailable',
    temp: 'Unavailable',
    risk: state.weatherStatus === 'demo' ? (state.warningBundle?.risk_assessment?.risk_category || 'Loading') : state.weatherStatus === 'loading' ? 'Loading' : 'Unavailable'
  };
}
const initials = name => (name || 'Citizen').split(/\s+/).slice(0, 2).map(part => part[0]).join('').toUpperCase();
const escapeHTML = value => String(value ?? '').replace(/[&<>"']/g, char => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[char]);
const warningItems = () => (state.warningBundle?.warnings || []).filter(item => Date.parse(item.expires_at) > Date.now()).map(item => ({
  id: item.category,
  title: item.category.replaceAll('_', ' '),
  message: (item.reason || []).join(' '),
  severity: item.severity,
  time: item.forecast_period?.from || '',
  read: false,
  raw: item
}));
const unreadCount = () => warningItems().length;
let searchTimer;
let searchController;
let weatherController;
let weatherRequestId = 0;
function liveCurrent() { return state.weatherStatus === 'demo' ? state.liveWeather?.measurements?.current : null; }
function liveUnits() { return state.liveWeather?.units?.current || {}; }
function formatMeasurement(value, unit = '') {
  if (typeof value !== 'number' || !Number.isFinite(value)) return 'Unavailable';
  return `${Number(value.toFixed(1))} ${unit}`.trim();
}
function locationRecord(location) {
  return {
    id: location.id ?? null,
    name: location.name || location.city,
    state: location.state || location.admin1 || location.area || null,
    district: location.district || location.admin2 || null,
    admin1: location.admin1 || location.state || location.area || null,
    admin2: location.admin2 || location.district || null,
    country: location.country || 'India',
    country_code: location.country_code || 'IN',
    latitude: Number(location.latitude ?? location.lat),
    longitude: Number(location.longitude ?? location.lon),
    timezone: location.timezone || null
  };
}
function locationSuggestions() {
  const search = state.locationSearch || {};
  if (search.status === 'idle' || (!search.query && !search.error)) return '<div id="location-suggestions" class="location-suggestions" hidden></div>';
  if (search.status === 'loading') return `<div id="location-suggestions" class="location-suggestions"><div class="suggestion-status">Searching Indian locations...</div></div>`;
  if (search.error) return `<div id="location-suggestions" class="location-suggestions"><div class="suggestion-status error">${escapeHTML(search.error)}</div></div>`;
  if (!search.results.length) return `<div id="location-suggestions" class="location-suggestions"><div class="suggestion-status">No matching Indian locations found.</div></div>`;
  return `<div id="location-suggestions" class="location-suggestions">${search.results.map((item, index) => `<button type="button" class="location-suggestion" data-location-index="${index}"><span class="suggestion-pin">${icon('pin')}</span><span><strong>${escapeHTML(item.name)}</strong><small>${escapeHTML([item.state || item.admin1, item.district || item.admin2].filter(Boolean).join(' · ') || 'India')}</small></span><span class="suggestion-coords">${Number(item.latitude).toFixed(3)}, ${Number(item.longitude).toFixed(3)}</span></button>`).join('')}</div>`;
}
async function searchLocations(rawQuery) {
  const query = String(rawQuery || '').trim();
  if (searchController) searchController.abort();
  if (query.length < 2) {
    state.locationSearch = { query, status: query ? 'error' : 'idle', results: [], error: query ? 'Enter at least 2 characters to search.' : '' };
    const suggestions = document.getElementById('location-suggestions');
    if (suggestions) suggestions.outerHTML = locationSuggestions();
    return;
  }
  searchController = new AbortController();
  state.locationSearch = { query, status: 'loading', results: [], error: '' };
  const suggestions = document.getElementById('location-suggestions');
  if (suggestions) suggestions.outerHTML = locationSuggestions();
  try {
    const response = await fetch(`${API_BASE}/api/locations/search?query=${encodeURIComponent(query)}&language=${state.profile.language === 'hi' ? 'hi' : 'en'}&limit=10`, { signal: searchController.signal });
    const payload = await response.json().catch(() => ({}));
    if (!response.ok) throw new Error(payload.detail || `Location search failed (${response.status}).`);
    state.locationSearch = { query, status: 'ready', results: Array.isArray(payload.results) ? payload.results : [], error: '' };
  } catch (error) {
    if (error.name === 'AbortError') return;
    state.locationSearch = { query, status: 'error', results: [], error: 'Location search is unavailable. Please try again.' };
  }
  const updatedSuggestions = document.getElementById('location-suggestions');
  if (updatedSuggestions) updatedSuggestions.outerHTML = locationSuggestions();
}
function queueLocationSearch(query) {
  clearTimeout(searchTimer);
  searchTimer = setTimeout(() => searchLocations(query), 350);
}
async function loadWeather(location) {
  const requestId = ++weatherRequestId;
  if (weatherController) weatherController.abort();
  weatherController = new AbortController();
  state.weatherStatus = 'loading';
  state.weatherError = '';
  state.liveWeather = null;
  state.warningBundle = null;
  persist();
  render();
  try {
    const response = await fetch(`${API_BASE}/api/warnings/assessment?latitude=${encodeURIComponent(location.latitude)}&longitude=${encodeURIComponent(location.longitude)}&scenario=${encodeURIComponent(state.scenario)}`, { signal: weatherController.signal });
    const bundle = await response.json().catch(() => ({}));
    const payload = bundle.weather;
    if (!response.ok) throw new Error(bundle.detail || `Forecast request failed (${response.status}).`);
    const current = payload.measurements?.current;
    const hourly = payload.measurements?.hourly;
    if (!current || !hourly || !Array.isArray(hourly.timestamps) || hourly.timestamps.length < 1) throw new Error('Weather response is missing valid measurements.');
    if (requestId !== weatherRequestId) return;
    state.liveWeather = payload;
    state.warningBundle = bundle;
    state.weatherStatus = 'demo';
    state.weatherError = '';
    persist();
    render();
  } catch (error) {
    if (error.name === 'AbortError' || requestId !== weatherRequestId) return;
    state.liveWeather = null;
    state.weatherStatus = 'error';
    state.weatherError = 'Synthetic demo data could not be loaded from the backend.';
    persist();
    render();
  }
}
function selectLocation(location) {
  const selected = locationRecord(location);
  if (!Number.isFinite(selected.latitude) || !Number.isFinite(selected.longitude)) {
    toast('This location does not have valid coordinates.');
    return;
  }
  state.selectedLocation = selected;
  state.activeCity = selected.name;
  state.profile.city = selected.name;
  state.locationSearch = { query: '', status: 'idle', results: [], error: '' };
  state.view = state.view === 'map' ? 'map' : 'overview';
  persist();
  render();
  loadWeather(selected);
  loadNearby();
}
function navButton(item, compact = false) {
  return `<button class="nav-link ${state.view === item.id ? 'active' : ''}" data-view="${item.id}" aria-current="${state.view === item.id ? 'page' : 'false'}">${icon(item.icon)}<span>${t(item.label)}</span>${item.id === 'alerts' && unreadCount() ? `<span class="nav-count">${unreadCount()}</span>` : ''}</button>`;
}
function sidebar() {
  return `<aside class="sidebar"><a class="brand" href="#" data-view="overview"><span class="brand-mark">${icon('droplet')}</span><span><span class="brand-name">WEW Kendra</span><span class="brand-sub">Water & Early Warning</span></span></a>
    <div class="nav-caption">${t('citizenTools')}</div><nav class="nav-links">${navItems.slice(0, 5).map(item => navButton(item)).join('')}</nav>
    <div class="nav-caption" style="margin-top:20px">${t('platform')}</div><nav class="nav-links">${navItems.slice(5).map(item => navButton(item)).join('')}</nav>
    <div class="side-bottom"><div class="safety-card"><div class="safety-icon">${icon('shield')}</div><strong>${t('help')}</strong><p>${t('helpText')}</p></div><div class="side-user"><span class="avatar">${escapeHTML(initials(state.profile.name))}</span><span><span class="user-name">${escapeHTML(state.profile.name)}</span><span class="user-place">${escapeHTML(state.activeCity)}, ${escapeHTML(currentCity().area)}</span></span></div></div></aside>`;
}
function topbar() {
  return `<header class="topbar"><div style="display:flex;align-items:center;gap:12px"><button class="top-icon mobile-menu" data-action="menu" aria-label="Open menu">${icon('menu')}</button><div class="crumbs">${t('home')} <span style="padding:0 6px">/</span> <strong>${t(state.view)}</strong></div></div><div class="top-actions"><select class="lang-select" data-change="language" aria-label="${t('language')}"><option value="en" ${state.profile.language === 'en' ? 'selected' : ''}>English</option><option value="hi" ${state.profile.language === 'hi' ? 'selected' : ''}>हिन्दी</option></select><button class="top-icon" data-view="alerts" aria-label="Notifications">${icon('bell')}${unreadCount() ? '<i class="top-dot"></i>' : ''}</button></div></header>`;
}
function heading(kicker, title, subtitle, action = '') {
  return `<div class="page-heading"><div><div class="eyebrow">${kicker}</div><h1>${title}</h1><p class="subtitle">${subtitle}</p></div>${action}</div>`;
}
function statCard(label, value, note, glyph, color = '') {
  if (label === 'WEATHER STATUS' && !state.selectedLocation) { value = 'Insufficient Data'; note = 'Select a location'; }
  if (label === t('tracked')) { value = authToken ? myReports.length : 'Sign in'; note = authToken ? 'Your submitted reports' : 'To view your reports'; }
  return `<article class="card stat-card"><div><div class="stat-label">${label}</div><div class="stat-value">${value}</div><div class="stat-note">${note}</div></div><span class="stat-icon ${color}">${icon(glyph)}</span></article>`;
}
function demoNote() { return `<div class="demo-banner">${icon('activity')} &nbsp;${t('demoNote')}. No live sensors, forecasts, or AI model are connected.</div>`; }
function chartCard() {
  return `<section class="card chart-card"><div class="chart-head"><div><h3>Rainfall outlook</h3><p>Illustrative 6-hour demo series · mm/hour</p></div><div class="chart-legend"><span class="legend-key"><i class="legend-dot"></i>Demo sample</span><span class="legend-key"><i class="legend-dot gray"></i>Demo outlook</span></div></div>
    <svg class="rain-chart" viewBox="0 0 560 165" preserveAspectRatio="none" role="img" aria-label="Illustrative rainfall chart using demo values">
      <defs><linearGradient id="rainFill" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#65b99a" stop-opacity=".24"/><stop offset="1" stop-color="#65b99a" stop-opacity=".01"/></linearGradient></defs>
      <path class="chart-grid" d="M36 20H550M36 57H550M36 94H550M36 131H550"/><text class="chart-label" x="3" y="23">30</text><text class="chart-label" x="3" y="60">20</text><text class="chart-label" x="3" y="97">10</text><text class="chart-label" x="10" y="134">0</text>
      <path class="chart-area" d="M40 118 C78 108 94 99 124 102 S177 93 210 88 S258 105 292 79 S345 78 376 64 S428 69 456 50 S512 56 545 36 V131 H40Z"/>
      <path class="chart-line" d="M40 118 C78 108 94 99 124 102 S177 93 210 88 S258 105 292 79 S345 78 376 64"/>
      <path class="forecast-line" d="M376 64 C405 55 427 69 456 50 S512 56 545 36"/>
      <text class="chart-label" x="38" y="153">Now</text><text class="chart-label" x="130" y="153">12 PM</text><text class="chart-label" x="223" y="153">2 PM</text><text class="chart-label" x="316" y="153">4 PM</text><text class="chart-label" x="408" y="153">6 PM</text><text class="chart-label" x="505" y="153">8 PM</text>
    </svg></section>`;
}
function demoNote() {
  return `<div class="demo-banner">${icon('activity')} &nbsp;${t('demoNote')}. Weather, forecasts, scenarios, and risk are locally generated synthetic examples, never live or official information.</div>`;
}
function chartCard() {
  const liveHourly = state.weatherStatus === 'demo' ? state.liveWeather?.measurements?.hourly : null;
  const selected = Boolean(state.selectedLocation);
  if (!selected && !liveHourly) return `<section class="card chart-card"><div class="chart-head"><div><h3>Rainfall outlook</h3><p>Select a catalog location to view its synthetic forecast.</p></div></div></section>`;
  if (selected && !liveHourly) return `<section class="card chart-card"><div class="chart-head"><div><h3>Rainfall outlook</h3><p>${escapeHTML(state.weatherError || 'Loading synthetic demo forecast...')}</p></div></div><div class="weather-empty">${icon('rain')} Demo forecast will appear here when available.</div></section>`;
  const values = liveHourly?.precipitation || [3, 5, 4, 7, 6, 9, 8, 11, 10, 14, 12, 16, 13, 15, 18, 16, 19, 17, 14, 12, 9, 7, 5, 4];
  const labels = liveHourly?.timestamps || ['Now', '12 PM', '2 PM', '4 PM', '6 PM', '8 PM'];
  const max = Math.max(1, ...values.map(value => Number(value) || 0));
  const points = values.map((value, index) => [40 + (505 / Math.max(1, values.length - 1)) * index, 131 - ((Number(value) || 0) / max) * 100]);
  const line = points.map(([x, y], index) => `${index ? 'L' : 'M'}${x.toFixed(1)} ${y.toFixed(1)}`).join(' ');
  const area = `${line} V131 H40Z`;
  const labelIndexes = values.length > 6 ? [0, 6, 12, 18, 23] : values.map((_, index) => index);
  return `<section class="card chart-card"><div class="chart-head"><div><h3>Rainfall outlook</h3><p>Synthetic ${escapeHTML(state.scenario)} forecast · mm/hour</p></div><div class="chart-legend"><span class="legend-key"><i class="legend-dot"></i>Demo forecast</span></div></div>
    <svg class="rain-chart" viewBox="0 0 560 165" preserveAspectRatio="none" role="img" aria-label="Synthetic demonstration rainfall forecast"><defs><linearGradient id="rainFillLive" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#65b99a" stop-opacity=".24"/><stop offset="1" stop-color="#65b99a" stop-opacity=".01"/></linearGradient></defs><path class="chart-grid" d="M36 20H550M36 57H550M36 94H550M36 131H550"/><text class="chart-label" x="3" y="23">${max.toFixed(0)}</text><text class="chart-label" x="3" y="60">${(max * .67).toFixed(0)}</text><text class="chart-label" x="3" y="97">${(max * .33).toFixed(0)}</text><text class="chart-label" x="10" y="134">0</text><path class="chart-area" fill="url(#rainFillLive)" d="${area}"/><path class="chart-line" d="${line}"/>${labelIndexes.map(index => `<text class="chart-label" x="${points[index][0].toFixed(1)}" y="153">${escapeHTML(String(labels[index] || '').replace(/T.*/, '').slice(-5))}</text>`).join('')}</svg></section>`;
}
function liveWeatherCard() {
  if (!state.selectedLocation) return '';
  const current = liveCurrent();
  const units = liveUnits();
  const timestamp = state.liveWeather?.measurements?.current?.timestamp;
  const status = state.weatherStatus === 'demo' ? `Synthetic demo profile · generated ${timestamp || 'now'}` : state.weatherStatus === 'loading' ? 'Loading synthetic demo data...' : state.weatherError || 'Demo data unavailable';
  return `<section class="card live-weather-card"><div class="section-row"><div><h2>Demo weather · ${escapeHTML(state.selectedLocation.name)}</h2><p class="weather-source">${escapeHTML(status)}</p></div><span class="badge ${state.weatherStatus === 'demo' ? 'amber' : 'gray'}">${state.weatherStatus === 'demo' ? 'DEMO DATA' : 'STATUS'}</span></div><div class="weather-readings"><div><span>Temperature</span><strong>${formatMeasurement(current?.temperature, units.temperature)}</strong></div><div><span>Humidity</span><strong>${formatMeasurement(current?.relative_humidity, units.relative_humidity)}</strong></div><div><span>Precipitation</span><strong>${formatMeasurement(current?.precipitation, units.precipitation)}</strong></div><div><span>Rain</span><strong>${formatMeasurement(current?.rain, units.rain)}</strong></div><div><span>Wind speed</span><strong>${formatMeasurement(current?.wind_speed, units.wind_speed)}</strong></div></div><p class="weather-attribution">Source: WEW Kendra seeded synthetic dataset. Not real-time, official, or suitable for emergency decisions.</p></section>`;
}
function mapFrame(city = currentCity(), wide = false) {
  const [west, south, east, north] = city.bbox.split(',').map(Number);
  const demoPoints = [
    { label: 'Demo watch', kind: 'watch', lat: city.lat + 0.008, lon: city.lon - 0.012 },
    { label: 'Demo report', kind: 'report', lat: city.lat - 0.012, lon: city.lon + 0.015 }
  ];
  return `<div class="map-frame-wrap"><iframe class="map-frame" title="OpenStreetMap view centered on ${escapeHTML(state.activeCity)}" loading="lazy" src="https://www.openstreetmap.org/export/embed.html?bbox=${city.bbox}&layer=mapnik&marker=${city.lat},${city.lon}"></iframe><span class="map-overlay-label">OpenStreetMap · ${escapeHTML(state.activeCity)}</span>${demoPoints.map(point => {
    const left = Math.max(4, Math.min(96, ((point.lon - west) / (east - west)) * 100));
    const top = Math.max(8, Math.min(92, ((north - point.lat) / (north - south)) * 100));
    return `<span class="map-demo-point ${point.kind}" style="left:${left}%;top:${top}%" title="${point.label} · illustrative only"><i></i><b>${point.label}</b></span>`;
  }).join('')}</div>`;
}
function mapCard(wide = false) {
  const city = currentCity();
  return `<section class="card map-card ${wide ? 'wide-map' : ''}"><div class="map-card-head"><div><h3>Neighbourhood map</h3><p>OpenStreetMap geographic basemap · ${escapeHTML(state.activeCity)}</p></div>${wide ? cityPicker() : `<button class="section-link" data-view="map">Explore map →</button>`}</div>${mapFrame(city, wide)}<div class="map-legend"><span><i></i>Demo watch point</span><span><i class="blue"></i>Demo report point</span><span><i class="gray"></i>OSM city center</span></div><div class="map-note">Demo points are approximate and illustrative, not verified hazard zones or reports. The basemap is © OpenStreetMap contributors.</div></section>`;
}
function cityPicker() {
  const names = Object.keys(cities);
  const options = names.includes(state.activeCity) ? names : [state.activeCity, ...names];
  return `<select class="city-select" data-change="city" aria-label="Choose location">${options.map(city => `<option value="${escapeHTML(city)}" ${city === state.activeCity ? 'selected' : ''}>${escapeHTML(city)}</option>`).join('')}</select>`;
}
function overview() {
  const alerts = warningItems().slice(0, 2);
  return `${heading(`${t('greeting')}, ${escapeHTML((state.profile.name || 'citizen').split(' ')[0])}`, t('dashboard'), `Here’s a demo snapshot for ${escapeHTML(state.activeCity)}. Check official local advisories before travelling.`)}
    <section class="hero"><div class="hero-content"><div class="hero-kicker">WEW KENDRA · COMMUNITY PREPAREDNESS</div><h2>${t('ready')}</h2><p>Understand local risks, share a community report and find practical preparedness guidance — all in one place.</p><button class="btn" data-view="report">${icon('plus')} Report a local issue</button></div><svg class="hero-orb" viewBox="0 0 150 150" fill="none" aria-hidden="true"><circle cx="76" cy="76" r="55" stroke="#fff" stroke-opacity=".5"/><circle cx="76" cy="76" r="40" stroke="#fff" stroke-opacity=".3"/><path d="M76 35C66 52 49 69 49 88a27 27 0 0 0 54 0c0-19-17-36-27-53Z" fill="#fff" fill-opacity=".16" stroke="#fff" stroke-opacity=".8" stroke-width="2"/><path d="M63 91c3 7 9 11 17 11" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-opacity=".8"/></svg></section>
    <form id="search-form" class="home-search card" role="search"><div class="search-input-wrap">${icon('search')}<input name="query" aria-label="Search Indian locations" placeholder="Search an Indian city, town or district..." autocomplete="off" required/><button class="btn" type="submit">Search</button></div>${locationSuggestions()}<div class="search-hints"><span>Try:</span><button type="button" data-search="waterlogging report">Waterlogging report</button><button type="button" data-search="today alerts">Today's alerts</button><button type="button" data-search="Guwahati map">Guwahati map</button><button type="button" data-search="preparedness kit">Preparedness kit</button></div></form>
    <div class="grid stats-grid">${statCard('DEMO RAINFALL', formatMeasurement(liveCurrent()?.precipitation, liveUnits().precipitation), 'Synthetic current precipitation', 'rain', 'blue')}${statCard('WEATHER STATUS', currentCity().risk, 'Synthetic demonstration estimate', 'activity', 'amber')}${statCard(t('tracked'), authToken ? myReports.length : 'Sign in', authToken ? 'Backend-submitted reports' : 'To view your reports', 'report')}${statCard(t('locations'), state.locations.length, 'Saved on this device', 'pin', 'red')}</div>
    ${demoNote()}${liveWeatherCard()}<section class="card scenario-card"><label for="scenario-select">DEMO SCENARIO</label><select id="scenario-select" data-change="scenario" aria-label="Select demonstration scenario">${[['normal','Normal weather'],['light-rainfall','Light rainfall'],['moderate-rainfall','Moderate rainfall'],['heavy-rainfall','Heavy rainfall'],['extreme-rainfall','Extreme rainfall'],['urban-waterlogging','Urban waterlogging'],['drainage-blockage','Drainage blockage'],['river-overflow','River overflow'],['flash-flood','Flash flood'],['widespread-flooding','Widespread flooding'],['road-closure','Road closure'],['emergency-evacuation','Emergency evacuation'],['post-flood-recovery','Post-flood recovery']].map(([value,label]) => `<option value="${value}" ${state.scenario === value ? 'selected' : ''}>${label}</option>`).join('')}</select><p class="field-help">Changing this updates synthetic weather and risk results only.</p></section>
    <div class="grid two-col" style="margin-top:16px"><div><div class="section-row"><h2>Recent community updates</h2><button class="section-link" data-view="alerts">${t('allAlerts')} →</button></div><section class="card"><div class="alert-list">${alerts.map(item => `<article class="alert-item"><i class="alert-bullet ${item.severity === 'Watch' ? 'red' : item.severity === 'Tip' ? 'green' : ''}"></i><div class="alert-copy"><strong>${escapeHTML(item.title)}</strong><p>${escapeHTML(item.message)}</p><span class="badge alert-badge ${item.severity === 'Watch' ? 'red' : item.severity === 'Tip' ? 'green' : ''}">${escapeHTML(item.severity)} · DEMO</span></div><span class="alert-time">${escapeHTML(item.time)}</span></article>`).join('')}</div></section>${chartCard()}</div>
      <div><div class="section-row"><h2>Local risk map</h2>${cityPicker()}</div>${mapCard()}<section class="card agent-status-card"><div class="section-row"><h2>AI support team</h2><button class="section-link" data-view="assistant">Ask assistant →</button></div><div class="mini-agent-grid">${agents.slice(0, 4).map(([glyph,name,desc]) => `<div class="agent-chip"><span class="agent-chip-icon">${icon(glyph)}</span><div><strong>${name}</strong><span>Demo tools · rules-based</span></div><i class="agent-status"></i></div>`).join('')}</div></section></div></div>`;
}
function mapPage() {
  return `${heading('GEOGRAPHIC VIEW','City map','Explore Google Maps when configured, with OpenStreetMap as a fallback. Risk information remains clearly labelled and illustrative.',cityPicker())}
    ${demoNote()}<div class="grid map-layout" style="margin-top:15px">${mapCard(true)}<div><section class="card map-side-card"><div class="section-row"><h2>Demo area outlook</h2><span class="badge">${currentCity().risk}</span></div><div class="risk-score"><div class="risk-ring"><strong>42</strong></div><p><strong>Illustrative risk indicator</strong><br>Demo-only score. Not a measured hazard level or official warning.</p></div><div class="location-list" style="margin-top:16px"><div class="location-item"><strong>${icon('rain')} Rain today</strong><span>${currentCity().rain} · demo</span></div><div class="location-item"><strong>${icon('thermometer')} Temperature</strong><span>${currentCity().temp} · demo</span></div><div class="location-item"><strong>Saved map center</strong><span>${escapeHTML(currentCity().lat.toFixed(4))}, ${escapeHTML(currentCity().lon.toFixed(4))}</span></div></div></section><section class="card"><div class="section-row"><h2>Saved locations</h2><button class="section-link" data-view="profile">Manage →</button></div>${state.locations.map(loc => `<div class="saved-location">${icon('pin')}<div><strong>${escapeHTML(loc.city)}</strong><small>${escapeHTML(loc.area)} · demo location</small></div><button data-action="set-city" data-city="${escapeHTML(loc.city)}">View</button></div>`).join('')}</section></div></div>`;
}
function alertsPage() {
  const visible = state.notifications.filter(item => state.notificationFilter === 'all' || (state.notificationFilter === 'unread' ? !item.read : item.read));
  return `${heading('YOUR UPDATES',t('alerts'),'Review demo rainfall notices, community reports and preparedness reminders.',`<button class="btn btn-outline" data-action="mark-all">${icon('check')} Mark all read</button>`)}${demoNote()}<div class="filter-row" style="margin-top:15px">${[['all','All'],['unread','Unread'],['read','Read']].map(([value,label]) => `<button class="filter-btn ${state.notificationFilter === value ? 'active' : ''}" data-filter="${value}">${label}${value === 'unread' ? ` (${unreadCount()})` : ''}</button>`).join('')}</div><section class="card">${visible.length ? visible.map(item => `<article class="notification-row ${item.read ? '' : 'unread'}"><i class="alert-bullet ${item.severity === 'Watch' ? 'red' : item.severity === 'Tip' ? 'green' : ''}"></i><div><div class="notification-title">${escapeHTML(item.title)}</div><div class="notification-desc">${escapeHTML(item.message)}</div><div class="notification-meta"><span>${escapeHTML(item.time)}</span><span class="badge ${item.severity === 'Watch' ? 'red' : item.severity === 'Tip' ? 'green' : ''}">${escapeHTML(item.severity)} · DEMO</span>${item.read ? '<span>Read</span>' : '<span>Unread</span>'}</div></div>${item.read ? '' : `<button class="section-link" data-action="read" data-id="${item.id}">Mark read</button>`}</article>`).join('') : `<div class="empty-state">${icon('bell')}${t('noAlerts')}</div>`}</section>`;
}
function complaintForm() {
  return `<form id="complaint-form" class="card"><div class="form-grid"><div class="field"><label for="category">Complaint category</label><select required id="category" name="category"><option>Blocked drainage</option><option>Waterlogging</option><option>Damaged drainage structure</option><option>Flooded roads</option><option>River overflow</option><option>Other</option></select></div><div class="field"><label for="area">Location / landmark</label><input id="area" name="area" required value="${escapeHTML(state.activeCity)}" placeholder="Area, street or landmark"/><span class="field-help">Location is typed by you. Browser location is not collected.</span></div><div class="field full"><label for="description">What did you observe?</label><textarea id="description" name="description" required minlength="10" maxlength="700" placeholder="Describe the issue, when you noticed it, and any safety concern."></textarea></div><div class="field full"><label for="evidence">Photo or video (optional)</label><div class="upload-box">${icon('image')}<input id="evidence" name="evidence" type="file" accept="image/*,video/*" capture="environment" multiple/><span class="field-help">Attachments are not uploaded or saved in this demo.</span></div></div><div class="field full"><label style="display:flex;align-items:flex-start;gap:8px;font-weight:500"><input type="checkbox" name="consent" required style="width:auto;margin:1px 0 0"/> I understand this demo saves my report details in this browser only and does not send it to local authorities.</label></div><div class="field full"><button class="btn" type="submit">${icon('send')} Submit demo report</button></div></div></form>`;
}
function reportPage() {
  return `${heading('COMMUNITY REPORTING',t('report'),'Tell us about a local drainage or waterlogging issue. Your submission stays in this browser demo.')}${demoNote()}<div class="grid two-col" style="margin-top:15px"><div>${complaintForm()}</div><div><section class="card"><div class="section-row"><h2>Your report history</h2><span class="badge gray">${state.complaints.length} reports</span></div>${state.complaints.length ? state.complaints.map(item => complaintItem(item)).join('') : '<div class="empty-state">No reports yet. Submit a report to get started.</div>'}</section><div class="demo-banner" style="margin-top:14px">Do not enter highly sensitive personal information. For immediate danger or rescue, call your local emergency services; this demo cannot dispatch help.</div></div></div>`;
}
function complaintItem(item, admin = false) {
  const statuses = ['Submitted','Under review','Assigned','Resolved'];
  return `<article class="complaint-row"><div><span class="complaint-id">${escapeHTML(item.id)} · ${escapeHTML(item.created)}</span><strong>${escapeHTML(item.category)} — ${escapeHTML(item.area)}</strong><p>${escapeHTML(item.description)}</p>${item.files?.length ? `<p style="margin-top:5px">Attachment names (not uploaded): ${item.files.map(escapeHTML).join(', ')}</p>` : ''}</div>${admin ? `<select class="status-select" data-status="${escapeHTML(item.id)}" aria-label="Update status for ${escapeHTML(item.id)}">${statuses.map(status => `<option ${status === item.status ? 'selected' : ''}>${status}</option>`).join('')}</select>` : `<span class="badge ${item.status === 'Resolved' ? 'green' : item.status === 'Under review' ? '' : 'gray'}">${escapeHTML(item.status)}</span>`}</article>`;
}
function assistantPage() {
  return `${heading('CENTRAL MULTI-AGENT DEMO',t('assistant'),'Ask a question to see how a simple local router directs requests to relevant support agents.')}
    <div class="demo-banner">AI-generated replies require a configured backend Gemini API key. Deterministic agents are available from the AI Agents page.</div>
    <div class="grid two-col" style="margin-top:15px"><section class="card"><div class="section-row"><h2>Citizen chat</h2><span class="badge green">Local demo</span></div><div class="chat-window" id="chat-window">${state.chat.map(message => `<div class="chat-message ${message.role === 'user' ? 'user' : ''}"><small>${message.role === 'user' ? 'YOU' : 'DEMO ASSISTANT · ROUTED LOCALLY'}</small>${escapeHTML(message.text)}</div>`).join('')}</div><form id="chat-form" class="chat-compose"><button class="top-icon" type="button" data-action="voice" aria-label="Use voice input">${icon('mic')}</button><input name="message" aria-label="Your question" placeholder="Ask about alerts, preparedness or reporting…" autocomplete="off" required/><button class="btn" type="submit" aria-label="Send message">${icon('send')}</button></form><p class="field-help" style="margin-top:9px">Voice input uses your browser's speech recognition, if available, only after you press the microphone button.</p></section>
      <div><section class="card"><div class="section-row"><h2>Independent agents</h2><span class="badge">15 agents</span></div><div class="agent-list">${agents.map(([glyph,name,desc]) => `<div class="agent-row"><span class="agent-chip-icon">${icon(glyph)}</span><div><strong>${name}</strong><small>${desc}</small></div><span class="online">Backend</span></div>`).join('')}</div><button class="section-link" data-view="agents">Open independent agent dashboard →</button></section><div class="demo-banner" style="margin-top:14px">Medical guidance is general only and never replaces advice from qualified medical professionals.</div></div></div>`;
}
function assistantPage() {
  const messages = state.chat.map(message => {
    const isUser = message.role === 'user';
    const isSystem = message.role === 'system';
    return `<div class="chat-message ${isUser ? 'user' : ''} ${isSystem ? 'system' : ''}"><small>${isUser ? 'YOU' : isSystem ? 'WEW KENDRA' : 'GEMINI ASSISTANT'}</small>${escapeHTML(message.text)}</div>`;
  }).join('');
  const loading = state.chatSending ? '<div class="chat-message assistant-loading"><small>GEMINI ASSISTANT</small><span class="loading-dots">Generating a response...</span></div>' : '';
  const error = state.chatError ? `<div class="chat-error" role="alert">${escapeHTML(state.chatError)}</div>` : '';
  return `${heading('AI ASSISTANT',t('assistant'),'Ask the Gemini-powered WEW Kendra assistant about weather, rainfall risk, preparedness, or waterlogging awareness.')}
    <div class="demo-banner">This chat uses the backend Gemini provider. Set GEMINI_API_KEY on the server for generated replies; without it, the API reports a configuration error.</div>
    <div class="grid two-col" style="margin-top:15px"><section class="card"><div class="section-row"><h2>Citizen chat</h2><span class="badge green">Gemini backend</span></div><div class="chat-window" id="chat-window">${messages}${loading}${error}</div><form id="chat-form" class="chat-compose"><button class="top-icon" type="button" data-action="voice" aria-label="Use voice input" ${state.chatSending ? 'disabled' : ''}>${icon('mic')}</button><input name="message" aria-label="Your question" placeholder="Ask about weather, rainfall risk or preparedness..." autocomplete="off" required ${state.chatSending ? 'disabled' : ''}/><button class="btn" type="submit" aria-label="Send message" ${state.chatSending ? 'disabled' : ''}>${icon('send')}</button></form><p class="field-help" style="margin-top:9px">Responses come from the backend Gemini service. No API key is sent to the browser.</p></section>
      <div><section class="card"><div class="section-row"><h2>Independent agents</h2><span class="badge">15 agents</span></div><div class="agent-list">${agents.map(([glyph,name,desc]) => `<div class="agent-row"><span class="agent-chip-icon">${icon(glyph)}</span><div><strong>${name}</strong><small>${desc}</small></div><span class="online">Backend</span></div>`).join('')}</div><button class="section-link" data-view="agents">Open independent agent dashboard →</button></section><div class="demo-banner" style="margin-top:14px">Medical guidance is general only and never replaces advice from qualified medical professionals.</div></div></div>`;
}
function profilePage() {
  const profile = state.profile;
  return `${heading('ACCOUNT & PREFERENCES',t('profile'),'Manage your local demo profile, saved locations and language.')}${demoNote()}<div class="grid two-col" style="margin-top:15px"><section class="card"><div class="profile-head"><span class="avatar">${escapeHTML(initials(profile.name))}</span><div><h3>${escapeHTML(profile.name || 'Citizen')}</h3><p>${escapeHTML(profile.email || 'Local demo profile')}</p></div><span class="badge green" style="margin-left:auto">This device</span></div>
    <form id="profile-form" class="form-grid"><div class="field"><label for="name">Name</label><input id="name" name="name" maxlength="70" value="${escapeHTML(profile.name)}" required/></div><div class="field"><label for="email">Email (optional)</label><input id="email" name="email" type="email" maxlength="120" value="${escapeHTML(profile.email)}"/></div><div class="field"><label for="phone">Phone (optional)</label><input id="phone" name="phone" type="tel" maxlength="30" value="${escapeHTML(profile.phone)}"/></div><div class="field"><label for="emergency">Emergency contact (optional)</label><input id="emergency" name="emergency" maxlength="70" value="${escapeHTML(profile.emergency)}"/></div><div class="field"><label for="profile-language">${t('language')}</label><select id="profile-language" name="language"><option value="en" ${profile.language === 'en' ? 'selected' : ''}>English</option><option value="hi" ${profile.language === 'hi' ? 'selected' : ''}>हिन्दी</option></select></div><div class="field"><label for="profile-city">Primary demo city</label><select id="profile-city" name="city">${Object.keys(cities).map(city => `<option ${profile.city === city ? 'selected' : ''}>${city}</option>`).join('')}</select></div><div class="field full"><button class="btn" type="submit">${icon('check')} ${t('save')}</button></div></form>
    <div style="border-top:1px solid var(--line);margin-top:18px;padding-top:14px"><button class="btn btn-outline" data-action="auth">${state.auth ? t('signOut') : 'Start local demo session'}</button><p class="field-help" style="margin:10px 0 0">This is not secure authentication. No password is requested or stored; profile data is stored in this browser only.</p></div></section>
    <div><section class="card"><div class="section-row"><h2>${t('locations')}</h2><span class="badge gray">${state.locations.length}</span></div>${state.locations.map((loc,index) => `<div class="saved-location">${icon('pin')}<div><strong>${escapeHTML(loc.city)}</strong><small>${escapeHTML(loc.area)} · approximate city center</small></div>${index ? `<button data-action="remove-location" data-index="${index}" aria-label="Remove ${escapeHTML(loc.city)}">Remove</button>` : '<span class="badge green" style="margin-left:auto">Primary</span>'}</div>`).join('')}<form id="location-form" class="chat-compose" style="border:0;padding-top:12px"><select name="city" class="city-select" aria-label="City to save">${Object.keys(cities).map(city => `<option>${city}</option>`).join('')}</select><button class="btn btn-soft" type="submit">${icon('plus')} Add</button></form></section><section class="card" style="margin-top:14px"><div class="section-row"><h2>Privacy & data</h2>${icon('shield')}</div><p class="subtitle">Your profile, reports and notifications are stored in local browser storage on this device. Nothing is sent to a server. Avoid storing sensitive information on a shared device.</p><button class="btn btn-danger" style="margin-top:14px" data-action="clear-data">Clear local demo data</button></section></div></div>`;
}
function authFormPage() {
  const register = authMode === 'register';
  const title = register ? 'Create citizen account' : 'Sign in to your profile';
  const subtitle = register ? 'Create a secure WEW Kendra citizen account.' : 'Manage your saved profile securely.';
  const formId = register ? 'auth-register-form' : 'auth-login-form';
  return `${heading('CITIZEN ACCOUNT',t('profile'),subtitle)}<section class="card auth-card"><div class="profile-head"><span class="avatar">WK</span><div><h3>${title}</h3><p>Your credentials are sent only to the WEW Kendra backend.</p></div></div><form id="${formId}" class="form-grid">${register ? `<div class="field full"><label for="auth-full-name">Full name</label><input id="auth-full-name" name="full_name" maxlength="160" required autocomplete="name"/></div>` : ''}<div class="field full"><label for="auth-email">Email</label><input id="auth-email" name="email" type="email" maxlength="320" required autocomplete="email"/></div><div class="field full"><label for="auth-password">Password</label><div class="password-field"><input id="auth-password" name="password" type="password" minlength="12" maxlength="128" required autocomplete="${register ? 'new-password' : 'current-password'}"/><button type="button" class="top-icon" data-action="auth-password-toggle" data-target="auth-password" aria-label="Show password">${icon('eye')}</button></div>${register ? '<span class="field-help">Use at least 12 characters with uppercase, lowercase, and a digit.</span>' : ''}</div>${register ? `<div class="field"><label for="auth-phone">Phone (optional)</label><input id="auth-phone" name="phone" type="tel" maxlength="30" autocomplete="tel"/></div><div class="field"><label for="auth-language">Preferred language</label><select id="auth-language" name="preferred_language"><option value="en">English</option><option value="hi">हिन्दी</option></select></div>` : ''}<div class="field full"><button class="btn" type="submit" ${authBusy ? 'disabled' : ''}>${authBusy ? 'Working...' : register ? 'Create account' : 'Sign in'}</button></div></form>${authMessage ? `<div class="auth-message" role="alert">${escapeHTML(authMessage)}</div>` : ''}<p class="auth-switch">${register ? 'Already have an account?' : 'New to WEW Kendra?'} <button type="button" class="section-link" data-auth-mode="${register ? 'login' : 'register'}">${register ? 'Sign in' : 'Create an account'}</button></p></section>`;
}
function authenticatedProfilePage() {
  const user = authUser;
  const created = user.created_at ? new Date(user.created_at).toLocaleString() : 'Unavailable';
  const locations = savedLocations.length
    ? savedLocations.map(location => `<div class="saved-location">${icon('pin')}<div><strong>${escapeHTML(location.name)}</strong><small>${escapeHTML([location.district, location.state].filter(Boolean).join(', ') || 'Saved location')} · ${Number(location.latitude).toFixed(4)}, ${Number(location.longitude).toFixed(4)}</small></div><button data-action="use-saved-location" data-id="${location.id}">View</button><button data-action="delete-saved-location" data-id="${location.id}" aria-label="Delete ${escapeHTML(location.name)}">Delete</button></div>`).join('')
    : '<div class="empty-state">No saved locations yet.</div>';
  return `${heading('CITIZEN ACCOUNT',t('profile'),'Manage your authenticated WEW Kendra citizen profile.')}${authMessage ? `<div class="auth-message" role="alert">${escapeHTML(authMessage)}</div>` : ''}<div class="grid two-col" style="margin-top:15px"><section class="card"><div class="profile-head"><span class="avatar">${escapeHTML(initials(user.full_name || user.email))}</span><div><h3>${escapeHTML(user.full_name || 'Citizen')}</h3><p>${escapeHTML(user.email)}</p></div><span class="badge green" style="margin-left:auto">Authenticated</span></div><form id="auth-profile-form" class="form-grid"><div class="field full"><label for="auth-profile-name">Full name</label><input id="auth-profile-name" name="full_name" maxlength="160" value="${escapeHTML(user.full_name || '')}" required/></div><div class="field full"><label for="auth-profile-email">Email</label><input id="auth-profile-email" name="email" type="email" maxlength="320" value="${escapeHTML(user.email)}" required/></div><div class="field"><label for="auth-profile-phone">Phone (optional)</label><input id="auth-profile-phone" name="phone" type="tel" maxlength="30" value="${escapeHTML(user.phone || '')}"/></div><div class="field"><label for="auth-profile-language">Preferred language</label><select id="auth-profile-language" name="preferred_language"><option value="en" ${user.preferred_language === 'en' ? 'selected' : ''}>English</option><option value="hi" ${user.preferred_language === 'hi' ? 'selected' : ''}>हिन्दी</option></select></div><div class="field full"><button class="btn" type="submit" ${authBusy ? 'disabled' : ''}>${authBusy ? 'Saving...' : 'Save profile'}</button></div></form><div class="profile-meta"><span>Account created</span><strong>${escapeHTML(created)}</strong></div><button class="btn btn-outline" style="margin-top:16px" data-action="auth-logout" ${authBusy ? 'disabled' : ''}>Sign out</button></section><section class="card"><div class="section-row"><h2>Account security</h2>${icon('shield')}</div><p class="subtitle">Your session token is kept in memory only. Refreshing the page requires you to sign in again.</p><p class="subtitle" style="margin-top:12px">Account status: <strong>${escapeHTML(user.account_status || 'active')}</strong></p><form id="change-password-form" class="form-grid" style="margin-top:14px"><div class="field"><label for="current-password">Current password</label><input id="current-password" name="current_password" type="password" maxlength="128" autocomplete="current-password" required/></div><div class="field"><label for="new-password">New password</label><input id="new-password" name="new_password" type="password" minlength="12" maxlength="128" autocomplete="new-password" required/><span class="field-help">At least 12 characters with uppercase, lowercase, and a digit.</span></div><div class="field full"><button class="btn btn-outline" type="submit" ${authBusy ? 'disabled' : ''}>${authBusy ? 'Updating...' : 'Change password'}</button></div></form><div class="section-row" style="margin-top:20px"><h2>Saved locations</h2><span class="badge gray">${savedLocations.length}/20</span></div>${locations}<form id="saved-location-form" class="form-grid" style="margin-top:14px"><div class="field"><label for="saved-city">Demo city</label><select id="saved-city" name="city">${Object.keys(cities).map(city => `<option>${city}</option>`).join('')}</select></div><div class="field"><label for="saved-location-name">Location name</label><input id="saved-location-name" name="name" maxlength="200" required placeholder="e.g. Home"/></div><div class="field full"><button class="btn btn-soft" type="submit" ${savedLocations.length >= 20 ? 'disabled' : ''}>${icon('plus')} Save location</button></div></form></section></div>`;
}
function profilePage() {
  return authToken && authUser ? authenticatedProfilePage() : authFormPage();
}
function sidebar() {
  const displayName = authUser?.full_name || 'Guest citizen';
  const displayPlace = authUser ? `${escapeHTML(state.activeCity)}, ${escapeHTML(currentCity().area)}` : 'Sign in to manage profile';
  return `<aside class="sidebar"><a class="brand" href="#" data-view="overview"><span class="brand-mark">${icon('droplet')}</span><span><span class="brand-name">WEW Kendra</span><span class="brand-sub">Water & Early Warning</span></span></a>
    <div class="nav-caption">${t('citizenTools')}</div><nav class="nav-links">${navItems.slice(0, 5).map(item => navButton(item)).join('')}</nav>
    <div class="nav-caption" style="margin-top:20px">${t('platform')}</div><nav class="nav-links">${navItems.slice(5).map(item => navButton(item)).join('')}</nav>
    <div class="side-bottom"><div class="safety-card"><div class="safety-icon">${icon('shield')}</div><strong>${t('help')}</strong><p>${t('helpText')}</p></div><div class="side-user"><span class="avatar">${escapeHTML(initials(displayName))}</span><span><span class="user-name">${escapeHTML(displayName)}</span><span class="user-place">${displayPlace}</span></span></div></div></aside>`;
}
function adminPage() {
  return `${heading('ADMIN ACCESS','Administrator dashboard','Administrative operations are not enabled for this account.')}${demoNote()}<section class="card" style="margin-top:14px"><h2>Restricted area</h2><p class="subtitle">Sign in with an account whose backend role is administrator. Demo-only browser state does not grant administrator permissions.</p></section>`;
}
function warningPanel() {
  const bundle = state.warningBundle;
  const assessment = bundle?.risk_assessment;
  const warnings = warningItems();
  if (!state.selectedLocation) return `<section class="card warning-panel"><h2>Synthetic demo risk outlook</h2><p>Select an Indian catalog location to load a hypothetical scenario estimate.</p></section>`;
  if (state.weatherStatus !== 'demo' || !assessment) return `<section class="card warning-panel"><h2>Synthetic demo risk outlook</h2><p>${escapeHTML(state.weatherError || 'Loading synthetic scenario data...')}</p></section>`;
  const category = assessment.risk_category === 'insufficient_data' ? 'Insufficient Data' : assessment.risk_category;
  const windows = assessment.rainfall_accumulation || {};
  const totals = ['3h','6h','12h','24h'].map(window => `<div><span>Next ${window}</span><strong>${windows[window] ? formatMeasurement(windows[window].value, windows[window].unit) : 'Unavailable'}</strong></div>`).join('');
  const current = bundle.weather?.measurements?.current;
  const currentUnit = bundle.weather?.units?.current?.precipitation || 'mm';
  const environmental = bundle.weather?.demo_environment?.risk_assessment;
  const riskCards = [
    ['Rainfall-only indicator', category],
    ['Synthetic combined risk', environmental?.risk_category || 'Unavailable'],
    ['Waterlogging score', environmental ? `${environmental.waterlogging_risk_score}/100` : 'Unavailable']
  ].map(([name, value]) => `<div><span>${name}</span><strong>${escapeHTML(value)}</strong><small>Hypothetical demo estimate</small></div>`).join('');
  return `<section class="card warning-panel ${warnings.length ? 'warning-active' : ''}"><div class="section-row"><div><h2>${warnings.length ? 'DEMO scenario alert' : 'Synthetic demo risk outlook'}</h2><p>${escapeHTML(bundle.weather?.scenario?.name || state.scenario)} · ${escapeHTML(state.activeCity)} · generated ${escapeHTML(bundle.weather?.retrieved_at || 'unknown')}</p></div><span class="badge ${warnings.length ? 'amber' : 'green'}">${escapeHTML(category)} · DEMO</span></div><div class="risk-indicators">${riskCards}</div><div class="weather-readings">${totals}<div><span>Current precipitation</span><strong>${formatMeasurement(current?.precipitation, currentUnit)}</strong></div></div><p class="subtitle" style="margin-top:14px">${escapeHTML(assessment.explanation || 'No risk classification available.')}</p><p class="subtitle" style="margin-top:8px">${escapeHTML((assessment.contributing_factors || []).join(' '))}</p><p class="weather-attribution">Synthetic local data only. This is not a real-time forecast, official warning, or confirmation of safe conditions.</p>${warnings.length ? `<button class="section-link" data-view="alerts">View ${warnings.length} demo alerts →</button>` : '<p class="weather-attribution">No alerts were generated for this demo scenario. This does not mean the area is safe.</p>'}</section>`;
}
const previousOverview = overview;
overview = function () {
  return previousOverview().replace('<section class="hero">', `${warningPanel()}<section class="hero">`)
    .replace('Recent community updates', 'Active rainfall warnings')
    .replace('<div class="alert-list"></div>', '<div class="empty-state">No active rainfall-based warnings for this location. Check official advisories.</div>');
};
mapPage = ((previousMapPage) => () => previousMapPage().replace(/<section class="card map-side-card">[\s\S]*?<\/section>/, warningPanel()))(mapPage);
alertsPage = function () {
  const warnings = warningItems();
  return `${heading('RAINFALL ADVISORIES',t('alerts'),`Provisional forecast-based warnings for ${escapeHTML(state.activeCity)}. Not official government flood alerts.`)}${warningPanel()}<section class="card" style="margin-top:16px"><div class="section-row"><h2>Active warnings</h2><span class="badge gray">${warnings.length}</span></div>${warnings.length ? warnings.map(item => `<article class="notification-row"><i class="alert-bullet ${item.severity === 'Very High' ? 'red' : ''}"></i><div><div class="notification-title">${escapeHTML(item.title)} · ${escapeHTML(item.severity)}</div><div class="notification-desc">${escapeHTML(item.message)}</div><div class="notification-meta">Forecast ${escapeHTML(item.raw.forecast_period?.from || '')}–${escapeHTML(item.raw.forecast_period?.through || '')} · Expires ${escapeHTML(item.raw.expires_at)}</div><p class="weather-attribution">${escapeHTML((item.raw.precautions || []).join(' '))}</p><p class="weather-attribution">${escapeHTML(item.raw.limitations)}</p></div></article>`).join('') : '<div class="empty-state">No active rainfall-based warnings for this forecast. Check official local advisories.</div>'}</section>`;
};
mapCard = function (wide = false) {
  const filters = `<select id="map-category" class="city-select" aria-label="Report category filter"><option value="all">All report categories</option>${reportCategories.map(category => `<option value="${category}" ${category === mapCategory ? 'selected' : ''}>${categoryLabel(category)}</option>`).join('')}</select>`;
  return `<section class="card map-card ${wide ? 'wide-map' : ''}"><div class="map-card-head"><div><h3>Interactive city map</h3><p id="map-provider">${escapeHTML(state.activeCity)} · loading map provider</p></div>${wide ? filters : `<button class="section-link" data-view="map">Explore map →</button>`}</div><div id="interactive-map" class="map-frame-wrap" role="application" aria-label="Interactive map centered on ${escapeHTML(state.activeCity)}"></div><div class="map-legend">${reportCategories.map(category => `<span><i style="background:${markerColors[category]}"></i>${categoryLabel(category)}</span>`).join('')}</div><div class="map-note">Markers are approximate 0.05° aggregates of unverified citizen reports, not confirmed flood zones or precise residences.</div></section>`;
};
function renderLeafletMap(element) {
  if (!element) return;
  if (leafletMap?.getContainer() === element) return;
  if (!window.L) { element.textContent = 'Map tiles are unavailable. Report details remain accessible in My Reports.'; return; }
  const city = currentCity();
  leafletMap = window.L.map(element).setView([city.lat, city.lon], 12);
  window.L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', { attribution: '&copy; OpenStreetMap contributors', maxZoom: 18 }).addTo(leafletMap);
  window.L.marker([city.lat, city.lon]).addTo(leafletMap).bindPopup('Selected city center · ' + escapeHTML(state.activeCity));
  for (const group of nearbyGroups) {
    if (mapCategory !== 'all' && group.category !== mapCategory) continue;
    const color = markerColors[group.category] || markerColors.other;
    window.L.circleMarker([group.latitude, group.longitude], { radius: 8, color, fillColor: color, fillOpacity: .75 })
      .addTo(leafletMap).bindPopup(`${escapeHTML(categoryLabel(group.category))}: ${group.report_count} unverified citizen report(s). Approximate area only.`);
  }
  setTimeout(() => leafletMap?.invalidateSize(), 60);
}
function loadGoogleMapsApi(apiKey) {
  if (window.google?.maps) return Promise.resolve(window.google.maps);
  if (googleMapsApiPromise) return googleMapsApiPromise;
  googleMapsApiPromise = new Promise((resolve, reject) => {
    const script = document.createElement('script');
    script.src = `https://maps.googleapis.com/maps/api/js?key=${encodeURIComponent(apiKey)}&v=weekly&loading=async`;
    script.async = true;
    script.defer = true;
    script.onload = () => window.google?.maps
      ? resolve(window.google.maps)
      : reject(new Error('Google Maps loaded without its JavaScript API.'));
    script.onerror = () => reject(new Error('Google Maps JavaScript API could not be loaded.'));
    document.head.appendChild(script);
  });
  return googleMapsApiPromise;
}
async function renderGoogleMap() {
  const element = document.getElementById('interactive-map');
  if (!element) return;
  if (googleMap?.getDiv() === element || leafletMap?.getContainer() === element) return;
  const provider = document.getElementById('map-provider');
  const city = currentCity();
  try {
    const response = await fetch(`${API_BASE}/api/maps/config`);
    const config = await response.json().catch(() => ({}));
    if (!response.ok) throw new Error(`Map configuration request failed (${response.status}).`);
    if (!element.isConnected) return;
    if (!config.configured || !config.api_key) {
      if (provider) provider.textContent = `OpenStreetMap fallback · Google Maps key not configured · ${state.activeCity}`;
      renderLeafletMap(element);
      return;
    }
    const maps = await loadGoogleMapsApi(config.api_key);
    if (!element.isConnected) return;
    if (provider) provider.textContent = `Google Maps · ${state.activeCity}`;
    googleMap = new maps.Map(element, {
      center: { lat: city.lat, lng: city.lon },
      zoom: 12,
      mapTypeControl: false,
      streetViewControl: false,
      clickableIcons: false
    });
    const infoWindow = new maps.InfoWindow();
    const centerMarker = new maps.Marker({
      map: googleMap,
      position: { lat: city.lat, lng: city.lon },
      title: `Selected city center · ${state.activeCity}`
    });
    googleMapMarkers.push(centerMarker);
    for (const group of nearbyGroups) {
      if (mapCategory !== 'all' && group.category !== mapCategory) continue;
      const color = markerColors[group.category] || markerColors.other;
      const marker = new maps.Marker({
        map: googleMap,
        position: { lat: group.latitude, lng: group.longitude },
        title: `${categoryLabel(group.category)} · ${group.report_count} unverified reports`,
        icon: {
          path: maps.SymbolPath.CIRCLE,
          scale: 8,
          fillColor: color,
          fillOpacity: 0.75,
          strokeColor: color,
          strokeWeight: 1
        }
      });
      marker.addListener('click', () => {
        infoWindow.setContent(`${escapeHTML(categoryLabel(group.category))}: ${group.report_count} unverified citizen report(s). Approximate area only.`);
        infoWindow.open({ map: googleMap, anchor: marker });
      });
      googleMapMarkers.push(marker);
    }
  } catch (error) {
    if (!element.isConnected) return;
    const reason = error instanceof Error ? error.message : 'Google Maps is unavailable.';
    if (provider) provider.textContent = `${reason} Showing OpenStreetMap fallback · ${state.activeCity}`;
    renderLeafletMap(element);
  }
}
mapPage = ((previous) => () => `${previous()}<section class="card" style="margin-top:14px"><form id="map-search-form" class="chat-compose"><input name="query" required minlength="2" placeholder="Search Indian locations" aria-label="Search Indian locations"/><button class="btn" type="submit">Search</button></form>${locationSuggestions()}<p class="weather-attribution">${nearbyGroups.length ? `${nearbyGroups.reduce((total, group) => total + group.report_count, 0)} unverified reports within 10 km` : 'No citizen reports within 10 km.'}</p></section>`)(mapPage);
reportPage = function () {
  const location = state.selectedLocation;
  const reportRows = myReports.map(report => `<article class="complaint-row"><div><span class="complaint-id">#${report.id} · ${escapeHTML(report.created_at)}</span><strong>${escapeHTML(categoryLabel(report.category))} · ${escapeHTML(report.city || '')}</strong><p>${escapeHTML(report.description)}</p></div><span class="badge">${escapeHTML(report.status.replaceAll('_',' '))}</span></article>`).join('');
  return `${heading('CITIZEN REPORTING',t('report'),'Share an observed water-related issue. New reports are unverified.')}${!authToken ? '<div class="demo-banner">Sign in through My profile to submit and track reports.</div>' : ''}<div class="grid two-col" style="margin-top:15px"><form id="citizen-report-form" class="card form-grid"><div class="field"><label>Category</label><select name="category" required>${reportCategories.map(category => `<option value="${category}">${categoryLabel(category)}</option>`).join('')}</select></div><div class="field"><label>Reported severity</label><select name="severity"><option value="low">Low</option><option value="moderate">Moderate</option><option value="high">High</option><option value="very_high">Very high</option></select></div><div class="field full"><label>Description</label><textarea name="description" required minlength="10" maxlength="2000" placeholder="Describe what you observed, without private address details"></textarea></div><div class="field"><label>State</label><input name="state" required maxlength="120" value="${escapeHTML(location?.state || '')}"/></div><div class="field"><label>District</label><input name="district" required maxlength="120" value="${escapeHTML(location?.district || '')}"/></div><div class="field"><label>City</label><input name="city" required maxlength="160" value="${escapeHTML(location?.name || '')}"/></div><div class="field"><label>Latitude</label><input name="latitude" type="number" step="any" min="-90" max="90" required value="${location?.latitude ?? ''}"/></div><div class="field"><label>Longitude</label><input name="longitude" type="number" step="any" min="-180" max="180" required value="${location?.longitude ?? ''}"/></div><div class="field full"><button class="btn btn-outline" type="button" data-action="report-geolocate">Use browser location</button><span class="field-help">Or select a city on the Home search and edit coordinates manually.</span></div><div class="field full"><button class="btn" type="submit" ${!authToken || reportBusy ? 'disabled' : ''}>${reportBusy ? 'Submitting...' : 'Submit report'}</button></div>${reportMessage ? `<p class="field full" role="status">${escapeHTML(reportMessage)}</p>` : ''}</form><section class="card"><div class="section-row"><h2>My reports</h2><span class="badge gray">${myReports.length}</span></div>${authToken ? (reportRows || '<div class="empty-state">No reports submitted yet.</div>') : '<div class="empty-state">Sign in to view your reports.</div>'}</section></div>`;
};
function agentsPage() {
  const cards = agentCatalog.map(agent => {
    const isBusy = agentBusy.has(agent.id);
    const output = agentOutputs[agent.id];
    const history = agentHistories[agent.id];
    const payload = agentPayloads[agent.id] || JSON.stringify(agentInput(agent.id), null, 2);
    const brainLabel = agent.brain?.configured
      ? `Gemini brain configured · ${escapeHTML(agent.brain.model)}`
      : 'Gemini key not configured · local specialist mode';
    const properties = agent.input_schema?.properties || {};
    const inputFields = Object.entries(properties).map(([name, schema]) =>
      `<li><code>${escapeHTML(name)}</code>${schema.description ? ` — ${escapeHTML(schema.description)}` : ''}${agent.input_schema.required?.includes(name) ? ' (required)' : ''}</li>`
    ).join('');
    const imageUpload = agent.id === 'vision'
      ? '<label for="agent-image-vision">Image for Gemini Vision</label><input id="agent-image-vision" type="file" accept="image/jpeg,image/png,image/webp" data-agent-image="vision"/><small>The image is sent to Gemini for analysis and is not saved by this app.</small>'
      : '';
    return `<article class="card agent-row"><span class="agent-chip-icon">${icon('activity')}</span>
      <div><strong>${escapeHTML(agent.name)}</strong><small>${escapeHTML(agent.description)}</small>
        <small>${escapeHTML(agent.status_note || agent.status)}</small><small>${brainLabel}</small>
        <small>Tools: ${escapeHTML(agent.tools.join(', '))}</small>
        <small>Runs ${agent.statistics?.total ?? 0} · success ${agent.statistics?.succeeded ?? 0} · failures ${agent.statistics?.failed ?? 0}</small>
      </div>
      <div class="agent-independent"><details><summary>Configure & run this agent alone</summary>
        <ul class="agent-input-fields">${inputFields}</ul>
        <form data-agent-form="${escapeHTML(agent.id)}">
          ${imageUpload}
          <label for="agent-input-${escapeHTML(agent.id)}">This agent's JSON input</label>
          <textarea id="agent-input-${escapeHTML(agent.id)}" name="payload" rows="8" spellcheck="false" data-agent-payload="${escapeHTML(agent.id)}">${escapeHTML(payload)}</textarea>
          <div class="agent-actions"><button class="btn btn-soft" type="submit" ${isBusy ? 'disabled' : ''}>${isBusy ? 'Running…' : `Run ${escapeHTML(agent.name)} only`}</button>
            <button class="btn btn-outline" type="button" data-agent-history="${escapeHTML(agent.id)}">Execution history</button>
          </div>
        </form>
      </details>
      ${output ? `<section class="agent-run-output"><strong>Latest result</strong>${output.error ? `<p role="alert">${escapeHTML(output.error)}</p>` : `<pre class="agent-output">${escapeHTML(JSON.stringify(output.result, null, 2))}</pre>`}</section>` : ''}
      ${history ? `<section class="agent-run-output"><strong>Recent redacted runs</strong><pre class="agent-output">${escapeHTML(JSON.stringify(history, null, 2))}</pre></section>` : ''}
      </div></article>`;
  }).join('');
  const workflow = workflowOutput ? `<pre class="agent-output" role="status">${escapeHTML(JSON.stringify(workflowOutput, null, 2))}</pre>` : '';
  return `${heading('INDEPENDENT SPECIALISTS','AI Agents & Command Center','Each specialist has its own input contract, execution button, output and history. Running one does not invoke the others.')}${demoNote()}${agentCatalogError ? `<div class="chat-error" role="alert">${escapeHTML(agentCatalogError)}</div>` : ''}<section class="card" style="margin-top:14px"><div class="section-row"><h2>Optional multi-agent workflow</h2><span class="badge">LangGraph</span></div><p class="subtitle">This separate workflow runs several selected specialists; individual agent runs above remain independent.</p><form id="workflow-form" class="chat-compose"><input name="message" minlength="2" maxlength="2000" placeholder="Ask a weather, risk, route, or emergency-preparedness question" required ${workflowBusy ? 'disabled' : ''}/><button class="btn" type="submit" ${workflowBusy ? 'disabled' : ''}>${workflowBusy ? 'Running…' : 'Run workflow'}</button></form>${workflow}</section><div class="agent-list" style="margin-top:14px">${cards || '<section class="card">Loading backend agent catalog…</section>'}</div>`;
}
const pages = { overview, map: mapPage, alerts: alertsPage, report: reportPage, assistant: assistantPage, agents: agentsPage, profile: profilePage, admin: adminPage };
function render() {
  if (leafletMap) { leafletMap.remove(); leafletMap = null; }
  for (const marker of googleMapMarkers) marker.setMap(null);
  googleMapMarkers = [];
  googleMap = null;
  document.documentElement.lang = state.profile.language === 'hi' ? 'hi' : 'en';
  document.getElementById('app').innerHTML = `<div class="app-shell">${sidebar()}<main class="main">${topbar()}<div class="page-enter">${(pages[state.view] || overview)()}</div></main></div><nav class="mobile-nav" aria-label="Mobile navigation">${[navItems[0],navItems[1],navItems[2],navItems[3],navItems[4]].map(item => navButton(item,true)).join('')}</nav>`;
  const chatWindow = document.getElementById('chat-window');
  if (chatWindow) chatWindow.scrollTop = chatWindow.scrollHeight;
  if (document.getElementById('interactive-map')) setTimeout(renderGoogleMap, 0);
}
let toastTimer;
function toast(message) {
  const el = document.getElementById('toast');
  el.textContent = message;
  el.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.classList.remove('show'), 3000);
}
function setView(view) {
  if (view === 'admin' && authUser?.role !== 'administrator') {
    toast('Admin access requires an authenticated administrator account.');
    return;
  }
  state.view = view;
  persist();
  render();
  if (view === 'report') loadMyReports();
  if (view === 'profile' && authToken) loadSavedLocations();
  if (view === 'agents') loadAgents();
  window.scrollTo({ top: 0, behavior: 'smooth' });
}
function loadAgents() {
  fetch(`${API_BASE}/api/agents`)
    .then(async response => {
      const body = await response.json().catch(() => ({}));
      if (!response.ok) throw new Error(body.detail || `Agent catalog request failed (${response.status}).`);
      agentCatalog = Array.isArray(body.agents) ? body.agents : [];
      agentCatalogError = '';
    })
    .catch(error => { agentCatalogError = error.message || 'Agent catalog unavailable.'; })
    .finally(() => { if (state.view === 'agents') render(); });
}
function agentInput(agentId) {
  const locationId = typeof state.selectedLocation?.id === 'string' ? state.selectedLocation.id : 'guwahati';
  const shared = { city: state.activeCity, scenario: state.scenario };
  const question = 'How should I prepare for the selected flood and waterlogging demo scenario?';
  const inputs = {
    'citizen-profile': { profile: {}, preferences: {}, saved_locations: [state.activeCity] },
    'user-guide': { question: 'How do I find local risk and preparedness guidance?' },
    assistant: { message: 'What is the current weather and flood risk?', location_id: locationId, scenario: state.scenario },
    weather: shared,
    'flood-prediction': shared,
    'analytics-recovery': { reports: [], location: state.activeCity },
    'medical-help': { question, ...shared },
    'report-verification': { report: { category: 'waterlogging', description: 'Demo report for agent self-check', latitude: state.selectedLocation.latitude, longitude: state.selectedLocation.longitude, created_at: new Date().toISOString() } },
    'safe-route-planning': { location_id: locationId, scenario: state.scenario, destination: 'shelter' },
    'risk-assessment': shared,
    notification: { ...shared, notifications_enabled: true },
    resources: { city: state.activeCity, category: null },
    vision: { filename: 'select-an-image.png', content_type: 'image/png', size_bytes: 1 },
    'citizen-chatbot': { message: 'How can I stay safe from floodwater?', language: state.profile.language },
    'emergency-rescue': { request: question, location_id: locationId, scenario: state.scenario }
  };
  return inputs[agentId] || {};
}
async function setVisionImage(file) {
  if (!file) return;
  if (file.size < 1 || file.size > 5 * 1024 * 1024) {
    agentOutputs.vision = { error: 'Choose an image no larger than 5 MiB.' };
    render();
    return;
  }
  try {
    const bytes = new Uint8Array(await file.arrayBuffer());
    let binary = '';
    for (let offset = 0; offset < bytes.length; offset += 0x8000) {
      binary += String.fromCharCode(...bytes.subarray(offset, Math.min(offset + 0x8000, bytes.length)));
    }
    const payload = JSON.parse(agentPayloads.vision || JSON.stringify(agentInput('vision')));
    payload.filename = file.name;
    payload.content_type = file.type;
    payload.size_bytes = file.size;
    payload.image_base64 = btoa(binary);
    agentPayloads.vision = JSON.stringify(payload, null, 2);
    delete agentOutputs.vision;
    render();
  } catch (error) {
    agentOutputs.vision = { error: error.message || 'Could not read the selected image.' };
    render();
  }
}
async function runAgent(agentId, payload) {
  if (agentBusy.has(agentId)) return;
  agentBusy.add(agentId);
  render();
  try {
    const response = await fetch(`${API_BASE}/api/agents/${encodeURIComponent(agentId)}/run`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });
    const body = await response.json().catch(() => ({}));
    if (!response.ok) {
      const detail = typeof body.detail === 'string' ? body.detail : JSON.stringify(body.detail || {});
      throw new Error(detail || `Agent execution failed (${response.status}).`);
    }
    agentOutputs[agentId] = { result: body };
  } catch (error) {
    agentOutputs[agentId] = { error: error.message || 'Agent execution failed.' };
  } finally {
    agentBusy.delete(agentId);
    loadAgents();
    render();
  }
}
async function loadAgentHistory(agentId) {
  try {
    const response = await fetch(`${API_BASE}/api/agents/${encodeURIComponent(agentId)}/history?limit=20`);
    const body = await response.json().catch(() => ({}));
    if (!response.ok) throw new Error(body.detail || `Could not load agent history (${response.status}).`);
    agentHistories[agentId] = body.executions || [];
  } catch (error) {
    agentHistories[agentId] = { error: error.message || 'Could not load agent history.' };
  }
  render();
}
async function runWorkflow(message) {
  workflowBusy = true;
  workflowOutput = null;
  render();
  try {
    const response = await fetch(`${API_BASE}/api/workflows/run`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message, location_id: state.selectedLocation?.id || 'guwahati', scenario: state.scenario, language: state.profile.language })
    });
    const body = await response.json().catch(() => ({}));
    if (!response.ok) throw new Error(typeof body.detail === 'string' ? body.detail : `Workflow failed (${response.status}).`);
    workflowOutput = body;
  } catch (error) {
    workflowOutput = { status: 'failed', error: error.message || 'Workflow failed.' };
  } finally {
    workflowBusy = false;
    render();
  }
}
function routeMessage(raw) {
  const text = raw.toLowerCase();
  if (/(medical|injur|hurt|doctor|health|medicine)/.test(text)) return 'Medical Help Agent';
  if (/(rescue|trapped|emergency|food|water|shelter)/.test(text)) return 'Emergency Rescue & Resource Agent';
  if (/(rain|weather|flood|waterlog|risk|forecast)/.test(text)) return 'Weather & Flood Prediction Agent';
  if (/(report|complaint|drain|road|photo|picture)/.test(text)) return 'Report Verification Agent';
  if (/(profile|location|language|contact)/.test(text)) return 'Citizen Profile Agent';
  return 'Assistant Agent';
}
function replyFor(raw, agent) {
  const text = raw.toLowerCase();
  if (agent === 'Medical Help Agent') return 'I can share general safety guidance only. Please contact a qualified medical professional for care; this demo cannot assess symptoms or prescribe medicine. If someone is in immediate danger, contact local emergency services.';
  if (agent === 'Emergency Rescue & Resource Agent') return 'If you are in immediate danger, call your local emergency services now and move to higher ground if it is safe. Avoid walking or driving through floodwater. This demo cannot locate verified shelters or dispatch rescue.';
  if (agent === 'Weather & Flood Prediction Agent') return `The ${state.activeCity} weather view contains illustrative demo values only (${currentCity().rain} demo rainfall). It is not a forecast or official warning. Check your local meteorological and disaster-management authorities for current information.`;
  if (agent === 'Report Verification Agent') return 'To log a demo issue, open “Report an issue,” choose a category, describe what you observed, and add an area or landmark. Reports remain in this browser; no authority receives them.';
  if (agent === 'Citizen Profile Agent') return 'Open “My profile” to edit the local demo profile, select English or Hindi, and manage saved demo cities. Your changes are stored only in this browser.';
  if (/prepare|ready|kit|bag/.test(text)) return 'A general preparedness step: keep drinking water, essential medicines, a torch, charged phone, power bank, and important documents in a ready-to-carry bag. Follow official local guidance.';
  return 'I can help explain this demo, show how to submit a community report, or share general flood-preparedness tips. Demo data is not live, and I cannot confirm current conditions. What would you like to do?';
}
function runSearch(raw) {
  const query = String(raw || '').trim();
  const text = query.toLowerCase();
  const matchedCity = Object.keys(cities).find(city => text.includes(city.toLowerCase()));
  if (matchedCity) { state.activeCity = matchedCity; state.profile.city = matchedCity; }
  let destination = 'assistant';
  if (/(map|city|location|route)/.test(text)) destination = 'map';
  else if (/(alert|notification|rain|weather|warning)/.test(text)) destination = 'alerts';
  else if (/(report|complaint|drain|road|waterlog)/.test(text)) destination = 'report';
  else if (/(profile|account|language|contact)/.test(text)) destination = 'profile';
  else if (/(admin|dashboard)/.test(text)) destination = 'admin';
  persist();
  setView(destination);
  toast(`Search routed to ${destination === 'assistant' ? 'the AI assistant' : destination}.`);
}
async function submitAuthForm(form) {
  const data = new FormData(form);
  authBusy = true;
  authMessage = '';
  render();
  try {
    const isRegister = form.id === 'auth-register-form';
    const payload = Object.fromEntries(data.entries());
    const response = await fetch(`${BACKEND_API_BASE}/api/auth/${isRegister ? 'register' : 'login'}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });
    const body = await response.json().catch(() => ({}));
    if (!response.ok) throw new Error(body.detail || `Authentication request failed (${response.status}).`);
    if (isRegister) {
      authMode = 'login';
      authMessage = 'Account created. Sign in to continue.';
    } else {
      if (!body.access_token || !body.user) throw new Error('The login response was incomplete.');
      authToken = body.access_token;
      authUser = body.user;
      authMessage = '';
    }
  } catch (error) {
    authMessage = error.message || 'Authentication failed. Please try again.';
  } finally {
    authBusy = false;
    persist();
    render();
    if (authToken) {
      loadSavedLocations();
      loadMyReports();
    }
  }
}
async function saveAuthenticatedLocation(form) {
  const data = new FormData(form);
  const city = cities[String(data.get('city'))];
  if (!authToken || !city) return;
  authBusy = true;
  authMessage = '';
  render();
  try {
    const response = await fetch(`${BACKEND_API_BASE}/api/profile/locations`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${authToken}` },
      body: JSON.stringify({
        name: String(data.get('name')).trim(),
        state: city.area,
        latitude: city.lat,
        longitude: city.lon
      })
    });
    const body = await response.json().catch(() => ({}));
    if (!response.ok) throw new Error(body.detail || `Could not save location (${response.status}).`);
    savedLocations.push(body);
    authMessage = '';
    toast(`${body.name} saved to your account.`);
  } catch (error) {
    authMessage = error.message || 'Could not save this location.';
  } finally {
    authBusy = false;
    render();
  }
}
async function changeAuthenticatedPassword(form) {
  if (!authToken) return;
  const payload = Object.fromEntries(new FormData(form).entries());
  authBusy = true;
  authMessage = '';
  render();
  try {
    const response = await fetch(`${BACKEND_API_BASE}/api/auth/change-password`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${authToken}` },
      body: JSON.stringify(payload)
    });
    const body = await response.json().catch(() => ({}));
    if (!response.ok) throw new Error(body.detail || `Password update failed (${response.status}).`);
    authToken = null;
    authUser = null;
    savedLocations = [];
    myReports = [];
    authMode = 'login';
    authMessage = 'Password changed. Sign in again with your new password.';
  } catch (error) {
    authMessage = error.message || 'Password update failed.';
  } finally {
    authBusy = false;
    render();
  }
}
async function logoutAuthenticatedUser() {
  authBusy = true;
  render();
  try {
    if (authToken) await fetch(`${BACKEND_API_BASE}/api/auth/logout`, { method: 'POST', headers: { Authorization: `Bearer ${authToken}` } });
  } finally {
    authToken = null;
    authUser = null;
    savedLocations = [];
    myReports = [];
    authBusy = false;
    authMode = 'login';
    authMessage = 'You have been signed out.';
    render();
  }
}
document.addEventListener('click', event => {
  const target = event.target.closest('[data-view],[data-action],[data-filter],[data-search],[data-location-index],[data-auth-mode],[data-agent-history]');
  if (!target) return;
  if (target.dataset.agentHistory) { loadAgentHistory(target.dataset.agentHistory); return; }
  if (target.dataset.view) { event.preventDefault(); setView(target.dataset.view); return; }
  if (target.dataset.filter) { state.notificationFilter = target.dataset.filter; render(); return; }
  if (target.dataset.search) { runSearch(target.dataset.search); return; }
  if (target.dataset.authMode) { authMode = target.dataset.authMode; authMessage = ''; render(); return; }
  if (target.dataset.locationIndex !== undefined) {
    const selected = state.locationSearch.results[Number(target.dataset.locationIndex)];
    if (selected) selectLocation(selected);
    return;
  }
  const action = target.dataset.action;
  if (action === 'read') { const item = state.notifications.find(entry => entry.id === target.dataset.id); if (item) item.read = true; persist(); render(); }
  if (action === 'mark-all') { state.notifications.forEach(item => { item.read = true; }); persist(); render(); toast('All demo notifications marked as read.'); }
  if (action === 'set-city') {
    const saved = state.locations.find(location => location.city === target.dataset.city);
    if (saved) selectLocation(saved);
  }
  if (action === 'remove-location') { const index = Number(target.dataset.index); if (index > 0) { state.locations.splice(index, 1); persist(); render(); toast('Saved location removed.'); } }
  if (action === 'auth') { state.auth = !state.auth; persist(); render(); toast(state.auth ? 'Local demo session started.' : 'Local demo session ended.'); }
  if (action === 'use-saved-location') {
    const location = savedLocations.find(item => item.id === Number(target.dataset.id));
    if (location) selectLocation({
      name: location.name,
      state: location.state,
      district: location.district,
      latitude: Number(location.latitude),
      longitude: Number(location.longitude)
    });
  }
  if (action === 'delete-saved-location') {
    const location = savedLocations.find(item => item.id === Number(target.dataset.id));
    if (!location || !authToken) return;
    fetch(`${BACKEND_API_BASE}/api/profile/locations/${location.id}`, {
      method: 'DELETE',
      headers: { Authorization: `Bearer ${authToken}` }
    }).then(async response => {
      if (!response.ok) {
        const body = await response.json().catch(() => ({}));
        throw new Error(body.detail || `Could not delete location (${response.status}).`);
      }
      savedLocations = savedLocations.filter(item => item.id !== location.id);
      authMessage = '';
      render();
    }).catch(error => {
      authMessage = error.message || 'Could not delete saved location.';
      render();
    });
  }
  if (action === 'clear-data') {
    const confirmed = window.confirm('Clear saved profile, reports, notifications and locations from this browser? This cannot be undone.');
    if (confirmed) { localStorage.removeItem(storageKey); state = structuredClone(initialState); render(); toast('Local demo data cleared.'); }
  }
  if (action === 'voice') {
    const Recognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!Recognition) { toast('Voice recognition is not available in this browser. You can type your question.'); return; }
    const recognition = new Recognition();
    recognition.lang = state.profile.language === 'hi' ? 'hi-IN' : 'en-IN';
    recognition.onresult = result => { const input = document.querySelector('#chat-form [name="message"]'); input.value = result.results[0][0].transcript; input.focus(); };
    recognition.onerror = error => toast(`Voice input stopped: ${error.error}.`);
    recognition.start();
  }
  if (action === 'auth-password-toggle') {
    const input = document.getElementById(target.dataset.target);
    if (input) { input.type = input.type === 'password' ? 'text' : 'password'; target.setAttribute('aria-label', input.type === 'password' ? 'Show password' : 'Hide password'); }
  }
  if (action === 'auth-logout') logoutAuthenticatedUser();
  if (action === 'report-geolocate') {
    if (!navigator.geolocation) { reportMessage = 'Browser geolocation is unavailable.'; render(); return; }
    navigator.geolocation.getCurrentPosition(position => {
      const form = document.getElementById('citizen-report-form');
      if (!form) return;
      form.elements.latitude.value = position.coords.latitude;
      form.elements.longitude.value = position.coords.longitude;
      reportMessage = 'Coordinates filled. Confirm state, district and city before submitting.';
      const status = form.querySelector('[role="status"]');
      if (status) status.textContent = reportMessage;
    }, () => { reportMessage = 'Location permission was denied or unavailable.'; render(); }, { enableHighAccuracy: false, timeout: 10000 });
  }
  if (action === 'menu') toast('Use the navigation bar at the bottom of the screen.');
});
document.addEventListener('input', event => {
  const target = event.target;
  if (target.dataset.agentPayload) {
    agentPayloads[target.dataset.agentPayload] = target.value;
    return;
  }
  if (target.matches('#search-form [name="query"]')) {
    state.locationSearch.query = target.value;
    queueLocationSearch(target.value);
  }
});
document.addEventListener('change', event => {
  const target = event.target;
  if (target.dataset.agentImage === 'vision') {
    setVisionImage(target.files?.[0]);
    return;
  }
  if (target.dataset.change === 'language') { state.profile.language = target.value; persist(); render(); }
  if (target.dataset.change === 'scenario') {
    state.scenario = target.value;
    persist();
    loadWeather(state.selectedLocation);
  }
  if (target.dataset.change === 'city') {
    const city = cities[target.value];
    if (city) selectLocation({ name: target.value, state: city.area, latitude: city.lat, longitude: city.lon });
  }
  if (target.dataset.status) {
    const complaint = state.complaints.find(item => item.id === target.dataset.status);
    if (complaint) { complaint.status = target.value; persist(); render(); toast(`Demo report ${complaint.id} updated.`); }
  }
  if (target.id === 'map-category') { mapCategory = target.value; render(); }
});
async function sendChatMessage(message) {
  const history = state.chat
    .filter(item => item.role === 'user' || item.role === 'assistant')
    .slice(-10)
    .map(item => ({ role: item.role, content: item.text }));
  const location = state.selectedLocation;
  state.chat.push({ role: 'user', text: message });
  state.chatSending = true;
  state.chatError = '';
  persist();
  render();
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 45000);
  try {
    const response = await fetch(`${CHAT_API_BASE}/api/chat`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      signal: controller.signal,
      body: JSON.stringify({
        message,
        language: state.profile.language === 'hi' ? 'hi' : 'en',
        history,
        ...(location ? { latitude: location.latitude, longitude: location.longitude } : {})
      })
    });
    const payload = await response.json().catch(() => ({}));
    if (!response.ok) throw new Error(payload.detail || `Assistant request failed (${response.status}).`);
    if (!payload.success || typeof payload.reply !== 'string' || !payload.reply.trim()) throw new Error('The assistant returned an empty response.');
    state.chat.push({ role: 'assistant', text: payload.reply.trim() });
  } catch (error) {
    state.chatError = error.name === 'AbortError'
      ? 'The assistant request timed out. Please try again.'
      : (error.message || 'The Gemini assistant is unavailable right now. Please try again.');
  } finally {
    clearTimeout(timeout);
    state.chatSending = false;
    state.chat = state.chat.slice(-30);
    persist();
    render();
  }
}
document.addEventListener('submit', event => {
  const form = event.target;
  if (!(form instanceof HTMLFormElement)) return;
  event.preventDefault();
  const data = new FormData(form);
  if (form.dataset.agentForm) {
    const agentId = form.dataset.agentForm;
    const rawPayload = String(data.get('payload') || '');
    agentPayloads[agentId] = rawPayload;
    try {
      const payload = JSON.parse(rawPayload);
      if (!payload || Array.isArray(payload) || typeof payload !== 'object') {
        throw new Error('Agent input must be a JSON object.');
      }
      runAgent(agentId, payload);
    } catch (error) {
      agentOutputs[agentId] = { error: error.message || 'Invalid JSON input.' };
      render();
    }
    return;
  }
  if (form.id === 'map-search-form') { searchLocations(data.get('query')); return; }
  if (form.id === 'workflow-form') {
    const message = String(data.get('message') || '').trim();
    if (message && !workflowBusy) runWorkflow(message);
    return;
  }
  if (form.id === 'citizen-report-form') {
    if (!authToken) { reportMessage = 'Sign in before submitting.'; render(); return; }
    const payload = Object.fromEntries(data.entries());
    payload.latitude = Number(payload.latitude);
    payload.longitude = Number(payload.longitude);
    reportBusy = true;
    reportMessage = '';
    render();
    fetch(`${BACKEND_API_BASE}/api/reports`, { method: 'POST', headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${authToken}` }, body: JSON.stringify(payload) })
      .then(async response => { const result = await response.json().catch(() => ({})); if (!response.ok) throw new Error(typeof result.detail === 'string' ? result.detail : `Submission failed (${response.status}).`); reportMessage = `Report #${result.id} submitted. Status: ${result.status}.`; await loadMyReports(); await loadNearby(); })
      .catch(error => { reportMessage = error.message || 'Report submission failed.'; })
      .finally(() => { reportBusy = false; render(); });
    return;
  }
  if (form.id === 'auth-register-form' || form.id === 'auth-login-form') {
    submitAuthForm(form);
    return;
  }
  if (form.id === 'search-form') {
    const query = String(data.get('query') || '').trim();
    if (state.locationSearch.query.toLowerCase() === query.toLowerCase() && state.locationSearch.results.length) selectLocation(state.locationSearch.results[0]);
    else searchLocations(query);
    return;
  }
  if (form.id === 'complaint-form') {
    const files = Array.from(form.elements.evidence.files || []).map(file => file.name).slice(0, 5);
    const complaint = {
      id: `WK-${String(Date.now()).slice(-6)}`, category: data.get('category'), area: String(data.get('area')).trim(),
      description: String(data.get('description')).trim(), status: 'Submitted', created: 'Just now', files
    };
    state.complaints.unshift(complaint);
    state.notifications.unshift({ id: `n-${Date.now()}`, title: `Report received · ${complaint.id}`, message: `Your local demo report for ${complaint.area} was saved in this browser. It has not been sent to an authority.`, severity: 'Info', time: 'Just now', read: false });
    persist(); setView('report'); toast(`Demo report ${complaint.id} saved on this device.`);
  }
  if (form.id === 'profile-form') {
    state.profile.name = String(data.get('name')).trim();
    state.profile.email = String(data.get('email')).trim();
    state.profile.phone = String(data.get('phone')).trim();
    state.profile.emergency = String(data.get('emergency')).trim();
    state.profile.language = String(data.get('language'));
    state.profile.city = String(data.get('city'));
    state.activeCity = state.profile.city;
    persist(); render(); toast('Local demo profile saved.');
  }
  if (form.id === 'auth-profile-form') {
    if (!authToken) { authMessage = 'Please sign in again.'; render(); return; }
    const payload = Object.fromEntries(data.entries());
    authBusy = true;
    authMessage = '';
    render();
    fetch(`${BACKEND_API_BASE}/api/profile`, {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${authToken}` },
      body: JSON.stringify(payload)
    }).then(async response => {
      const body = await response.json().catch(() => ({}));
      if (!response.ok) {
        if (response.status === 401) { authToken = null; authUser = null; }
        throw new Error(body.detail || `Profile update failed (${response.status}).`);
      }
      authUser = body;
      authMessage = 'Profile saved.';
    }).catch(error => {
      authMessage = error.message || 'Profile update failed. Please try again.';
    }).finally(() => {
      authBusy = false;
      persist();
      render();
    });
    return;
  }
  if (form.id === 'saved-location-form') {
    saveAuthenticatedLocation(form);
    return;
  }
  if (form.id === 'change-password-form') {
    changeAuthenticatedPassword(form);
    return;
  }
  if (form.id === 'location-form') {
    const city = String(data.get('city'));
    if (!state.locations.some(location => location.city === city)) {
      state.locations.push({ city, area: cities[city].area, lat: cities[city].lat, lon: cities[city].lon });
      persist(); render(); toast(`${city} added to saved demo locations.`);
    } else toast(`${city} is already saved.`);
  }
  if (form.id === 'notice-form') {
    state.notifications.unshift({ id: `n-${Date.now()}`, title: String(data.get('title')).trim(), message: String(data.get('message')).trim(), severity: String(data.get('severity')), time: 'Just now', read: false });
    persist(); render(); toast('Demo notice added to local notification history.');
  }
  if (form.id === 'chat-form') {
    const message = String(data.get('message')).trim();
    if (!message) return;
    if (state.chatSending) return;
    sendChatMessage(message);
  }
});
render();
if (state.selectedLocation) loadWeather(state.selectedLocation);
