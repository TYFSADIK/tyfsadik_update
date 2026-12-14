from svgdiagram import Flow, Stack, Timeline

PAGE = "work/web-development/crown-shisha.html"

build = (
    Flow("crownshisha-build", "From source files to crownshisha.ca",
         "Content lives in three JSON files and 17 page fragments. One Python script with no dependencies turns them "
         "into the finished site, a checker fails the deploy on any broken link or schema, and GitHub Pages serves it "
         "behind Cloudflare.", cols=4)
    .node("data", "site.json, content.json, flavours.json", "phone, hours, areas, services, packages, 12 flavours", at=(0, 0), color="yellow")
    .node("pages", "17 page fragments", "front matter + placeholders", at=(1, 0), color="yellow")
    .node("build", "build.py", "Python standard library only", at=(0, 1), span=1, color="blue")
    .node("site", "_site", "pages, sitemap, llms.txt, feeds for AI", at=(0, 2), color="green")
    .node("check", "tools/check.py", "links, anchors, JSON-LD, h1, title lengths", at=(1, 2), color="purple")
    .node("pages_host", "GitHub Pages", "deployed by Actions on every push", at=(0, 3), color="grey")
    .node("cf", "Cloudflare", "DNS, HTTPS", at=(1, 3), color="orange")
    .edge("data", "build").edge("pages", "build", exit="r", enter="b")
    .edge("build", "site").edge("site", "check", exit="b", enter="t")
    .edge("check", "pages_host", label="pass").edge("pages_host", "cf", exit="b", enter="t")
)

stack = (
    Stack("crownshisha-stack", "What each page carries",
          "Every page is plain HTML that works without JavaScript; scripts add the flavour filter, the planner, the "
          "booking form and video playback on top.")
    .layer("Content", ["Services x 5", "12 flavours,\n3 collections", "3 packages +\nplanner", "FAQ, reviews,\n12 areas"], "yellow")
    .layer("Search", ["LocalBusiness +\nFoodService", "Service, Offer,\nMenu", "FAQPage,\nBreadcrumbList", "sitemap,\nOpen Graph"], "blue")
    .layer("AI assistants", ["llms.txt", "llms-full.txt", "robots.txt allows\nAI crawlers", "Speakable"], "purple")
    .layer("Media", ["13 clips AV1 +\nH.264", "WebP posters", "play only\non screen"], "green")
    .layer("Booking", ["4-step form", "email or\nWhatsApp", "no server,\nno tracking"], "orange")
)

timeline = (
    Timeline("crownshisha-timeline", "Build status",
             "The two older sites were merged into one repository, rebuilt, and moved to crownshisha.ca; "
             "the old repositories are archived.")
    .phase("Lounge site", "2023, Faiaz Shisha", "done")
    .phase("Flavour page", "separate subdomain", "done")
    .phase("One new site", "17 pages, SEO", "done")
    .phase("Video", "13 clips", "done")
    .phase("Live", "crownshisha.ca", "done")
    .phase("Real event footage", "and photos", "next")
)

DIAGRAMS = [build, stack, timeline]
