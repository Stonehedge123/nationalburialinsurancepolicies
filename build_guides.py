# Builds the SEO guide pages (/guides/...), the /about/ page, and sitemap.xml.
# Run:  python build_guides.py   (from the repo folder). Edit content in guides_content.py.
import html, json, os, datetime
from guides_content import ARTICLES as _BASE
from guides_conditions import CONDITIONS
from guides_states import STATES

HEALTH = {"burial-insurance-with-copd", "burial-insurance-after-cancer"}
for _a in _BASE:
    _a.setdefault("category", "health" if _a["slug"] in HEALTH else "basics")
for _a in CONDITIONS:
    _a.setdefault("category", "health")
ARTICLES = _BASE + CONDITIONS + STATES
CATEGORIES = [("basics", "Costs, coverage &amp; benefits"), ("health", "Coverage with health conditions"), ("state", "Burial insurance by state")]

SITE = "https://nationalburialinsurancepolicies.com"
BRAND = "National Burial Insurance Policies"
PHONE_TEL = "+18662758784"
PHONE_TXT = "(866) 275-8784"
HOURS = "Weekdays 9 AM&ndash;6 PM ET"
UPDATED = "2026-12-16"
UPDATED_TXT = "December 2026"
ROOT = os.path.dirname(os.path.abspath(__file__))

DISCLAIMER = (
    f"{BRAND} is a referral source that provides information and access to a helpline to match "
    "consumers with companies that may provide certain insurance coverage to them. We are not an insurance "
    "company, do not act as an insurance broker, and do not make decisions about coverage. Prices, ages and "
    "benefits described on this site are general examples; actual coverage, rates and eligibility depend on the "
    "insurance company, your state and your health. Calling the helpline is free; policies you choose have premiums. "
    "Neither this site nor any plan you may be connected to is endorsed by the U.S. Government, Social Security, "
    "Medicare or the VA."
)

BEACON = """<script>
(function(){
  function send(e){var u='https://seniorhomewarranties.com/api/t?e='+e+'&p=seo&c='+encodeURIComponent(location.pathname);
    try{if(!navigator.sendBeacon(u))throw 0}catch(x){fetch(u,{mode:'no-cors',keepalive:true})}}
  send('view');
  document.addEventListener('click',function(ev){var a=ev.target.closest&&ev.target.closest('a[href^="tel:"]');if(a){send('tap')}});
})();
</script>"""


def cta(head="Talk to a licensed agent", sub="Free quotes from several carriers. No obligation, no medical exam on most plans."):
    return f"""<aside class="cta">
  <p class="cta-h">{head}</p>
  <p>{sub}</p>
  <a class="cta-btn" href="tel:{PHONE_TEL}">&#128222; Call {PHONE_TXT}</a>
  <p class="cta-small">{HOURS} &middot; Free to call</p>
</aside>"""


def page(*, path, title, description, body, schema, noindex=False, og_type="article"):
    url = SITE + path
    robots = '<meta name="robots" content="noindex" />' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large" />'
    schema_tags = "\n".join(
        f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schema
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}" />
{robots}
<link rel="canonical" href="{url}" />
<meta property="og:type" content="{og_type}" />
<meta property="og:site_name" content="{BRAND}" />
<meta property="og:title" content="{html.escape(title)}" />
<meta property="og:description" content="{html.escape(description)}" />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="{SITE}/images/casket.jpg" />
<link rel="icon" href="/images/NBIP.png" />
<link rel="stylesheet" href="/guides/guides.css" />
{schema_tags}
</head>
<body>
<header class="g-header">
  <a href="/" class="g-logo"><img src="/images/NBIP.png" alt="{BRAND}" width="180" height="60" /></a>
  <nav><a href="/guides/">Guides</a><a href="/about/">About</a></nav>
  <a class="g-call" href="tel:{PHONE_TEL}">&#128222; {PHONE_TXT}</a>
</header>
<main class="g-main">
{body}
</main>
<footer class="g-footer">
  <p><a href="/">Home</a> &middot; <a href="/guides/">Guides</a> &middot; <a href="/about/">About &amp; how we're paid</a> &middot; <a href="/privacy-policy.html">Privacy Policy</a> &middot; <a href="/terms-conditions.html">Terms</a></p>
  <p class="g-disc">{DISCLAIMER}</p>
  <p>&copy; 2026 {BRAND}</p>
</footer>
<a class="g-bar" href="tel:{PHONE_TEL}">&#128222; Call for a Free Burial Insurance Quote</a>
{BEACON}
</body>
</html>
"""


ORG = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": BRAND,
    "url": SITE + "/",
    "logo": SITE + "/images/NBIP.png",
    "telephone": "+1-866-275-8784",
}


def article_page(a, all_articles):
    path = f"/guides/{a['slug']}/"
    related = [x for x in all_articles if x["slug"] in a["related"]]
    rel_html = "".join(f'<li><a href="/guides/{r["slug"]}/">{r["h1"]}</a></li>' for r in related)
    faq_html = "".join(
        f"<details><summary>{q}</summary><p>{ans}</p></details>" for q, ans in a["faqs"]
    )
    body_html = a["body"].replace("{CTA}", cta(*a.get("cta", ())))
    body = f"""<nav class="crumbs"><a href="/">Home</a> &rsaquo; <a href="/guides/">Guides</a> &rsaquo; <span>{a['crumb']}</span></nav>
<article>
  <h1>{a['h1']}</h1>
  <p class="byline">By the {BRAND} editorial team &middot; Updated {UPDATED_TXT}</p>
  <div class="summary"><p class="summary-h">The short answer</p>{a['summary']}</div>
  {body_html}
  <h2>Frequently asked questions</h2>
  <div class="faq">{faq_html}</div>
  {cta("Get your free quote today", "A licensed agent can compare plans for your age, health and budget in one short call.")}
  <section class="related"><h2>Related guides</h2><ul>{rel_html}</ul></section>
</article>"""
    schema = [
        {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": a["h1"],
            "description": a["description"],
            "datePublished": UPDATED,
            "dateModified": UPDATED,
            "mainEntityOfPage": SITE + path,
            "image": SITE + "/images/casket.jpg",
            "author": {"@type": "Organization", "name": BRAND + " editorial team", "url": SITE + "/about/"},
            "publisher": ORG,
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}}
                for q, ans in a["faqs"]
            ],
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Guides", "item": SITE + "/guides/"},
                {"@type": "ListItem", "position": 3, "name": a["crumb"], "item": SITE + path},
            ],
        },
    ]
    return path, page(path=path, title=a["title"], description=a["description"], body=body, schema=schema)


def hub_page(all_articles):
    path = "/guides/"
    cards = ""
    for key, label in CATEGORIES:
        items = "".join(
            f'<li><a href="/guides/{a["slug"]}/"><strong>{a["h1"]}</strong><span>{a["description"]}</span></a></li>'
            for a in all_articles if a["category"] == key
        )
        cards += f'<h2>{label}</h2><ul class="cards">{items}</ul>'

    body = f"""<nav class="crumbs"><a href="/">Home</a> &rsaquo; <span>Guides</span></nav>
<h1>Burial &amp; Final Expense Insurance Guides</h1>
<p class="lead">Plain-English answers about burial insurance, funeral costs and the benefits families can count on. Written for people 50 and older and the adult children who help them plan.</p>
{cards}
{cta()}"""
    schema = [ORG, {
        "@context": "https://schema.org", "@type": "CollectionPage",
        "name": "Burial & Final Expense Insurance Guides", "url": SITE + path,
    }]
    return path, page(path=path, title="Burial & Final Expense Insurance Guides | NBIP",
                      description="Free guides on burial and final expense insurance: costs by age, coverage with health conditions, waiting periods, funeral prices and government death benefits.",
                      body=body, schema=schema, og_type="website")


def about_page():
    path = "/about/"
    body = f"""<nav class="crumbs"><a href="/">Home</a> &rsaquo; <span>About</span></nav>
<article>
<h1>About {BRAND}</h1>
<p>{BRAND} helps people 50 and older find burial and final expense insurance, the small whole life policies families use to pay for a funeral, burial or cremation and the bills that come with a death.</p>
<h2>What we do</h2>
<p>We publish free guides on this site and run a free helpline. When you call {PHONE_TXT}, you are connected with a licensed insurance agent or agency that can quote final expense plans from one or more insurance companies. You never pay us anything, and there is no obligation to buy.</p>
<h2>How we're paid</h2>
<p>We are a referral service, not an insurance company or broker. Agencies we connect callers to pay us a marketing fee for some calls. That fee never changes the price of a policy. Rates are set by the insurance company and filed with your state.</p>
<h2>How we write our guides</h2>
<ul>
<li>We explain how final expense insurance works in general. Exact ages, limits, waiting periods and prices vary by insurance company and by state, so we say so wherever it matters.</li>
<li>For government benefits (Social Security, the VA) we summarize the official rules and link to the official source so you can confirm current amounts.</li>
<li>We review every guide at least once a year and show the date it was last updated.</li>
</ul>
<h2>What we are not</h2>
<p>We are not affiliated with or endorsed by the U.S. Government, Social Security, Medicare or the Department of Veterans Affairs. Nothing on this site is financial, legal or tax advice.</p>
<p>Questions about this site? Call {PHONE_TXT} ({HOURS}).</p>
</article>
{cta()}"""
    return path, page(path=path, title=f"About Us & How We're Paid | {BRAND}",
                      description=f"Who runs {BRAND}, how our free burial insurance helpline works, and how we are paid.",
                      body=body, schema=[ORG], og_type="website")


def write(path, content):
    out = os.path.join(ROOT, path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    return out


def main():
    paths = ["/"]
    for p, c in [hub_page(ARTICLES), about_page()]:
        write(p, c); paths.append(p)
    for a in ARTICLES:
        p, c = article_page(a, ARTICLES)
        write(p, c); paths.append(p)
    urls = "".join(
        f"  <url><loc>{SITE}{p}</loc><lastmod>{UPDATED}</lastmod></url>\n" for p in paths
    )
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    print(f"Built {len(paths)} URLs into sitemap.xml")


if __name__ == "__main__":
    main()
