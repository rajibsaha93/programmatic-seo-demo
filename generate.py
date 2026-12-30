# Programmatic SEO demo by Rajib Saha
# One template + one data file = many city pages.
# Add a city in data/cities.json, run this file, new page is ready.
import json, os
base = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(base, "data/cities.json")))
os.makedirs(os.path.join(base, "pages"), exist_ok=True)
urls = []
for d in data:
    title = f"{d['service']} in {d['city']} - Price, Reviews, Book Online"
    desc = f"Need a {d['service'].lower()} in {d['city']}? Average price {d['price']}/hour, rating {d['rating']}, {d['jobs']} jobs done. Book online."
    schema = {"@context":"https://schema.org","@type":"LocalBusiness",
              "name":f"{d['service']} in {d['city']}",
              "areaServed":d["city"],
              "aggregateRating":{"@type":"AggregateRating","ratingValue":d["rating"],"reviewCount":d["jobs"]}}
    faq = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":f"How much does a {d['service'].lower()} cost in {d['city']}?",
         "acceptedAnswer":{"@type":"Answer","text":f"Average price is {d['price']} per hour in {d['city']}."}}]}
    html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>{title}</title>
<meta name="description" content="{desc}">
<script type="application/ld+json">{json.dumps(schema)}</script>
<script type="application/ld+json">{json.dumps(faq)}</script>
</head><body>
<h1>{d['service']} in {d['city']}</h1>
<p>Average price: {d['price']}/hour. Rating {d['rating']} from {d['jobs']} jobs.</p>
<h2>Common questions</h2>
<p><b>How much does a {d['service'].lower()} cost in {d['city']}?</b> Average {d['price']} per hour.</p>
</body></html>"""
    path = os.path.join(base, "pages", d["slug"] + ".html")
    open(path, "w").write(html)
    urls.append(f"https://example.com/{d['slug']}/")
    print("made", path)
sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls: sitemap += f"<url><loc>{u}</loc></url>\n"
sitemap += "</urlset>"
open(os.path.join(base, "pages/sitemap.xml"), "w").write(sitemap)
print("sitemap ready with", len(urls), "urls")
