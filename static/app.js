const NAV = {
  student: [
    { section: 'Your workspace', items: [['overview','Overview','home'],['team','My team','users'],['progress','Project progress','chart']] },
    { section: 'Mentor & reviews', items: [['availability','Mentor availability','calendar'],['reviews','Review requests','check']] },
    { section: 'Stay connected', items: [['feedback','Feedback history','message'],['messages','Messages & updates','chat'],['deadlines','Deadlines','flag']] },
    { section: 'Account', items: [['profile','Profile settings','settings']] }
  ],
  mentor: [
    { section: 'Your workspace', items: [['overview','Overview','home'],['teams','Assigned teams','users'],['monitoring','Progress monitoring','chart']] },
    { section: 'Mentor tools', items: [['availability','Availability','calendar'],['reviews','Review requests','check'],['feedback','Feedback management','message']] },
    { section: 'Stay connected', items: [['messages','Messages & notices','chat'],['deadlines','Deadlines','flag']] },
    { section: 'Account', items: [['profile','Profile settings','settings']] }
  ]
};

const TITLES = {
  overview: 'Overview', team: 'My team', progress: 'Project progress', availability: 'Availability',
  reviews: 'Review requests', feedback: 'Feedback history', messages: 'Messages & updates',
  deadlines: 'Deadlines', profile: 'Profile settings', teams: 'Assigned teams', monitoring: 'Progress monitoring'
};

const ICONS = {
  home: '<path d="m3 10 9-7 9 7v10a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1V10Z"/>',
  users: '<path d="M16 20v-1.5a4 4 0 0 0-4-4H7a4 4 0 0 0-4 4V20M9.5 10.5a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7ZM17 4a3.5 3.5 0 0 1 0 6.8M17 14.5a4 4 0 0 1 4 4V20"/>',
  chart: '<path d="M4 19V5M4 19h17M8 15l3.5-4 3 2 5.5-7"/><path d="M16 6h4v4"/>',
  calendar: '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 10h18M8 14h.01M12 14h.01M16 14h.01M8 17h.01"/>',
  check: '<path d="M21 12a9 9 0 1 1-5.6-8.35"/><path d="m8.5 11.5 3.2 3.2L21 5"/>',
  message: '<path d="M20 11.5a7.5 7.5 0 0 1-7.5 7.5H5l-2 2v-9.5A7.5 7.5 0 0 1 10.5 4H12"/><path d="M17 3v7M13.5 6.5h7"/>',
  chat: '<path d="M21 11.5a7.5 7.5 0 0 1-8 7.5 8.5 8.5 0 0 1-3.5-.8L3 20l1.7-5.5A7.4 7.4 0 0 1 4 11.5 7.5 7.5 0 0 1 12 4a7.5 7.5 0 0 1 9 7.5Z"/><path d="M8 12h.01M12 12h.01M16 12h.01"/>',
  flag: '<path d="M5 21V5M5 5c5-4 9 4 14 0v10c-5 4-9-4-14 0"/>',
  settings: '<circle cx="12" cy="12" r="3"/><path d="m19.4 15 .1.1a1.8 1.8 0 1 1-2.5 2.5l-.1-.1a1.8 1.8 0 0 0-3 .9v.2a1.8 1.8 0 1 1-3.6 0v-.2a1.8 1.8 0 0 0-3-.9l-.1.1a1.8 1.8 0 1 1-2.5-2.5l.1-.1a1.8 1.8 0 0 0-.9-3h-.2a1.8 1.8 0 1 1 0-3.6h.2a1.8 1.8 0 0 0 .9-3l-.1-.1a1.8 1.8 0 1 1 2.5-2.5l.1.1a1.8 1.8 0 0 0 3-.9v-.2a1.8 1.8 0 1 1 3.6 0v.2a1.8 1.8 0 0 0 3 .9l.1-.1a1.8 1.8 0 1 1 2.5 2.5l-.1.1a1.8 1.8 0 0 0 .9 3h.2a1.8 1.8 0 1 1 0 3.6h-.2a1.8 1.8 0 0 0-.9 3Z"/>',
  phone: '<path d="M21 16.5v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.4 19.4 0 0 1-6-6A19.8 19.8 0 0 1 1.1 3.7 2 2 0 0 1 3.1 1.5h3a2 2 0 0 1 2 1.7c.1 1 .4 2 .7 2.9a2 2 0 0 1-.5 2.1L7 9.5a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.9.6 2.9.7a2 2 0 0 1 1.7 2.1Z"/>',
  mail: '<rect x="2.5" y="4" width="19" height="16" rx="2"/><path d="m3 6 9 7 9-7"/>',
  alert: '<circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16h.01"/>',
  task: '<rect x="4" y="4" width="16" height="17" rx="2"/><path d="M8 4V2M16 4V2M8 10h8M8 14h5"/>',
  clock: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  bell: '<path d="M18 9a6 6 0 0 0-12 0c0 7-3 7-3 9h18c0-2-3-2-3-9M10 21h4"/>',
  arrow: '<path d="M5 12h14M13 6l6 6-6 6"/>',
  book: '<path d="M4 4.5A2.5 2.5 0 0 1 6.5 2H20v18H6.5A2.5 2.5 0 0 1 4 17.5v-13Z"/><path d="M4 17.5A2.5 2.5 0 0 1 6.5 15H20M8 6h8M8 9h6"/>',
  moon: '<path d="M20.7 13.1A8.6 8.6 0 0 1 10.9 3.3 8.8 8.8 0 1 0 20.7 13Z"/>',
  sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4m11.4 11.4 1.4 1.4M2 12h2m16 0h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>'
};

const state = { user: null, role: null, view: 'overview', teamIds: [], summaries: [], bundles: {}, bundleRequests: {}, activeTeamId: null, notifications: [], demoInfo: {}, selectedRole: 'student', theme: 'light', toastTimer: null };
const $ = (selector, root = document) => root.querySelector(selector);
const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];

function esc(value) {
  return String(value ?? '').replace(/[&<>"']/g, char => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[char]));
}
function svg(name) { return `<svg viewBox="0 0 24 24" aria-hidden="true">${ICONS[name] || ''}</svg>`; }
function applyTheme() {
  document.documentElement.dataset.theme = state.theme;
  const isDark = state.theme === 'dark';
  $$('.theme-toggle').forEach(button => {
    const label = isDark ? 'Switch to light mode' : 'Switch to dark mode';
    button.setAttribute('aria-label', label);
    button.title = label;
    button.setAttribute('aria-pressed', String(isDark));
    button.innerHTML = `${svg(isDark ? 'sun' : 'moon')}<span>${isDark ? 'Light mode' : 'Dark mode'}</span>`;
  });
}
function toggleTheme() {
  state.theme = state.theme === 'dark' ? 'light' : 'dark';
  try { localStorage.setItem('mentorconnect-theme', state.theme); } catch { /* keep theme for this page session */ }
  applyTheme();
}
function initials(value) {
  const parts = String(value || '').trim().split(/\s+/).filter(Boolean);
  return parts.length > 1 ? `${parts[0][0]}${parts.at(-1)[0]}`.toUpperCase() : (parts[0] || 'MC').slice(0, 2).toUpperCase();
}
function formatDate(value, options = { month: 'short', day: 'numeric', year: 'numeric' }) {
  if (!value) return 'Not set';
  const parsed = new Date(`${value}T00:00:00`);
  return Number.isNaN(parsed.valueOf()) ? esc(value) : parsed.toLocaleDateString('en-IN', options);
}
function formatTime(value) {
  if (!value) return '';
  const [h, m] = value.split(':').map(Number);
  return new Date(2000, 0, 1, h, m).toLocaleTimeString('en-IN', { hour: 'numeric', minute: '2-digit' });
}
function formatStamp(value) {
  if (!value) return '';
  const parsed = new Date(value);
  return Number.isNaN(parsed.valueOf()) ? esc(value) : parsed.toLocaleString('en-IN', { month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit' });
}
function phase(team) { return team?.phase || 'Not set'; }
function percent(team) { return Number.isFinite(team?.progress_percent) ? team.progress_percent : 0; }
function currentBundle() { return state.bundles[state.activeTeamId] || Object.values(state.bundles)[0] || null; }
function currentTeam() { return currentBundle()?.team || null; }
function teamOptionLabel(team) { return `${team.display_code}${team.student_count === 0 ? ' · roster missing' : ''}`; }

async function api(path, options = {}) {
  const config = { method: options.method || 'GET', headers: { ...(options.body ? { 'Content-Type': 'application/json' } : {}), ...(options.headers || {}) }, credentials: 'same-origin' };
  if (options.body) config.body = JSON.stringify(options.body);
  const response = await fetch(path, config);
  let payload = {};
  try { payload = await response.json(); } catch { /* error text is intentionally generic */ }
  if (!response.ok) {
    if (response.status === 401 && !['/api/login', '/api/session'].includes(path)) showAuth();
    throw new Error(payload.error || `Request failed (${response.status}).`);
  }
  return payload;
}

function ensureBundle(teamId) {
  if (!teamId || state.bundles[teamId]) return Promise.resolve(state.bundles[teamId] || null);
  if (state.bundleRequests[teamId]) return state.bundleRequests[teamId];
  const request = api(`/api/team/${encodeURIComponent(teamId)}`)
    .then(bundle => (state.bundles[teamId] = bundle))
    .finally(() => { delete state.bundleRequests[teamId]; });
  state.bundleRequests[teamId] = request;
  return request;
}

function ensureBundles(teamIds) {
  return Promise.all(teamIds.map(ensureBundle));
}

function requiredBundleIds() {
  if (state.role === 'student') return state.teamIds;
  if (state.view === 'reviews') return state.teamIds;
  if (['monitoring', 'availability', 'feedback', 'messages', 'deadlines'].includes(state.view)) return state.activeTeamId ? [state.activeTeamId] : [];
  return [];
}

function toast(message, error = false) {
  const node = $('#toast');
  node.textContent = message;
  node.classList.toggle('error', error);
  node.classList.add('show');
  clearTimeout(state.toastTimer);
  state.toastTimer = setTimeout(() => node.classList.remove('show'), 3000);
}

function setRole(role) {
  state.selectedRole = role;
  $$('.role-option').forEach(button => {
    const active = button.dataset.role === role;
    button.classList.toggle('active', active);
    button.setAttribute('aria-selected', String(active));
  });
  $('#login-id').placeholder = role === 'student' ? 'Enter your USN' : 'Enter your mentor name';
  $('.field-label[for="login-id"]').textContent = role === 'student' ? 'Student identifier' : 'Mentor name';
  $('#login-id').autocomplete = role === 'student' ? 'username' : 'name';
  $('#login-error').textContent = '';
}

async function signIn(role, loginId, password) {
  const button = $('.login-submit');
  button.disabled = true;
  button.querySelector('span').textContent = 'Signing in…';
  $('#login-error').textContent = '';
  try {
    const result = await api('/api/login', { method: 'POST', body: { role, loginId, password } });
    await loadWorkspace(result.workspace);
  } catch (error) {
    $('#login-error').textContent = error.message;
  } finally {
    button.disabled = false;
    button.querySelector('span').textContent = 'Sign in';
  }
}

function showAuth() {
  state.user = null;
  state.role = null;
  state.teamIds = [];
  state.summaries = [];
  state.bundles = {};
  state.bundleRequests = {};
  $('#workspace').classList.add('hidden');
  $('#auth-view').classList.remove('hidden');
}

async function loadWorkspace(initialData = null) {
  $('#auth-view').classList.add('hidden');
  $('#workspace').classList.remove('hidden');
  $('#view-content').innerHTML = '<div class="loading-state"><span class="spinner"></span><p>Loading your workspace…</p></div>';
  try {
    const data = initialData || await api('/api/bootstrap');
    state.user = data.user;
    state.role = data.user.role;
    state.teamIds = data.teamIds || [];
    state.summaries = data.teamSummaries || [];
    state.bundles = {};
    state.bundleRequests = {};
    if (!state.teamIds.includes(state.activeTeamId)) state.activeTeamId = state.teamIds[0] || null;
    setupShell();
    render();
    loadNotifications();
    if (state.role === 'mentor' && state.activeTeamId) {
      ensureBundle(state.activeTeamId).then(() => {
        if (state.user && state.view === 'overview') render();
      }).catch(() => {});
    }
  } catch (error) {
    if ($('#workspace').classList.contains('hidden')) return;
    $('#view-content').innerHTML = `<div class="empty-state"><div class="empty-icon">${svg('alert')}</div><strong>Workspace could not be loaded</strong><p>${esc(error.message)}</p></div>`;
  }
}

async function reloadWorkspace(showMessage = '') {
  const keepView = state.view;
  await loadWorkspace();
  state.view = keepView;
  render();
  if (showMessage) toast(showMessage);
}

async function loadNotifications() {
  try {
    const result = await api('/api/notifications');
    state.notifications = result.items || [];
    const unread = state.notifications.filter(item => !item.read_at).length;
    $('#notification-dot').classList.toggle('hidden', unread === 0);
  } catch { /* notifications do not block the rest of the workspace */ }
}

async function loadDemoInfo() {
  try {
    const info = await api('/api/demo-info');
    if (info.demoEnabled === false) {
      $('#demo-access').classList.add('hidden');
      return;
    }
    state.demoInfo = info.accounts || {};
    const student = state.demoInfo.student;
    const mentor = state.demoInfo.mentor;
    if (student) $('#student-demo-id').textContent = student.loginId;
    if (mentor) $('#mentor-demo-id').textContent = mentor.loginId;
    const defaultIsActive = Boolean(student?.defaultPasswordActive || mentor?.defaultPasswordActive);
    $('#demo-password-note').innerHTML = defaultIsActive ? 'Local demo password: <code>MentorConnect!2026</code>' : 'Use the local demo password configured for this account.';
  } catch { /* the sign-in form remains usable if demo hints are unavailable */ }
}

function setupShell() {
  const mentor = state.role === 'mentor';
  $('#role-chip-mark').textContent = mentor ? 'M' : 'S';
  $('#role-chip-title').textContent = mentor ? 'Mentor workspace' : 'Student workspace';
  $('#role-chip-subtitle').textContent = mentor ? `${state.summaries.length} assigned formation group${state.summaries.length === 1 ? '' : 's'}` : 'Your project space';
  $('#sidebar-user-name').textContent = state.user.name || state.user.loginId;
  $('#sidebar-user-id').textContent = mentor ? 'Mentor account' : state.user.identifier || state.user.loginId;
  $('#sidebar-avatar').textContent = initials(state.user.name);
  $('#top-avatar').textContent = initials(state.user.name);
  $('#breadcrumb').innerHTML = `${mentor ? 'Mentor' : 'Student'} workspace <span>/</span> ${esc(TITLES[state.view] || 'Overview')}`;
  $('#today-label').textContent = new Date().toLocaleDateString('en-IN', { weekday: 'short', month: 'short', day: 'numeric' });
  $('#primary-nav').innerHTML = NAV[state.role].map(section => `<div class="nav-section-label">${esc(section.section)}</div>${section.items.map(([view,label,icon]) => `<button type="button" class="nav-item ${state.view === view ? 'active' : ''}" data-view="${view}"><span class="nav-icon">${svg(icon)}</span><span>${esc(label)}</span>${view === 'reviews' && pendingCount() ? `<span class="nav-count">${pendingCount()}</span>` : ''}</button>`).join('')}`).join('');
  $$('.signout-button').forEach(button => button.onclick = logout);
}

function pendingCount() {
  return Object.values(state.bundles).flatMap(bundle => bundle.reviews || []).filter(review => review.status === 'pending').length;
}

function changeView(view) {
  state.view = view;
  $('#sidebar').classList.remove('open');
  $('#mobile-shade').classList.remove('show');
  setupShell();
  render();
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

function intro(title, subtitle, actions = '') {
  return `<div class="page-intro"><div><p class="eyebrow-blue">${state.role === 'mentor' ? 'Mentor workspace' : 'Student workspace'}</p><h2>${esc(title)}</h2><p>${esc(subtitle)}</p></div>${actions ? `<div class="intro-actions">${actions}</div>` : ''}</div>`;
}
function panel(title, subtitle = '', body = '', action = '') {
  return `<section class="panel"><div class="panel-header"><div><h3 class="panel-title">${esc(title)}</h3>${subtitle ? `<p class="panel-subtitle">${esc(subtitle)}</p>` : ''}</div>${action}</div>${body}</section>`;
}
function empty(title, text, icon = 'book') {
  return `<div class="empty-state"><div class="empty-icon">${svg(icon)}</div><strong>${esc(title)}</strong><p>${esc(text)}</p></div>`;
}
function stat(label, value, foot, icon, progress = null) {
  return `<article class="stat-card"><div class="stat-top"><span class="stat-label">${esc(label)}</span><span class="stat-icon">${svg(icon)}</span></div><div class="stat-value">${esc(value)}</div>${progress === null ? `<div class="stat-foot">${foot}</div>` : `<div class="stat-progress"><i style="width:${Math.max(0, Math.min(100, progress))}%"></i></div>`}</article>`;
}
function groupNote() {
  return `<div class="notice-banner"><span class="notice-symbol">i</span><div><strong>About these team labels</strong><p>The workbook did not contain team names or IDs. “Formation group” labels are generated from table order, with the source sheet row retained for reference.</p></div></div>`;
}
function issueBanner(bundle) {
  if (!bundle?.issues?.length) return '';
  const issues = bundle.issues;
  const dupe = issues.some(issue => issue.code.includes('duplicate_identifier'));
  const missing = issues.some(issue => ['missing_student_identifier','missing_student_name','missing_branch','empty_team_roster'].includes(issue.code));
  let detail = [];
  if (dupe) detail.push('One or more student identifiers repeat elsewhere in the source workbook.');
  if (missing) detail.push('Some roster fields are blank or this group has no student rows.');
  if (issues.some(issue => issue.code === 'unusual_student_identifier')) detail.push('An identifier is outside the common USN pattern and was preserved as entered.');
  if (issues.some(issue => issue.code === 'nonstandard_roster_size')) detail.push('The number of source roster entries differs from four.');
  return `<div class="notice-banner warning-red"><span class="notice-symbol">!</span><div><strong>Source record needs attention</strong><p>${esc(detail.join(' '))} The original values and row numbers are available below.</p><details class="issue-details"><summary>View source flags (${issues.length})</summary><ul>${issues.map(issue => `<li>Row ${esc(issue.source_row || '—')}${issue.identifier ? ` · ${esc(issue.identifier)}` : ''}: ${esc(issue.message)}</li>`).join('')}</ul></details></div></div>`;
}
function teamOptions(active = state.activeTeamId) {
  return state.summaries.map(team => `<option value="${esc(team.id)}" ${team.id === active ? 'selected' : ''}>${esc(teamOptionLabel(team))}</option>`).join('');
}
function teamSelect(className = 'team-filter') {
  if (state.summaries.length < 2) return '';
  return `<select class="${className}" data-team-select aria-label="Select team">${teamOptions()}</select>`;
}
function rosterMembers(bundle) {
  if (!bundle?.members?.length) return empty('Roster not recorded', 'This formation group has a mentor allocation, but the workbook contains no student details for it.', 'users');
  return `<div class="member-list">${bundle.members.map((member,index) => {
    const name = member.roster_name || 'Name not recorded';
    const ident = member.roster_usn || 'Identifier not recorded';
    return `<div class="member-row"><div class="member-avatar">${initials(name)}</div><div class="member-main"><strong>${esc(name)}${member.identity_status === 'conflict' ? ' <span class="status-pill amber">Check identifier</span>' : ''}</strong><small>${esc(ident)}${member.roster_branch ? ` · ${esc(member.roster_branch)}` : ''} · source row ${esc(member.source_row)}</small></div><div class="member-contact">${member.roster_email ? `<a href="mailto:${esc(member.roster_email)}">${esc(member.roster_email)}</a>` : ''}${member.roster_phone ? `<span>${member.roster_email ? '<br>' : ''}${esc(member.roster_phone)}</span>` : ''}</div></div>`;
  }).join('')}</div>`;
}
function marksPanel(bundle) {
  const marks = bundle?.marks || [];
  const value = n => n === null || n === undefined ? '—' : esc(n);
  const rows = marks.map(mark => {
    const member = bundle.members.find(m => m.student_id === mark.student_id);
    return `<tr><th scope="row">${esc(member?.roster_name || 'Student')}</th><td>${value(mark.phase1)} / 40</td><td>${value(mark.phase2)} / 60</td><td>${value(mark.phase3)} / 100</td><td>${value(mark.total200)} / 200</td><td>${value(mark.total40)} / 40</td><td>${value(mark.rounded40)} / 40</td></tr>`;
  }).join('');
  const table = rows ? `<div class="table-wrap"><table class="data-table marks-table"><thead><tr><th>Student</th><th>Phase 1</th><th>Phase 2</th><th>Phase 3</th><th>Total</th><th>Scaled</th><th>Rounded</th></tr></thead><tbody>${rows}</tbody></table></div>` : empty('No matched marks yet','Marks appear after the final sheet is imported and matched to this roster.','book');
  return panel('Final EL marks','Marks recorded in the final phase sheet',table);
}
function mentorCard(team) {
  if (!team?.mentor_name) return empty('Mentor not recorded', 'The workbook does not list a mentor for this team.', 'users');
  return `<div class="mentor-card"><div class="mentor-avatar-large">${initials(team.mentor_name)}</div><div class="mentor-details"><strong>${esc(team.mentor_name)}</strong><p>Assigned mentor · source allocation</p>${team.mentor_email ? `<div class="contact-line">${svg('mail')}<a href="mailto:${esc(team.mentor_email)}">${esc(team.mentor_email)}</a></div>` : `<div class="contact-line">${svg('mail')}<span>Contact details not in the workbook</span></div>`}${team.mentor_phone ? `<div class="contact-line">${svg('phone')}<span>${esc(team.mentor_phone)}</span></div>` : ''}</div></div>`;
}
function progressRing(team) {
  const pct = team?.progress_percent;
  return `<div class="progress-display"><div class="progress-ring" style="--progress:${percent(team)}%"><strong>${pct === null || pct === undefined ? '—' : `${pct}%`}</strong></div><div class="progress-text"><strong>${pct === null || pct === undefined ? 'No update submitted' : `Current phase · ${esc(phase(team))}`}</strong><small>${pct === null || pct === undefined ? 'Progress has not been submitted yet.' : team.progress_updated_at ? `Updated ${esc(formatStamp(team.progress_updated_at))}` : 'Current project progress'}</small></div></div>`;
}
function statusPill(status) {
  const labels = { pending: ['Pending','amber'], scheduled: ['Accepted','green'], rescheduled: ['Proposed time','blue'], declined: ['Declined','red'], completed: ['Completed','green'], upcoming: ['Upcoming','blue'] };
  const [label, color] = labels[status] || [status || 'Not set',''];
  return `<span class="status-pill ${color}">${esc(label)}</span>`;
}
function availabilityList(bundle) {
  if (!bundle?.availability?.length) return empty('No availability shared yet', 'Your mentor has not added any meeting slots. Check again later or send a message.', 'calendar');
  return `<div class="availability-list">${bundle.availability.map(slot => `<div class="availability-row"><div class="calendar-date"><small>${formatDate(slot.slot_date,{month:'short'}).slice(0,3)}</small><strong>${new Date(`${slot.slot_date}T00:00:00`).getDate()}</strong></div><div class="availability-main"><strong>${formatDate(slot.slot_date,{weekday:'long',month:'short',day:'numeric'})}</strong><small>${esc(slot.note || 'Available for a review or project check-in')}</small></div><div class="availability-time">${formatTime(slot.start_time)} – ${formatTime(slot.end_time)}</div>${state.role === 'mentor' ? `<button class="button button-danger button-small" data-delete-slot="${slot.id}" type="button">Remove</button>` : ''}</div>`).join('')}</div>`;
}
function taskList(bundle, compact = false) {
  const tasks = bundle?.tasks || [];
  if (!tasks.length) return empty('No project tasks yet', 'Add the agreed tasks for your team to keep completed and pending work together.', 'task');
  const today = new Date().toISOString().slice(0,10);
  return `<div class="task-list">${tasks.map(task => `<div class="task-row ${task.done ? 'done' : ''} ${task.due_date && task.due_date < today && !task.done ? 'overdue' : ''}">${state.role === 'student' ? `<input class="task-check" type="checkbox" data-task-check="${task.id}" ${task.done ? 'checked' : ''} aria-label="Mark ${esc(task.title)} ${task.done ? 'pending' : 'complete'}">` : `<span class="task-check-static">${task.done ? '✓' : '○'}</span>`}<span class="task-text">${esc(task.title)}</span>${task.due_date ? `<small class="task-due">${formatDate(task.due_date,{month:'short',day:'numeric'})}</small>` : ''}</div>`).join('')}</div>`;
}
function historyList(bundle, limit = 5) {
  const items = (bundle?.history || []).slice(0,limit);
  if (!items.length) return empty('No progress updates yet', 'A student can submit the first project update from the Project progress page.', 'chart');
  return `<div class="timeline">${items.map(item => `<div class="timeline-item"><span class="timeline-marker"></span><div class="timeline-body"><strong>${esc(item.phase)} · ${item.percent}%</strong><p>${esc(item.note)}</p><small>${esc(item.login_id)} · ${esc(formatStamp(item.created_at))}</small></div></div>`).join('')}</div>`;
}
function reviewCard(review, mentor = state.role === 'mentor') {
  const proposed = review.status === 'rescheduled' && review.proposed_date;
  const when = proposed ? `${formatDate(review.proposed_date)} · ${formatTime(review.proposed_time)}` : `${formatDate(review.requested_date)} · ${formatTime(review.requested_time)}`;
  let actions = '';
  if (mentor && review.status === 'pending') actions = `<div class="review-actions"><button class="button button-primary button-small" data-review-action="accept" data-review-id="${review.id}">Accept</button><button class="button button-secondary button-small" data-review-action="reschedule" data-review-id="${review.id}">Propose another time</button><button class="button button-secondary button-small" data-review-action="decline" data-review-id="${review.id}">Decline</button></div>`;
  else if (mentor && review.status === 'rescheduled') actions = `<div class="review-actions"><button class="button button-secondary button-small" data-review-action="reschedule" data-review-id="${review.id}">Change proposal</button><button class="button button-secondary button-small" data-review-action="decline" data-review-id="${review.id}">Decline</button></div>`;
  else if (!mentor && review.status === 'rescheduled') actions = `<div class="review-actions"><button class="button button-primary button-small" data-review-action="confirm" data-review-id="${review.id}">Confirm proposed time</button></div>`;
  return `<article class="review-card"><div class="review-top"><div><h4>${esc(review.topic)}</h4><div class="review-meta"><span>${esc(review.display_code || '')}</span><span>${esc(when)}</span>${mentor ? '' : `<span>${esc(review.mentor_note || 'Mentor response pending')}</span>`}</div></div>${statusPill(review.status)}</div>${mentor && review.requested_by ? `<p class="review-note">Requested by ${esc(review.requested_by)}</p>` : ''}${actions}</article>`;
}
function feedbackList(items) {
  if (!items?.length) return empty('No feedback recorded', 'Mentor feedback will appear here after a review or project check-in.', 'message');
  return items.map(item => `<article class="feedback-card"><div class="feedback-top"><span>${esc(item.mentor_name || 'Mentor')} · ${esc(formatStamp(item.created_at))}</span>${item.rating ? `<span class="feedback-stars">${'★'.repeat(item.rating)}${'☆'.repeat(5-item.rating)}</span>` : ''}</div><p>${esc(item.body)}</p></article>`).join('');
}
function announcementList(items) {
  if (!items?.length) return empty('No announcements yet', 'Important mentor updates will appear here.', 'message');
  return items.map(item => `<article class="announcement-card"><strong>${esc(item.title)}</strong><p>${esc(item.body)}</p><small>${esc(item.author_name)} · ${esc(formatStamp(item.created_at))}</small></article>`).join('');
}
function milestoneList(bundle, manage = false) {
  const list = bundle?.milestones || [];
  if (!list.length) return empty('No deadlines added', 'Milestones and submission dates will appear here when your mentor adds them.', 'flag');
  const today = new Date(); today.setHours(0,0,0,0);
  return `<div>${list.map(item => {
    const due = new Date(`${item.due_date}T00:00:00`);
    const days = Math.ceil((due - today) / 86400000);
    const approaching = item.status !== 'completed' && days >= 0 && days <= 7;
    return `<div class="milestone-row">${manage ? `<input class="milestone-check" type="checkbox" data-milestone-check="${item.id}" ${item.status === 'completed' ? 'checked' : ''} aria-label="Mark ${esc(item.title)} complete">` : `<span class="milestone-marker">${item.status === 'completed' ? '✓' : '•'}</span>`}<div class="milestone-main"><strong>${esc(item.title)}</strong><small>${item.status === 'completed' ? 'Completed' : approaching ? `Due soon · ${days === 0 ? 'today' : `${days} days`}` : 'Submission milestone'}</small></div><span class="deadline-date ${approaching ? 'approaching' : ''}">${formatDate(item.due_date,{month:'short',day:'numeric',year:'numeric'})}</span></div>`;
  }).join('')}</div>`;
}
function allReviews() {
  return Object.values(state.bundles).flatMap(bundle => (bundle.reviews || []).map(review => ({ ...review, display_code: bundle.team.display_code }))).sort((a,b) => String(b.created_at).localeCompare(String(a.created_at)));
}
function allFeedback() {
  return Object.values(state.bundles).flatMap(bundle => (bundle.feedback || []).map(item => ({ ...item, display_code: bundle.team.display_code }))).sort((a,b) => String(b.created_at).localeCompare(String(a.created_at)));
}
function allMilestones() {
  return Object.values(state.bundles).flatMap(bundle => (bundle.milestones || []).map(item => ({ ...item, display_code: bundle.team.display_code }))).sort((a,b) => String(a.due_date).localeCompare(String(b.due_date)));
}
function allDatedTasks() {
  return Object.values(state.bundles).flatMap(bundle => (bundle.tasks || []).filter(task => task.due_date).map(task => ({ ...task, display_code: bundle.team.display_code }))).sort((a,b) => String(a.due_date).localeCompare(String(b.due_date)));
}
function datedTaskList(items, includeTeam = false) {
  if (!items.length) return empty('No task deadlines', 'Tasks with due dates will appear here after your team adds them.', 'task');
  const today = new Date(); today.setHours(0,0,0,0);
  return `<div>${items.map(task => {
    const due = new Date(`${task.due_date}T00:00:00`);
    const days = Math.ceil((due - today) / 86400000);
    const overdue = !task.done && days < 0;
    const near = !task.done && days >= 0 && days <= 7;
    return `<div class="milestone-row"><span class="milestone-marker">${task.done ? '✓' : '•'}</span><div class="milestone-main"><strong>${esc(task.title)}</strong><small>${includeTeam ? `${esc(task.display_code)} · ` : ''}${task.done ? 'Completed' : overdue ? 'Overdue' : near ? `Due soon · ${days === 0 ? 'today' : `${days} days`}` : 'Team task'}</small></div><span class="deadline-date ${near || overdue ? 'approaching' : ''}">${formatDate(task.due_date,{month:'short',day:'numeric',year:'numeric'})}</span></div>`;
  }).join('')}</div>`;
}
function statFootNoData(team) { return team?.progress_percent === null || team?.progress_percent === undefined ? 'No update submitted' : `Phase · ${esc(phase(team))}`; }

function renderStudentOverview() {
  const bundle = currentBundle();
  if (!bundle) return `${intro('Your workspace','Your spreadsheet-linked team data will appear here after your account is assigned.')}${empty('No student team linked','Ask for an individual account to be linked to one clear USN and formation group.','users')}`;
  const team = bundle.team;
  const open = bundle.tasks.filter(task => !task.done).length;
  const upcoming = (bundle.milestones || []).filter(item => item.status !== 'completed' && item.due_date >= new Date().toISOString().slice(0,10)).length;
  const nextReview = bundle.reviews.find(item => ['pending','scheduled','rescheduled'].includes(item.status));
  return `${intro(`Good ${greeting()}, ${(state.user.name || '').split(' ')[0]}`, 'Here’s the latest from your Experiential Learning project.')}
    ${issueBanner(bundle)}
    <section class="hero-card"><div class="hero-card-content"><p class="eyebrow-blue">YOUR PROJECT · ${esc(team.display_code)}</p><h2>${esc(team.project_title || 'Your project workspace is ready')}</h2><p>${team.project_title ? `Project theme: ${esc(team.project_theme || 'Not recorded in the workbook')}.` : `The workbook did not include a project title or theme for this team. Keep your latest work, mentor check-ins and deadlines together here.`}</p><div class="hero-card-footer"><div class="hero-mini-progress"><i style="width:${percent(team)}%"></i></div><span>${team.progress_percent === null ? 'No progress update yet' : `${team.progress_percent}% complete`}</span></div></div></section>
    <div class="grid stats-grid">${stat('Project progress',team.progress_percent === null ? '—' : `${team.progress_percent}%`,esc(statFootNoData(team)),'chart',team.progress_percent === null ? 0 : percent(team))}${stat('Team members',String(bundle.members.length),`Assigned to ${esc(team.display_code)}`,'users')}${stat('Open tasks',String(open),open ? 'Still to complete' : 'No pending tasks','task')}${stat('Upcoming milestones',String(upcoming),upcoming ? 'Deadlines ahead' : 'No deadlines added','flag')}</div>
    <div class="grid dashboard-grid"><div class="stack">${panel('Project progress',`Current phase · ${phase(team)}`,progressRing(team),`<button class="panel-action" data-view="progress">Update progress →</button>`)}${panel('Latest project updates','Progress history from your team',historyList(bundle,3),`<button class="panel-action" data-view="progress">View history →</button>`)}${panel('Project tasks','Track work completed by your team',taskList(bundle,true),`<button class="panel-action" data-view="progress">Manage tasks →</button>`)}</div><div class="stack">${panel('Your mentor','Assigned from the team formation sheet',mentorCard(team),`<button class="panel-action" data-view="availability">Availability →</button>`)}${panel('Next review',nextReview ? 'Your latest active request' : 'Review scheduling',nextReview ? reviewCard(nextReview,false) : empty('No review requested','Check your mentor’s available slots, then request a project review.','calendar'),`<button class="panel-action" data-view="reviews">Open reviews →</button>`)}${panel('Recent feedback','Feedback shared by your mentor',feedbackList(bundle.feedback.slice(-2).reverse()),`<button class="panel-action" data-view="feedback">View feedback →</button>`)}</div></div>`;
}

function greeting() {
  const hour = new Date().getHours();
  return hour < 12 ? 'morning' : hour < 17 ? 'afternoon' : 'evening';
}

function teamTable(teams = state.summaries, monitor = false) {
  if (!teams.length) return empty('No teams assigned', 'Teams assigned to this mentor in the workbook will appear here.', 'users');
  return `<div class="table-wrap"><table class="data-table"><thead><tr><th>Formation group</th><th>Members</th><th>Project phase</th><th>Progress</th><th>Review requests</th><th>Source flags</th><th></th></tr></thead><tbody>${teams.map(team => `<tr><td><strong>${esc(team.display_code)}</strong><br><small class="table-muted">${esc(team.source_sheet)} · row ${team.source_header_row}</small></td><td>${team.student_count}${team.student_count === 0 ? ' · roster missing' : ''}</td><td>${esc(team.phase || 'Not set')}</td><td><div class="team-progress-cell"><div class="horizontal-progress"><i style="width:${percent(team)}%"></i></div><small>${team.progress_percent === null ? 'No update' : `${team.progress_percent}%`}</small></div></td><td>${team.pending_reviews}</td><td>${team.source_flags ? `<span class="status-pill amber">${team.source_flags} flagged</span>` : '<span class="table-muted">—</span>'}</td><td><button class="button button-secondary button-small" data-open-team="${esc(team.id)}">${monitor ? 'Monitor' : 'Open team'}</button></td></tr>`).join('')}</tbody></table></div>`;
}

function renderMentorOverview() {
  const teams = state.summaries;
  const reviews = allReviews();
  const pendingItems = reviews.filter(item => item.status === 'pending').slice(0,3);
  const pending = teams.reduce((sum, team) => sum + Number(team.pending_reviews || 0), 0);
  const reviewContent = pendingItems.length
    ? pendingItems.map(item => reviewCard(item,true)).join('')
    : empty(pending ? 'Review details are loading' : 'No requests waiting', pending ? 'Open review management to load requests from all assigned teams.' : 'New review requests will appear here.', 'calendar');
  const monitored = teams.filter(team => team.progress_percent !== null && team.progress_percent !== undefined).length;
  const slots = new Set(Object.values(state.bundles).flatMap(bundle => bundle.availability.map(slot => slot.id))).size;
  const avg = monitored ? Math.round(teams.filter(team => team.progress_percent !== null && team.progress_percent !== undefined).reduce((sum,team) => sum + team.progress_percent,0) / monitored) : null;
  return `${intro(`Good ${greeting()}, ${(state.user.name || '').split(' ').slice(-1)[0]}`, 'Your assigned teams, project updates and review requests in one view.')}
    ${groupNote()}
    <div class="grid stats-grid">${stat('Assigned teams',String(teams.length),'From the imported formation sheet','users')}${stat('Awaiting response',String(pending),pending ? 'Review requests to action' : 'No pending requests','calendar')}${stat('Teams with updates',`${monitored} / ${teams.length}`,monitored ? 'Progress submitted' : 'No student updates yet','chart')}${stat('Average progress',avg === null ? '—' : `${avg}%`,avg === null ? 'Appears after the first update' : 'Across updated teams','chart',avg === null ? 0 : avg)}</div>
    <div class="grid dashboard-grid"><div class="stack">${panel('My assigned teams','Open a team to review its roster, history and deadlines',teamTable(teams),`<button class="panel-action" data-view="teams">View all teams →</button>`)}${panel('Review requests','Requests from your assigned teams',reviewContent,`<button class="panel-action" data-view="reviews">Manage reviews →</button>`)}</div><div class="stack">${panel('Availability','Students can request the slots you share',availabilityList(currentBundle()),`<button class="panel-action" data-view="availability">Manage slots →</button>`)}${panel('Latest team updates','Most recent student progress',mentorLatestUpdates(),`<button class="panel-action" data-view="monitoring">Monitor progress →</button>`)}</div></div>`;
}
function mentorLatestUpdates() {
  const updates = Object.entries(state.bundles).flatMap(([id,bundle]) => (bundle.history || []).slice(0,1).map(update => ({...update,display_code:bundle.team.display_code,teamId:id}))).sort((a,b) => String(b.created_at).localeCompare(String(a.created_at))).slice(0,4);
  if (!updates.length) return empty('No updates submitted','Student progress updates will appear here as they are saved.','chart');
  return `<div class="timeline">${updates.map(item => `<div class="timeline-item"><span class="timeline-marker"></span><div class="timeline-body"><strong><button class="panel-action" data-open-team="${esc(item.teamId)}">${esc(item.display_code)}</button> · ${esc(item.phase)} · ${item.percent}%</strong><p>${esc(item.note)}</p><small>${esc(formatStamp(item.created_at))}</small></div></div>`).join('')}</div>`;
}

function renderTeamPage() {
  const bundle = currentBundle();
  if (!bundle) return `${intro('My team','Your assigned team information')}${empty('No team available','This account is not linked to a single formation group.','users')}`;
  const team = bundle.team;
  const members = bundle.members;
  return `${intro(team.display_code,'Student roster and mentor allocation from the imported workbook.')}${issueBanner(bundle)}<div class="grid detail-grid"><div class="stack">${panel('Team roster',`${members.length} student record${members.length === 1 ? '' : 's'} · source ${team.source_sheet}, header row ${team.source_header_row}`,rosterMembers(bundle))}${team.project_theme || team.project_title ? panel('Project details','Details present in the formation sheet',`<div class="form-grid"><div><small class="table-muted">PROJECT TITLE</small><p>${esc(team.project_title || 'Not recorded')}</p></div><div><small class="table-muted">PROJECT THEME</small><p>${esc(team.project_theme || 'Not recorded')}</p></div></div>`) : ''}</div><div class="stack">${panel('Assigned mentor','Allocation from the formation sheet',mentorCard(team))}${team.evaluator_name ? panel('Evaluator', 'Recorded separately from the mentor allocation', `<div class="mentor-card"><div class="mentor-avatar-large">${initials(team.evaluator_name)}</div><div class="mentor-details"><strong>${esc(team.evaluator_name)}</strong><p>Evaluator listed in the workbook</p></div></div>`) : ''}${panel('Project snapshot','Current shared team status',`<p class="panel-subtitle">Phase · ${esc(phase(team))}</p><div style="height:9px"></div>${progressRing(team)}`)}</div></div>`;
}

function renderProgressPage() {
  if (state.role === 'mentor') return renderMonitoringPage(true);
  const bundle = currentBundle();
  if (!bundle) return empty('No team linked','Progress tracking appears after your team is assigned.','chart');
  const team = bundle.team;
  return `${intro('Project progress','Share a clear snapshot of your current phase and what moved forward.')}${issueBanner(bundle)}<div class="grid detail-grid"><div class="stack">${panel('Current project status','The workbook has no prefilled progress or phase. Submit your team’s first update below.',`<div class="progress-display">${progressRing(team)}</div><form id="progress-form" class="form-grid" style="margin-top:18px"><input type="hidden" name="teamId" value="${esc(team.id)}"><div class="form-field"><label for="progress-phase">Current project phase</label><input id="progress-phase" name="phase" maxlength="80" placeholder="Enter your agreed phase" required value="${esc(team.phase || '')}"></div><div class="form-field"><label for="progress-percent">Completion</label><div class="range-row"><input id="progress-percent" name="percent" type="range" min="0" max="100" value="${percent(team)}"><output id="progress-output" class="range-value">${percent(team)}%</output></div></div><div class="form-field full"><label for="progress-note">Progress update</label><textarea id="progress-note" name="note" maxlength="2000" placeholder="What did your team complete? What is next?" required></textarea></div><div class="form-field full"><div class="form-actions"><button class="button button-primary" type="submit">Save progress update</button><span class="panel-subtitle">Your mentor can view this update right away.</span></div></div></form>`)}${panel('Progress history','Earlier updates remain available to your mentor and team',historyList(bundle,100))}</div><div class="stack">${panel('Team tasks','Add the work your team has agreed to track',`<form id="task-form" class="form-grid"><input type="hidden" name="teamId" value="${esc(team.id)}"><div class="form-field full"><label for="task-title">Task</label><input id="task-title" name="title" maxlength="180" placeholder="Task name" required></div><div class="form-field"><label for="task-due">Due date · optional</label><input id="task-due" name="dueDate" type="date" min="${new Date().toISOString().slice(0,10)}"></div><div class="form-field"><span class="field-label">&nbsp;</span><button class="button button-secondary" type="submit">Add task</button></div></form><div style="height:12px"></div>${taskList(bundle)}`)}${panel('Assigned mentor','The workbook does not list mentor contact details',mentorCard(team))}</div></div>`;
}

function renderTeamsPage() {
  return `${intro('My assigned teams','Every formation group allocated to your mentor account. Open a team to inspect details.')}${groupNote()}${panel('Formation groups',`${state.summaries.length} source groups · sorted by workbook order`,teamTable(state.summaries))}`;
}
function renderMonitoringPage(embed = false) {
  const bundle = currentBundle();
  if (!bundle) return `${intro('Progress monitoring','Your team updates and milestones')}${empty('No assigned teams','Teams allocated to this mentor account will appear here.','users')}`;
  const team = bundle.team;
  const title = embed ? 'Team progress' : 'Progress monitoring';
  const content = `${teamSelect()}${issueBanner(bundle)}<div class="grid detail-grid"><div class="stack">${panel('Team roster',`${bundle.members.length} student record${bundle.members.length === 1 ? '' : 's'} · source ${team.source_sheet}, header row ${team.source_header_row}`,rosterMembers(bundle))}${panel('Assigned mentor','Allocation recorded in the formation sheet',mentorCard(team))}${panel('Current progress',`Phase · ${phase(team)}`,progressRing(team))}${panel('Progress history','Student updates in chronological order',historyList(bundle,100))}</div><div class="stack">${panel('Pending and completed tasks','Team task tracker',taskList(bundle))}${panel('Project milestones','Deadlines for this team',milestoneList(bundle,true))}</div></div>`;
  return embed ? content : `${intro(title,'Monitor project updates, task status and milestones across your teams.')}${groupNote()}${content}`;
}

function availabilityForm() {
  return `<form id="availability-form" class="form-grid"><div class="form-field"><label for="availability-date">Available date</label><input id="availability-date" name="date" type="date" min="${new Date().toISOString().slice(0,10)}" required></div><div class="form-field"><label for="availability-note">Note · optional</label><input id="availability-note" name="note" maxlength="160" placeholder="For example, project review"></div><div class="form-field"><label for="availability-start">From</label><input id="availability-start" name="startTime" type="time" required></div><div class="form-field"><label for="availability-end">Until</label><input id="availability-end" name="endTime" type="time" required></div><div class="form-field full"><button class="button button-primary" type="submit">Add availability</button></div></form>`;
}
function renderAvailabilityPage() {
  const bundle = currentBundle();
  if (state.role === 'mentor') {
    const all = Object.values(state.bundles).flatMap(item => item.availability).filter((slot,index,arr) => arr.findIndex(x => x.id === slot.id) === index).sort((a,b) => `${a.slot_date}${a.start_time}`.localeCompare(`${b.slot_date}${b.start_time}`));
    const markup = all.length ? `<div class="availability-list">${all.map(slot => `<div class="availability-row"><div class="calendar-date"><small>${formatDate(slot.slot_date,{month:'short'}).slice(0,3)}</small><strong>${new Date(`${slot.slot_date}T00:00:00`).getDate()}</strong></div><div class="availability-main"><strong>${formatDate(slot.slot_date,{weekday:'long',month:'short',day:'numeric'})}</strong><small>${esc(slot.note || 'Available for project meetings')}</small></div><div class="availability-time">${formatTime(slot.start_time)} – ${formatTime(slot.end_time)}</div><button class="button button-danger button-small" data-delete-slot="${slot.id}">Remove</button></div>`).join('')}</div>` : empty('No availability slots yet','Add dates and times students can request for reviews or check-ins.','calendar');
    return `${intro('Availability management','Publish your available date and time slots. Students will only be able to request times you share.')}${panel('Add a time slot','Availability is shared with all teams assigned to you.',availabilityForm())}<div style="height:15px"></div>${panel('Published availability',`${all.length} slot${all.length === 1 ? '' : 's'}`,markup)}`;
  }
  if (!bundle) return `${intro('Mentor availability','Available meeting times from your assigned mentor')}${empty('No mentor assigned','Your assigned mentor will appear here when the source allocation is available.','calendar')}`;
  return `${intro('Mentor availability','Check open times before requesting a review.')}${panel('Your assigned mentor','Availability is managed by your mentor',mentorCard(bundle.team))}<div style="height:15px"></div>${panel('Available time slots','Choose one of these exact dates and times in your review request.',availabilityList(bundle))}<div class="form-actions"><button class="button button-primary" data-view="reviews">Request a review</button></div>`;
}

function reviewForm(bundle) {
  const slots = bundle?.availability || [];
  const enabled = slots.length > 0;
  return `<form id="review-form" class="form-grid"><input type="hidden" name="teamId" value="${esc(bundle.team.id)}"><div class="form-field full"><label for="review-topic">What would you like to review?</label><input id="review-topic" name="topic" maxlength="200" placeholder="A short focus for this review" required></div><div class="form-field full"><label for="review-slot">Preferred available slot</label><select id="review-slot" name="slot" ${enabled ? 'required' : 'disabled'}><option value="">${enabled ? 'Choose a date and time' : 'No mentor availability shared yet'}</option>${slots.map(slot => `<option value="${esc(slot.slot_date)}|${esc(slot.start_time)}">${formatDate(slot.slot_date,{weekday:'short',month:'short',day:'numeric'})} · ${formatTime(slot.start_time)} – ${formatTime(slot.end_time)}</option>`).join('')}</select></div><div class="form-field full"><button class="button button-primary" type="submit" ${enabled ? '' : 'disabled'}>Send review request</button></div></form>`;
}
function renderReviewsPage() {
  const reviews = allReviews();
  if (state.role === 'student') {
    const bundle = currentBundle();
    return `${intro('Review requests','Choose a time your mentor has shared, then follow each request here.')}${bundle ? panel('Request a project review','Your mentor will receive a notification when you submit.',reviewForm(bundle)) : ''}<div style="height:15px"></div>${panel('Your review history',`${reviews.length} request${reviews.length === 1 ? '' : 's'} · newest first`,reviews.length ? reviews.map(review => reviewCard(review,false)).join('') : empty('No review requests yet','Your requested, accepted and rescheduled reviews will be listed here.','calendar'))}`;
  }
  const active = reviews.filter(item => ['pending','rescheduled'].includes(item.status));
  const upcoming = reviews.filter(item => item.status === 'scheduled');
  return `${intro('Review management','Respond to team requests, offer a new available time and keep scheduled reviews in view.')}${panel('Requests needing a response',`${active.length} pending or rescheduled`,active.length ? active.map(review => reviewCard(review,true)).join('') : empty('Nothing awaiting a response','New requests from your teams appear here.','calendar'))}<div style="height:15px"></div>${panel('Scheduled reviews',`${upcoming.length} accepted`,upcoming.length ? upcoming.map(review => reviewCard(review,true)).join('') : empty('No reviews scheduled','Accepted review requests will appear here.','check'))}`;
}

function renderFeedbackPage() {
  if (state.role === 'student') {
    const bundle = currentBundle();
    return `${intro('Feedback history','Feedback your mentor has shared with your team, newest first.')}${bundle ? issueBanner(bundle) : ''}${panel('Mentor feedback',`${bundle?.feedback?.length || 0} recorded`,feedbackList(bundle?.feedback || []))}`;
  }
  const bundle = currentBundle();
  if (!bundle) return `${intro('Feedback management','Share review notes with your teams')}${empty('No assigned teams','A mentor team is needed to record feedback.','message')}`;
  return `${intro('Feedback management','Save feedback against the team it belongs to. Students can see it in their workspace.')}${teamSelect()}<div class="grid detail-grid"><div class="stack">${panel(`Feedback · ${bundle.team.display_code}`,'Feedback history for the selected team',feedbackList(bundle.feedback))}</div><div class="stack">${panel('Share feedback','This will be visible to students in this team.',`<form id="feedback-form" class="form-grid"><input type="hidden" name="teamId" value="${esc(bundle.team.id)}"><div class="form-field full"><label for="feedback-body">Feedback</label><textarea id="feedback-body" name="body" maxlength="4000" placeholder="Summarize strengths, next steps and guidance" required></textarea></div><div class="form-field"><label for="feedback-rating">Rating · optional</label><select id="feedback-rating" name="rating"><option value="">No rating</option><option value="5">5 · Excellent</option><option value="4">4 · Strong</option><option value="3">3 · On track</option><option value="2">2 · Needs focus</option><option value="1">1 · Needs support</option></select></div><div class="form-field full"><button class="button button-primary" type="submit">Save feedback</button></div></form>`)}</div></div>`;
}

function renderMessagesPage() {
  const bundle = currentBundle();
  if (!bundle) return `${intro('Messages & updates','Keep communication with your assigned teams in one place.')}${empty('No team conversation available','A team assignment is needed to open messages.','chat')}`;
  const messages = bundle.messages || [];
  const conversation = messages.length ? `<div class="message-list">${messages.map(message => `<article class="message-bubble ${message.sender_id === state.user.id ? 'own' : ''}"><div class="message-meta"><strong>${esc(message.sender_name)}</strong><span>${esc(formatStamp(message.created_at))}</span></div><p>${esc(message.body)}</p></article>`).join('')}</div>` : empty('No messages yet','Start a conversation with your mentor or team.','chat');
  const composer = `<form id="message-form" class="message-composer"><input type="hidden" name="teamId" value="${esc(bundle.team.id)}"><textarea name="body" maxlength="3000" placeholder="Write a message…" required aria-label="Write a message"></textarea><button class="button button-primary button-small" type="submit">Send</button></form>`;
  let announcementComposer = '';
  if (state.role === 'mentor') announcementComposer = `<form id="announcement-form" class="form-grid"><input type="hidden" name="teamId" value="${esc(bundle.team.id)}"><div class="form-field full"><label for="announcement-title">Announcement title</label><input id="announcement-title" name="title" maxlength="160" placeholder="Important update" required></div><div class="form-field full"><label for="announcement-body">Message</label><textarea id="announcement-body" name="body" maxlength="3000" required></textarea></div><div class="form-field full"><button class="button button-secondary" type="submit">Publish announcement</button></div></form>`;
  return `${intro(state.role === 'mentor' ? 'Messages & notices' : 'Messages & updates','A shared conversation and important project announcements.')}${teamSelect()}<div class="grid detail-grid"><div class="stack">${panel(`Team conversation · ${bundle.team.display_code}`,'Messages are shared between this team and its assigned mentor.',conversation,composer)}</div><div class="stack">${panel('Important announcements',state.role === 'mentor' ? 'Publish a team update below' : 'Updates shared by your mentor',announcementList(bundle.announcements))}${state.role === 'mentor' ? panel('Publish an announcement','Every team member receives an in-app notification.',announcementComposer) : ''}</div></div>`;
}

function renderDeadlinesPage() {
  if (state.role === 'student') {
    const milestones = allMilestones();
    const tasks = allDatedTasks();
    const milestonePanel = milestones.length ? `<div>${milestones.map(item => `<div class="milestone-row"><span class="milestone-marker">${item.status === 'completed' ? '✓' : '•'}</span><div class="milestone-main"><strong>${esc(item.title)}</strong><small>${esc(item.display_code)} · ${item.status === 'completed' ? 'Completed' : 'Submission milestone'}</small></div><span class="deadline-date">${formatDate(item.due_date,{month:'short',day:'numeric',year:'numeric'})}</span></div>`).join('')}</div>` : empty('No milestones added','Milestones will appear here when your mentor adds them.','flag');
    return `${intro('Project deadlines','Upcoming milestones, task dates and submission deadlines shared with your team.')}${milestones.length || tasks.length ? `<div class="grid dashboard-grid"><div class="stack">${panel('Milestones & submissions',`${milestones.length} item${milestones.length === 1 ? '' : 's'}`,milestonePanel)}${panel('Task due dates',`${tasks.length} task${tasks.length === 1 ? '' : 's'} with a due date`,datedTaskList(tasks,true))}</div><div class="stack">${panel('How deadlines appear','Dates are added as they are agreed.',`<p class="panel-subtitle">The source workbook did not include project deadlines. Your mentor can add milestones; your team can also set dates on its task list.</p>`)}</div></div>` : panel('All team deadlines','Milestones and task dates appear here when added.',empty('No deadlines added','The workbook did not include milestones or submission dates. Once your mentor adds a milestone or your team adds a dated task, it will appear here.','flag'))}`;
  }
  const bundle = currentBundle();
  if (!bundle) return `${intro('Deadlines','Monitor milestones for your assigned teams')}${empty('No team selected','A team assignment is needed to add milestones.','flag')}`;
  const form = `<form id="milestone-form" class="form-grid"><input type="hidden" name="teamId" value="${esc(bundle.team.id)}"><div class="form-field full"><label for="milestone-title">Milestone or submission</label><input id="milestone-title" name="title" maxlength="180" placeholder="Add an agreed deliverable or milestone" required></div><div class="form-field"><label for="milestone-date">Due date</label><input id="milestone-date" name="dueDate" type="date" min="${new Date().toISOString().slice(0,10)}" required></div><div class="form-field"><span class="field-label">&nbsp;</span><button class="button button-primary" type="submit">Add milestone</button></div></form>`;
  return `${intro('Deadlines & milestones','Add the project dates your teams have agreed to track.')}${teamSelect()}<div class="grid detail-grid"><div class="stack">${panel(`Milestones · ${bundle.team.display_code}`,'Students can see these dates in their dashboard.',milestoneList(bundle,true))}${panel('Task due dates','Student tasks with an optional due date',datedTaskList(bundle.tasks.filter(task => task.due_date).map(task => ({...task,display_code:bundle.team.display_code}))))}</div><div class="stack">${panel('Add a milestone','No deadlines were present in the workbook.',form)}${panel('Team progress','Current project phase and submitted progress',progressRing(bundle.team))}</div></div>`;
}

function renderProfilePage() {
  const user = state.user;
  const bundle = currentBundle();
  let contact = '';
  if (state.role === 'mentor') {
    contact = `<section class="panel"><div class="panel-header"><div><h3 class="panel-title">Mentor contact details</h3><p class="panel-subtitle">The workbook did not contain mentor email addresses or phone numbers. Add your preferred contact details here.</p></div></div><form id="profile-form" class="form-grid"><div class="form-field"><label for="profile-email">Email</label><input id="profile-email" name="email" type="email" maxlength="180" value="${esc(user.email || '')}" placeholder="name@college.edu"></div><div class="form-field"><label for="profile-phone">Phone</label><input id="profile-phone" name="phone" maxlength="40" value="${esc(user.phone || '')}" placeholder="Optional contact number"></div><div class="form-field full"><button class="button button-secondary" type="submit">Save contact details</button></div></form></section>`;
  }
  const identity = state.role === 'student' ? `<div class="mentor-card"><div class="avatar">${initials(user.name)}</div><div class="mentor-details"><strong>${esc(user.name)}</strong><p>Student · ${esc(user.identifier || user.loginId)}</p><div class="contact-line">${svg('mail')}<span>${esc(bundle?.members?.find(member => member.roster_usn === user.identifier)?.roster_email || 'Email as recorded in workbook')}</span></div></div></div>` : `<div class="mentor-card"><div class="mentor-avatar-large">${initials(user.name)}</div><div class="mentor-details"><strong>${esc(user.name)}</strong><p>Mentor · ${state.summaries.length} assigned formation groups</p></div></div>`;
  return `${intro('Profile settings','Your account details and sign-in security.')}${contact ? `${contact}<div style="height:15px"></div>` : ''}<div class="grid detail-grid"><div class="stack">${panel('Account', 'Identity associated with this workspace',identity)}${panel('Password reset','Change your password while signed in.',`<form id="password-form" class="form-grid"><div class="form-field full"><label for="current-password">Current password</label><input id="current-password" name="currentPassword" type="password" autocomplete="current-password" required></div><div class="form-field full"><label for="new-password">New password · at least 10 characters</label><input id="new-password" name="newPassword" type="password" minlength="10" maxlength="200" autocomplete="new-password" required></div><div class="form-field full"><button class="button button-primary" type="submit">Update password</button></div></form>`)}</div><div class="stack">${panel('Access scope','Your role limits which project records you can open.',`<p class="panel-subtitle">${state.role === 'student' ? 'Students can open only the single team linked to their unambiguous workbook identifier.' : 'Mentors can open formation groups allocated to their mentor record.'}</p>`)}${panel('Dataset','Initial team and mentor allocations',`<p class="panel-subtitle">Imported from the attached workbook. Team labels are generated because it has no explicit team name or ID field. Source row references are retained.</p><div style="height:10px"></div><span class="status-pill blue">${state.summaries.length} team group${state.summaries.length === 1 ? '' : 's'} in this account</span>`)}</div></div>`;
}

function render() {
  if (!state.user || !state.role) return;
  setupShell();
  const needed = requiredBundleIds();
  const missing = needed.filter(teamId => !state.bundles[teamId]);
  if (missing.length) {
    $('#view-content').innerHTML = '<div class="loading-state"><span class="spinner"></span><p>Loading team details…</p></div>';
    const view = state.view;
    ensureBundles(missing).then(() => {
      if (state.user && state.view === view) render();
    }).catch(error => {
      if (state.user && state.view === view) $('#view-content').innerHTML = `<div class="empty-state"><div class="empty-icon">${svg('alert')}</div><strong>Team details could not be loaded</strong><p>${esc(error.message)}</p></div>`;
    });
    return;
  }
  const renderer = state.role === 'student'
    ? { overview: renderStudentOverview, team: renderTeamPage, progress: renderProgressPage, availability: renderAvailabilityPage, reviews: renderReviewsPage, feedback: renderFeedbackPage, messages: renderMessagesPage, deadlines: renderDeadlinesPage, profile: renderProfilePage }
    : { overview: renderMentorOverview, teams: renderTeamsPage, monitoring: renderMonitoringPage, availability: renderAvailabilityPage, reviews: renderReviewsPage, feedback: renderFeedbackPage, messages: renderMessagesPage, deadlines: renderDeadlinesPage, profile: renderProfilePage };
  let content = renderer[state.view] ? renderer[state.view]() : renderer.overview();
  if (currentBundle() && ((state.role === 'student' && ['overview','team'].includes(state.view)) || (state.role === 'mentor' && state.view === 'monitoring'))) {
    content += `<div class="marks-section">${marksPanel(currentBundle())}</div>`;
  }
  $('#view-content').innerHTML = content;
  $('#page-title').textContent = TITLES[state.view] || 'Overview';
}

function formObject(form) { return Object.fromEntries(new FormData(form).entries()); }
async function handleSubmit(event) {
  const form = event.target;
  if (!(form instanceof HTMLFormElement)) return;
  event.preventDefault();
  try {
    if (form.id === 'login-form') {
      return signIn(state.selectedRole, form.loginId.value.trim(), form.password.value);
    }
    const values = formObject(form);
    if (form.id === 'signup-form') {
      await api('/api/register-student',{method:'POST',body:values});
      $('#modal-root').innerHTML = '';
      await loadWorkspace();
      return toast('Student account created and linked to your team.');
    }
    if (form.id === 'progress-form') {
      await api('/api/progress',{method:'POST',body:{...values,percent:Number(values.percent)}});
      form.reset();
      return reloadWorkspace('Progress saved. Your mentor can view the update.');
    }
    if (form.id === 'task-form') {
      await api('/api/tasks',{method:'POST',body:values});
      form.reset();
      return reloadWorkspace('Task added to your team list.');
    }
    if (form.id === 'review-form') {
      const [date,time] = values.slot.split('|');
      await api('/api/reviews',{method:'POST',body:{teamId:values.teamId,date,time,topic:values.topic}});
      return reloadWorkspace('Review request sent to your mentor.');
    }
    if (form.id === 'availability-form') {
      await api('/api/availability',{method:'POST',body:values});
      form.reset();
      return reloadWorkspace('Availability added.');
    }
    if (form.id === 'feedback-form') {
      await api('/api/feedback',{method:'POST',body:values});
      form.reset();
      return reloadWorkspace('Feedback saved for this team.');
    }
    if (form.id === 'message-form') {
      await api('/api/messages',{method:'POST',body:values});
      return reloadWorkspace('Message sent.');
    }
    if (form.id === 'announcement-form') {
      await api('/api/announcements',{method:'POST',body:values});
      form.reset();
      return reloadWorkspace('Announcement published.');
    }
    if (form.id === 'milestone-form') {
      await api('/api/milestones',{method:'POST',body:values});
      form.reset();
      return reloadWorkspace('Milestone added.');
    }
    if (form.id === 'password-form') {
      await api('/api/password',{method:'POST',body:values});
      if (state.demoInfo[state.role]) state.demoInfo[state.role].defaultPasswordActive = false;
      form.reset();
      await loadDemoInfo();
      return toast('Password updated.');
    }
    if (form.id === 'profile-form') {
      await api('/api/profile',{method:'PATCH',body:values});
      await loadWorkspace();
      return toast('Contact details saved.');
    }
    if (form.id === 'review-reschedule-form') {
      const [date,time] = values.slot.split('|');
      await api(`/api/reviews/${form.dataset.reviewId}`,{method:'PATCH',body:{action:'reschedule',date,time,note:values.note}});
      $('#modal-root').innerHTML = '';
      return reloadWorkspace('A new review time was proposed.');
    }
  } catch (error) { toast(error.message, true); }
}

function openReschedule(reviewId) {
  const review = allReviews().find(item => item.id === reviewId);
  const bundle = review ? state.bundles[state.teamIds.find(id => state.bundles[id]?.reviews.some(item => item.id === reviewId))] : null;
  const slots = bundle?.availability || [];
  if (!slots.length) return toast('Add an available slot before proposing another time.', true);
  $('#modal-root').innerHTML = `<div class="modal-backdrop" data-close-modal><section class="modal" role="dialog" aria-modal="true" aria-labelledby="reschedule-title"><div class="modal-header"><div><h3 id="reschedule-title">Propose another time</h3><p>Choose a date and time from your published availability.</p></div><button class="modal-close" type="button" data-close-modal aria-label="Close">×</button></div><form id="review-reschedule-form" data-review-id="${reviewId}" class="form-grid"><div class="form-field full"><label for="proposed-slot">Available slot</label><select id="proposed-slot" name="slot" required>${slots.map(slot => `<option value="${esc(slot.slot_date)}|${esc(slot.start_time)}">${formatDate(slot.slot_date,{weekday:'short',month:'short',day:'numeric'})} · ${formatTime(slot.start_time)} – ${formatTime(slot.end_time)}</option>`).join('')}</select></div><div class="form-field full"><label for="mentor-note">Note for the team · optional</label><textarea id="mentor-note" name="note" maxlength="1000"></textarea></div><div class="form-field full"><button class="button button-primary" type="submit">Send proposed time</button></div></form></section></div>`;
}

async function handleActionClick(event) {
  const target = event.target.closest('[data-view],[data-open-team],[data-review-action],[data-delete-slot],[data-close-modal],[data-read-notification]');
  if (!target) return false;
  if (target.dataset.view) { changeView(target.dataset.view); return true; }
  if (target.dataset.openTeam) { state.activeTeamId = target.dataset.openTeam; changeView(state.role === 'mentor' ? 'monitoring' : 'team'); return true; }
  if (target.dataset.reviewAction) {
    const id = Number(target.dataset.reviewId);
    const action = target.dataset.reviewAction;
    try {
      if (action === 'reschedule') return openReschedule(id), true;
      await api(`/api/reviews/${id}`,{method:'PATCH',body:{action}});
      await reloadWorkspace(action === 'confirm' ? 'Proposed review time confirmed.' : action === 'accept' ? 'Review accepted.' : 'Review request declined.');
    } catch (error) { toast(error.message,true); }
    return true;
  }
  if (target.dataset.deleteSlot) {
    try { await api(`/api/availability/${target.dataset.deleteSlot}`,{method:'DELETE'}); await reloadWorkspace('Availability slot removed.'); }
    catch (error) { toast(error.message,true); }
    return true;
  }
  if (target.hasAttribute('data-close-modal')) {
    if (event.target === target || target.classList.contains('modal-close')) $('#modal-root').innerHTML = '';
    return true;
  }
  if (target.dataset.readNotification) {
    try { await api(`/api/notifications/${target.dataset.readNotification}`,{method:'PATCH',body:{read:true}}); await loadNotifications(); renderNotifications(); }
    catch (error) { toast(error.message,true); }
    return true;
  }
  return false;
}

async function handleChange(event) {
  const target = event.target;
  if (target.matches('[data-team-select]')) {
    state.activeTeamId = target.value;
    return render();
  }
  if (target.matches('[data-task-check]')) {
    try { await api(`/api/tasks/${target.dataset.taskCheck}`,{method:'PATCH',body:{done:target.checked}}); await reloadWorkspace(target.checked ? 'Task marked complete.' : 'Task marked pending.'); }
    catch (error) { toast(error.message,true); }
  }
  if (target.matches('[data-milestone-check]')) {
    try { await api(`/api/milestones/${target.dataset.milestoneCheck}`,{method:'PATCH',body:{status:target.checked ? 'completed' : 'upcoming'}}); await reloadWorkspace('Milestone status updated.'); }
    catch (error) { toast(error.message,true); }
  }
}

function renderNotifications() {
  const popover = $('#notification-popover');
  const unread = state.notifications.filter(item => !item.read_at);
  const items = state.notifications.slice(0,8);
  popover.innerHTML = `<div class="notification-heading"><span>Notifications</span><small>${unread.length} new</small></div>${items.length ? items.map(item => `<button class="notification-item" data-read-notification="${item.id}"><strong>${esc(item.title)}</strong><small>${esc(item.body)} · ${esc(formatStamp(item.created_at))}</small></button>`).join('') : '<div class="notification-empty">You’re all caught up.</div>'}`;
}

async function logout() {
  try { await api('/api/logout',{method:'POST',body:{}}); } catch { /* clear local view either way */ }
  showAuth();
  $('#login-password').value = '';
  $('#login-id').value = '';
}

document.addEventListener('click', async event => {
  if (event.target.closest('[data-theme-toggle]')) { toggleTheme(); return; }
  if (event.target.closest('[data-open-signup]')) {
    $('#modal-root').innerHTML = `<div class="modal-backdrop" data-close-modal><section class="modal signup-modal" role="dialog" aria-modal="true" aria-labelledby="signup-title"><div class="modal-header"><div><h3 id="signup-title">Create your student account</h3><p>Use the USN and college email recorded for you in the imported workbook.</p></div><button class="modal-close" type="button" data-close-modal aria-label="Close">×</button></div><form id="signup-form" class="form-grid"><div class="form-field full"><label for="signup-usn">USN</label><input id="signup-usn" name="usn" maxlength="40" autocomplete="username" placeholder="Your student identifier" required></div><div class="form-field full"><label for="signup-email">College email</label><input id="signup-email" name="email" type="email" maxlength="180" autocomplete="email" placeholder="Your email from the workbook" required></div><div class="form-field full"><label for="signup-password">Create password · at least 10 characters</label><input id="signup-password" name="password" type="password" minlength="10" maxlength="200" autocomplete="new-password" required></div><div class="form-field full"><label for="signup-confirm">Confirm password</label><input id="signup-confirm" name="confirmPassword" type="password" minlength="10" maxlength="200" autocomplete="new-password" required></div><div class="form-field full"><div class="signup-security-note">Your USN and email are matched against the workbook. This local app does not send an email verification code.</div><button class="button button-primary" type="submit">Create student account</button></div></form></section></div>`;
    return;
  }
  const roleButton = event.target.closest('[data-role]');
  if (roleButton) return setRole(roleButton.dataset.role);
  const demoButton = event.target.closest('[data-demo]');
  if (demoButton) {
    const role = demoButton.dataset.demo;
    const info = state.demoInfo[role];
    if (!info) return toast('No local demo account is provisioned for this role.', true);
    const loginId = info.loginId;
    setRole(role);
    $('#login-id').value = loginId;
    if (info.defaultPasswordActive) {
      $('#login-password').value = 'MentorConnect!2026';
      return signIn(role,loginId,'MentorConnect!2026');
    }
    $('#login-password').focus();
    return toast('Enter the local demo password configured for this account.');
  }
  if (event.target.closest('#forgot-link')) {
    $('#modal-root').innerHTML = `<div class="modal-backdrop" data-close-modal><section class="modal" role="dialog" aria-modal="true"><div class="modal-header"><div><h3>Password help</h3><p>There is no email reset service configured for this local build. A workspace operator can reset an account password with the provided command-line account tool.</p></div><button class="modal-close" type="button" data-close-modal aria-label="Close">×</button></div><p class="panel-subtitle">For a college deployment, connect your institutional sign-in or configure a verified password-reset email service.</p></section></div>`;
    return;
  }
  if (event.target.closest('.password-toggle')) {
    const input = $('#login-password');
    input.type = input.type === 'password' ? 'text' : 'password';
    return;
  }
  if (event.target.closest('#mobile-menu')) { $('#sidebar').classList.add('open'); $('#mobile-shade').classList.add('show'); return; }
  if (event.target.closest('#mobile-close') || event.target.closest('#mobile-shade')) { $('#sidebar').classList.remove('open'); $('#mobile-shade').classList.remove('show'); return; }
  if (event.target.closest('#notification-button')) {
    renderNotifications();
    $('#notification-popover').classList.toggle('hidden');
    await loadNotifications();
    return;
  }
  if (!event.target.closest('#notification-popover')) $('#notification-popover').classList.add('hidden');
  if (await handleActionClick(event)) return;
  if (event.target.closest('.signout-button')) return logout();
});

document.addEventListener('submit', handleSubmit);
document.addEventListener('change', handleChange);
document.addEventListener('input', event => {
  if (event.target.closest('form')) event.target.closest('form').dataset.edited = 'true';
  if (event.target.id === 'progress-percent') $('#progress-output').value = `${event.target.value}%`;
});

let refreshingWorkspace = false;
async function refreshSharedWorkspace() {
  const editing = () => Boolean($('form[data-edited]') || $('#modal-root .modal') || document.activeElement?.matches('input, textarea, select'));
  if (!state.user || document.hidden || refreshingWorkspace || editing()) return;
  const userId = state.user.id;
  const view = state.view;
  const activeId = state.activeTeamId;
  refreshingWorkspace = true;
  try {
    const data = await api('/api/bootstrap');
    const ids = view === 'reviews' ? state.teamIds : activeId && state.bundles[activeId] ? [activeId] : [];
    const bundles = await Promise.all(ids.map(id => api(`/api/team/${encodeURIComponent(id)}`)));
    if (!state.user || state.user.id !== userId || state.view !== view || state.activeTeamId !== activeId || editing()) return;
    const changed = JSON.stringify(state.summaries) !== JSON.stringify(data.teamSummaries || []) ||
      bundles.some((bundle, index) => JSON.stringify(state.bundles[ids[index]]) !== JSON.stringify(bundle));
    state.summaries = data.teamSummaries || [];
    state.teamIds = data.teamIds || [];
    bundles.forEach((bundle, index) => { state.bundles[ids[index]] = bundle; });
    if (changed) render();
  } catch { /* Keep the current view and retry on the next refresh. */ }
  finally { refreshingWorkspace = false; }
}
window.addEventListener('focus', refreshSharedWorkspace);
document.addEventListener('visibilitychange', () => { if (!document.hidden) refreshSharedWorkspace(); });
setInterval(refreshSharedWorkspace, 20000);

async function boot() {
  try { state.theme = localStorage.getItem('mentorconnect-theme') === 'dark' ? 'dark' : 'light'; } catch { state.theme = 'light'; }
  applyTheme();
  loadDemoInfo();
  try {
    const result = await api('/api/session');
    if (result.user) await loadWorkspace();
    else showAuth();
  } catch { showAuth(); }
  setRole('student');
  setInterval(async () => {
    if (!state.user) return;
    await loadNotifications();
    if (!$('#notification-popover').classList.contains('hidden')) renderNotifications();
  }, 30000);
}
boot();
