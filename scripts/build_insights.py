"""Builds /insights/ (blog index) and /insights/<slug>/ pages from scripts/posts.json,
and refreshes the insights entries in sitemap.xml. Run from the repo root:
    python3 scripts/build_insights.py
New weekly post: add an entry to posts.json (newest anywhere; sorted by date), add its
1200x900 image to assets/img/, run this script."""
import json, re, os, html
B = 'https://www.zghighleveldevs.com/'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tpl = open(os.path.join(ROOT, 'reviews/index.html'), encoding='utf-8').read()
HEAD = tpl[:tpl.index('<main id="main"')]
FOOT = tpl[tpl.index('<footer class="ftr">'):].replace('<script src="/reviews.js" defer></script>\n', '')
OLD_T = re.search(r'<title>(.*?)</title>', HEAD).group(1)
OLD_D = re.search(r'<meta name="description" content="([^"]+)">', HEAD).group(1)
OLD_IMG = re.search(r'<meta property="og:image" content="([^"]+)">', HEAD).group(1)
OLD_ALT = re.search(r'<meta property="og:image:alt" content="([^"]+)">', HEAD).group(1)
ARROW = '<svg class="i" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CAL = 'https://api.leadconnectorhq.com/widget/booking/Km0nlAk8Qe2W4bS4EdKs'
e = lambda s: html.escape(s, quote=True)

def head(title, desc, url, img, alt, w, h, ld, ogtype='website'):
    s = HEAD
    s = s.replace(f'<title>{OLD_T}</title>', f'<title>{e(title)}</title>')
    s = s.replace(OLD_T, e(title)).replace(OLD_D, e(desc))
    s = s.replace('https://www.zghighleveldevs.com/reviews/', url)
    s = s.replace(OLD_IMG, B + 'assets/img/' + img).replace(OLD_ALT, e(alt))
    s = re.sub(r'<meta property="og:image:width" content="\d+"><meta property="og:image:height" content="\d+">',
               f'<meta property="og:image:width" content="{w}"><meta property="og:image:height" content="{h}">', s)
    s = s.replace('<meta property="og:type" content="website">', f'<meta property="og:type" content="{ogtype}">')
    s = s.replace('<!-- SEO:end -->', '<script type="application/ld+json">' + json.dumps(ld) + '</script>\n<!-- SEO:end -->')
    return s.replace('<body class="ab-page rvw-page">', '<body class="ab-page ins-page">')

def nice(d):
    import datetime
    return datetime.date.fromisoformat(d).strftime('%-d %B %Y')

posts = sorted(json.load(open(os.path.join(ROOT, 'scripts/posts.json'), encoding='utf-8')), key=lambda p: p['date'], reverse=True)
author = {"@type": "Person", "name": "Ghayas Ahmed", "url": B + "about/", "jobTitle": "Founder & CEO, ZG HighLevel Devs"}

# Index page
T = 'Insights & Blog | Ghayas Ahmed, ZG HighLevel Devs'
D = 'Weekly insights from Ghayas Ahmed, Founder & CEO of ZG HighLevel Devs, on lead follow-up, AI automation, GoHighLevel, ads and growing a service business.'
ld = {"@context": "https://schema.org", "@type": "Blog", "@id": B + "insights/#blog", "url": B + "insights/", "name": T, "description": D,
      "author": author, "publisher": {"@id": B + "#org"},
      "blogPost": [{"@type": "BlogPosting", "headline": p['title'], "url": B + f"insights/{p['slug']}/", "datePublished": p['date'],
                    "image": B + 'assets/img/' + p['image'], "author": {"@type": "Person", "name": "Ghayas Ahmed"}} for p in posts]}
cards = ''.join(f'''
      <article class="ins-card rv">
        <a class="ins-card-img" href="/insights/{p['slug']}/"><img src="/assets/img/{p['image']}" alt="{e(p['alt'])}" width="1200" height="900" loading="{'eager' if i < 3 else 'lazy'}"></a>
        <div class="ins-card-body">
          <p class="ins-meta"><time datetime="{p['date']}">{nice(p['date'])}</time> · Ghayas Ahmed</p>
          <h2><a href="/insights/{p['slug']}/">{e(p['title'])}</a></h2>
          <p>{e(p['excerpt'])}</p>
          <a class="ins-more" href="/insights/{p['slug']}/">Read the article {ARROW}</a>
        </div>
      </article>''' for i, p in enumerate(posts))
body = f'''<main id="main" class="ab insm">
  <section class="ab-hero ins-hero">
    <div class="wrap">
      <nav class="ab-crumb rv" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><span aria-current="page">Insights</span></nav>
      <p class="tag-pill rv">Insights &amp; Blog · New every week</p>
      <h1 class="ab-h1 rv">Stop losing leads <span class="grad-text">you already paid for</span></h1>
      <p class="ab-lead rv">Practical ideas from Ghayas Ahmed, Founder &amp; CEO of ZG HighLevel Devs, on lead follow-up, AI automation, ads and running your whole growth system inside GoHighLevel. A new article every week.</p>
    </div>
  </section>
  <section class="sec">
    <div class="wrap ins-grid">{cards}
    </div>
  </section>
  <section class="ab-cta-wrap"><div class="wrap"><div class="ab-cta rv">
    <h2>Want this working in your business?</h2>
    <p>Book a free 30-minute call and we'll show you where your leads are slipping through.</p>
    <div class="ab-jumps"><a class="btn btn-white" href="{CAL}" data-cal>Book a free call {ARROW}</a><a class="btn btn-outline-w" href="/portfolio/">See the portfolio</a></div>
  </div></div></section>
</main>
'''
os.makedirs(os.path.join(ROOT, 'insights'), exist_ok=True)
open(os.path.join(ROOT, 'insights/index.html'), 'w', encoding='utf-8').write(
    head(T, D, B + 'insights/', posts[0]['image'], posts[0]['alt'], 1200, 900, ld) + body + FOOT)

# Article pages
for p in posts:
    url = B + f"insights/{p['slug']}/"
    faq = p.get('faq', [])
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "@id": url + "#post", "headline": p['title'], "description": p['description'], "url": url,
         "mainEntityOfPage": url, "datePublished": p['date'], "dateModified": p['date'], "author": author, "publisher": {"@id": B + "#org"},
         "isPartOf": {"@id": B + "insights/#blog"},
         "image": {"@type": "ImageObject", "url": B + 'assets/img/' + p['image'], "width": 1200, "height": 900, "caption": p['alt'],
                   "creator": {"@type": "Person", "name": "Ghayas Ahmed"}, "creditText": "ZG HighLevel Devs", "copyrightNotice": "ZG HighLevel Devs"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": B},
            {"@type": "ListItem", "position": 2, "name": "Insights", "item": B + "insights/"},
            {"@type": "ListItem", "position": 3, "name": p['title'], "item": url}]}]
        + ([{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}] if faq else [])}
    faq_html = ''.join(f'<details class="ins-q"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq)
    more = [x for x in posts if x['slug'] != p['slug']][:2]
    more_html = ''.join(f'<a class="ins-rel" href="/insights/{x["slug"]}/"><img src="/assets/img/{x["image"]}" alt="{e(x["alt"])}" width="1200" height="900" loading="lazy"><b>{e(x["title"])}</b></a>' for x in more)
    body = f'''<main id="main" class="ab insm">
  <article class="ins-art">
    <header class="ab-hero ins-hero"><div class="wrap ins-narrow">
      <nav class="ab-crumb rv" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/insights/">Insights</a></nav>
      <p class="ins-meta rv"><time datetime="{p['date']}">{nice(p['date'])}</time> · By <a href="/about/">Ghayas Ahmed</a>, Founder &amp; CEO, ZG HighLevel Devs</p>
      <h1 class="ab-h1 rv">{e(p['title'])}</h1>
      <p class="ab-lead rv">{e(p['excerpt'])}</p>
    </div></header>
    <div class="wrap ins-narrow">
      <figure class="ins-hero-img"><img src="/assets/img/{p['image']}" alt="{e(p['alt'])}" width="1200" height="900"><figcaption>{e(p['alt'])}</figcaption></figure>
      <div class="ins-body">{p['body']}</div>
      {'<section class="ins-faq"><h2>Questions we get asked</h2>' + faq_html + '</section>' if faq else ''}
      <aside class="ins-author"><img src="/assets/img/ghayas-ahmed-email-signature.png" alt="Ghayas Ahmed, Founder & CEO of ZG HighLevel Devs" width="72" height="72" loading="lazy"><div><b>Ghayas Ahmed</b><span>Founder &amp; CEO of ZG HighLevel Devs. GoHighLevel, AI and business growth expert helping 25+ businesses across the US and UK stop losing leads.</span></div><a class="btn btn-red btn-sm" href="{CAL}" data-cal>Book a free call {ARROW}</a></aside>
      {'<section class="ins-more-wrap"><h2>More insights</h2><div class="ins-rels">' + more_html + '</div></section>' if more else ''}
    </div>
  </article>
</main>
'''
    d = os.path.join(ROOT, 'insights', p['slug'])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(
        head(f"{p['title']} | Ghayas Ahmed, ZG HighLevel Devs", p['description'], url, p['image'], p['alt'], 1200, 900, ld, 'article') + body + FOOT)

# Sitemap
sm_path = os.path.join(ROOT, 'sitemap.xml')
sm = open(sm_path, encoding='utf-8').read()
sm = re.sub(r'\s*<url><loc>https://www\.zghighleveldevs\.com/insights/[^<]*</loc>.*?</url>', '', sm, flags=re.S)
newest = posts[0]['date']
img = lambda f: f'<image:image><image:loc>{B}assets/img/{f}</image:loc></image:image>'
entries = f'  <url><loc>{B}insights/</loc><lastmod>{newest}</lastmod><changefreq>weekly</changefreq><priority>0.8</priority>' + ''.join(img(p['image']) for p in posts) + '</url>\n'
entries += ''.join(f'  <url><loc>{B}insights/{p["slug"]}/</loc><lastmod>{p["date"]}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority>{img(p["image"])}</url>\n' for p in posts)
sm = sm.replace('</urlset>', entries + '</urlset>')
open(sm_path, 'w', encoding='utf-8').write(sm)
print('built', len(posts), 'posts')
