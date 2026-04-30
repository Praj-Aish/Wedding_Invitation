# PRD — Prajwal & Aishwarya (#PandA) Wedding Website

## Original Problem Statement
Create a modern, romantic multi-page wedding website with smooth animations, storytelling design, and interactive elements for Prajwal ❤️ Aishwarya. Wedding date: 13 May 2026, Dhaare Muhurta 11:00 AM, Reception 7:30 PM, Bhanavi Convention Hall (https://bit.ly/PwedsA). Pages: Home, Our Story, Gallery. Hashtag #PandA. Glassmorphism, burgundy + gold + ivory palette.

## Architecture
- Frontend-only React app (FastAPI backend untouched, default `/api/` ping route)
- React Router multi-page (`/`, `/story`, `/gallery`)
- Tailwind CSS with custom palette + animations
- No 3rd-party LLM/integrations; ambient music streamed from CDN (Pixabay)

## Tech
- React 19, react-router-dom 7, lucide-react, Tailwind, shadcn (UI base preserved)

## What's Implemented (2026-04-30)
- Living animated gradient/ripple background (burgundy/gold radial layers + grain)
- Sticky glass navigation with mobile menu
- Hero: P & A title, "Our Journey Together", #PandA hashtag, live countdown to 13 May 2026 11:00 IST
- Wedding details glass cards (Date, Muhurta, Reception, Venue) + View Location CTA → `https://bit.ly/PwedsA`
- HTML5 Canvas scratch-card revealing date/venue/#PandA
- Floating love-note hearts (3 corners), Memory pop-ups (auto), Surprise button with confetti modal
- Our Story: alternating timeline with 5 editable chapters + closing #PandA card
- Gallery: masonry grid + lightbox (keyboard nav, ESC) + #PandA hover overlay
- Footer with #PandA glow
- Ambient music toggle (CDN, muted by default)

## User Personas
- Couple (Prajwal, Aishwarya) — share invite link
- Guests — view details, RSVP intent, gallery, story

## Backlog / Next Tasks
- P1: Real photos upload UI
- P1: Story editor (CMS-light) so the couple can edit timeline without code
- P2: RSVP form with backend persistence (MongoDB)
- P2: Guest message wall / well-wishes
- P3: Multi-language (English + Kannada)

## Test Credentials
N/A — public read-only website.
