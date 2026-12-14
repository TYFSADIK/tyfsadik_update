from svgdiagram import Flow, Stack, Timeline

PAGE = "work/infrastructure/model-vault.html"

arch = (
    Flow("modelvault-arch", "From the source hubs to a visitor's download",
         "The admin adds a model from Hugging Face, the Huffing Face mirror or NVIDIA's catalog. A managed queue "
         "downloads it with the Hugging Face CLI and verifies it, a torrent is built from the finished files, and nginx "
         "serves files behind a per-request check while Cloudflare Tunnel publishes the site.", cols=4)
    .node("hf", "Hugging Face", "official files and SHA-256", at=(0, 0), color="yellow")
    .node("huff", "Huffing Face", "mirror, checked against HF hashes", at=(0, 1), color="purple")
    .node("nv", "NVIDIA build catalog", "95 models, 44 with public weights", at=(0, 2), color="green")
    .node("admin", "Admin portal", "add, filter, queue, verify", at=(0, 3), color="orange")
    .node("queue", "Download manager", "hf CLI jobs, retries, disk reserve", at=(1, 1), span=2, color="blue")
    .node("store", "Model storage", "original files + checksums", at=(2, 0), color="grey")
    .node("tor", "Torrent builder", "torf, trackers, HTTPS web seed", at=(2, 1), color="purple")
    .node("app", "FastAPI + SQLite", "pages, APIs, file gate", at=(2, 2), color="blue")
    .node("nginx", "nginx", "files with range requests", at=(3, 1), color="grey")
    .node("cf", "Cloudflare Tunnel", "HTTPS, no open ports", at=(3, 2), color="orange")
    .node("users", "Visitors and agents", "browser, wget, aria2, torrents", at=(3, 3), color="green")
    .edge("hf", "queue").edge("huff", "queue").edge("nv", "admin", exit="r", enter="l")
    .edge("admin", "queue", exit="b", enter="t")
    .edge("queue", "store", exit="b", enter="t").edge("store", "tor", exit="r", enter="l")
    .edge("store", "nginx", exit="b", enter="t").edge("app", "nginx", label="allow", exit="b", enter="t")
    .edge("nginx", "cf", exit="r", enter="l").edge("cf", "users", exit="r", enter="l")
)

stack = (
    Stack("modelvault-stack", "What the site gives each kind of visitor",
          "Every model page works without JavaScript; scripts add the hardware fit, live progress and the animations.")
    .layer("Download", ["Browser files", "wget / aria2\nlists", "Magnet +\n.torrent", "sha256.txt"], "yellow")
    .layer("Choose", ["Specs from\nconfig.json", "Model card", "Hardware fit\nfor 37 devices", "VRAM calculator"], "green")
    .layer("Learn", ["Install guides\nper OS", "Formats and\nquantization", "Torrent guide", "Run snippets\nfor 6 runtimes"], "blue")
    .layer("Search engines", ["Dataset +\nDataDownload", "FAQPage,\nHowTo", "Share images", "Sitemap +\nIndexNow"], "purple")
    .layer("AI agents", ["llms.txt", "Markdown per\nmodel", "JSON catalog", "robots.txt\nwelcomes bots"], "orange")
)

timeline = (
    Timeline("modelvault-timeline", "Build status",
             "From a download script to a public vault with an admin portal, discovery and torrents.")
    .phase("Mirror script", "first models", "done")
    .phase("Public site", "catalog, model pages", "done")
    .phase("Admin portal", "queue, discover", "done")
    .phase("Explore, hardware, learn", "for visitors", "done")
    .phase("SEO and torrents", "agents, web seed", "done")
    .phase("Full catalog", "Kimi, Ergo, DeepSeek", "doing")
    .phase("Open source kit", "run your own vault", "next")
)

DIAGRAMS = [arch, stack, timeline]
