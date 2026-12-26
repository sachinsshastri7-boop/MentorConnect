# MentorConnect design system

## Direction

MentorConnect is an academic project workspace. Its interface uses an editorial heading face with a clear humanist sans serif for controls and records. Warm paper surfaces, evergreen navigation, and a small rust accent establish a calm campus character. The visual system avoids decorative dashboard art and makes team, progress, review, and feedback information the focus.

## Typography

- **Headings:** Literata, with Georgia as the local fallback.
- **Interface and body:** Source Sans 3, with Segoe UI as the local fallback.
- **Hierarchy:** Page titles use a 31–40px range, panel titles 19px, body text 14–16px, and supporting labels 12–14px. Compact metadata remains legible and uses sentence case.
- **Loading:** Google Fonts are loaded from fonts.googleapis.com. System fallbacks keep layout usable when the font service is unavailable.

## Color and surfaces

- **Page:** `#f5f4ef`, a warm neutral.
- **Surface:** `#fffefa`.
- **Primary ink:** `#28332f`.
- **Evergreen action:** `#315c4b`.
- **Muted text:** `#66736d`.
- **Accent:** restrained rust `#9a6446` in the sign-in headline.
- **Lines:** `#e2e4dd`, used as low contrast separators.
- Status colors are reserved for meaningful review, deadline, or progress states.
- Dark mode uses a deep evergreen charcoal base and lighter sage foregrounds.

## Layout and components

- Desktop navigation is 274px wide. The content column is centered and capped at 1510px.
- Cards use a consistent 16px radius, generous 20–24px padding, and subtle shadows.
- Active navigation uses a padded sage surface and a short inset evergreen rail. It has no outline-only selection state.
- Buttons use a 46px minimum height, stay on one line, and keep consistent vertical alignment.
- Tables, team rosters, and project records use 13–15px text. Status pills are aligned with the related record and reserved for meaningful states.
- The sign-in layout uses typography and whitespace. The decorative orbit illustration and synthetic member bubbles were removed.
- Existing hand-drawn line icons remain because they are consistent and contextual. The brand mark is a compact custom SVG.

## Responsive behavior

- At 1080px the sign-in columns tighten and dashboard statistic cards use two columns.
- At 800px the sidebar becomes a slide-in menu, the content uses one column, and the sign-in story yields to the form.
- At 540px page padding and card padding contract, tables scroll horizontally, and flexible controls wrap as groups. Button labels remain on one line.
- Reduced-motion preferences disable smooth scrolling and nonessential transitions.

## Audit findings addressed

1. The active sidebar item was a thin bordered row with a weak visual cue. It now has consistent inset padding, a quiet filled state, and a short leading rail.
2. Workspace labels and table headers used tiny, widely tracked uppercase text. They now use sentence case and larger sizes.
3. A green live dot and multiple colored pills appeared without useful context. The unlabelled role dot was removed. Status pills remain only for real data states and have consistent padding.
4. The login story used a blue radial glow and a fabricated network illustration. Both were removed in favor of typography and whitespace.
5. Thin hard borders and small rounded boxes appeared across cards, inputs, and controls. They now use low contrast dividers, consistent radii, and restrained shadows.
6. Buttons had small type and flexible content that could wrap. Controls now have a stable minimum height and `white-space: nowrap`.
7. The app mixed Segoe UI with a late Times New Roman override that enlarged only selected workspace elements. Literata and Source Sans 3 now establish one consistent hierarchy across sign-in and dashboards.
8. The earlier palette relied on bright generic blue surfaces and blue gradients. Evergreen, warm neutral, and a limited rust accent now guide the interface. Dark mode follows the same palette.
9. Sidebar help content had no action behind it and added a generic prompt. That block was removed. Existing custom line icons remain, while the MentorConnect mark is now a crisp SVG.

## Files

- `static/styles.css` contains the design tokens, component styles, dark theme, and responsive rules.
- `static/index.html` loads the fonts and contains the brand and sign-in structure.
- `static/app.js` supplies sentence-case navigation labels and page eyebrow text.
