# Workstation CPU + GPU Research — Blender, Roblox Studio & Local AI (India)

**Research date:** 8 December 2026 (India prices captured 7–8 Dec 2026)
**Baseline machine:** HP Victus 15-fb0134AX — Ryzen 5 5600H (6C/12T) · Radeon RX 6500M 4GB (mobile, Navi 24) · 32GB RAM · Windows 11
**Target work:** 1080p Blender animation (~10-minute videos), Roblox Studio cinematics, local LLMs (Qwen etc.) and image generation

---

## 0. The short answer (read this first)

| Decision | Pick | Why, in one line |
|---|---|---|
| **GPU I would buy** | **NVIDIA RTX 5070 Ti 16GB** (~₹1.70–1.73 lakh) | ~**20× your RX 6500M** in Blender (measured), 16GB removes the 12GB ceiling for scenes and 14B-class AI models, and 896 GB/s bandwidth for LLMs |
| Value alternative | RTX 5070 12GB (~₹1.15 lakh) | ~**16×** your laptop GPU and the best Blender speed per rupee at ≥12GB. Its only weakness is 12GB |
| **CPU I would buy** | **Intel Core Ultra 7 270K Plus** (~₹34,300) | Blender CPU score ≈ Ryzen 9 9950X (632 vs 672) at **~57% of the price**. It is **~5.6× your 5600H** |
| AM5 alternative | AMD Ryzen 9 9900X (~₹40,200) or Ryzen 7 9700X (~₹29,450) | Slower per rupee today, but AM5 is the only platform with a **confirmed next-gen CPU upgrade (Zen 6)** |
| RAM | **32GB DDR5-6000 now**, 64GB later | DDR5 costs **~₹52k for 32GB and ~₹1.0–1.5 lakh for 64GB** in India right now (memory shortage) |
| Full build | Config C below, **≈ ₹3.36 lakh** | 270K Plus + B860 + 32GB DDR5 + RTX 5070 Ti + 850W Gold + 2TB SSD |
| Skip | RTX 5080 (+₹61k over the 5070 Ti for ~+20% Blender), RTX 5060 Ti 16GB at today's ₹1.05 lakh (only ~₹10k below the much faster 5070), every Radeon for Blender at Indian prices | Explained below |

**The honest market warning.** December 2026 is one of the worst times in years to buy a GPU or RAM in India. AI data-centres are absorbing DRAM and GDDR7, so in-stock RTX 50 cards cost roughly **2–2.3× their US launch MSRP**, even after converting at ~₹90/$ and adding 18% GST. DDR5 costs several times its 2025 level. NVIDIA's RTX 50 "Super" refresh is reported as delayed indefinitely or cancelled. Nothing points to a quick price drop. If you can wait, waiting is a legitimate option. If you need the machine now, Config C is still the smartest way to spend the money.

---

## 1. Methodology and how to read the numbers

### 1.1 Blender performance: I computed it from the raw data

Rather than quoting someone's summary, I downloaded today's complete **Blender Open Data dump** (`opendata-2026-12-08`, 440,346 benchmark submissions, CC0) from [opendata.blender.org/snapshots](https://opendata.blender.org/snapshots/). For every device I computed the **median Blender Benchmark score**: the sum of *samples per minute* across the three official scenes (monster, junkshop, classroom). I did this separately for:

- **Blender 4.2–4.5** (largest sample sizes; this is the main comparison window), and
- **Blender 5.0–5.3** (current releases; used as a cross-check).

The full table is in [`blender-opendata-gpu-medians.csv`](./blender-opendata-gpu-medians.csv), and the scripts are in [`scripts/`](./scripts/). **Higher score = faster.** The score is linear: double the score means roughly half the path-tracing time.

**Your exact baseline exists in the data.** *AMD Radeon RX 6500M* (laptop GPU, HIP backend) has a median of **384** (n=13, Blender 4.2–4.5) and **365** (n=2, Blender 5.x). The desktop RX 6500 XT scores ~410–510, so the data clearly separates the two. Every "× faster" figure in this report is **desktop GPU median ÷ 384**, with both numbers taken from the same Blender version window.

**Independent cross-check:** Puget Systems' June 2026 Radeon rendering article ([link](https://www.pugetsystems.com/labs/articles/amd-gpu-rendering-performance-is-radeon-a-viable-alternative/)) measured RTX 5080 = 9,035, RTX 5070 Ti = 7,882, RTX 5070 = 5,968, RX 7900 XTX = 4,941 and RX 9070 XT = 3,722. My Open Data medians (5.x) are 9,256 / 7,861 / 5,916 / 4,885 / 3,401. Agreement is within ~1–3% for NVIDIA. The 9070 XT result is ~9% higher in Puget's controlled test than in the crowd median (see §5.4 on why AMD varies more).

### 1.2 Prices

- **GPU prices:** the [GPU Prix India tracker](https://gpuprix.com/india/gpus/geforce-rtx-5070-ti) (updated 7 Dec 2026, scrapes Vedant Computers and EliteHubs). I read the **in-stock** listings, not the "lowest ever" figure. Cross-checked against **live PrimeABGB listings** fetched 8 Dec 2026 and a Vedant listing.
- **CPU, motherboard, RAM, PSU, cooler, SSD, case:** live PrimeABGB listings fetched 8 Dec 2026, in stock unless stated.
- **MDComputers** blocked automated access (HTTP 403), so I could not verify it live. Its cached pages (late Nov 2026) show most RTX 5060 Ti 16GB SKUs out of stock, with the one in-stock card at ₹1,02,599 ([search result](https://mdcomputers.in/product/asus-dual-graphics-card-rtx5060ti-o16g)). That is consistent with the other retailers.
- **Price rule used here:** "Street price" means the cheapest in-stock listing from a mainstream Indian retailer on 7–8 Dec 2026. Cheaper prices on trackers are almost always **out-of-stock listings frozen at old prices**, so I don't use them. Prices move daily right now; re-check before you pay.

### 1.3 What I could and could not verify

| Category | Status |
|---|---|
| Blender GPU/CPU performance | **Measured** (Open Data medians, cross-checked with Puget) |
| GPU/CPU specifications | Verified against well-established spec databases (TechPowerUp / vendor specs). Memory bandwidth is recomputed from data rate × bus width |
| Qwen model sizes | **Verified** directly from Hugging Face (parameter counts, `config.json` attention layouts, GGUF file sizes) |
| KV-cache sizes | **Computed** from each model's config (layers × KV heads × head dim). The formula is shown in §7 |
| LLM tokens/second | **Estimates** from memory bandwidth, anchored on a handful of **community-reported** runs (single runs, mixed setups). Treat them as ±25% |
| Render-time scenarios (§5.5) | **Illustrative estimates** built on measured multipliers. These are not measurements |
| Reddit | **Not accessible from this research environment**: reddit.com refused both the search tool and direct requests (HTTP 403). I substituted Blender Artists, TechEnclave, the Blender bug tracker and llama.cpp GitHub discussions as community sources, and I don't claim any "Reddit consensus" I could not read |
| HP Victus GPU power limit | Not published for your exact SKU. Notebookcheck lists the RX 6500M at **50 W** in a sibling Victus 15 ([link](https://www.notebookcheck.net/HP-Victus-15-fb0035ns.731176.0.html)). The Open Data median already reflects real laptops, so this does not affect the multipliers |

---

## 2. Your baseline, in plain terms

| | Your laptop | What that means |
|---|---|---|
| Ryzen 5 5600H (Zen 3, 6C/12T, laptop power limits) | Blender CPU score **~113** (Open Data median, n=37 on 5.x; 112 on 4.x) | A Ryzen 9 9950X scores 672, so it is ~6× faster |
| RX 6500M (16 CUs, **4GB GDDR6, 64-bit bus, 144 GB/s**, ~50 W) | Blender GPU score **~384** (HIP) | An RTX 5070 Ti scores 7,583, so it is ~20× faster |
| 4GB VRAM | The official "junkshop" benchmark scene alone peaks at **~4.6 GB** of GPU memory (Open Data median, OptiX, n≈24k) | Your laptop **already can't hold a mid-size scene fully in VRAM**. It spills or fails, which is part of why it feels so slow |
| RAM (32GB laptop SO-DIMMs) | Can't be moved into a desktop (different module type) | Budget for new desktop RAM |

The jump you're about to make is unusually large. A mid-range 2026 desktop GPU is not "2–3× faster" than your laptop. It is **10–20× faster in Blender Cycles**, because you're moving from a 4GB, 64-bit, ~50 W AMD laptop chip running HIP to a 180–300 W NVIDIA card running OptiX with hardware ray tracing.

---

## 3. CPU research — AMD vs Intel

### 3.1 Why cores matter (and where they stop mattering) for you

- **Cycles CPU rendering** scales almost perfectly with cores, but for you **the GPU does the rendering**. An RTX 5070 Ti (7,583) is ~12× faster than the fastest mainstream CPU (9950X, 672). Adding the CPU to a GPU render ("hybrid") gains at most a few percent and often slows things down because of synchronisation.
- **Where the CPU still matters in Blender:** scene/BVH preparation before each frame, modifiers and Geometry Nodes evaluation, rigid-body/cloth/fluid simulation baking, viewport responsiveness with heavy rigs, EEVEE shader compilation, and compositing. Most of these use many threads. Some (rigid-body solver, parts of the depsgraph, Python add-ons) lean on **single-thread speed**.
- **Roblox Studio** is mostly a **single-thread workload** with a light GPU load. Roblox publishes only RAM (8GB recommended) and OS requirements for Studio, with no CPU/GPU figures ([Roblox docs](https://create.roblox.com/docs/studio/setup)). Any modern Zen 4/5 or Arrow Lake chip is far beyond what Studio needs.
- **Local AI:** when a model spills out of VRAM, CPU-side speed is limited by **RAM bandwidth** (dual-channel DDR5 ≈ 80–100 GB/s), not core count. 8+ fast cores are plenty.
- **Diminishing returns:** past ~16–24 threads, more cores help almost nothing in your workflow *except* CPU rendering and simulation baking. Because you render on the GPU, a 24-core chip is "nice to have", not essential.

### 3.2 AMD CPU table (India street price, 8 Dec 2026)

Blender scores are Open Data medians (CPU device). 5.x = Blender 5.0–5.3, 4.x = Blender 4.2–4.5. "× laptop" is relative to your 5600H (113).

| CPU | Gen / Socket | C/T | Base / Boost | L3 cache | TDP | India price | Blender CPU (5.x / 4.x) | × laptop | Pts per ₹1k | Value |
|---|---|---|---|---|---|---|---|---|---|---|
| Ryzen 5 5600H (yours) | Zen 3 mobile | 6/12 | 3.3/4.2 GHz | 16 MB | 45 W | — | 113 / 112 | 1.0× | — | — |
| Ryzen 7 5700X | Zen 3 / AM4 | 8/16 | 3.4/4.6 | 32 MB | 65 W | not verified (AM4 is end-of-life) | 221 / 206 | 2.0× | — | ★★ only on a DDR4 shoestring |
| Ryzen 7 5800X3D | Zen 3 / AM4 | 8/16 | 3.4/4.5 | 96 MB | 105 W | ₹39,060 (anniversary re-release) | — / 203 | 1.8× | 5.2 | ★ poor value for this work |
| Ryzen 5 7500F | Zen 4 / AM5 | 6/12 | 3.7/5.0 | 32 MB | 65 W | ₹15,217 | ≈7600: 220 / 196 | 1.9× | 14.5 | ★★★★ budget AM5 entry |
| Ryzen 5 7600X | Zen 4 / AM5 | 6/12 | 4.7/5.3 | 32 MB | 105 W | ₹17,236 | — / 199 | 1.8× | 11.5 | ★★★ |
| Ryzen 9 7900X | Zen 4 / AM5 | 12/24 | 4.7/5.6 | 64 MB | 170 W | ₹35,960 | 421 / 398 | 3.7× | 11.7 | ★★★ |
| Ryzen 5 9600X | Zen 5 / AM5 | 6/12 | 3.9/5.4 | 32 MB | 65 W | ₹19,840 | 273 / 237 | 2.4× | 13.8 | ★★★ |
| **Ryzen 7 9700X** | Zen 5 / AM5 | 8/16 | 3.8/5.5 | 32 MB | 65 W (105 W mode) | **₹29,450** | 327 / 302 | 2.9× | 11.1 | ★★★ upgrade-path pick |
| Ryzen 7 9800X3D | Zen 5 / AM5 | 8/16 | 4.7/5.2 | 96 MB | 120 W | ₹48,360 | 368 / 326 | 3.3× | 7.6 | ★★ gaming chip, poor value here |
| Ryzen 7 9850X3D | Zen 5 / AM5 | 8/16 | 4.7/5.6 | 96 MB | 120 W | ₹55,800 | 379 / 343 | 3.4× | 6.8 | ★ |
| **Ryzen 9 9900X** | Zen 5 / AM5 | 12/24 | 4.4/5.6 | 64 MB | 120 W | **₹40,200** | 518 / 470 | 4.6× | 12.9 | ★★★★ best AMD for you |
| Ryzen 9 9900X3D | Zen 5 / AM5 | 12/24 | 4.4/5.5 | 128 MB | 120 W | ₹61,335 | — / 473 | 4.2× | 7.7 | ★ |
| Ryzen 9 9950X | Zen 5 / AM5 | 16/32 | 4.3/5.7 | 64 MB | 170 W | ₹60,760 | 672 / 611 | 5.9× | 11.1 | ★★★ fastest mainstream, but priced like it |
| Ryzen 9 9950X3D | Zen 5 / AM5 | 16/32 | 4.3/5.7 | 128 MB | 170 W | ₹71,300 | — / 643 | 5.7× | 9.0 | ★★ |

Notes: Ryzen 8000G APUs (8600G 173, 8700G 243 on 4.x) trade CPU cache for an iGPU you won't use, so skip them. Zen 6 ("Olympic Ridge") is **confirmed for AM5** on AMD's technical portal, but desktop launch reports have slipped to **2027, possibly H2 2027** ([TechPowerUp](https://www.techpowerup.com/346588/amd-next-gen-ryzen-olympic-ridge-zen-6-delayed-to-2027), [TweakTown](https://www.tweaktown.com/news/113283/amd-zen-6-olympic-ridge-desktop-cpus-confirmed-to-be-compatible-with-the-am5-socket/index.html), [Wccftech](https://wccftech.com/amd-zen-6-olympic-ridge-desktop-cpus-reportedly-slip-past-computex-2027-after-a-switch-to-tsmcs-performance-focused-n2x-2nm-process/)).

### 3.3 Intel CPU table (India street price, 8 Dec 2026)

| CPU | Gen / Socket | C/T (P+E) | Boost | Cache (L3) | Base / Max power | India price | Blender CPU (5.x / 4.x) | × laptop | Pts per ₹1k | Value |
|---|---|---|---|---|---|---|---|---|---|---|
| Core i5-12400 | 12th / LGA1700 | 6/12 (6+0) | 4.4 | 18 MB | 65/117 W | ₹20,584 | 165 / 150 | 1.5× | 8.0 | ★ |
| Core i7-12700K | 12th / LGA1700 | 12/20 (8+4) | 5.0 | 25 MB | 125/190 W | ₹32,860 | — / 279 | 2.5× | 8.5 | ★ |
| Core i5-14400F | 14th / LGA1700 | 10/16 (6+4) | 4.7 | 20 MB | 65/148 W | ₹15,686 | 206 / 193 | 1.8× | 13.1 | ★★★ (DDR4 option) |
| Core i5-14600K | 14th / LGA1700 | 14/20 (6+8) | 5.3 | 24 MB | 125/181 W | ₹30,380 | 327 / 301 | 2.9× | 10.8 | ★★ |
| Core i7-14700F | 14th / LGA1700 | 20/28 (8+12) | 5.4 | 33 MB | 65/219 W | ₹34,934 | 327 / 291 | 2.9× | 9.4 | ★★ (power-limited on cheap boards) |
| Core i7-14700KF | 14th / LGA1700 | 20/28 (8+12) | 5.6 | 33 MB | 125/253 W | ₹39,804 | 444 / 434 | 3.9× | 11.2 | ★★★ |
| Core Ultra 5 225F | 200S / LGA1851 | 10/10 (6+4) | 4.9 | 20 MB | 65/121 W | ₹13,640 | 232 / 214 | 2.1× | 17.0 | ★★★ (very cheap, but limited) |
| Core Ultra 5 245K | 200S / LGA1851 | 14/14 (6+8) | 5.2 | 24 MB | 125/159 W | ₹22,940 | 298 / 320 | 2.6× | 13.0 | ★★★ |
| **Core Ultra 5 250K Plus** | 200S Plus / LGA1851 | 18/18 (6+12) | 5.3 | 30 MB | 125/159 W | **₹23,684** | **480** / 432 | **4.2×** | **20.3** | ★★★★★ best value |
| Core Ultra 7 265K | 200S / LGA1851 | 20/20 (8+12) | 5.5 | 30 MB | 125/250 W | ₹32,984 | 519 / 469 | 4.6× | 15.7 | ★★★★ |
| **Core Ultra 7 270K Plus** | 200S Plus / LGA1851 | 24/24 (8+16) | 5.5 | 36 MB | 125/250 W | **₹34,348** | **632** / 610 | **5.6×** | **18.4** | ★★★★★ best for you |
| Core Ultra 9 285K | 200S / LGA1851 | 24/24 (8+16) | 5.7 | 36 MB | 125/250 W | ₹56,420 (OEM) | 586 / 557 | 5.2× | 10.4 | ★★ (beaten by the cheaper 270K Plus) |

Notes:
- **Core Ultra 200S Plus ("Arrow Lake Refresh")** launched in 2026. Independent reviews agree the 270K Plus is unusually strong for productivity per dollar. Tom's Hardware: *"unbelievable productivity performance at an even more unbelievable price"*, with AMD's 16-cores still ahead in Blender but "not far behind" ([Tom's](https://www.tomshardware.com/pc-components/cpus/intel-core-ultra-7-270k-plus-review/4), [GamersNexus](https://gamersnexus.net/cpus/not-waste-sand-ultra-7-270k-plus-cpu-review-benchmarks), [TechSpot](https://techspot.com/review/3107-intel-core-ultra-7-270k-plus/)). My Open Data numbers agree: 632 vs 672 for the 9950X.
- **Raptor Lake (13th/14th gen):** Intel's 0x12B microcode addressed the Vmin-shift degradation issue. If you buy one, update the BIOS before first use. I'd still prefer Arrow Lake or AM5 for a new build.
- **Nova Lake (Core Ultra 400) uses a new socket, LGA1954**, expected Q1 2027 ([VideoCardz](https://videocardz.com/newz/intel-core-ultra-400-nova-lake-s-desktop-reportedly-arrives-at-ces-2027), [Wccftech](https://wccftech.com/intel-nova-lake-core-ultra-400-q1-2027-launch-lga-1954-razor-lake-hammer-lake-desktop-cpus/)). That makes **LGA1851 a dead-end socket**: the 270K Plus is the last meaningful CPU for it.

### 3.4 Single-core performance

Zen 5, Arrow Lake Refresh and Raptor Lake K-chips are within roughly 5–8% of each other in single-thread tests. Club386 measured the 270K Plus at 580 vs 550 for the 9700X in Cinebench 2026 single-thread ([Club386](https://www.club386.com/intel-core-ultra-7-270k-plus-vs-amd-ryzen-7-9700x/)). Intel's own figures say 145 vs 136 in Cinebench 2024, but those are vendor numbers. For Roblox Studio and the Blender viewport you will not feel that difference. Both feel like a different universe compared with a power-limited 5600H.

### 3.5 Total platform cost (CPU + cheapest sensible board + 32GB RAM)

Comparing CPU prices alone is misleading, so here is the full platform cost.

| Platform | CPU | Board (PrimeABGB) | RAM 32GB | Platform total | Blender CPU (5.x) | Upgrade path |
|---|---|---|---|---|---|---|
| AM5 budget | 7500F ₹15,217 | B650M D3HP ₹12,400 | DDR5-6000 ₹52,254 | **₹79,871** | ~220 | **Zen 6 drop-in (2027)** |
| AM5 mid | 9700X ₹29,450 | B850 Eagle WiFi6E ₹17,181 | DDR5 ₹52,254 | **₹98,885** | 327 | Zen 6 |
| AM5 12-core | 9900X ₹40,200 | B850 Eagle WiFi6E ₹17,181 | DDR5 ₹52,254 | **₹1,09,635** | 518 | Zen 6 |
| AM5 16-core | 9950X ₹60,760 | B850 Tomahawk MAX ₹25,296 | DDR5 ₹52,254 | **₹1,38,310** | 672 | Zen 6 |
| LGA1851 value | 250K Plus ₹23,684 | B860M DS3H ₹15,779 | DDR5 ₹52,254 | **₹91,717** | 480 | none |
| **LGA1851 best** | **270K Plus ₹34,348** | B860 Eagle WiFi6E ₹18,730 | DDR5 ₹52,254 | **₹1,05,332** | **632** | none |
| LGA1700 DDR4 saver | i7-14700F ₹34,934 | B760M Gaming X DDR4 ₹15,996 | **DDR4-3200 ₹25,519** | **₹76,449** | ~327 (power-limited) | none |
| AM4 DDR4 | 5700X (price unverified) | B550M ₹9,486 | DDR4 ₹25,519 | ~₹55–60k est. | 221 | none |

**Takeaways:**
- **At equal money, the 270K Plus platform delivers ~22% more CPU render throughput than the 9900X platform and ~94% more than the 9700X platform**, but it has no CPU upgrade path.
- **DDR4 is suddenly relevant again:** 32GB of DDR4 is ~₹27k cheaper than 32GB of DDR5. The catch is that you're locked into older, slower, dead-end platforms. For a 2026 purchase I would still go DDR5, because the price premium is temporary and the platform is not.
- **Cooling:** the 270K Plus and 9950X can pull 200–250 W in all-core loads, so use a good dual-tower air cooler (e.g. CM MasterAir MA624 Stealth, ₹8,399). The 9700X/7500F (65 W) are fine on a ₹2.7–5.7k single tower.

### 3.6 AMD vs Intel — final verdict

| Question | Winner | Reasoning |
|---|---|---|
| 1. Blender CPU rendering | **Intel (value) / AMD (absolute)** | 9950X is the fastest mainstream chip (672). The 270K Plus gets 94% of that for 57% of the price |
| 2. Single-core | **Tie** (Intel marginally ahead in most 2026 tests) | Within ~5–8%; imperceptible in your apps |
| 3. Roblox Studio | **Tie** | Both are massive overkill for Studio. X3D chips help Roblox *games*, not editing |
| 4. Upgrade path | **AMD (clearly)** | Zen 6 confirmed for AM5. LGA1851 ends with the 200S Plus |
| 5. Performance per rupee | **Intel** | 250K Plus (20.3 pts/₹1k) and 270K Plus (18.4) vs best AMD 9900X (12.9) |
| 6. Long-term value | **AMD**, *if* you will actually upgrade the CPU in 2027–28 | Otherwise the 270K Plus will stay adequate for 5+ years because your GPU does the heavy lifting |
| 7. My personal pick | **Core Ultra 7 270K Plus** | The CPU is your #4 priority. The 270K Plus gives near-flagship multi-thread for mid-range money and frees ~₹33k versus a 9950X platform for the GPU, which is your #1 priority. Choose a Ryzen 9 9900X if a guaranteed CPU upgrade matters more to you than ~22% CPU throughput |

---

## 4. GPU research — NVIDIA vs AMD

### 4.1 Master GPU table

- **Blender score** = Open Data median, Blender 4.2–4.5. NVIDIA uses OptiX, AMD uses HIP, Intel uses oneAPI. The 5.x score is in brackets.
- **× RX 6500M** = score ÷ 384.
- **India price** = cheapest **in-stock** mainstream listing on 7–8 Dec 2026.
- "Disc." = discontinued or no new stock.

| GPU | Arch (year) | VRAM | Bus | Memory · bandwidth | Shaders / units | Board power · PSU | India price (new) | Blender (4.x) [5.x] | **× RX 6500M** | Blender pts per ₹1k |
|---|---|---|---|---|---|---|---|---|---|---|
| **RX 6500M (yours)** | RDNA2 mobile | 4GB | 64-bit | GDDR6 18 Gbps · 144 GB/s | 16 CU (1,024 SP), 16MB IC | ~50 W | — | **384** [365] | **1.0×** | — |
| GTX 1080 Ti | Pascal (2017) | 11GB | 352-bit | GDDR5X 11 · 484 | 3,584 CUDA, no RT | 250 W · 600 W | used only | 821 (CUDA 912) | 2.1–2.4× | — |
| GTX 1660 Super | Turing (2019) | 6GB | 192-bit | GDDR6 14 · 336 | 1,408 CUDA, no RT | 125 W · 450 W | used only | 746 (CUDA 856) | 1.9–2.2× | — |
| RTX 2060 | Turing (2019) | 6GB | 192-bit | GDDR6 14 · 336 | 1,920 / 30 RT | 160 W · 500 W | used only | 1,527 | 4.0× | — |
| RTX 2070 Super | Turing | 8GB | 256-bit | GDDR6 14 · 448 | 2,560 / 40 RT | 215 W · 650 W | used only | 2,215 | 5.8× | — |
| RTX 2080 Ti | Turing | 11GB | 352-bit | GDDR6 14 · 616 | 4,352 / 68 RT | 250 W · 650 W | used only | 2,813 | 7.3× | — |
| RTX 3050 8GB | Ampere (2022) | 8GB | 128-bit | GDDR6 14 · 224 | 2,560 / 20 RT | 130 W · 550 W | not checked | 1,375 | 3.6× | — |
| **RTX 3060 12GB** | Ampere (2021) | 12GB | 192-bit | GDDR6 15 · 360 | 3,584 / 28 RT | 170 W · 550 W | **₹51,460** | 2,152 [2,006] | **5.6×** | 41.8 |
| RTX 3060 Ti | Ampere | 8GB | 256-bit | GDDR6 14 · 448 | 4,864 / 38 RT | 200 W · 600 W | Disc. / used | 2,737 | 7.1× | — |
| RTX 3070 / 3070 Ti | Ampere | 8GB | 256-bit | GDDR6 448 / GDDR6X 608 | 5,888 / 6,144 | 220–290 W | Disc. / used | 3,155 / 3,491 | 8.2× / 9.1× | — |
| RTX 3080 10GB | Ampere | 10GB | 320-bit | GDDR6X 19 · 760 | 8,704 / 68 RT | 320 W · 750 W | Disc. / used | 4,494 | 11.7× | — |
| RTX 3080 Ti | Ampere | 12GB | 384-bit | GDDR6X 19 · 912 | 10,240 / 80 RT | 350 W · 750 W | Disc. / used | 5,279 | 13.7× | — |
| **RTX 3090** | Ampere (2020) | **24GB** | 384-bit | GDDR6X 19.5 · 936 | 10,496 / 82 RT | 350 W · 750 W | **used ~₹1.2–1.65 L** (see §9.3) | 5,365 [5,132] | **14.0×** | ~33–45 |
| RTX 4060 | Ada (2023) | 8GB | 128-bit | GDDR6 17 · 272 | 3,072 / 24 RT | 115 W · 550 W | Disc. (out of stock) | 3,106 | 8.1× | — |
| RTX 4060 Ti 8/16GB | Ada | 8/16GB | 128-bit | GDDR6 18 · 288 | 4,352 / 34 RT | 160–165 W · 550 W | Disc. (out of stock) | 3,807 | 9.9× | — |
| RTX 4070 | Ada | 12GB | 192-bit | GDDR6X 21 · 504 | 5,888 / 46 RT | 200 W · 650 W | Disc. (out of stock) | 5,151 | 13.4× | — |
| RTX 4070 Super | Ada | 12GB | 192-bit | GDDR6X 21 · 504 | 7,168 / 56 RT | 220 W · 650 W | Disc. (out of stock) | 6,111 | 15.9× | — |
| RTX 4070 Ti Super | Ada | 16GB | 256-bit | GDDR6X 21 · 672 | 8,448 / 66 RT | 285 W · 700 W | Disc. (one ₹2.96 L outlier) | 7,046 | 18.3× | — |
| RTX 4080 Super | Ada | 16GB | 256-bit | GDDR6X 23 · 736 | 10,240 / 80 RT | 320 W · 750 W | Disc. | 8,370 | 21.8× | — |
| RTX 4090 | Ada (2022) | 24GB | 384-bit | GDDR6X 21 · 1,008 | 16,384 / 128 RT | 450 W · 850 W | ₹5.27 L+ (absurd) | 10,971 [11,617] | 28.6× | ~21 |
| RTX 5050 | Blackwell (2025) | 8GB | 128-bit | GDDR6 20 · 320 | 2,560 / 20 RT | 130 W · 550 W | ₹49,000 | 2,867 | 7.5× | 58.5 |
| RTX 5060 | Blackwell | 8GB | 128-bit | GDDR7 28 · 448 | 3,840 / 30 RT | 145 W · 550 W | ₹56,000 | 3,691 [3,721] | 9.6× | 65.9 |
| RTX 5060 Ti **8GB** | Blackwell | 8GB | 128-bit | GDDR7 28 · 448 | 4,608 / 36 RT | 180 W · 600 W | ₹63,900 | 4,319 [4,256] | 11.2× | 67.6 |
| RTX 5060 Ti **16GB** | Blackwell | 16GB | 128-bit | GDDR7 28 · 448 | 4,608 / 36 RT | 180 W · 600 W | **₹1,04,750–1,08,500** | 4,319 [4,256] | **11.2×** | 41.2 |
| **RTX 5070** | Blackwell | 12GB | 192-bit | GDDR7 28 · 672 | 6,144 / 48 RT | 250 W · 650 W | **₹1,14,750–1,19,660** | 6,174 [5,916] | **16.1×** | **53.8** |
| **RTX 5070 Ti** | Blackwell | 16GB | 256-bit | GDDR7 28 · 896 | 8,960 / 70 RT | 300 W · 750 W | **₹1,69,500–1,72,360** | 7,583 [7,861] | **19.7×** | 44.7 |
| RTX 5080 | Blackwell | 16GB | 256-bit | GDDR7 30 · 960 | 10,752 / 84 RT | 360 W · 850 W | ₹2,33,809–2,68,056 | 9,137 [9,256] | 23.8× | 39.1 |
| RTX 5090 | Blackwell | 32GB | 512-bit | GDDR7 28 · 1,792 | 21,760 / 170 RT | 575 W · 1000 W | out of scope | 14,998 [16,237] | 39× | — |
| RX 9060 XT 16GB | RDNA4 (2025) | 16GB | 128-bit | GDDR6 20 · 320 | 32 CU, 32MB IC | 160–182 W · 450–500 W | ₹56,319–75,640 | 1,602 [1,686] | 4.2× | 28.4 |
| RX 7800 XT | RDNA3 | 16GB | 256-bit | GDDR6 19.5 · 624 | 60 CU, 64MB IC | 263 W · 700 W | Disc. (out of stock) | 2,442 [2,838] | 6.4× | — |
| RX 9070 | RDNA4 | 16GB | 256-bit | GDDR6 20 · 640 | 56 CU, 64MB IC | 220 W · 650 W | ₹89,900 | 2,753 [2,959] | 7.2× | 30.6 |
| RX 9070 XT | RDNA4 | 16GB | 256-bit | GDDR6 20 · 640 | 64 CU, 64MB IC | 304 W · 750 W | ₹1,03,540–1,07,500 | 3,174 [3,401] | 8.3× | 30.7 |
| RX 7900 XTX | RDNA3 | 24GB | 384-bit | GDDR6 20 · 960 | 96 CU, 96MB IC | 355 W · 800 W | not stocked new | 4,261 [4,885] | 11.1× | — |
| Intel Arc A770 16GB | Alchemist | 16GB | 256-bit | GDDR6 17.5 · 560 | 32 Xe cores | 225 W | not checked | 2,182 [2,473] | 5.7× | — |

**Sample sizes are large.** For example: RTX 5070 Ti n=2,325, RTX 5070 n=1,395, RTX 5060 Ti n=964, RX 9070 XT n=1,050, RX 6500M n=13. The two VRAM variants of the 4060 Ti and 5060 Ti report under the same name in Open Data. They have identical chips, so their benchmark scores are identical; the VRAM only matters once a scene exceeds 8GB.

**Ray tracing, CUDA, OptiX:** every RTX card (20-series onward) has RT cores and supports OptiX. GTX cards run OptiX on shader cores only. That is why the GTX 1660 Super is *slower* in OptiX (746) than in CUDA (856). AMD uses HIP. HIP-RT (AMD's hardware ray tracing in Cycles) exists but is optional and less mature. Intel uses oneAPI with Embree GPU.

**CUDA vs OptiX on the same card** (Open Data, 4.x): the RTX 4070 Super scores 6,111 in OptiX vs 4,063 in CUDA (n=28), so **OptiX is ~1.5× faster**. Other cards show 1.4–1.6× with smaller samples. Always select **OptiX** in Preferences → System.

**AI suitability** (details in §7):

| Rating | Cards |
|---|---|
| **Excellent** | 5070 Ti, 5080, 3090 (24GB) |
| **Good** | 5060 Ti 16GB (capacity good, speed modest), 5070 (fast, but 12GB caps model size) |
| **Limited** | 8GB cards |
| **Workable, with caveats** | AMD 16GB cards. LLMs run via llama.cpp Vulkan/ROCm, but image-generation and training tooling is far less smooth than CUDA |

### 4.2 Shortlist and why the others are out

| Status | GPU | Reason |
|---|---|---|
| ✅ **Shortlist** | RTX 5070 Ti 16GB | Best balance for you |
| ✅ **Shortlist** | RTX 5070 12GB | Value pick |
| ⚠️ Conditional | RTX 5060 Ti 16GB | Right card at ₹55–65k. Wrong card at today's ₹1.05L |
| ⚠️ Conditional | RTX 5080 | Only if the extra ₹61k is genuinely spare money |
| ⚠️ Conditional | Used RTX 3090 | Only for an AI-first build with a trustworthy seller |
| ❌ Out | GTX 10/16, RTX 20 | Too little VRAM, slow, used-only. NVIDIA announced that its 580 driver branch is the last Game Ready branch for GTX 900/10-series |
| ❌ Out | RTX 30 (except 3060 12GB / 3090) | 8–10GB, used-only, older |
| ❌ Out | RTX 40 | Discontinued; no in-stock new cards at sane prices |
| ❌ Out | 8GB cards | Fine benchmark speed per rupee, but 8GB is the problem (see §6) |
| ❌ Out | All Radeons | Slower per rupee in Blender (see §4.4) |

### 4.3 Myth-busting — GPU specs and Blender

| Popular claim | Verdict | Actual evidence | Practical implication |
|---|---|---|---|
| **RTX 5080 = RTX 4090** | **FALSE** | Blender OptiX: 5080 9,137 vs 4090 10,971 (4.x), 9,256 vs 11,617 (5.x), so **5080 ≈ 80–83% of a 4090** (n≈2,900 / 2,450). Tech4Gamers' Barbershop scene: ~41 s vs ~34 s ([link](https://tech4gamers.com/rtx-5080-vs-rtx-4090/)). Gaming is a separate question; reviewers also have the 4090 ahead at 4K. AI: 4090 has **24GB vs 16GB** and 1,008 vs 960 GB/s. Price in India: 4090 ₹5.27 L+ (scarce), 5080 ₹2.34 L | Neither is a smart buy for you. The 5080 is ~2× the 5070's price for ~1.5× its speed |
| **RTX 5070 = RTX 4090** (NVIDIA launch-keynote claim) | **FALSE / MISLEADING** | The claim relied on 4× multi-frame generation in games. In Blender the 5070 scores 6,174 vs 10,971, which is **56% of a 4090** | Frame generation does nothing for final renders |
| More CUDA cores = faster | **MISLEADING** | The RTX 3080 (8,704 CUDA) scores 4,494; the RTX 5070 (6,144 CUDA) scores 6,174. Ampere doubled FP32 lanes per SM, and later generations added cache and better RT cores | Compare **benchmarks**, not core counts, across generations |
| More VRAM = better performance | **FALSE** (as a speed claim) | The 5060 Ti 16GB and 8GB score identically (same chip). The 3090 (24GB) is slower than the 5070 (12GB): 5,365 vs 6,174 | VRAM is a **capacity limit**, not a speed booster. It matters only once you hit it, and then it matters a lot |
| More TFLOPS = faster rendering | **FALSE** | RX 9070 XT ≈ 48.7 FP32 TFLOPS (dual-issue) vs RTX 5070 Ti ≈ 43.9, yet Blender is 3,174 vs 7,583. RX 7900 XTX ≈ 61 TFLOPS vs RTX 4070 Super ≈ 35.5, yet Blender is 4,261 vs 6,111 | Paper TFLOPS ignore RT-core path tracing, software maturity and whether dual-issue is actually used |
| Gaming benchmarks represent Blender | **FALSE** | RX 9070 XT is close to the RTX 5070 Ti in launch-review raster gaming, but it is **~42–43% of the 5070 Ti** in Blender | Use Blender Open Data, never FPS charts |
| AMD GPUs are useless for rendering | **MISLEADING** | Blender supports HIP officially, and Puget (2026): *"Blender no longer feels like a platform where AMD is automatically disqualified."* But at Indian prices the RX 9070 XT (₹1.04 L, 3,174) is ~half the speed of a 5070 (₹1.15 L, 6,174) | Usable, not competitive. Buy NVIDIA for Blender |
| An expensive CPU matters more than the GPU for Blender | **FALSE** | Ryzen 9 9950X CPU = 672. A ₹56k RTX 5060 GPU = 3,691 (5.5×). An RTX 5070 Ti = 7,583 (11×) | Spend on the GPU first |
| GPU performance scales linearly with price | **FALSE** | 5070 → 5070 Ti: +48% price, +23% Blender. 5070 Ti → 5080: +38% price, +20% Blender. 4090: ~2.3× a 5080's price for +20% | The sweet spot is the 5070/5070 Ti |
| DLSS / frame-gen / "AI TOPS" predict Blender speed | **FALSE** | Cycles final renders don't use DLSS or frame generation. Tensor cores only help the OptiX denoiser. The RTX 5070's "988 AI TOPS" says nothing about Cycles path tracing | Ignore marketing TOPS for rendering |

---

### 4.4 AMD GPU section — is there a compelling Radeon?

**Evidence:**
- Open Data (4.x / 5.x): RX 9070 XT 3,174 / 3,401; RX 9070 2,753 / 2,959; RX 9060 XT 1,602 / 1,686; RX 7900 XTX 4,261 / 4,885.
- AMD improved more between 4.x and 5.x (+5–16%) than NVIDIA did (roughly ±5%). The gap is narrowing, but it is still large.
- Puget 2026: the RX 9070 XT scores 3,722 vs 5,968 for the RTX 5070. Puget notes that at **US** retail prices the 9070 XT beats even the RTX 5080 on price-to-performance in their Junkshop test, but NVIDIA "still maintains a sizable lead overall."
- Puget's 2025 roundup put the 7900 XTX (AMD's best) "sandwiched between the RTX 5060 Ti and 4060 Ti" ([Puget 2025](https://www.pugetsystems.com/labs/articles/2025-consumer-gpu-content-creation-roundup/)).
- **Indian prices make AMD worse, not better.** The RX 9070 XT (₹1.04–1.08 L) costs about the same as an RTX 5060 Ti 16GB and is **~25% slower** in Blender (3,174 vs 4,319 on 4.x; 3,401 vs 4,256 on 5.x). Against the RTX 5070 (₹1.15 L), it is ~half the Blender speed.

**Where AMD would win:**
- The RX 9070 XT has 640 GB/s vs the 5060 Ti's 448 GB/s, so for **pure LLM text generation** via llama.cpp (Vulkan/ROCm) at equal price it can generate ~35–40% more tokens/s on models that fit.
- That is a legitimate niche. But your #1 priority is Blender, and CUDA is far smoother for image generation (ComfyUI, PyTorch) on Windows.

**Verdict:** **No AMD GPU is a sensible purchase for your workload at current Indian prices.** The least-bad AMD option is the RX 9070 XT, and only if local LLMs became your primary use.

---

## 5. Blender benchmark analysis — render-time improvements

### 5.1 Measured relative performance vs your RX 6500M

These are measured Open Data medians, Blender 4.2–4.5.

| GPU | Score | % improvement | Speed multiplier | Notes |
|---|---|---|---|---|
| RX 6500M (yours) | 384 | — | 1.0× | HIP, 4GB |
| RTX 3060 12GB | 2,152 | +460% | **5.6×** | |
| RX 9070 XT | 3,174 | +727% | **8.3×** (≈9.3× on 5.x) | HIP |
| RTX 5060 Ti 8/16GB | 4,319 | +1,025% | **11.2×** | |
| RTX 3090 | 5,365 | +1,297% | **14.0×** | |
| RTX 5070 | 6,174 | +1,508% | **16.1×** | |
| RTX 5070 Ti | 7,583 | +1,875% | **19.7×** | |
| RTX 5080 | 9,137 | +2,279% | **23.8×** | |
| RTX 4090 (reference) | 10,971 | +2,757% | 28.6× | |

**Why real projects show somewhat less than these multipliers:** the benchmark measures sampling throughput. A real frame also includes scene sync, BVH rebuilds, image loading, compositing, denoising and saving the file. A faster GPU doesn't shrink those fixed costs, so lightweight frames benefit least.

The opposite also happens. Scenes that **don't fit in 4GB** spill into system memory on your laptop, which is dramatically slower. For those scenes the real-world speedup can be *larger* than the benchmark suggests.

### 5.2 CUDA vs OptiX

On the same NVIDIA card, OptiX is ~1.4–1.6× faster than CUDA in Open Data. The most reliable pair is the RTX 4070 Super: OptiX 6,111 vs CUDA 4,063 (n=28). The only exception is GTX cards without RT cores, where CUDA is faster.

Use **OptiX** for rendering and the **OptiX or OpenImageDenoise (GPU)** denoiser.

### 5.3 Why a 10-minute video is a big render job even at 1080p

At 30 fps: **10 min × 60 s × 30 fps = 18,000 frames.** At 24 fps it is 14,400 frames, 20% less work.

Every frame is a full path-traced image. If one frame takes 60 seconds, the video needs **300 hours**. Render time depends on:

| Factor | Effect on render time |
|---|---|
| Frame count | Frame rate × length |
| Samples | Roughly linear |
| Resolution | 1080p is ~44% of the pixels of 1440p and 25% of 4K |
| Lighting | Many lights, emissive meshes and caustics are expensive |
| Light-path bounces | More bounces cost more |
| Volumetrics and transparency | Fog and hair are very expensive |
| Geometry density | Affects the BVH |
| Texture size | Mostly affects VRAM, and speed once VRAM is exceeded |
| Denoising | Lets you use far fewer samples |
| Render engine | **EEVEE renders 1080p frames in seconds, often 5–50× faster than Cycles**, at some quality cost |

### 5.4 Why benchmark results disagree between sources

Results vary for several reasons:
- **Blender version:** AMD gained 5–16% from 4.x to 5.x.
- **Backend:** CUDA vs OptiX, HIP vs HIP-RT.
- **Driver versions:** AMD HIP results vary more between driver releases.
- **Board power limits and factory overclocks.**
- **Laptop vs desktop variants:** Open Data names laptop cards separately ("Laptop GPU"), and I used only desktop names except for your 6500M.
- **Scene mix:** junkshop needs ~4.6 GB, monster/classroom ~1 GB.
- **Medians vs single controlled runs:** Puget uses single controlled runs on one test bench.

My Open Data medians and Puget's controlled 2026 numbers agree within ~1–3% for NVIDIA. AMD varies by ~9%.

### 5.5 Illustrative render-time scenarios (ESTIMATES)

**These are illustrative estimates, not measurements.** They assume a 10-minute, 30 fps, 1080p Cycles animation (18,000 frames). The laptop per-frame times are assumptions for typical scene classes, *assuming the scene fits in your 4GB at all*.

Desktop frame time = laptop time ÷ measured multiplier, plus **2 s fixed per-frame overhead** (sync, BVH, saving), assuming "Persistent Data" is enabled.

| Scenario | Laptop (6500M) | RTX 3060 12GB | RX 9070 XT | RTX 5060 Ti 16GB | **RTX 5070** | **RTX 5070 Ti** | RTX 5080 |
|---|---|---|---|---|---|---|---|
| **Simple**: stylised characters, few lights, 64 samples + denoise. Laptop ≈20 s/frame | **100 h** (≈4 days) | 28 h | 22 h | 19 h | **16 h** | **15 h** | 14 h |
| **Moderate**: characters, environment, HDRI, 128–256 samples. Laptop ≈60 s/frame | **300 h** (12.5 days) | 64 h | 46 h | 37 h | **29 h** | **25 h** | 23 h |
| **Demanding**: dense environment, volumetrics, many lights, 512+ samples. Laptop ≈180 s/frame | **900 h** (37 days; and likely won't fit in 4GB) | 171 h | 119 h | 90 h | **66 h**\* | **56 h** | 48 h |

\* A demanding scene can exceed 12GB. When that happens, the 5070 slows sharply or fails, and the 16GB cards keep working.

**What this teaches:**
1. **Simple scenes:** fixed overhead dominates, so a 5080 saves you only ~2 hours over a 5070. For this class, switching to EEVEE or reducing samples saves more than buying a bigger GPU.
2. **Moderate scenes:** this is where you'll spend most of your time. The 5070 → 5070 Ti step saves ~3.5 h per 10-minute video (≈12%). The 5060 Ti → 5070 step saves ~8 h.
3. **Demanding scenes:** the 16GB cards earn their keep here, through both speed and capacity.
4. **Free speed:**
   - Use 24 fps instead of 30 (−20% frames).
   - Use adaptive sampling and the denoiser.
   - Re-use renders of static shots.
   - Use Simplify → texture limit 2K for 1080p output (cuts VRAM with little visible loss).
   - Render background plates once.

---

## 6. VRAM vs GPU processing power — critical analysis

### 6.1 Which specifications actually matter

| Spec | Blender Cycles | Local LLMs (text) | Image generation |
|---|---|---|---|
| **VRAM capacity** | Hard limit: the scene must fit. Doesn't add speed | **Decides which models fit** | Decides which models and resolutions fit |
| **Compute (SMs/CUDA cores) + architecture** | **Main speed driver** | Matters for prompt processing (prefill) | **Main speed driver** |
| **RT cores (OptiX)** | **Huge**: the reason NVIDIA leads | Irrelevant | Irrelevant |
| **Tensor cores** | Only the OptiX denoiser | Prefill, and FP8/FP4 on Blackwell | Big: FP16/FP8/FP4 matrix math |
| **Memory bandwidth** | Secondary. Helped by large L2 caches | **Main driver of tokens/second** | Moderate |
| **Bus width** | Only through bandwidth | Only through bandwidth | Only through bandwidth |

### 6.2 The eight questions

1. **When does 8GB become restrictive?**
   - Blender: as soon as you combine detailed characters, a textured environment and 4K textures. A single official benchmark scene (junkshop) already uses ~4.6GB, and Windows plus the viewport take another 0.5–1.5GB. Long animation renders also suffer from VRAM creep across frames (documented on the [Blender tracker](https://projects.blender.org/blender/blender/issues/110520) and [Blender Artists](https://blenderartists.org/t/cuda-out-of-memory-while-rendering-an-animation-but-nothing-in-the-scene-is-changing/688170)).
   - AI: an 8B model at Q4 fits, but 14B does not. Flux-class image models need heavy compression.
   - **8GB is the wrong buy for you.**
2. **Is 12GB sufficient for your current workload?** **Yes, mostly.**
   - 1080p animation with sensibly sized textures fits comfortably.
   - 7–9B LLMs at Q4–Q8 fit; 14B at Q4 fits with short context.
   - SDXL fits; Flux needs FP8/GGUF.
   - A Blender Artists user describes 12GB as "pretty close" to running out on heavy Cycles scenes ([thread](https://blenderartists.org/t/3060-12gb-vs-3060ti-8gb-rtx-4060/1391315)), so 12GB has little headroom.
3. **When does 16GB become genuinely valuable?**
   - Dense environments (foliage, crowds), volumetrics, 4K texture sets, and large simulations.
   - 14B LLMs at Q5–Q6 or with long context.
   - 27B-class models with ≤4-bit quants.
   - 30–35B MoE models with partial offload.
   - Flux/Qwen-Image-class models at FP8.
   - Running a small LLM while Blender is open.
4. **A faster 12GB GPU or a slower 16GB GPU?**
   - **Today in India: the faster 12GB card (RTX 5070) beats the slower 16GB card (5060 Ti 16GB).** It is 43% faster in Blender and 50% faster in LLM token generation on models that fit, for only ~₹10k more.
   - At normal prices (5060 Ti 16GB ≈ ₹50–60k) the 5060 Ti 16GB would be the smart budget AI card.
   - **The real answer is "both": the RTX 5070 Ti** is faster *and* has 16GB. Tom's Hardware reaches the same speed-vs-VRAM conclusion ([5070 vs 5060 Ti 16GB](https://www.tomshardware.com/pc-components/gpus/rtx-5070-vs-rtx-5060-ti-16gb)).
5. **Can system RAM compensate for insufficient VRAM?** **Partially, and slowly.**
   - Blender: Cycles can fall back to host memory for some data, but performance collapses. The PCIe link (~25–30 GB/s effective for PCIe 4.0/5.0 x16) is 20–30× slower than VRAM. Forum reports say the same ([Blender Artists](https://blenderartists.org/t/vram-increase/1274086)).
   - LLMs: llama.cpp can split layers between GPU and CPU. That works for dense models but drops speed toward RAM bandwidth (~80–100 GB/s on DDR5). It works **well for MoE models**, because their expert weights can live in system RAM (`--n-cpu-moe`). For that you want **64GB system RAM** eventually.
6. **How much does VRAM affect local Qwen inference?**
   - VRAM decides *which* Qwen you can run at full speed.
   - Bandwidth decides *how fast* it generates.
   - See the table in §7.3.
7. **Can quantization reduce VRAM needs?** **Yes, dramatically.**
   - Q4_K_M is ~30% of BF16 size (Qwen3-8B: 16.4 GB → 5.0 GB, verified on Hugging Face).
   - Quality loss at Q4_K_M is small for chat and coding. Q5/Q6 are nearly lossless. Q8 is effectively lossless.
   - The KV cache can be quantized too, with q8_0 halving it.
8. **What happens when a model exceeds VRAM?**
   - It either fails to load, or runs partially offloaded.
   - When partially offloaded, speed falls sharply: often from 50–100 tokens/s to 5–15 tokens/s for dense models.
   - With Ollama/LM Studio, this can happen silently.

**Practical recommendation:** for *your* mix, **16GB is the right target and 12GB is the acceptable floor**. Don't buy a slow 16GB card at a fast 12GB card's price. That is exactly the trap the 5060 Ti 16GB represents at ₹1.05 L.

### 6.3 Myth-busting — VRAM

| Popular claim | Verdict | Actual evidence | Practical implication |
|---|---|---|---|
| RTX 5060 Ti 16GB is automatically better than every 12GB GPU | **FALSE** | RTX 5070 12GB: 6,174 vs 4,319 Blender (+43%) and 672 vs 448 GB/s. Even the discontinued 4070 Super (6,111) beats it | Buy the 5060 Ti 16GB only when it is clearly cheaper than a 5070 (it isn't today) |
| 8GB VRAM is enough for every 1080p animation | **FALSE** | Junkshop alone ≈4.6GB. Real scenes with characters, environments and 4K textures pass 8GB quickly. VRAM creep in long renders is documented | 12GB minimum for you, 16GB preferred |
| More VRAM always means more performance | **FALSE** | Identical scores for the 8GB and 16GB 5060 Ti. The 3090 (24GB) is slower than the 5070 | Capacity ≠ speed |
| System RAM can replace VRAM | **PARTIALLY TRUE** | It works for MoE LLMs with expert offload. Dense models and Blender become 5–20× slower | Plan VRAM for your working set, and use RAM as overflow, not as primary memory |

---

## 7. Local AI workstation requirements

### 7.1 Beginner explanation

An LLM's weights must sit in memory. For every token it generates, the GPU reads (roughly) **all the active weights once**. That gives two rules:

- **VRAM capacity decides whether a model runs fast at all.**
- **Memory bandwidth ÷ model size ≈ the maximum tokens per second.**

Real-world efficiency is ~70–85% of that maximum. For example, an RTX 5060 Ti (448 GB/s) running an 8B Q4 model (~5 GB) gives a ~90 t/s ceiling and ~65–75 t/s in practice.

Community runs agree with this rule, though each is a single run:
- [llamaperf](https://llamaperf.com/gpu/rtx-5060-ti-16gb) reports Qwen2.5-7B 4-bit at **77 t/s** on a 5060 Ti 16GB, **49 t/s** on an RTX 3060 12GB (360 GB/s) and **171–177 t/s** on an RTX 5080 (960 GB/s).
- It also reports Qwen2.5-14B 4-bit at **95 t/s** on the 5080.
- A separate user measured Qwen3.5-9B at **~71 t/s** short-context and ~60 t/s at 32K context on a 5060 Ti ([dev.to](https://dev.to/elcances/qwen35-9b-on-rtx-5060-ti-260k-tokens-of-context-in-16-gb-1dmj)).

**Other key ideas:**
- **Context (KV cache):** the model's working memory grows with every token of conversation and documents. It is computed as 2 × layers-with-attention × KV-heads × head-dim × 2 bytes per token at FP16.
- **Newer Qwen models (3.5 / 3.6 / 3.8 / 4)** use *hybrid attention*: only 1 in 4 layers keeps a KV cache, so long contexts are **4–8× cheaper** than in Qwen3.
- **Why CUDA matters:** Ollama, LM Studio, llama.cpp, vLLM, ExLlama, ComfyUI and PyTorch all treat NVIDIA as the first-class target. AMD works for llama.cpp-style LLMs, but image/video generation and fine-tuning on Windows are much rougher.
- **Tools to start with:** LM Studio or Ollama (easiest), llama.cpp (most control, MoE offload), and ComfyUI (image generation).

### 7.2 Qwen family (verified on Hugging Face, 8 Dec 2026)

**Current open-weight Qwen models:**
- Qwen3 (8B / 14B / 32B / 30B-A3B)
- Qwen3.5 (0.8B / 2B / 4B / 9B / 27B / 35B-A3B / 122B-A10B / 397B-A17B, Feb 2026)
- Qwen3.6 (27B, 35B-A3B, Apr 2026)
- Qwen3.8 (27B, Flash-Next, Aug 2026)
- **Qwen4-35B-A3B (released 3–4 Dec 2026)**
- Qwen-Image 2.1 (text-to-image, Sep 2026)

Source: [Hugging Face — Qwen](https://huggingface.co/Qwen).

"A3B" means a mixture-of-experts model with ~3B parameters active per token. These generate tokens fast even when only partially in VRAM.

### 7.3 Model × quantization × VRAM table

- Weights are real GGUF file sizes ([unsloth GGUF repos](https://huggingface.co/unsloth)).
- KV is computed from each model's `config.json` at FP16. It can be halved with q8 KV cache.
- **"Total @8K" = weights + KV at 8K context + ~1 GB runtime/compute overhead.** Add ~0.5–1 GB more if your desktop or Blender is using the same GPU.

| Model | Quant | Weights | KV @8K / @32K | Total @8K (incl. overhead) | 12GB GPU | 16GB GPU | Expected usability |
|---|---|---|---|---|---|---|---|
| Qwen3-8B | Q4_K_M | 5.0 GB | 1.2 / 4.8 GB | ~7.2 GB | ✅ (32K ok) | ✅ | Excellent. ~95–110 t/s on 5070, ~65–75 on 5060 Ti (est.) |
| Qwen3-8B | Q8_0 | 8.7 GB | 1.2 / 4.8 GB | ~10.9 GB | ✅ 8K / ❌ 32K | ✅ (32K ok) | Near-lossless quality |
| Qwen3.5-9B (hybrid) | Q4_K_M | 5.7 GB | 0.27 / 1.1 GB | ~7.0 GB | ✅ (long ctx ok) | ✅ (128K+ ok) | Best small model to start with |
| Qwen3.5-9B | Q8_0 | 9.5 GB | 0.27 / 1.1 GB | ~10.8 GB | ✅ | ✅ | |
| Qwen3-14B | Q4_K_M | 9.0 GB | 1.3 / 5.4 GB | ~11.3 GB | ⚠️ borderline (use IQ4_XS 8.1 GB or q8 KV) | ✅ (~16–24K ctx) | Very usable on 16GB, ~75–85 t/s on 5070 Ti (est.; a 5080 measured 95 t/s on a 14B 4-bit model) |
| Qwen3-14B | Q5_K_M / Q6_K | 10.5 / 12.1 GB | 1.3 GB | ~12.8 / 14.4 GB | ❌ (partial offload) | ✅ | 16GB advantage |
| Qwen3-14B | Q8_0 | 15.7 GB | 1.3 GB | ~18 GB | ❌ | ❌ (partial offload) | Needs 24GB |
| Qwen3.8-27B (dense, hybrid) | UD-IQ4_XS | 14.4 GB | 0.5 / 2.1 GB | ~15.9 GB | ❌ (heavy offload, ~5–10 t/s) | ⚠️ fits only at short context. 3-bit quants are comfortable (community: ~29 t/s on 5060 Ti, ~53 t/s on 5070 Ti) | Real 16GB-only capability |
| Qwen3.8-27B | UD-Q4_K_M | 16.6 GB | 0.5 GB | ~18 GB | ❌ | ❌ (partial offload) | 24GB class |
| Qwen3-30B-A3B (MoE) | Q4_K_M | 18.6 GB | 0.8 / 3.2 GB | ~20 GB | ⚠️ expert offload to RAM | ⚠️ expert offload, fast | MoE offload works well, needs ≥32GB system RAM (64GB better) |
| Qwen3.6 / Qwen4 35B-A3B (MoE) | UD-Q4_K_M | 22.1 GB (3.6) | 0.17 / 0.7 GB | ~23 GB | ⚠️ offload, est. 20–35 t/s | ⚠️ offload. A user reports **47–51 t/s at 160K ctx on a 5060 Ti 16GB** ([blog](https://njannasch.dev/blog/running-qwen-3-5-35b-a3b-on-5060-ti/)) | The most capable "fits-with-tricks" option |
| Qwen3-32B (dense) | Q4_K_M | ~19.8 GB | 2.1 GB | ~23 GB | ❌ | ❌ | Needs 24GB+ |

**Image generation (approximate, ComfyUI):**
- SDXL (≈7 GB FP16) is comfortable on 12GB.
- Flux.1-dev class (12B): FP16 ≈ 23 GB needs offload anywhere. FP8/GGUF-Q8 ≈ 12 GB is tight on 12GB and comfortable on 16GB.
- Video models (Wan-class) want 16GB+ and benefit from 64GB system RAM.

**Bottom line for AI:**
- **12GB is enough to start** with 8–9B models and SDXL.
- **16GB is a substantial practical advantage**: 14B at good quality, 27B at 3–4 bit, MoE 30–35B with offload, and FP8 Flux.
- Above 16GB you need a 24GB card, i.e. a used RTX 3090 or a ₹5 L+ RTX 4090.

### 7.4 Myth-busting — AI

| Popular claim | Verdict | Actual evidence | Practical implication |
|---|---|---|---|
| "A 14B model needs 14GB" / "any small model fits" | **MISLEADING** | Size depends on quantization *and* context. 14B Q4_K_M = 9.0 GB weights but ~11.3 GB in use at 8K context, and ~15 GB at 32K | Budget weights + KV + 1–2 GB |
| A wider bus helps local AI | **TRUE (via bandwidth)** | Measured 7B 4-bit: 49 t/s on a 3060 (360 GB/s), 77 on a 5060 Ti (448), ~171 on a 5080 (960) | Bandwidth ∝ tokens/s *once the model fits* |
| AMD is useless for local AI | **FALSE** | llama.cpp Vulkan/ROCm runs well on RDNA3/4 | Fine for text LLMs, weaker for image/video tooling |
| AI TOPS predicts LLM speed | **MISLEADING** | Token generation is bandwidth-bound. TOPS mostly affects prompt processing | Compare GB/s and VRAM |

---

## 8. GPU memory technology, bandwidth, bus width and architecture

### 8.1 Memory specification table

| GPU | Memory type | VRAM | Data rate | Bus width | Bandwidth (GB/s) |
|---|---|---|---|---|---|
| RX 6500M (yours) | GDDR6 | 4GB | 18 Gbps | 64-bit | **144** |
| GTX 1080 Ti | GDDR5X | 11GB | 11 Gbps | 352-bit | 484 |
| RTX 3060 12GB | GDDR6 | 12GB | 15 Gbps | 192-bit | 360 |
| RTX 3080 10GB | GDDR6X | 10GB | 19 Gbps | 320-bit | 760 |
| RTX 3090 | GDDR6X | 24GB | 19.5 Gbps | 384-bit | 936 |
| RTX 4060 Ti 16GB | GDDR6 | 16GB | 18 Gbps | 128-bit | 288 |
| RTX 4070 Super | GDDR6X | 12GB | 21 Gbps | 192-bit | 504 |
| RTX 4070 Ti Super | GDDR6X | 16GB | 21 Gbps | 256-bit | 672 |
| RTX 4090 | GDDR6X | 24GB | 21 Gbps | 384-bit | 1,008 |
| RTX 5060 / 5060 Ti | GDDR7 | 8 / 8–16GB | 28 Gbps | 128-bit | 448 |
| RTX 5070 | GDDR7 | 12GB | 28 Gbps | 192-bit | 672 |
| RTX 5070 Ti | GDDR7 | 16GB | 28 Gbps | 256-bit | 896 |
| RTX 5080 | GDDR7 | 16GB | 30 Gbps | 256-bit | 960 |
| RX 9060 XT 16GB | GDDR6 | 16GB | 20 Gbps | 128-bit | 320 |
| RX 9070 / 9070 XT | GDDR6 | 16GB | 20 Gbps | 256-bit | 640 |
| RX 7900 XTX | GDDR6 | 24GB | 20 Gbps | 384-bit | 960 |

### 8.2 The formula (with one correction)

**Bandwidth (GB/s) = data rate per pin (Gbps) × bus width (bits) ÷ 8.**

Dividing by 8 converts bits to bytes. The extra "÷ 1,000" in your formula converts the answer to **TB/s**, so leave it out if you want GB/s.

Worked examples:
- **RX 6500M:** 18 × 64 ÷ 8 = **144 GB/s**
- **RTX 5070 Ti:** 28 × 256 ÷ 8 = **896 GB/s**
- **RTX 5080 (GDDR7, 256-bit):** 30 × 256 ÷ 8 = **960 GB/s**
- **RTX 3090 (GDDR6X, 384-bit):** 19.5 × 384 ÷ 8 = **936 GB/s**. A narrower GDDR7 bus *beats* a wider GDDR6X bus because each pin is ~54% faster.
- **RTX 4090 (GDDR6X, 384-bit):** 21 × 384 ÷ 8 = 1,008 GB/s, only 5% more than the 256-bit 5080.
- **RTX 5060 Ti (128-bit GDDR7):** 28 × 128 ÷ 8 = 448 GB/s. That beats the 4060 Ti's 288 GB/s by 56% on the same bus width.

### 8.3 Beginner explanations

1. **GDDR generation:** the signalling technology. Each generation sends more data per pin per second.
   - GDDR5 (~7–9 Gbps) and GDDR5X (10–12 Gbps) are old.
   - GDDR6 (14–20 Gbps) is standard on AMD and lower NVIDIA cards.
   - GDDR6X (19–23 Gbps; PAM4 signalling) was NVIDIA/Micron-only on RTX 30/40.
   - GDDR7 (28–30 Gbps now, roadmap higher; PAM3 signalling) is used on RTX 50.
   - GDDR7 also introduced **3GB chips**, which is how a rumoured "18GB on 192-bit" card would work.
   - HBM is a datacenter-only stacked memory.
2. **Bus width:** the number of lanes between the GPU and its memory chips. Each 32-bit lane connects to one memory chip:
   - 128-bit = 4 chips
   - 192-bit = 6 chips
   - 256-bit = 8 chips
   - 384-bit = 12 chips

   Bus width also fixes VRAM capacity options. For example, 192-bit × 2GB chips = 12GB.
3. **Memory speed (Gbps):** how many gigabits each pin moves per second. 18 → 21 → 28 → 30 Gbps roughly tracks GDDR6 → GDDR6X → GDDR7.
4. **Memory bandwidth (GB/s):** total throughput. 400 GB/s is entry level, 600–700 GB/s mid-high, 900–1,000 GB/s high-end, and 1,792 GB/s for the 5090.
5. **Cache:** large on-die caches serve repeat requests without touching VRAM, which raises *effective* bandwidth. Examples are NVIDIA's L2 (Ampere 3–6 MB; Ada/Blackwell tens of MB) and AMD's Infinity Cache (16 MB on your 6500M, 64 MB on the 9070 XT). This is why Ada/Blackwell 128-bit cards are not as bad as their raw GB/s suggests in rendering. LLMs stream weights far larger than any cache, so **cache doesn't help token generation much**.
6. **Compression:** lossless delta colour compression helps graphics (textures, framebuffers) and partly offsets narrow buses in games. It does **not** compress LLM weights or Cycles' BVH/geometry meaningfully. Quantization is the "compression" that matters for AI.

### 8.4 Your questions answered

| Question | Answer |
|---|---|
| Is GDDR7 automatically better than GDDR6X? | No. It is faster *per pin*, but total bandwidth depends on bus width (the 5080's 960 < the 4090's 1,008). The GPU core matters more for rendering |
| Can a 128-bit GPU outperform a 256-bit GPU? | **Yes.** RTX 5060 Ti (128-bit) 4,319 vs RTX 3070 (256-bit) 3,155 vs RX 9070 XT (256-bit) 3,174 in Blender |
| Does higher bandwidth always mean faster Blender? | **No.** RTX 3090 (936 GB/s) 5,365 < RTX 5070 (672 GB/s) 6,174. RX 7900 XTX (960 GB/s) 4,261 |
| Bandwidth vs CUDA processing power for Blender? | Compute + RT cores + architecture dominate. Bandwidth is secondary. For LLM decoding it's the reverse |
| Can 16GB GDDR6 outperform 12GB GDDR7? | In Blender: RX 9070 XT (16GB GDDR6) is ~half an RTX 5070 (12GB GDDR7). In LLMs: yes, *if* the model needs 12–16GB, because then the 12GB card is offloading |
| When is bandwidth the bottleneck? | LLM token generation (almost always). Large-texture/geometry Cycles scenes on narrow 128-bit cards (partly). Rarely in Roblox Studio |
| Does a wider bus help local AI? | Yes, through bandwidth. It also enables more VRAM chips |
| How do capacity, bandwidth and compute work together? | Capacity = *can it run*. Bandwidth = *how fast it streams data* (LLMs). Compute/RT = *how fast it calculates* (Blender, image generation). A card is only as good as its weakest link for a given job |

### 8.5 Architecture comparison

- **NVIDIA SM** (Streaming Multiprocessor): since Ampere, each SM has 128 FP32 "CUDA cores", 4 tensor cores and 1 RT core.
  - **RT cores** do ray–triangle and BVH traversal in hardware. That is exactly Cycles' hot loop, which is why OptiX is 1.4–1.6× CUDA on the same card.
  - Blackwell added 4th-gen RT cores, 5th-gen tensor cores (FP4/FP6) and GDDR7.
- **AMD RDNA Compute Unit:** 64 stream processors plus one **Ray Accelerator** per CU. RDNA4 added AI accelerators with FP8 and faster RT. AMD advertises "dual-issue" FP32, which doubles paper TFLOPS that real code rarely achieves. Cycles HIP has historically used AMD's RT hardware less effectively than OptiX uses NVIDIA's.
- **Why "cores" can't be compared across architectures:**
  - Ampere counted doubled FP32 lanes, so its "CUDA cores" inflated relative to Turing.
  - AMD's stream processors aren't equivalent to CUDA cores.
  - Clocks, cache, RT hardware and software maturity differ.
  - Example: RTX 2080 Ti (4,352 CUDA) 2,813 vs RTX 5060 Ti (4,608 CUDA) 4,319. Similar core counts, 54% apart.

### 8.6 Myth-busting — memory

| Popular claim | Verdict | Actual evidence | Practical implication |
|---|---|---|---|
| GDDR7 automatically makes a GPU faster than GDDR6X | **FALSE** | 5080 GDDR7 (960 GB/s) < 4090 GDDR6X (1,008 GB/s) and 20% slower in Blender | Judge the whole card |
| A 256-bit GPU is always faster than a 192-bit GPU | **FALSE** | RTX 5070 (192-bit) 6,174 vs RX 9070 XT (256-bit) 3,174 and RTX 3070 (256-bit) 3,155 | Ignore bus width in isolation |
| Higher bandwidth always renders faster | **FALSE** | 3090 (936 GB/s) < 5070 (672 GB/s) in Blender | Bandwidth predicts LLM speed, not Cycles speed |

---

## 9. Indian market pricing and availability (7–8 December 2026)

### 9.1 GPUs

| GPU | Status | Cheapest in-stock (new) | Other in-stock listings | Sources |
|---|---|---|---|---|
| RTX 3060 12GB | Old stock | ₹51,460 (Gigabyte Windforce OC, PrimeABGB) | ₹51,490–59,989 | PrimeABGB, [GPU Prix](https://gpuprix.com/india/gpus/geforce-rtx-3060-12gb) |
| RTX 5050 8GB | Current | ₹49,000 | ₹54,200–55,500 | GPU Prix |
| RTX 5060 8GB | Current | ₹56,000 | ₹56,500–70,999. PrimeABGB TUF ₹63,250 | GPU Prix, PrimeABGB |
| RTX 5060 Ti 8GB | Current | ₹63,900 | ₹64,480–75,000 | GPU Prix, PrimeABGB |
| **RTX 5060 Ti 16GB** | Current, scarce | **₹1,04,750** (ASUS Dual, tracker) | PrimeABGB ₹1,08,500–1,14,700. Vedant Zotac ₹1,10,900. MDComputers ₹1,02,599 (cached) | GPU Prix, PrimeABGB, Vedant |
| **RTX 5070 12GB** | Current | **₹1,14,750** (Zotac Solid OC) | ₹1,15,999–1,44,990. PrimeABGB Gigabyte Eagle OC Ice ₹1,19,660 | GPU Prix, PrimeABGB |
| **RTX 5070 Ti 16GB** | Current | **₹1,69,500** (PNY OC) | Gigabyte Windforce SFF ₹1,72,360 · GALAX ₹1,73,600 · Zotac Solid ₹1,77,709 · MSI Shadow ₹1,79,800 · ASUS ProArt ₹1,80,540 | [GPU Prix](https://gpuprix.com/india/gpus/geforce-rtx-5070-ti), PrimeABGB |
| RTX 5080 16GB | Current | ₹2,33,809 (Zotac Solid OC) | ₹2,55,500–3,49,990. PrimeABGB from ₹2,68,056 | GPU Prix, PrimeABGB |
| RTX 4060 / 4060 Ti / 4070 / 4070 Super / 4070 Ti Super / 4080 | **Discontinued**: all mainstream listings out of stock (last seen ₹27k–₹1.0 L) | — | Rare outliers at ₹2–3 L are gouging | GPU Prix |
| RTX 4090 | Effectively unavailable | ₹5.27 L+ | | GPU Prix |
| RX 9060 XT 16GB | Current | ₹56,319 (tracker) | PrimeABGB ₹75,640–85,560 | GPU Prix, PrimeABGB |
| RX 9070 16GB | Current | ₹89,900 | ₹95,600 | GPU Prix |
| RX 9070 XT 16GB | Current | ₹1,03,540 (ASRock Challenger, PrimeABGB) | ₹1,07,500–1,44,999 | GPU Prix, PrimeABGB |
| RX 7800 XT | **Discontinued** (out of stock) | — | | GPU Prix |

**Context:** Indian GPU prices rose ~30% in a single month in mid-2026, roughly double the global increase ([Times of Games summarising TechSpot](https://www.timesofgames.com/news/gpu-prices-in-india-rise-2026/), [TechSpot Q4 2026](https://www.techspot.com/article/3192-gpu-pricing-q4-2026/)). Board partners raised RTX 50 prices again in November. The RTX 50 Super refresh is reported as delayed indefinitely or cancelled because of GDDR7 supply ([TechPowerUp](https://www.techpowerup.com/350844/nvidia-board-partners-receive-rtx-50-super-but-gddr7-pricing-holds-the-release-back), [TweakTown](https://www.tweaktown.com/news/109694/geforce-rtx-50-super-series-delayed-indefinitely-as-nvidia-informs-its-partners/index.html)).

**Price-to-performance ranking** (Blender points per ₹1,000, ≥12GB only):

| Rank | GPU | Points per ₹1k |
|---|---|---|
| 1 | **RTX 5070** | 53.8 |
| 2 | RTX 5070 Ti | 44.7 |
| 3 | RTX 3060 12GB | 41.8 |
| 4 | RTX 5060 Ti 16GB | 41.2 |
| 5 | RTX 5080 | 39.1 |
| 6 | RX 9070 XT | 30.7 |
| 7 | RX 9070 | 30.6 |
| 8 | RX 9060 XT 16GB | 28.4 |

The 8GB RTX 5060/5060 Ti score 66–68, but the 8GB capacity disqualifies them for you.

### 9.2 CPUs and platform parts (PrimeABGB, in stock, 8 Dec 2026)

| Part | Price |
|---|---|
| **CPUs** | |
| Ryzen 5 7500F | ₹15,217 |
| Ryzen 5 7600X | ₹17,236 |
| Ryzen 5 9600X | ₹19,840 |
| Ryzen 7 7700X | ₹26,040 |
| Ryzen 7 9700X | ₹29,450 |
| Ryzen 7 7800X3D (OEM) | ₹30,132 |
| Ryzen 9 7900X | ₹35,960 |
| Ryzen 7 5800X3D | ₹39,060 |
| Ryzen 9 9900X | ₹40,200 |
| Ryzen 7 9800X3D | ₹48,360 |
| Ryzen 7 9850X3D | ₹55,800 |
| Ryzen 9 9950X | ₹60,760 |
| Ryzen 9 9900X3D | ₹61,335 |
| Ryzen 9 9950X3D | ₹71,300 |
| Core i5-14400F | ₹15,686 |
| Core i5-12400 | ₹20,584 |
| Core i5-14600K | ₹30,380 |
| Core i7-12700K | ₹32,860 |
| Core i7-14700F | ₹34,934 |
| Core i7-14700KF | ₹39,804 |
| Core Ultra 5 225F | ₹13,640 |
| Core Ultra 5 245K | ₹22,940 |
| Core Ultra 5 250K Plus | ₹23,684 |
| Core Ultra 7 265K | ₹32,984 |
| Core Ultra 7 270K Plus | ₹34,348 |
| Core Ultra 9 285K | ₹56,420 (OEM) / ₹99,999 (boxed, gouged) |
| **Motherboards** | |
| B650M D3HP | ₹12,400 |
| B850M DS3H | ₹12,570 |
| B850 Eagle WiFi6E | ₹17,181 |
| MSI B850 Tomahawk MAX WiFi | ₹25,296 |
| B860M DS3H | ₹15,779 |
| B860 Eagle WiFi6E | ₹18,730 |
| MSI B860 Gaming Plus WiFi | ₹21,328 |
| Z890 boards | from ₹25,399 |
| B760M DDR4 boards | ₹9,486–16,740 |
| B550 boards | ₹9,486–20,460 |
| **RAM** (the shock) | |
| 32GB (2×16) DDR5-6000 | **₹52,009–66,532** |
| 64GB (2×32) DDR5-5600 | **₹1,02,226–1,03,428** |
| 64GB (2×32) DDR5-6000 | **₹1,17,874–1,51,900** |
| 32GB (2×16) DDR4-3200 | **₹25,519** |
| **SSDs** | |
| 1TB Gen4 | from ₹15,810 (Crucial P310) |
| 2TB Gen4 | ₹29,036 (Kingston NV3) |
| **PSUs** | |
| 750W Gold | ₹7,316–11,499 |
| 850W Gold ATX 3.1 | ₹8,990–11,160 (Corsair RM850e/RM850x ₹11,160) |
| **Coolers** | |
| CM Hyper 212 3DHP | ₹2,725 |
| be quiet! Pure Rock Pro 3 | ₹5,704 |
| CM MasterAir MA624 Stealth | ₹8,399 |
| **Cases** | |
| MSI Forge 320R | ₹5,456 |
| Corsair 3000D Airflow | ₹9,238 |
| Lian Li Lancool 216 | ₹10,540 |

### 9.3 Used market (low reliability, labelled as estimates)

**Used RTX 3090 24GB:**
- OLX asking prices range from ~₹35k (likely scams or bait) to ₹1.5 L ([OLX](https://www.olx.in/en-in/computer-accessories_c1515/q-RTX-3090)).
- A refurbished Colorful 3090 with a 6-month warranty is listed at ₹1,64,999 ([secondhandlistings.in](https://secondhandlistings.in/second-hand/gpu)).
- TechEnclave has a PNY 3090 at ₹1,20,000 with no warranty ([TechEnclave](https://techenclave.com/t/nvidia-geforce-rtx-3090-pny-xlr8-gaming/452365)).
- eBay-import tracker median: ~₹1.49 L ([pcprice.watch](https://www.pcprice.watch/search/RTX3090/IN/GPU)).
- US used average: ~$1,343, inflated by AI demand ([PCServerAndParts](https://pcserverandparts.com/news/used-graphics-card-buying-guide-2026/)).

**Verdict:** at ₹1.2–1.65 L, a 5–6-year-old, 350 W card with GDDR6X thermal-pad risk is **not** a bargain against a new RTX 5070 Ti at ₹1.70 L. The 5070 Ti is 41% faster in Blender and comes with warranty. The 3090 makes sense only if **24GB for AI** outranks Blender for you, and you can test it in person.

**Used RTX 4070 / 4070 Super / 4070 Ti:** Indian listings exist ([secondhandlistings.in](https://secondhandlistings.in/second-hand/gpu)), but I could not verify representative prices. The US used average for a 4070 Super is ~$576 ([ResalePrices](https://resaleprices.com/gpu/nvidia-rtx-4070-super)). A used 4070 Super (Blender 6,111 ≈ RTX 5070) **with remaining warranty, under ~₹70k**, would be a genuinely good buy. Treat that as a deal-hunting target, not a plan.

**Rule:** buy used only in person, run Blender's benchmark (Junkshop) and a 20-minute stress test, check memory temperatures, and get the original invoice.

---

## 10. Recommended configurations (all compatible, all priced 8 Dec 2026)

Notes that apply to every build:
- Prices exclude Windows, monitor, keyboard and mouse.
- All boards are DDR5 except Config F.
- All PSUs are ATX 3.1 with a native 12V-2×6 / 16-pin connector for RTX 50 cards.
- Every listed GPU is ≤ 340 mm long. The Corsair 3000D fits GPUs up to 360 mm, and the Lancool 216 up to 392 mm.
- **Before buying an LGA1851 B860/Z890 board for a "Plus" CPU, confirm with the seller that its BIOS supports Core Ultra 200S Plus.** For AM5 B650 boards with Ryzen 9000, confirm a 2024+ BIOS. B850 boards ship with it.

### Config A — Budget-conscious (AM5 entry, 16GB GPU)

| Component | Part | Price |
|---|---|---|
| CPU | AMD Ryzen 5 7500F (6C/12T, AM5) | ₹15,217 |
| GPU | RTX 5060 Ti **16GB** (ASUS Dual OC) | ₹1,08,500 (₹1,04,750 cheapest seen) |
| Motherboard | Gigabyte B650M D3HP (AM5, DDR5, mATX) | ₹12,400 |
| RAM | 32GB (2×16) DDR5-6000 CL36 | ₹52,254 |
| PSU | Gigabyte P750GM 750W Gold | ₹7,316 |
| CPU cooler | Cooler Master Hyper 212 3DHP | ₹2,725 |
| Storage | Crucial P310 1TB Gen4 | ₹15,810 |
| Case | MSI MAG Forge 320R Airflow | ₹5,456 |
| **Estimated total** | | **≈ ₹2,19,700** |

**Performance:** 11× your GPU, 2× your CPU. **Drop-in Zen 6 upgrade** later.

**Honest note:** at today's prices, **adding ~₹6–10k to get the RTX 5070 (Config B's GPU) is the better use of money** unless 16GB matters more to you than 43% more render speed.

### Config B — Best performance per rupee

| Component | Part | Price |
|---|---|---|
| CPU | Intel Core Ultra 5 250K Plus (18C/18T) | ₹23,684 |
| GPU | RTX 5070 12GB (Zotac Solid OC / Gigabyte Eagle OC) | ₹1,14,750 |
| Motherboard | Gigabyte B860M DS3H (LGA1851, DDR5) | ₹15,779 |
| RAM | 32GB DDR5-6000 CL36 | ₹52,254 |
| PSU | Cooler Master Elite Gold 750 ATX 3.1 | ₹7,936 |
| CPU cooler | be quiet! Pure Rock Pro 3 | ₹5,704 |
| Storage | Kingston NV3 2TB Gen4 | ₹29,036 |
| Case | Corsair 3000D RGB Airflow | ₹9,238 |
| **Estimated total** | | **≈ ₹2,58,400** |

**Performance:** **16× your GPU**, **4.2× your CPU**. This is the most capable build per rupee. Its only real limit is 12GB VRAM.

### Config C — Balanced Blender + local AI ⭐ (my recommendation)

| Component | Part | Price |
|---|---|---|
| CPU | **Intel Core Ultra 7 270K Plus** (24C/24T) | ₹34,348 |
| GPU | **RTX 5070 Ti 16GB** (Gigabyte Windforce OC SFF, 304 mm) | ₹1,72,360 (₹1,69,500 cheapest seen) |
| Motherboard | Gigabyte B860 Eagle WiFi6E (ATX) | ₹18,730 |
| RAM | 32GB (2×16) DDR5-6000 CL36 | ₹52,254 |
| PSU | Corsair RM850e 850W Gold ATX 3.1 | ₹11,160 |
| CPU cooler | Cooler Master MasterAir MA624 Stealth (dual tower) | ₹8,399 |
| Storage | Kingston NV3 2TB Gen4 | ₹29,036 |
| Case | Corsair 3000D RGB Airflow | ₹9,238 |
| **Estimated total** | | **≈ ₹3,35,500** |

**Performance:**
- **~20× your GPU in Blender**
- **~5.6× your CPU**
- 16GB for scenes and AI

**Power and headroom:** ~300 W GPU + up to 250 W CPU + ~75 W for everything else ≈ 625 W peak, so 850W leaves ~35% headroom.

### Config D — High-performance animation workstation

| Component | Part | Price |
|---|---|---|
| CPU | AMD Ryzen 9 9950X (16C/32T) | ₹60,760 |
| GPU | RTX 5080 16GB (Zotac Solid OC) | ₹2,33,809 |
| Motherboard | MSI MAG B850 Tomahawk MAX WiFi | ₹25,296 |
| RAM | **64GB** (2×32) DDR5-5600 CL40 | ₹1,02,226 |
| PSU | Corsair RM850x 850W ATX 3.1 | ₹11,160 |
| CPU cooler | Cooler Master MasterAir MA624 Stealth | ₹8,399 |
| Storage | Kingston NV3 2TB Gen4 | ₹29,036 |
| Case | Lian Li Lancool 216 | ₹10,540 |
| **Estimated total** | | **≈ ₹4,81,200** |

**Performance:** ~24× your GPU and ~6× your CPU, with 64GB RAM for simulations and MoE offload.

**Brutal honesty:** this costs **₹1.46 L more than Config C** for ~20% faster GPU renders and ~6% faster CPU. In the moderate scenario in §5.5 it saves ~2.6 h per 10-minute video. That is not worth it for a non-studio creator.

### Config E — Long-term upgrade-oriented (AM5)

| Component | Part | Price |
|---|---|---|
| CPU | AMD Ryzen 7 9700X (8C/16T) | ₹29,450 |
| GPU | RTX 5070 Ti 16GB | ₹1,72,360 |
| Motherboard | MSI MAG B850 Tomahawk MAX WiFi (strong VRM for a future 12–24-core Zen 6) | ₹25,296 |
| RAM | 32GB DDR5-6000 CL36 | ₹52,254 |
| PSU | Corsair RM850e 850W Gold ATX 3.1 | ₹11,160 |
| CPU cooler | be quiet! Pure Rock Pro 3 | ₹5,704 |
| Storage | Kingston NV3 2TB Gen4 | ₹29,036 |
| Case | Corsair 3000D RGB Airflow | ₹9,238 |
| **Estimated total** | | **≈ ₹3,34,500** |

**Performance:** the same GPU as Config C, about **half its CPU throughput today** (327 vs 632), and a **guaranteed CPU upgrade path to Zen 6 in 2027**.

Swapping the 9700X for a 9900X (+₹10,750) brings CPU throughput close to the 270K Plus while keeping the upgrade path.

### Config F — DDR4 money-saver (for completeness)

| Component | Part | Price |
|---|---|---|
| CPU | Intel Core i7-14700F | ₹34,934 |
| GPU | RTX 5070 12GB | ₹1,14,750 |
| Motherboard | Gigabyte B760M Gaming X WiFi6E **DDR4** | ₹15,996 |
| RAM | 32GB (2×16) **DDR4-3200** | ₹25,519 |
| PSU / cooler / storage / case | as Config B (CM Elite Gold 750, MA624, NV3 2TB, 3000D) | ₹54,609 |
| **Estimated total** | | **≈ ₹2,45,800** |

**Trade-offs:** saves ~₹27k on RAM, but you get a dead-end platform, Raptor Lake power/BIOS care, and roughly half the CPU throughput of the 270K Plus. **Not recommended** unless the budget is hard-capped.

### Cheaper CPU, better GPU?

**Yes. For your workload this is the single most important rule.**
- The GPU does ~92–95% of your rendering work.
- Example: dropping from a Ryzen 9 9950X platform (₹1.38 L) to a 250K Plus platform (₹0.92 L) frees **₹46k**. That is almost exactly the price gap between an RTX 5070 and a 5070 Ti (+23% render speed, +4GB VRAM).
- The **270K Plus** gives you most of a 9950X for less money anyway, which is why Config C pairs it with the 5070 Ti.

### RAM: 32GB or 64GB?

| Use | Verdict |
|---|---|
| Blender at 1080p, Roblox Studio, 7–14B LLMs fully on GPU | 32GB is enough |
| Large simulations, 30–35B MoE models with expert offload, video-diffusion models, Blender + LLM + browser simultaneously | 64GB is valuable |

**Given that 64GB currently costs ₹1–1.5 L, buy 32GB (2×16) now and upgrade to 2×32GB when prices normalise.** Avoid running 4 DDR5 sticks: it forces lower memory speeds.

---

## 11. Community research and myth-busting summary

### 11.1 What I could access and what it says

| Type | Finding | Source |
|---|---|---|
| **Verified technical fact** | Open Data medians (n in the thousands) and Puget's controlled tests agree on NVIDIA's Blender lead | §1.1 |
| **Verified technical fact** | GGUF sizes and Qwen configs come from Hugging Face directly | §7 |
| **Benchmark-based conclusion** | 5070 ≫ 5060 Ti 16GB for speed; 16GB matters for heavy scenes and 14B+ AI | Open Data, [Tom's Hardware](https://www.tomshardware.com/pc-components/gpus/rtx-5070-vs-rtx-5060-ti-16gb) |
| **Community experience** | 12GB "pretty close" to running out on heavy Cycles scenes | [Blender Artists](https://blenderartists.org/t/3060-12gb-vs-3060ti-8gb-rtx-4060/1391315) |
| **Community experience** | VRAM can creep across frames in long animation renders; restarting Blender or toggling Persistent Data fixes it | [Blender tracker #110520](https://projects.blender.org/blender/blender/issues/110520), [Blender Artists](https://blenderartists.org/t/cuda-out-of-memory-while-rendering-an-animation-but-nothing-in-the-scene-is-changing/688170) |
| **Community experience** | RX 9070 XT on HIP "reliable and fast enough, though not on par with OptiX" (an older thread) | [Blender Artists](https://blenderartists.org/t/blender-performance-on-the-radeon-9070xt/1583721) |
| **Community experience** | Qwen 35B-A3B MoE at 47–51 t/s on a 16GB 5060 Ti with offload; Qwen3.8-27B ~30–40 t/s at long context with special KV tricks | [njannasch.dev](https://njannasch.dev/blog/running-qwen-3-5-35b-a3b-on-5060-ti/), [llama.cpp #28894](https://github.com/ggml-org/llama.cpp/discussions/28894) |
| **Unverified opinion** | "HIP is 30–50% slower than OptiX on comparable hardware" | Affiliate-style buying guides. Directionally consistent with the data, but the figure is not measured |
| **Not accessed** | Reddit (r/blender, r/buildapc, r/LocalLLaMA, r/IndianGaming…) | **Blocked from this environment (HTTP 403).** I did not fabricate Reddit links or consensus. When you read those subs yourself, weigh them below Open Data |

### 11.2 Why the popular myths became popular

| Myth | Where it came from |
|---|---|
| "5070 = 4090" | NVIDIA's own CES 2025 claim, based on 4× multi-frame generation in games |
| "5080 = 4090" | Close in some 1440p gaming charts, which people then generalised |
| "More VRAM = faster" | People see stutter disappear in VRAM-limited *games* after upgrading |
| "AMD is useless for Blender" | True in the OpenCL era (removed in Blender 3.0) and early HIP. HIP has since improved |
| "Wide bus = fast" | True within one generation and vendor, false across them |

---

## 12. Final recommendation

| # | Category | Winner | Why it wins | Compromise | vs your laptop | Premium justified? | Practical lifespan |
|---|---|---|---|---|---|---|---|
| 1 | **Best AMD CPU** | **Ryzen 9 9900X** (₹40,200) | Best MT per rupee on AM5 (518), Zen 6 upgrade path | ~18% slower than the 270K Plus for ₹6k more | 4.6× | Yes, if you value the upgrade path | 5–7 yrs (more with Zen 6) |
| 2 | **Best Intel CPU** | **Core Ultra 7 270K Plus** (₹34,348) | ~9950X-class Blender CPU (632) at mid-range price; strong single-thread | Dead-end LGA1851; needs a good cooler (250 W) | 5.6× | Yes, it *is* the value option | 5–6 yrs |
| 3 | **Overall CPU** | **Core Ultra 7 270K Plus** | Best performance per rupee at the performance level you want | No upgrade path | 5.6× | — | 5–6 yrs |
| 4 | **Best NVIDIA GPU** | **RTX 5070 Ti 16GB** (~₹1.70–1.73 L) | Fastest card before prices go vertical; 16GB; 896 GB/s; OptiX | 48% dearer than the 5070 for +23% speed; ~2× US MSRP in India | **~20×** | Yes for you: the 16GB matters for both Blender and AI | 5–6 yrs at 1080p |
| 5 | **Best AMD GPU** | **None recommended.** Least-bad: RX 9070 XT | 16GB at 640 GB/s is good for LLM-only use | ~Half the Blender speed of a similarly priced RTX 5070 | 8–9× | **No** | — |
| 6 | **Best 12GB GPU** | **RTX 5070** (~₹1.15 L) | Best Blender per rupee ≥12GB (53.8 pts/₹1k) | 12GB ceiling for heavy scenes and 14B+ AI | **~16×** | — | 4–5 yrs |
| 7 | **Best 16GB GPU** | **RTX 5070 Ti** | Only 16GB card that's also fast at a non-flagship price | Price | ~20× | Yes | 5–6 yrs |
| 8 | **Best CPU + GPU combo** | **Core Ultra 7 270K Plus + RTX 5070 Ti** | Best balance of rendering, VRAM, AI and CPU per rupee | No CPU upgrade socket | GPU ~20×, CPU ~5.6× | Yes | 5+ yrs |
| 9 | **What I'd personally buy** | **Config C (≈ ₹3.36 L)** | See below | | | | |

### What I'd buy with your requirements

**Config C:**
- Intel Core Ultra 7 270K Plus
- Gigabyte B860 Eagle WiFi6E (confirm Plus-ready BIOS)
- 32GB DDR5-6000 (2×16)
- **RTX 5070 Ti 16GB** (any 2–3-fan model at ₹1.70–1.75 L: Gigabyte Windforce SFF, GALAX 1-Click, Zotac Solid, PNY)
- Corsair RM850e
- CM MA624 Stealth
- Kingston NV3 2TB
- Corsair 3000D Airflow

**≈ ₹3.36 lakh.**

**If you want to spend less,** move down to **Config B (≈ ₹2.58 L, RTX 5070 + 250K Plus)**. You keep ~80% of the rendering speed and accept a 12GB VRAM ceiling.

**If a guaranteed CPU upgrade path matters more than ~20% CPU throughput,** take **Config E with a Ryzen 9 9900X** (≈ ₹3.45 L).

**Skip these:**
- The RTX 5080 (the extra ₹61k+ buys ~20%).
- The RTX 5060 Ti 16GB at ₹1.05 L.
- Every Radeon, for Blender.
- 64GB RAM at today's prices.
- Used RTX 3090s at ₹1.2 L+ (unless 24GB AI is your priority).

**Timing:** if you are not under deadline pressure, it is reasonable to watch prices into Q1 2027. In-stock RTX 50 cards currently cost ~2–2.3× US MSRP even after tax, and DDR5 costs several times its 2025 level. But there is **no confirmed relief** (no RTX 50 Super, no announced price cuts), so don't wait indefinitely.

One middle path: buy the platform now (CPU, board, RAM, PSU, case) and keep using the laptop for a few weeks while watching RTX 5070 Ti prices. If the GPU drops below ~₹1.5 L, buy immediately.

---

### Sources (primary)

- Blender Open Data raw snapshot, 8 Dec 2026: https://opendata.blender.org/snapshots/ (my medians: [`blender-opendata-gpu-medians.csv`](./blender-opendata-gpu-medians.csv))
- Puget Systems:
  - https://www.pugetsystems.com/labs/articles/amd-gpu-rendering-performance-is-radeon-a-viable-alternative/
  - https://www.pugetsystems.com/labs/articles/2025-consumer-gpu-content-creation-roundup/
  - https://www.pugetsystems.com/labs/articles/amd-radeon-rx-9070-xt-content-creation-review/
- Tom's Hardware:
  - https://www.tomshardware.com/pc-components/gpus/rtx-5070-vs-rtx-5060-ti-16gb
  - https://www.tomshardware.com/pc-components/cpus/intel-core-ultra-7-270k-plus-review/4
- GamersNexus 270K Plus: https://gamersnexus.net/cpus/not-waste-sand-ultra-7-270k-plus-cpu-review-benchmarks
- TechSpot:
  - 270K Plus review: https://techspot.com/review/3107-intel-core-ultra-7-270k-plus/
  - Q4 2026 GPU pricing: https://www.techspot.com/article/3192-gpu-pricing-q4-2026/
- Club386 270K Plus vs 9700X: https://www.club386.com/intel-core-ultra-7-270k-plus-vs-amd-ryzen-7-9700x/
- Tech4Gamers 5080 vs 4090: https://tech4gamers.com/rtx-5080-vs-rtx-4090/
- RTX 50 Super status:
  - https://www.techpowerup.com/350844/nvidia-board-partners-receive-rtx-50-super-but-gddr7-pricing-holds-the-release-back
  - https://www.tweaktown.com/news/109694/geforce-rtx-50-super-series-delayed-indefinitely-as-nvidia-informs-its-partners/index.html
- Platform roadmaps:
  - https://www.techpowerup.com/346588/amd-next-gen-ryzen-olympic-ridge-zen-6-delayed-to-2027
  - https://www.tweaktown.com/news/113283/amd-zen-6-olympic-ridge-desktop-cpus-confirmed-to-be-compatible-with-the-am5-socket/index.html
  - https://videocardz.com/newz/intel-core-ultra-400-nova-lake-s-desktop-reportedly-arrives-at-ces-2027
  - https://wccftech.com/intel-nova-lake-core-ultra-400-q1-2027-launch-lga-1954-razor-lake-hammer-lake-desktop-cpus/
- India prices:
  - GPU Prix India tracker (Vedant / EliteHubs listings): https://gpuprix.com/india/gpus/geforce-rtx-5070-ti (and sibling pages)
  - PrimeABGB live search results: https://www.primeabgb.com
  - Vedant Computers: https://www.vedantcomputers.com
  - MDComputers (cached): https://mdcomputers.in/product/asus-dual-graphics-card-rtx5060ti-o16g
  - India price-rise context: https://www.timesofgames.com/news/gpu-prices-in-india-rise-2026/
- Used market:
  - https://www.olx.in/en-in/computer-accessories_c1515/q-RTX-3090
  - https://secondhandlistings.in/second-hand/gpu
  - https://techenclave.com/t/nvidia-geforce-rtx-3090-pny-xlr8-gaming/452365
  - https://www.pcprice.watch/search/RTX3090/IN/GPU
  - https://pcserverandparts.com/news/used-graphics-card-buying-guide-2026/
  - https://resaleprices.com/gpu/nvidia-rtx-4070-super
- Qwen models:
  - https://huggingface.co/Qwen
  - https://huggingface.co/unsloth (GGUF sizes)
- LLM speed (community):
  - https://llamaperf.com/gpu/rtx-5060-ti-16gb
  - https://dev.to/elcances/qwen35-9b-on-rtx-5060-ti-260k-tokens-of-context-in-16-gb-1dmj
  - https://njannasch.dev/blog/running-qwen-3-5-35b-a3b-on-5060-ti/
  - https://github.com/ggml-org/llama.cpp/discussions/28894
- Community (Blender):
  - https://blenderartists.org/t/3060-12gb-vs-3060ti-8gb-rtx-4060/1391315
  - https://blenderartists.org/t/blender-performance-on-the-radeon-9070xt/1583721
  - https://projects.blender.org/blender/blender/issues/110520
- Baseline laptop: https://www.digit.in/laptops/hp-victus-15-fb0134ax-gaming-laptop-amd-ryzen-5-5600h-16gb-512gb-ssd-win11-4gb-graph.html, https://www.notebookcheck.net/HP-Victus-15-fb0035ns.731176.0.html
- Roblox Studio requirements: https://create.roblox.com/docs/studio/setup
