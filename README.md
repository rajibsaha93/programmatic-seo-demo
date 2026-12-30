# Programmatic SEO Demo - Local Service Pages

I made this small project to show how programmatic SEO works for
local service businesses.

One template + one data file = many city pages. I do not write every
page by hand. I add a city in `data/cities.json`, run `generate.py`,
and the new page is ready with title, meta description, LocalBusiness
schema, FAQ schema, and sitemap.

The demo data has 50 cities and 3 services, so it makes 150 pages. Example pages: Plumber in Austin, Electrician in Dallas, House Cleaning in Houston.
The prices and ratings in the data file are sample data for the demo.

## How to run
python3 generate.py
Pages will be inside the `pages` folder.

## Why I made it
I work in SEO since 2020. Many clients need hundreds of city pages
or service pages. I wanted to show I can build this structure myself,
not only give advice.

Rajib Saha
