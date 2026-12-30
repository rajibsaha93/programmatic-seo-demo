# Programmatic SEO demo by Rajib Saha
# One template + one data file = many city pages.
# Add a city in data/cities.json, run this file, new page is ready.
# Features: homepage, internal linking, breadcrumb, Open Graph,
# LocalBusiness + FAQ schema, reviews, sitemap.
import json, os
base = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(base, "data/cities.json")))
os.makedirs(os.path.join(base, "pages"), exist_ok=True)

# Small unique line for some cities, so pages are not all the same.
city_notes = {
 "Austin": "Austin is growing fast, and new homes need plumbing and electric work every week.",
 "Dallas": "Dallas has many old houses, so repair work is common here.",
 "Houston": "Houston weather is hot and wet, so water damage repair is common.",
 "Denver": "Denver winters are cold, so pipe and heating problems come often.",
 "Phoenix": "Phoenix is very hot in summer, so AC and electric work is in high demand.",
}
# Review pool: each page picks different reviews, so pages are not identical.
reviews = [
 ("Sarah M.", "Booked in the morning, work done same day. Price was clear before start."),
 ("James L.", "Good work and clean finish. I will book again."),
 ("Priya K.", "They came on time and explained the problem in simple words."),
 ("David R.", "Fair price, no hidden cost. Very happy with the service."),
 ("Emily T.", "Quick reply and professional work from start to finish."),
 ("Michael B.", "Fixed the problem in one visit. Highly recommended."),
 ("Anna S.", "Clean, polite and on time. Booking was very easy."),
 ("Chris P.", "Good communication. They told me the cost before starting."),
 ("Laura G.", "Second time booking with them. Same good quality."),
]
CSS = """body{font-family:Arial,sans-serif;margin:0;background:#f4f7fa;color:#14213d}
header{background:#0a1f44;color:#fff;padding:36px 20px}
.wrap{max-width:820px;margin:0 auto;padding:0 20px}
header h1{margin:0 0 8px;font-size:34px}
header p{margin:0;color:#bcd3f5}
.crumb{font-size:13px;color:#bcd3f5;margin-bottom:14px}
.crumb a{color:#fff}
.stats{display:flex;gap:12px;flex-wrap:wrap;margin:-24px auto 24px}
.card{background:#fff;border-radius:12px;padding:18px 22px;box-shadow:0 2px 10px rgba(0,0,0,.08);flex:1;min-width:150px}
.card b{display:block;font-size:24px;color:#0a7c86}
.card span{color:#5a6b84;font-size:14px}
section{background:#fff;border-radius:12px;padding:22px;margin-bottom:20px;box-shadow:0 2px 10px rgba(0,0,0,.06)}
h2{margin-top:0}
.btn{display:inline-block;background:#0a7c86;color:#fff;padding:12px 22px;border-radius:8px;text-decoration:none;font-weight:bold}
.links a{display:inline-block;margin:4px 6px 4px 0;background:#e8f2f3;color:#0a5c63;padding:7px 12px;border-radius:20px;text-decoration:none;font-size:14px}
.review{border-left:4px solid #0a7c86;padding:6px 14px;margin:12px 0;background:#f7fbfb}
footer{text-align:center;color:#7a8aa0;padding:24px;font-size:13px}"""

urls = []
for idx, d in enumerate(data):
    title = f"{d['service']} in {d['city']} - Price, Reviews, Book Online"
    desc = f"Need a {d['service'].lower()} in {d['city']}? Average price {d['price']}/hour, rating {d['rating']}, {d['jobs']} jobs done. Book online."
    schema = {"@context":"https://schema.org","@type":"LocalBusiness",
              "name":f"{d['service']} in {d['city']}","areaServed":d["city"],
              "aggregateRating":{"@type":"AggregateRating","ratingValue":d["rating"],"reviewCount":d["jobs"]}}
    faq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":f"How much does a {d['service'].lower()} cost in {d['city']}?",
         "acceptedAnswer":{"@type":"Answer","text":f"Average price is {d['price']} per hour in {d['city']}."}}]}
    note = city_notes.get(d["city"], f"People in {d['city']} book {d['service'].lower()} service for home repair and regular maintenance.")
    # Internal links: other services in same city + same service in other cities
    same_city = [x for x in data if x["city"]==d["city"] and x["slug"]!=d["slug"]]
    same_service = [x for x in data if x["service"]==d["service"] and x["slug"]!=d["slug"]][:6]
    links = "".join(f'<a href="{x["slug"]}.html">{x["service"]} in {x["city"]}</a>' for x in same_city+same_service)
    page_reviews = [reviews[(idx+k) % len(reviews)] for k in range(3)]
    review_html = "".join(f'<div class="review"><b>{n}</b><p>{t}</p></div>' for n,t in page_reviews)
    html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<script type="application/ld+json">{json.dumps(schema)}</script>
<script type="application/ld+json">{json.dumps(faq)}</script>
<style>{CSS}</style></head><body>
<header><div class="wrap">
<div class="crumb"><a href="index.html">Home</a> &gt; {d['service']} &gt; {d['city']}</div>
<h1>{d['service']} in {d['city']}</h1>
<p>Trusted local {d['service'].lower()} service in {d['city']}. Book online in minutes.</p></div></header>
<div class="wrap">
<div class="stats">
<div class="card"><b>{d['price']}/hour</b><span>Average price</span></div>
<div class="card"><b>{d['rating']} / 5</b><span>Customer rating</span></div>
<div class="card"><b>{d['jobs']}+</b><span>Jobs done</span></div>
</div>
<section><h2>Why people in {d['city']} book with us</h2>
<p>{note}</p>
<p>We send verified {d['service'].lower()} professionals in {d['city']}. You see the price before booking, and you pay after the work is done.</p>
<a class="btn" href="#">Book a {d['service'].lower()} in {d['city']}</a></section>
<section><h2>Customer reviews</h2>{review_html}</section>
<section><h2>Common questions</h2>
<p><b>How much does a {d['service'].lower()} cost in {d['city']}?</b><br>Average {d['price']} per hour. Final price depends on the work.</p>
<p><b>How fast can I book?</b><br>Same day booking is available in most areas of {d['city']}.</p></section>
<section class="links"><h2>Related services</h2>{links}</section>
</div>
<footer>Demo page made with programmatic SEO - sample data</footer>
</body></html>"""
    open(os.path.join(base,"pages",d["slug"]+".html"),"w").write(html)
    urls.append(f"https://example.com/{d['slug']}/")

# Homepage: list every service and city with links
services = sorted(set(d["service"] for d in data))
home_sections = ""
for s in services:
    links = "".join(f'<a href="{d["slug"]}.html">{d["city"]}</a>' for d in data if d["service"]==s)
    home_sections += f'<section class="links"><h2>{s} by city</h2>{links}</section>'
home = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Local Home Services - Plumber, Electrician, House Cleaning</title>
<meta name="description" content="Book trusted local home services in 50 cities. Clear price, verified professionals, same day booking.">
<meta property="og:title" content="Local Home Services in 50 Cities">
<meta property="og:description" content="Plumber, electrician and house cleaning in 50 cities.">
<meta property="og:type" content="website">
<style>{CSS}</style></head><body>
<header><div class="wrap"><h1>Local Home Services</h1>
<p>Plumber, electrician and house cleaning in 50 cities. {len(data)} service pages, made from one template and one data file.</p></div></header>
<div class="wrap" style="margin-top:24px">{home_sections}</div>
<footer>Demo site made with programmatic SEO - sample data</footer>
</body></html>"""
open(os.path.join(base,"pages","index.html"),"w").write(home)
urls.insert(0,"https://example.com/")

sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls: sitemap += f"<url><loc>{u}</loc></url>\n"
sitemap += "</urlset>"
open(os.path.join(base,"pages","sitemap.xml"),"w").write(sitemap)
print("made", len(data), "pages + homepage, sitemap urls:", len(urls))
