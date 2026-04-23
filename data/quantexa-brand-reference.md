# Quantexa Brand Reference

Complete brand specifications for building HTML presentations.

---

## Colors

### Primary Palette

| Name | Hex | RGB | Usage |
|------|-----|-----|-------|
| **Deep Purple** | `#210C33` | 33, 12, 51 | Primary background, darkest shade |
| **Brand Purple** | `#30124B` | 48, 18, 75 | Headers, nav backgrounds |
| **Mid Purple** | `#571E8D` | 87, 30, 141 | Gradients, secondary elements |
| **Accent Purple** | `#9A58DA` | 154, 88, 218 | Interactive elements, highlights |
| **Light Purple** | `#C9A0F0` | 201, 160, 240 | Light accents |

### Accent Colors

| Name | Hex | RGB | Usage |
|------|-----|-----|-------|
| **Teal** | `#1AE2BF` | 26, 226, 191 | Primary accent, CTAs, success states |
| **Teal Dark** | `#15B89C` | 21, 184, 156 | Teal hover states |
| **Amber** | `#FFC000` | 255, 192, 0 | Warnings, attention |

### Neutrals

| Name | Hex | Usage |
|------|-----|-------|
| **White** | `#FFFFFF` | Backgrounds, text on dark |
| **Off White** | `#F7F5FA` | Alt backgrounds |
| **Light Gray** | `#E8E4ED` | Borders, dividers |
| **Text Dark** | `#210C33` | Primary text |
| **Text Muted** | `#6B5E7B` | Secondary text |

### CSS Variables (Copy/Paste Ready)

```css
:root {
  --deep-purple: #210C33;
  --brand-purple: #30124B;
  --mid-purple: #571E8D;
  --accent-purple: #9A58DA;
  --light-purple: #C9A0F0;
  --teal: #1AE2BF;
  --teal-dark: #15B89C;
  --amber: #FFC000;
  --white: #FFFFFF;
  --off-white: #F7F5FA;
  --light-gray: #E8E4ED;
  --text-dark: #210C33;
  --text-muted: #6B5E7B;
}
```

---

## Typography

### Font Family

**Primary:** Inter (Google Fonts)

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
```

```css
font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
```

### Font Weights

| Weight | Name | Usage |
|--------|------|-------|
| 300 | Light | Subtitles, large display text |
| 400 | Regular | Body text |
| 500 | Medium | Nav links, labels |
| 600 | Semibold | Table headers, tags |
| 700 | Bold | Headings, card titles |
| 800 | Extrabold | Hero titles, metrics |

### Type Scale

| Element | Size | Weight | Letter Spacing |
|---------|------|--------|----------------|
| Hero H1 | clamp(36px, 5vw, 64px) | 800 | -1.5px |
| Section H2 | clamp(28px, 3vw, 42px) | 700 | -0.8px |
| Card H3 | 18px | 700 | - |
| Body | 14px | 400 | - |
| Small/Tags | 11-13px | 600-700 | 1-2px (uppercase) |
| Metrics | 28px | 800 | -0.5px |

---

## Logo

### Primary Logotype
- Full wordmark: "quantexa" in lowercase
- Purple text on light backgrounds, white text on dark backgrounds
- The 'q' has a distinctive teal swoosh as its tail
- Two color variations: dark (for light backgrounds) and light (for dark backgrounds)

### Q Lettermark
- Standalone Q mark used as favicon, app icon, small spaces
- Consists of two elements:
  1. **Q body**: Brand Purple (#30124B) rounded square/circle shape with opening at bottom-right
  2. **Teal swoosh**: Teal (#1AE2BF) checkmark/swoosh extending diagonally from bottom-right at ~45°
- The swoosh forms the distinctive "tail" of the Q
- Never place Q in a colored box or modify the proportions

### Q Lettermark SVG (Inline)
```html
<svg viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg">
  <!-- Q body: rounded square with gap -->
  <path d="M20 4C11.2 4 4 11.2 4 20C4 28.8 11.2 36 20 36C24.4 36 28.4 34.2 31.2 31.2L28 28C26 30 23.2 31.2 20 31.2C13.9 31.2 8.8 26.1 8.8 20C8.8 13.9 13.9 8.8 20 8.8C26.1 8.8 31.2 13.9 31.2 20C31.2 22.4 30.4 24.6 29.2 26.4" stroke="#30124B" stroke-width="4" stroke-linecap="round" fill="none"/>
  <!-- Teal swoosh/checkmark tail -->
  <path d="M24 24L36 36" stroke="#1AE2BF" stroke-width="4" stroke-linecap="round"/>
</svg>
```

---

## Gradients

### Primary Background Gradient
```css
background: linear-gradient(160deg, var(--deep-purple) 0%, var(--brand-purple) 40%, var(--mid-purple) 100%);
```

### Section Divider Gradient
```css
background: linear-gradient(135deg, var(--brand-purple), var(--mid-purple));
```

### Accent Gradient (Badges, CTAs)
```css
background: linear-gradient(135deg, var(--teal), var(--accent-purple));
```

### Purple Accent Gradient
```css
background: linear-gradient(135deg, var(--accent-purple), var(--mid-purple));
```

### Ambient/Decorative Gradient
```css
background: radial-gradient(circle at 30% 70%, rgba(26, 226, 191, 0.08) 0%, transparent 50%),
            radial-gradient(circle at 70% 30%, rgba(154, 88, 218, 0.1) 0%, transparent 50%);
```

---

## Component Styles

### Navigation Bar
```css
nav {
  background: rgba(33, 12, 51, 0.92);
  backdrop-filter: blur(20px);
  border-bottom: 1px solid rgba(154, 88, 218, 0.2);
  height: 64px;
}
```

### Cards
```css
.card {
  background: var(--white);
  border: 1px solid var(--light-gray);
  border-radius: 16px;
  padding: 32px;
}
.card:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 32px rgba(33, 12, 51, 0.08);
  border-color: var(--accent-purple);
}
```

### Dark Cards
```css
.dark .card {
  background: rgba(255,255,255,0.06);
  border-color: rgba(255,255,255,0.1);
}
```

### Section Tags
```css
.section-tag {
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 2px;
  color: var(--teal);
  padding: 4px 12px;
  background: rgba(26, 226, 191, 0.1);
  border-radius: 4px;
}
```

### Tags/Badges
```css
.tag {
  font-size: 11px;
  font-weight: 600;
  padding: 3px 8px;
  border-radius: 4px;
  background: rgba(154, 88, 218, 0.1);
  color: var(--accent-purple);
}
```

### Status Badges
```css
.pb-done { background: rgba(26, 226, 191, 0.15); color: var(--teal-dark); }
.pb-dev { background: rgba(154, 88, 218, 0.15); color: var(--mid-purple); }
.pb-req { background: rgba(255, 192, 0, 0.15); color: #B8860B; }
.pb-plan { background: rgba(107, 94, 123, 0.12); color: var(--text-muted); }
```

### Bullet Points (Teal Dots)
```css
li::before {
  content: '';
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--teal);
}
```

### Metrics Box
```css
.metric {
  padding: 16px 24px;
  background: linear-gradient(135deg, rgba(26, 226, 191, 0.08), rgba(26, 226, 191, 0.02));
  border: 1px solid rgba(26, 226, 191, 0.15);
  border-radius: 12px;
}
.metric .value { font-size: 28px; font-weight: 800; color: var(--teal-dark); }
.metric .label { font-size: 12px; font-weight: 600; text-transform: uppercase; }
```

---

## Slide Types

### 1. Title/Hero Slide
- Full gradient background (deep-purple to mid-purple)
- Centered content
- H1 with subtitle in teal
- Meta text (date, company) in muted white

### 2. Section Divider
- Gradient background
- Centered H2 with teal underline (80px x 4px)
- Optional subtitle in teal

### 3. Content Slide (Light)
- White or off-white background
- Section tag + H2 header
- Card grid layout (cols-2, cols-3, cols-4)

### 4. Content Slide (Dark)
- Deep purple background
- White text
- Cards with translucent backgrounds

---

## Spacing & Layout

| Element | Value |
|---------|-------|
| Slide padding | 100px 80px 60px |
| Card padding | 32px |
| Card gap | 24px |
| Card border-radius | 16px |
| Small border-radius | 4-8px |
| Nav height | 64px |

---

## Animations

### Float (Background)
```css
@keyframes float {
  0%, 100% { transform: translate(0, 0) rotate(0deg); }
  33% { transform: translate(2%, -1%) rotate(1deg); }
  66% { transform: translate(-1%, 1%) rotate(-0.5deg); }
}
```

### Fade In Up (Cards)
```css
@keyframes fadeInUp {
  from { opacity: 0; transform: translateY(30px); }
  to { opacity: 1; transform: translateY(0); }
}
```

---

## Quick Reference: Color Semantics

| Purpose | Color |
|---------|-------|
| Success, positive, CTA | Teal (`#1AE2BF`) |
| Interactive, links | Accent Purple (`#9A58DA`) |
| Warning, attention | Amber (`#FFC000`) |
| Primary branding | Brand Purple (`#30124B`) |
| Backgrounds (dark) | Deep Purple (`#210C33`) |
| Borders | Light Gray (`#E8E4ED`) |

---

## Responsive Breakpoints

| Breakpoint | Behavior |
|------------|----------|
| > 1024px | Full grid layouts |
| 768-1024px | Reduce columns (4->2, 3->2) |
| < 768px | Single column, stack metrics |
