# Sukun · Barcelona — landing page concept

A one-page, mobile-first landing page concept for **Sukun سكون Specialty Coffee**, Carrer de les Navas de Tolosa 320, Barcelona.

Concept by [Rebecca Pearce Design](https://rebeccapearce.design).

## What's in it

- Full menu in six tabbed sections, with extras
- Hero with the café name, a live "open now / closed" badge (Barcelona time), and menu / directions buttons
- About, menu highlights, photo gallery, Google reviews, opening hours and address, contact
- Spanish first, with an ES / EN switch
- Google-ready business data (address, hours) and a link preview for sharing
- Light and dark mode (follows the device, with a Claro / Oscuro switch in the footer), scroll animations (off when the visitor prefers reduced motion)

## Files

| Path | What it is |
|---|---|
| `index.html` | The finished page. One self-contained file, with images embedded. Open it in a browser or host it anywhere. |
| `src/template.html` | The page source. Images are written as `{{name}}` placeholders. |
| `src/images/` | The edited photos used on the page. |
| `build.py` | Rebuilds `index.html` from the template and images. |

## Editing

1. Change `src/template.html`, or replace a photo in `src/images/` (keep the file name).
2. Run `python3 build.py`.
3. Open `index.html` to check it.

The full menu (sections, items, prices and extras) lives in the `M` array near the bottom of the template. Opening hours are in two places: the hours list in the "Visita" section and the `H` object in the script, which drives the live open/closed badge.

## Still to confirm with the café

- Phone / WhatsApp number (to add WhatsApp and Call buttons; contact currently goes through Instagram DM)
- Menu prices (taken from a menu posted on Instagram)
- Higher-resolution originals of the photos

## Photos and content

Photos and reviews belong to Sukun and their customers and are used here only for this concept. Fonts load from Google Fonts.
