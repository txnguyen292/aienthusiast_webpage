# Daily Enthusiasts Webapp - TODO

## Current Status
Migration from Flask to Reflex (pure Python) is **80-90% complete**. Core functionality is working, but some features and cleanup remain.

---

## Phase 1: Complete Missing Features (High Priority)

### 1. Add External Links Display ⏳
**File**: `dailyenthusiasts/__init__.py`

- [ ] Create `icon_component()` function to render SVG icons
- [ ] Add external links section to `article_detail()` function
- [ ] Style external links with icons (colab, medium)
- [ ] Test with `fintech-support-llm.md` article (has 2 external links)

**Why**: The `ArticleState` already loads external links from article frontmatter, but there's no UI to display them.

**Assets available**:
- `assets/icons/colab.svg`
- `assets/icons/medium.svg`

---

### 2. Update Contact Information ⏳
**File**: `dailyenthusiasts/site.py`

- [ ] Replace LinkedIn URL: `"linkedin.com/in/yourprofile"` → actual profile
- [ ] Replace Calendly URL: `"https://calendly.com/yourname/intro-call"` → actual booking link
- [ ] Verify email address is correct

**Current placeholders**:
```python
"linkedin": "linkedin.com/in/yourprofile",
"calendly": "https://calendly.com/yourname/intro-call"
```

---

### 3. Add SEO Meta Tags ⏳
**File**: `dailyenthusiasts/__init__.py`

- [ ] Add `rx.Head()` components to pages with:
  - Page title tags
  - Meta description
  - Open Graph tags (og:title, og:description, og:image, og:url)
  - Twitter card metadata (twitter:card, twitter:title, twitter:description)
- [ ] Create dynamic meta tags for article pages (use article title, summary)
- [ ] Add canonical URLs

**Benefits**: Better search engine ranking and social media sharing previews

---

### 4. Add Favicon ⏳
**Files**: `assets/` directory

- [ ] Create or obtain favicon.ico file
- [ ] Add favicon to `assets/` directory
- [ ] Reference in `rxconfig.py` or app configuration
- [ ] Test favicon appears in browser tab

---

## Phase 2: Cleanup Legacy Files

### 5. Remove Flask Remnants 🧹
**Directories/Files to delete**:

- [ ] Delete `app/` directory (Flask application)
- [ ] Delete `templates/` directory (Jinja2 HTML templates)
- [ ] Delete `static/` directory (duplicate CSS/icons)
- [ ] Delete `main.py` (Flask entry point)
- [ ] Delete `app/__pycache__/` and other `__pycache__` directories

**Why**: These are no longer used. The app is now pure Python with Reflex.

**Keep**: `mockups/` directory (design reference - optional to keep)

---

### 6. Update .gitignore 📝
**File**: `.gitignore`

- [ ] Add Reflex-specific patterns:
  ```
  .web/
  .reflex/
  *.db
  ```
- [ ] Add Python cache patterns:
  ```
  __pycache__/
  *.py[cod]
  *$py.class
  ```
- [ ] Add environment and IDE patterns if missing

---

## Phase 3: Optional Enhancements (Future)

### 7. Custom 404 Page 💡
- [ ] Create branded 404 error page
- [ ] Add navigation back to homepage
- [ ] Style to match site design

---

### 8. Analytics Integration 📊
- [ ] Choose analytics platform (Google Analytics, Plausible, etc.)
- [ ] Add tracking code to app
- [ ] Set up conversion tracking for Calendly clicks
- [ ] Configure event tracking for article views

---

### 9. Sitemap Generation 🗺️
- [ ] Re-enable sitemap plugin in `rxconfig.py` or implement custom
- [ ] Generate XML sitemap with all pages and articles
- [ ] Submit to Google Search Console

---

### 10. RSS Feed 📡
- [ ] Create `/rss.xml` route
- [ ] Generate RSS XML with article metadata
- [ ] Add RSS link to site header/footer

---

### 11. Search Functionality 🔍
- [ ] Add search bar to articles section
- [ ] Implement client-side filtering by title/tags/content
- [ ] Add tag filtering/browsing

---

### 12. Advanced Features (Low Priority)
- [ ] Dark mode toggle
- [ ] Newsletter signup form
- [ ] Related articles section on article pages
- [ ] Article categories/archive page
- [ ] Interactive AI demos (as mentioned in README)
- [ ] Performance optimization (image lazy loading, etc.)

---

## Testing Checklist

- [ ] Run `reflex run` and verify app starts without errors
- [ ] Test homepage loads at http://localhost:3000
- [ ] Test all 3 articles load correctly:
  - `/articles/ai-guardrails`
  - `/articles/fintech-support-llm`
  - `/articles/roadmap-to-roi`
- [ ] Test external links display on fintech article
- [ ] Test responsive design on mobile/tablet/desktop
- [ ] Test all contact links work (email, LinkedIn, Calendly)
- [ ] Verify SEO meta tags in page source
- [ ] Test 404 handling for non-existent article

---

## Deployment Checklist

- [ ] Update contact URLs with real information
- [ ] Test production build: `reflex export --frontend-only`
- [ ] Choose hosting platform (Reflex hosting, Vercel, etc.)
- [ ] Configure custom domain
- [ ] Set up SSL certificate
- [ ] Submit sitemap to search engines
- [ ] Monitor analytics

---

## Notes

**Tech Stack**:
- Reflex 0.6.0+ (pure Python web framework)
- Markdown + PyYAML (content management)
- Custom CSS with CSS variables (theming)

**Content**:
- Articles stored in `content/articles/*.md`
- YAML frontmatter for metadata
- Automatic slug generation

**Architecture**:
- Repository pattern (`articles.py`)
- Dataclass models (`Article`, `ExternalLink`)
- Configuration dict (`site.py`)
- Component-based UI (`__init__.py`)

---

**Last Updated**: 2025-11-14
