# Crown Shisha

Written by [Taki Sadik](../../about) · Last updated 2026-12-13 · 6 min read

The website for Crown Shisha Catering, a mobile shisha service for weddings, corporate events and private parties across the Greater Toronto Area

## Overview

Crown Shisha Catering brings a shisha lounge to events across Toronto and the GTA. Its website had grown into two separate projects, a lounge-style site and a flavour menu on its own subdomain. I merged them into one repository and rebuilt everything: a 17-page site on its own domain, built to turn a visitor into a quote request and to be found by both search engines and AI assistants.

The site is static: one Python script with no dependencies builds every page from JSON content files, and GitHub Pages serves it behind Cloudflare at [crownshisha.ca](https://crownshisha.ca/). It has light and dark themes, works without JavaScript, and checks itself on every deploy. It replaces my earlier [Faiaz Shisha](faiaz-shisha) lounge site from 2023.

## What Is on the Site

| Page | What it does |
| --- | --- |
| Home | Video hero, trust points, services, a reel of how the service runs, flavours, packages, reviews, service areas and a call to book |
| Services (5 pages) | Corporate events, weddings, private parties and custom events, each with its own video, what is included and questions answered |
| Flavours | 12 flavours in 3 collections, with filter, search, intensity, sweetness and cooling ratings, pairings, and a “my mix” list kept in the browser |
| Packages | Essential, Premium and Executive, a comparison table, and a planner that suggests a package from the guest count and hours |
| How it works, Reviews, FAQ, About, Service areas | The booking steps, testimonials, grouped questions, the story, and 12 towns across the GTA |
| Contact | A four-step booking form that writes the request into an email or a WhatsApp message, with a 19+ confirmation and a spam trap; no server and no tracking |
| Privacy, Terms, 404 | Plain-language policies and a helpful not-found page |

## How It Is Built

Content separate from layout. The phone number, hours, service areas, services, packages, reviews, FAQ and all 12 flavours live in three JSON files. Pages are HTML fragments with a small block of front matter (title, description, breadcrumb, video) and placeholders such as {{packages}} or {{faq:weddings}}. Changing the phone number or adding a flavour is a one-line edit, and every page, the structured data and the AI summaries pick it up.

A check before every deploy. GitHub Actions builds the site, then tools/check.py fails the deploy on a broken link or in-page anchor, invalid JSON-LD, a page without exactly one heading, or a title or description too long for search results. A repository variable builds a no-index preview under a sub-path, which is how the new site was reviewed before it replaced the old one.

## Search and AI Assistants

- Structured data on every page. One schema.org graph per page: the business as a LocalBusiness and FoodService with hours, phone, price range and 12 served areas; each service as a Service with its offers; the flavours as a Menu; the packages as an OfferCatalog; FAQPage and BreadcrumbList; and a ReserveAction that points to the booking form.

- For AI assistants. llms.txt gives a short, linked summary of the business and llms-full.txt the full text of every page, so an assistant asked about shisha catering in Toronto can answer from the source. robots.txt welcomes the search and assistant crawlers by name.

- The basics, everywhere. A title and description written for each page, canonical links, Open Graph and Twitter cards with a shared image, en-CA language tags, geo tags, a sitemap with images, a web app manifest, and pages that read well with JavaScript off.

## Video Without the Weight

The site uses 13 short clips: a hero, one per service, and a reel on the home page. Each is encoded twice, AV1 for browsers that support it and H.264 as the fallback, with a WebP poster, 32 MB for all of them. A clip plays only while it is on screen, does not play at all for visitors who ask for reduced motion or save data, and has a pause button. The poster of the first clip on a page is preloaded, so the page looks finished before any video arrives.

## Moving to crownshisha.ca

The domain already pointed at the old site, so the switch had to happen without a broken link. The new site was built and reviewed as a no-index preview, then the custom domain moved to the new repository, the old /flavour/ address got a redirect to the new flavours page, the old GitHub Pages site was switched off, and both old repositories were archived rather than deleted. After the move every page was checked live for errors, layout on phones, and video playback.

## What I Learned

- A small generator beats a framework for a small business. About 700 lines of Python produce every page, the sitemap and the AI summaries. There is nothing to update and nothing that breaks on its own.

- A containing block can be hiding in your CSS. The mobile menu sized itself to the header instead of the screen, because backdrop-filter on the header makes it the containing block for fixed children. The menu now hangs from the bottom of the header.

- Write the facts once. Keeping phone, hours and areas in one JSON file means the visible page, the structured data and llms.txt can never disagree.

## What Is Next

- Photos and video from real Crown Shisha events.

- A Google Business Profile linked from the structured data.

- More reviews, collected after each event.

## Cite This Page

**Q: Citation formats**

A: Plain text
