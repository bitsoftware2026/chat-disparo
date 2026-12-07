---
version: alpha
name: google.com
description: Minimal, high-contrast consumer search homepage with a centered search experience, sparse navigation, and soft rounded controls. Typography is Roboto-first, with Google Sans Text used for primary action buttons where available.
colors:
  primary: "#0b57d0"
  secondary: "#1f1f1f"
  tertiary: "#5f6368"
  neutral:
    background: "#ffffff"
    surface: "#ffffff"
    border: "#e5e7eb"
    text: "#1f1f1f"
    muted: "#5f6368"
  on-surface: "#1f1f1f"
  error: "#d93025"
typography:
  fontFamily: "Roboto"
  fontFallbacks:
    - "Roboto"
    - "Arial"
    - "sans-serif"
  headline-display:
    fontFamily: "Roboto"
    fontSize: "32px"
    lineHeight: "38px"
    letterSpacing: "0px"
    fontWeight: 700
  headline-lg:
    fontFamily: "Roboto"
    fontSize: "24px"
    lineHeight: "29px"
    letterSpacing: "0px"
    fontWeight: 700
  headline-md:
    fontFamily: "Roboto"
    fontSize: "20px"
    lineHeight: "24px"
    letterSpacing: "0px"
    fontWeight: 600
  body-lg:
    fontFamily: "Roboto"
    fontSize: "18px"
    lineHeight: "22px"
    letterSpacing: "0px"
    fontWeight: 400
  body-md:
    fontFamily: "Roboto"
    fontSize: "16px"
    lineHeight: "normal"
    letterSpacing: "0px"
    fontWeight: 400
  body-sm:
    fontFamily: "Roboto"
    fontSize: "14px"
    lineHeight: "normal"
    letterSpacing: "0px"
    fontWeight: 400
  label-lg:
    fontFamily: "Roboto"
    fontSize: "16px"
    lineHeight: "normal"
    letterSpacing: "0px"
    fontWeight: 500
  label-md:
    fontFamily: "Roboto"
    fontSize: "14px"
    lineHeight: "normal"
    letterSpacing: "0px"
    fontWeight: 500
  label-sm:
    fontFamily: "Roboto"
    fontSize: "12px"
    lineHeight: "normal"
    letterSpacing: "0px"
    fontWeight: 500
rounded:
  none: "0px"
  sm: "4px"
  md: "8px"
  lg: "6px"
  xl: "100px"
  full: "9999px"
spacing:
  xs: "4px"
  sm: "12px"
  md: "20px"
  lg: "32px"
  xl: "108px"
components:
  button:
    primary:
      backgroundColor: "#0b57d0"
      color: "#ffffff"
      borderRadius: "100px"
      borderWidth: "0px"
      borderStyle: "none"
      padding: "10px 12px"
      minWidth: "85px"
      minHeight: "48px"
      fontFamily: "Google Sans Text"
      fontFallbacks:
        - "Google Sans Text"
        - "Roboto"
        - "Helvetica"
        - "Arial"
        - "sans-serif"
      fontSize: "14px"
      fontWeight: 500
      textDecoration: "none"
      boxShadow: "none"
    secondary:
      backgroundColor: "transparent"
      color: "#1f1f1f"
      borderRadius: "0px"
      borderWidth: "0px"
      borderStyle: "none"
      padding: "10px 12px"
      minWidth: "85px"
      minHeight: "48px"
      fontFamily: "Roboto"
      fontFallbacks:
        - "Roboto"
        - "Arial"
        - "sans-serif"
      fontSize: "14px"
      fontWeight: 500
      textDecoration: "none"
      boxShadow: "none"
    link:
      backgroundColor: "transparent"
      color: "#ff0000"
      borderRadius: "0px"
      borderWidth: "0px"
      borderStyle: "none"
      padding: "0px"
      minWidth: "0px"
      minHeight: "0px"
      fontFamily: "Roboto"
      fontFallbacks:
        - "Roboto"
        - "Arial"
        - "sans-serif"
      fontSize: "14px"
      fontWeight: 400
      textDecoration: "underline"
      boxShadow: "none"
  card:
    backgroundColor: "#ffffff"
    color: "#ff0000"
    borderColor: "#e5e7eb"
    borderWidth: "1px"
    borderStyle: "solid"
    borderRadius: "8px"
    padding: "16px"
    boxShadow: "none"
---

# Overview

google.com is intentionally spare: a white canvas, centered logo, prominent search field, and a small set of utility links. The visual hierarchy depends on whitespace, simple alignment, and a single strong accent blue for the main action. Supporting text stays low-contrast and compact. The screenshot shows a light homepage with top-right account actions, a centered search control, and minimal footer links.

# Colors

Use a near-white background and dark gray text as the default foundation. Reserve blue for primary action states and brand emphasis.

- Primary: `#0b57d0`
- Secondary text / controls: `#1f1f1f`
- Tertiary / muted text: `#5f6368`
- Background and surface: `#ffffff`
- Border: `#e5e7eb`
- Error: `#d93025`

Guidance:
- Keep most surfaces white.
- Use color sparingly; the interface should feel calm, not saturated.
- Avoid heavy gradients, shadows, or multi-color UI treatments outside of branding.

# Typography

Roboto is the default reading and interface face. Use Google Sans Text only for primary button treatment when available.

- `headline-display`: 32px / 38px, 700
- `headline-lg`: 24px / 29px, 700
- `headline-md`: 20px / 24px, 600
- `body-lg`: 18px / 22px, 400
- `body-md`: 16px / normal, 400
- `body-sm`: 14px / normal, 400
- `label-lg`: 16px / normal, 500
- `label-md`: 14px / normal, 500
- `label-sm`: 12px / normal, 500

Guidance:
- Prefer short labels and low line count.
- Keep letter spacing at `0px`.
- Use medium weight for buttons and small navigational actions.
- Do not introduce decorative or condensed display type.

# Layout

The homepage is centered and symmetric with large surrounding whitespace.

- Global canvas: white background, edge-to-edge
- Primary content: centered both horizontally and vertically
- Top navigation: small utility links aligned to the left and right edges
- Footer: anchored to bottom, split left/center/right groups
- Search module: central focal point with logo above, buttons below

Spacing tokens:
- `xs`: 4px
- `sm`: 12px
- `md`: 20px
- `lg`: 32px
- `xl`: 108px

Guidance:
- Keep vertical spacing generous around the central search area.
- Use simple row alignment for utility groups.
- Avoid dense card grids or sidebars on the homepage.

# Elevation & Depth

Depth is minimal. Most elements rely on border, spacing, and subtle shape rather than shadow.

- Default shadow: none
- Mild shadow token exists for raised or transient surfaces, but should be used sparingly
- Cards, menus, and overlays should feel light and unobtrusive

Guidance:
- Prefer flat surfaces with thin borders.
- Use stronger depth only for active overlays or floating popups.
- Do not layer multiple shadows on the same element.

# Shapes

Shapes are mostly soft for primary actions and neutral for text links.

- `none`: `0px`
- `sm`: `4px`
- `md`: `8px`
- `lg`: `16px`
- `xl`: `100px`
- `full`: `9999px`

Guidance:
- Use pill geometry for primary action buttons.
- Use 8px radius for cards and containers.
- Keep secondary utility links square and unadorned.

# Components

## Button

### Primary
Use for the main call to action.

- Background: `#0b57d0`
- Text: `#ffffff`
- Radius: `100px`
- Size: 14px text, 10px 12px padding, 48px minimum height
- Weight: 500
- No border, no shadow

### Secondary
Use for neutral navigation and adjacent actions.

- Transparent background
- Text: `#1f1f1f`
- Radius: `0px`
- Size: 14px text, 10px 12px padding, 48px minimum height
- Weight: 500
- No border, no shadow

### Link
Use for tertiary actions in footers and lightweight utility areas.

- Transparent background
- Red link color in the extracted styleguide, though production usage on google.com is typically dark utility text; treat red as a token, not a recommendation for broad application.
- Underlined text
- No padding, border, or shadow

## Card

Use cards sparingly for grouped content or dropdown-like surfaces.

- White background
- 1px light border
- 8px radius
- 16px padding
- No shadow

## Search field

The search field is the primary interaction pattern on the page, though its exact internal tokenization is not fully exposed in the source data. Treat it as a wide, low-profile, rounded container with subtle border treatment and embedded icon actions.

Guidance:
- Keep the field centered and horizontally dominant.
- Include compact icon buttons for voice, image, or AI-related actions only when relevant.
- Preserve a calm, uncluttered interior.

# Do's and Don'ts

## Do
- Do center the logo and search experience on a mostly empty white page.
- Do keep top and footer links small, lightweight, and horizontally spaced.
- Do use blue only for the primary action or active emphasis.
- Do use Roboto with 14–16px body text for most UI.
- Do keep shadows off by default.
- Do use pill-shaped primary buttons and simple borders for surfaces.
- Do anchor utility navigation to the page edges rather than clustering it near the center.

## Don't
- Don't fill the homepage with panels, promos, or dense content blocks.
- Don't use strong gradients, dark surfaces, or saturated decorative colors.
- Don't add heavy elevation to buttons, cards, or the search box.
- Don't use large headline text for routine navigation labels.
- Don't make the primary button square or overly tall.
- Don't break the centered composition with left-aligned main content.
- Don't introduce ornate motion or complex chrome that competes with search.