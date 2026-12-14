# Model Vault

Written by [Taki Sadik](../../about) · Last updated 2026-12-14 · 8 min read

A self-hosted mirror of open weight AI models: free, resumable downloads with checksums and torrents, a guide to what your hardware can run, and an admin portal that pulls models from Hugging Face and NVIDIA's catalog

## Overview

Model Vault keeps copies of important open weight AI models on hardware I run and lets anyone download them for free, with no account. Every model has its original files, SHA-256 checksums, a torrent, a hardware guide and install steps, so a beginner can go from "which model?" to a running model on their own machine.

It started as a folder of downloads and a script. It is now a full application: a Python backend that mirrors models from Hugging Face in a managed queue, a public site with a catalog, an explorer for the NVIDIA build catalog and all of Hugging Face, a hardware calculator and long-form guides, and a private admin portal to run it all from anywhere. The catalog holds nine models today, from a 28B Qwen merge to three 1.6 TB Kimi K3.1 Pro variants, about 6.5 TB in total.

## Why I Built It

Open weights are only open if people can actually get them. Large models live in a handful of places, downloads of hundreds of gigabytes fail and restart, and access can be narrowed by policy, outages or a repository going private. I wanted a mirror that keeps working copies available, verifies that they are byte for byte the publisher's files, and teaches people how to run them on hardware they own.

Every model is shared under its own license, and every license in the vault explicitly allows redistribution: Apache 2.0, MIT, and the Qwen, Kimi, Ergo and NVIDIA open model licenses. The license file travels with each download and is shown on each model page.

## What Visitors Get

| Page | What it does |
| --- | --- |
| Home | An animated vault scene driven by live numbers (catalog mirrored, download speed, data served), search across every open model, a "What can my PC run?" answer, a rotating showcase and the full catalog with filters |
| Model pages | Specs read from each model's config (parameters, context, experts, layers), the rendered model card, every file with size and SHA-256, a magnet link and .torrent, wget and aria2 commands, run snippets for six runtimes, a hardware matrix and the license text |
| Explore | The NVIDIA build catalog with each model's exact Hugging Face weights, plus live search of Hugging Face and the Huffing Face mirror, each with size, license, a fit badge and a "Get it" dialog with download and run commands for the visitor's system |
| Hardware | Pick a device from 37 (laptops, RTX cards, Macs, Jetson, DGX Spark and Station, H100 to GB200 NVL72) and see every model that fits, the best precision and an estimated speed, plus a VRAM calculator |
| Learn | Guides for choosing a model, VRAM and quantization, downloading, torrents, and installing Ollama, LM Studio, llama.cpp, vLLM, SGLang, MLX, Open WebUI and NVIDIA NIM on Windows, macOS, Linux and DGX |
| Status | Live storage, outgoing bandwidth and the mirror queue |

A visitor sets their hardware once in the navigation bar. From then on every card on every page says whether a model fits, at which precision and roughly how fast. The estimate respects what the device can really do: NVFP4 only on Blackwell, FP8 only on NVIDIA GPUs, GGUF quantizations on Macs, AMD and CPUs, and speeds capped at realistic single user rates.

## The Admin Portal

Adding a model takes a repo name or a link. Before anything downloads, the portal shows its size, license, parameter count, whether it is gated, how it fits on disk after the current queue, and every file with tick boxes. For GGUF repos it groups files by quantization and preselects the highest precision, so a 600 GB repo of twenty quantizations becomes one 60 GB download.

- Queue control: drag to reorder, pause and resume, start next, parallel downloads, a disk reserve that holds models back when space runs low, and automatic retries.

- Per model: edit name, summary, public warning and private notes, change file filters, read the live download log, verify checksums, rebuild the torrent, hide it or turn off its downloads.

- Discover: the NVIDIA catalog with each linked repo labelled as the exact model, related or base model, Hugging Face search, and the models visitors asked to have mirrored, with vote counts.

- Insight: live network, CPU and memory charts, storage and array health, downloads per day, per model and per country, top files and a live request log.

- Control: maintenance mode, a switch that blocks all downloads, per address blocking, an announcement banner, a Hugging Face token, torrent seeding settings, sessions and sign in history.

## How It Works

One backend, few moving parts. A FastAPI app with SQLite runs the public pages, the admin API and the download queue. Each download is the Hugging Face CLI in its own process group, so it can be paused, resumed or killed cleanly; the app reads progress from the files on disk and computes speed and time left. Files are served by nginx straight from disk, and every file request first asks the app whether that model is public, its downloads are on, the site is not in maintenance and the visitor is not blocked. Cloudflare Tunnel publishes it without opening a port.

No frontend framework. The public site and the admin portal are plain HTML, CSS and JavaScript with hand-written SVG charts and a canvas animation in the hero, about 8 KB, that pauses off screen and respects reduced motion. Pages also render on the server, so they work without JavaScript.

## Integrity and Torrents

Every file's SHA-256 comes from Hugging Face, and each model has a sha256.txt so downloaders can check everything with one command. The portal can also pull from Huffing Face, an unofficial mirror; anything fetched from it is checked against the official hashes before it is published, and mismatches are deleted.

When a model is fully mirrored, the vault builds a torrent of exactly its files, with public trackers, DHT and an HTTPS web seed pointing back at the vault. The web seed means a torrent works even when nobody else is sharing, and every visitor who keeps seeding becomes another copy that does not depend on this server. Seeding from the vault itself is a separate switch, off by default, because it connects outside the tunnel.

## Search Engines and AI Agents

Each model page carries a schema.org Dataset with its creator, license, size, parameters, base model and every weight file as a DataDownload with its checksum. The home page adds a WebSite with a search box, a DataCatalog and an FAQ; the guides add a TechArticle, a HowTo and a troubleshooting FAQ. Each page and model gets its own generated share image.

For AI agents there is llms.txt, llms-full.txt, a Markdown version of every model page, a public JSON catalog and a robots file that welcomes named AI crawlers while keeping them out of the multi-gigabyte files. New and finished models are announced to search engines through IndexNow.

## What I Learned

- A download tool's flags can change under you. The Hugging Face CLI takes one pattern per --include; listing several after one flag silently turned them into file names and started a 600 GB download. Every filter is now tested with a dry run first.

- Partial files do not resume across restarts. Each new run picks a new temporary name, so stale partial files pile up and inflate progress. The queue now cleans them before each start and counts each file once.

- Honest estimates need limits. Pure bandwidth maths promised 600 tokens per second and FP4 on cards that cannot run it. Capping speeds per device class and tracking which formats each device supports made the hardware guide trustworthy.

- Catalogs repeat themselves. NVIDIA's model index lists every model twice: 95 unique models, 44 with their exact weights public, not 190 and 100.

## What Is Next

- Finish mirroring DeepSeek V4.1 Flash, Ergo and the three Kimi K3.1 Pro variants.

- More storage with redundancy, and more mirrors run by others.

- Package the portal as an open source kit so anyone can run their own vault.

## Cite This Page

**Q: Citation formats**

A: Plain text
