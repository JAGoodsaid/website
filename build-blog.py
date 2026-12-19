"""Build the Field Notes blog from Markdown files in posts/.

Usage:
  python3 build-blog.py            # publish every post dated today or earlier
  python3 build-blog.py --preview  # also build future-dated (queued) posts, for local review only

Each post is posts/YYYY-MM-DD-slug.md and starts with front matter:

  ---
  title: Post title
  date: 2026-12-26
  description: One-sentence summary for the blog index, search and social cards.
  tags: GTM Engineering, AI
  ---

Posts dated in the future stay queued: they are not built, listed, or added to the
feed or sitemap until you run this script on or after their date. That is how the
weekly cadence works: write ahead, then rebuild each week (or on any push).

Supported Markdown: ## and ### headings, paragraphs, - and 1. lists, > quotes,
**bold**, *italic*, `code`, [links](https://example.com) and --- rules.
No dependencies are needed.
"""
import sys, re, html, json, datetime
from pathlib import Path
from email.utils import format_datetime

ROOT = Path(__file__).resolve().parent
POSTS = ROOT / 'posts'
OUT = ROOT / 'blog'
BASE = 'https://www.jagoodsaid.com/'
AUTHOR = 'Jasmine Goodsaid'
BLOG_NAME = 'Field Notes'
BLOG_DESC = ('A weekly blog by Jasmine Goodsaid on GTM engineering, applied AI, revenue '
             'operations and shipping internal tools like products.')
HOME_LATEST = 3

preview = '--preview' in sys.argv
today = datetime.date.today()
esc = lambda s: html.escape(s, quote=True)


# ---------- Markdown (small, predictable subset) ----------
def inline(text):
    text = html.escape(text, quote=False)
    code = []
    text = re.sub(r'`([^`]+)`', lambda m: code.append(m.group(1)) or f'\x00{len(code)-1}\x00', text)
    def link(m):
        label, url = m.group(1), m.group(2)
        external = url.startswith('http')
        attrs = ' target="_blank" rel="noopener noreferrer"' if external else ''
        return f'<a class="inline-link" href="{url.replace(chr(34), "%22")}"{attrs}>{label}</a>'
    text = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', link, text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', text)
    return re.sub('\x00(\\d+)\x00', lambda m: f'<code>{code[int(m.group(1))]}</code>', text)


def markdown(src):
    out, para, items, kind = [], [], [], None
    def flush():
        nonlocal para, items, kind
        if para:
            out.append('<p>' + inline(' '.join(para)) + '</p>'); para = []
        if items:
            out.append(f'<{kind}>' + ''.join(f'<li>{inline(i)}</li>' for i in items) + f'</{kind}>')
            items, kind = [], None
    for raw in src.splitlines():
        line = raw.strip()
        if not line:
            flush(); continue
        if m := re.match(r'(#{2,3})\s+(.*)', line):
            flush(); n = len(m.group(1)); out.append(f'<h{n}>{inline(m.group(2))}</h{n}>'); continue
        if line == '---':
            flush(); out.append('<hr>'); continue
        if line.startswith('>'):
            flush(); out.append('<blockquote><p>' + inline(line.lstrip('> ')) + '</p></blockquote>'); continue
        if m := re.match(r'[-*]\s+(.*)', line):
            if para or kind == 'ol': flush()
            kind = 'ul'; items.append(m.group(1)); continue
        if m := re.match(r'\d+[.)]\s+(.*)', line):
            if para or kind == 'ul': flush()
            kind = 'ol'; items.append(m.group(1)); continue
        if items:  # continuation of a list item
            items[-1] += ' ' + line; continue
        para.append(line)
    flush()
    return '\n'.join(out)


# ---------- Load posts ----------
def load(path):
    text = path.read_text(encoding='utf-8')
    m = re.match(r'---\n(.*?)\n---\n(.*)', text, re.S)
    if not m: sys.exit(f'{path.name}: missing front matter')
    meta = dict(line.split(':', 1) for line in m.group(1).splitlines() if ':' in line)
    meta = {k.strip(): v.strip() for k, v in meta.items()}
    for key in ('title', 'date', 'description'):
        if not meta.get(key): sys.exit(f'{path.name}: front matter needs {key}')
    slug = re.sub(r'^\d{4}-\d{2}-\d{2}-', '', path.stem)
    body = m.group(2)
    words = len(re.findall(r'\w+', body))
    return {
        'title': meta['title'], 'description': meta['description'], 'slug': slug,
        'date': datetime.date.fromisoformat(meta['date']),
        'tags': [t.strip() for t in meta.get('tags', '').split(',') if t.strip()],
        'html': markdown(body), 'minutes': max(1, round(words / 230)),
        'url': BASE + f'blog/{slug}.html',
    }

all_posts = sorted((load(p) for p in POSTS.glob('*.md')), key=lambda p: p['date'], reverse=True)
posts = [p for p in all_posts if preview or p['date'] <= today]
queued = [p for p in all_posts if p not in posts]


# ---------- Shared page parts ----------
def fmt(d): return d.strftime('%b %-d, %Y')

def head(title, desc, url, kind, extra_ld):
    image = BASE + 'assets/portfolio-preview.png'
    metas = [
        f'<title>{esc(title)}</title>',
        f'<meta name="description" content="{esc(desc)}">',
        f'<meta name="author" content="{AUTHOR}">',
        '<meta name="robots" content="index,follow,max-image-preview:large">',
        '<meta name="theme-color" content="#1B8F74">',
        '<link rel="icon" href="../assets/JG.svg" type="image/svg+xml">',
        '<link rel="icon" href="../assets/favicon-96.png" sizes="96x96" type="image/png">',
        '<link rel="apple-touch-icon" href="../assets/Logo.png">',
        f'<link rel="canonical" href="{esc(url)}">',
        f'<link rel="alternate" type="application/rss+xml" title="{BLOG_NAME} by {AUTHOR}" href="{BASE}blog/feed.xml">',
    ]
    for k, v in [('type', kind), ('locale', 'en_US'), ('site_name', AUTHOR), ('title', title),
                 ('description', desc), ('url', url), ('image', image)]:
        metas.append(f'<meta property="og:{k}" content="{esc(v)}">')
    for k, v in [('card', 'summary_large_image'), ('title', title), ('description', desc), ('image', image)]:
        metas.append(f'<meta name="twitter:{k}" content="{esc(v)}">')
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Person', '@id': BASE + '#jasmine', 'name': AUTHOR,
         'sameAs': ['https://www.linkedin.com/in/jasminegoodsaid/']}, extra_ld]}
    metas.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>')
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            + '\n'.join(metas) + '\n<link rel="stylesheet" href="../css/styles.css">\n</head>')

def header(back_href, back_label):
    return ('<body>\n<a class="skip" href="#main">Skip to content</a>\n'
            '<header class="header"><div class="container case-nav">'
            '<a class="brand" href="../index.html"><img src="../assets/JG.png" alt=""> Jasmine Goodsaid</a>'
            f'<a class="inline-link" href="{back_href}">{back_label}</a></div></header>')

FOOTER = ('<footer><div class="container footer-inner"><a class="brand" href="../index.html">'
          '<img src="../assets/JG.png" alt=""><span>Jasmine Goodsaid</span></a>'
          f'<p>© {today.year} Jasmine A. Goodsaid · <a class="inline-link" href="feed.xml">RSS</a></p>'
          '</div></footer>\n</body></html>\n')

def tag_list(tags):
    return '<ul class="post-tags" aria-label="Topics">' + ''.join(f'<li>{esc(t)}</li>' for t in tags) + '</ul>' if tags else ''

def card(p, href):
    return (f'<article class="post-card"><p class="post-meta"><time datetime="{p["date"]}">{fmt(p["date"])}</time>'
            f' · {p["minutes"]} min read</p><h3><a href="{href}">{esc(p["title"])}</a></h3>'
            f'<p>{esc(p["description"])}</p>{tag_list(p["tags"])}'
            f'<a class="inline-link" href="{href}" aria-label="Read {esc(p["title"])}">Read post <span aria-hidden="true">↗</span></a></article>')


# ---------- Write post pages ----------
OUT.mkdir(exist_ok=True)
for stale in OUT.glob('*.html'):
    stale.unlink()  # rebuilt below; removes renamed or still-queued posts

for i, p in enumerate(posts):
    newer = posts[i - 1] if i > 0 else None
    older = posts[i + 1] if i + 1 < len(posts) else None
    ld = {'@type': 'BlogPosting', '@id': p['url'] + '#post', 'headline': p['title'],
          'description': p['description'], 'datePublished': p['date'].isoformat(),
          'author': {'@id': BASE + '#jasmine'}, 'url': p['url'], 'keywords': ', '.join(p['tags']),
          'isPartOf': {'@type': 'Blog', 'name': BLOG_NAME, 'url': BASE + 'blog/'}}
    pager = '<nav class="post-pager" aria-label="More posts">'
    pager += (f'<a href="{older["slug"]}.html"><span>← Previous</span>{esc(older["title"])}</a>' if older else '<span></span>')
    pager += (f'<a class="next" href="{newer["slug"]}.html"><span>Next →</span>{esc(newer["title"])}</a>' if newer else '<span></span>')
    pager += '</nav>'
    page = (head(f'{p["title"]} | {AUTHOR}', p['description'], p['url'], 'article', ld) + '\n'
            + header('index.html', '← All posts') + '\n'
            '<main id="main" class="section container case-page post-page"><article>\n'
            f'<p class="eyebrow">{BLOG_NAME.upper()} · {" · ".join(t.upper() for t in p["tags"][:2])}</p>'
            f'<h1>{esc(p["title"])}</h1>'
            f'<p class="case-byline">By {AUTHOR} · <time datetime="{p["date"]}">{fmt(p["date"])}</time> · {p["minutes"]} min read</p>'
            f'<p class="lead">{esc(p["description"])}</p>\n<div class="post-body">\n{p["html"]}\n</div>\n'
            f'{tag_list(p["tags"])}\n'
            '<aside class="case-toolbox post-cta"><h2>Building something similar?</h2>'
            '<p>I write about the systems I build every week. If you are hiring for GTM engineering, '
            'revenue systems or applied AI, <a class="inline-link" href="https://www.linkedin.com/in/jasminegoodsaid/" '
            'target="_blank" rel="noopener noreferrer">let’s connect on LinkedIn</a> or '
            '<a class="inline-link" href="mailto:jagoodsaid@gmail.com">email me</a>.</p></aside>\n'
            f'{pager}\n</article></main>\n' + FOOTER)
    (OUT / f'{p["slug"]}.html').write_text(page, encoding='utf-8')


# ---------- Blog index ----------
index_ld = {'@type': 'Blog', '@id': BASE + 'blog/#blog', 'name': BLOG_NAME, 'url': BASE + 'blog/',
            'description': BLOG_DESC, 'author': {'@id': BASE + '#jasmine'},
            'blogPost': [{'@type': 'BlogPosting', 'headline': p['title'], 'url': p['url'],
                          'datePublished': p['date'].isoformat()} for p in posts]}
all_tags = sorted({t for p in posts for t in p['tags']})
index = (head(f'{BLOG_NAME} | Weekly writing on GTM engineering & applied AI | {AUTHOR}', BLOG_DESC,
              BASE + 'blog/', 'website', index_ld) + '\n'
         + header('../index.html', '← Portfolio') + '\n'
         '<main id="main" class="section container blog-index">\n'
         f'<div class="blog-hero"><p class="eyebrow">{BLOG_NAME.upper()} · A NEW POST EVERY WEEK</p>'
         '<h1>Notes from the systems<br><span class="muted">behind growth.</span></h1>'
         f'<p class="lead">{esc(BLOG_DESC)}</p>'
         '<p class="blog-subscribe"><a class="inline-link" href="feed.xml">Subscribe via RSS <span aria-hidden="true">↗</span></a></p>'
         + (('<p class="blog-topics">Topics: ' + ' · '.join(esc(t) for t in all_tags) + '</p>') if all_tags else '')
         + '</div>\n<div class="post-list">\n'
         + '\n'.join(card(p, f'{p["slug"]}.html') for p in posts)
         + '\n</div>\n</main>\n' + FOOTER)
(OUT / 'index.html').write_text(index, encoding='utf-8')


# ---------- RSS feed ----------
def rfc822(d): return format_datetime(datetime.datetime(d.year, d.month, d.day, 12, tzinfo=datetime.timezone.utc))
items = ''.join(
    f'<item><title>{esc(p["title"])}</title><link>{p["url"]}</link><guid>{p["url"]}</guid>'
    f'<pubDate>{rfc822(p["date"])}</pubDate><description>{esc(p["description"])}</description>'
    + ''.join(f'<category>{esc(t)}</category>' for t in p['tags']) + '</item>' for p in posts)
feed = ('<?xml version="1.0" encoding="utf-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
        f'<title>{BLOG_NAME} by {AUTHOR}</title><link>{BASE}blog/</link><description>{esc(BLOG_DESC)}</description>'
        f'<language>en-us</language><atom:link href="{BASE}blog/feed.xml" rel="self" type="application/rss+xml"/>'
        f'{items}</channel></rss>\n')
(OUT / 'feed.xml').write_text(feed, encoding='utf-8')


# ---------- Homepage "latest writing" block ----------
home = ROOT / 'index.html'
src = home.read_text(encoding='utf-8')
block = ('<!-- blog:start (generated by build-blog.py) -->\n'
         + '\n'.join(card(p, f'blog/{p["slug"]}.html') for p in posts[:HOME_LATEST])
         + '\n<!-- blog:end -->')
src, n = re.subn(r'<!-- blog:start.*?<!-- blog:end -->', lambda m: block, src, flags=re.S)
if n: home.write_text(src, encoding='utf-8')


# ---------- Sitemap: keep portfolio URLs, refresh blog URLs ----------
sitemap = ROOT / 'sitemap.xml'
if sitemap.exists():
    locs = [l for l in re.findall(r'<loc>(.*?)</loc>', sitemap.read_text()) if '/blog/' not in l]
    locs += [BASE + 'blog/'] + [p['url'] for p in posts]
    sitemap.write_text("<?xml version='1.0' encoding='utf-8'?>\n<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">\n"
                       + ''.join(f'  <url>\n    <loc>{l}</loc>\n  </url>\n' for l in locs) + '</urlset>')

print(f'Built {len(posts)} post(s)' + (' (preview: includes queued posts — do not deploy)' if preview else '')
      + (f'; {len(queued)} queued: ' + ', '.join(f'{p["date"]} {p["slug"]}' for p in reversed(queued)) if queued else ''))
