# Irozuke demo

**Irozuke** is a manga colorization web app I built in late 2025. You upload a black and white manga chapter as a PDF (or a single page as an image), a GPU backend colors every page with a neural network, and you get a colored PDF back at the original page size.

I stopped before launching it as a business (the reasons are [near the bottom](#why-i-didnt-turn-this-into-a-business)). This repo is the record of it working: **11 numbered screen recordings** that go from an empty terminal to three full manga volumes being colored, plus the write-up of what is inside.

The app's code is in the main repo: [ShivankXD/Irozuke](https://github.com/ShivankXD/Irozuke).

## Contents

1. [The demo videos](#the-demo-videos)
2. [What it does](#what-it-does)
3. [What it is built with](#what-it-is-built-with)
4. [How the coloring works](#how-the-coloring-works)
5. [The three models on the site](#the-three-models-on-the-site)
6. [Measured results](#measured-results)
7. [Known limits](#known-limits)
8. [Why I didn't turn this into a business](#why-i-didnt-turn-this-into-a-business)
9. [Running it yourself](#running-it-yourself)
10. [Repo layout](#repo-layout)
11. [Credits and notices](#credits-and-notices)

---

## The demo videos

Everything below is raw screen capture (1080p, no editing, no captions). Click a thumbnail to open that video in the player page. Total running time is about 20 minutes.

> **[▶ Open the player page: all 11 videos, playable in the browser](https://shivankxd.github.io/Irozuki-demo/)**
>
> GitHub cannot play video files from inside a repo (it only offers a download), so the videos are served from this repo's GitHub Pages site. The `.mp4` files themselves are in [`videos/`](videos).

### Part 1: Setup

<table>
<tr>
<td width="380"><a href="https://shivankxd.github.io/Irozuki-demo/#v01"><img src="thumbnails/01_Setup_and_Servers_Terminal.jpg" width="360" alt="Video 01"></a></td>
<td><b>01 · Setup and servers</b> (1:35)<br>Checking the project is in sync with GitHub, the folder layout, the Python environment, a CUDA check on the GPU, then starting the FastAPI backend (port 8000) and the frontend server (port 5500), and a health check.<br><a href="https://shivankxd.github.io/Irozuki-demo/#v01">▶ Watch</a></td>
</tr>
</table>

### Part 2: The website

<table>
<tr>
<td width="380"><a href="https://shivankxd.github.io/Irozuki-demo/#v02"><img src="thumbnails/02_Website_Tour.jpg" width="360" alt="Video 02"></a></td>
<td><b>02 · Website tour</b> (4:36)<br>Every page of the site: Home (hero before/after and "how it works"), Studio (PDF and single image tabs), Models (model cards, before/after slider, architecture details, demo terminal), Gallery (color reveal on sample panels), Pricing, API, Beta Access form, and the Sign in / Sign up window.<br><a href="https://shivankxd.github.io/Irozuki-demo/#v02">▶ Watch</a></td>
</tr>
</table>

### Part 3: Coloring real manga

Each of these uploads a file in the Studio page. The backend log and a GPU monitor run next to the browser, so you can see each page being processed.

<table>
<tr>
<td width="380"><a href="https://shivankxd.github.io/Irozuki-demo/#v03"><img src="thumbnails/03_Colorize_Dandadan_v15_PDF.jpg" width="360" alt="Video 03"></a></td>
<td><b>03 · Dandadan v15, full volume</b> (3:17)<br>PDF upload, GANs model, 187 pages colored in 148 s. Ends with the colored PDF opened in the browser.<br><a href="https://shivankxd.github.io/Irozuki-demo/#v03">▶ Watch</a></td>
</tr>
<tr>
<td width="380"><a href="https://shivankxd.github.io/Irozuki-demo/#v04"><img src="thumbnails/04_Colorize_Gachiakuta_001-004_PDF.jpg" width="360" alt="Video 04"></a></td>
<td><b>04 · Gachiakuta chapters 1 to 4</b> (3:16)<br>PDF upload, GANs model, 194 pages in 146 s.<br><a href="https://shivankxd.github.io/Irozuki-demo/#v04">▶ Watch</a></td>
</tr>
<tr>
<td width="380"><a href="https://shivankxd.github.io/Irozuki-demo/#v05"><img src="thumbnails/05_Colorize_DemonSlayer_Another_Story_PDF.jpg" width="360" alt="Video 05"></a></td>
<td><b>05 · Demon Slayer: Another Story</b> (3:30)<br>PDF upload, GANs model, 172 pages in 160 s. The largest input of the three (110 MB).<br><a href="https://shivankxd.github.io/Irozuki-demo/#v05">▶ Watch</a></td>
</tr>
<tr>
<td width="380"><a href="https://shivankxd.github.io/Irozuki-demo/#v06"><img src="thumbnails/06_Colorize_Single_Image_GANs.jpg" width="360" alt="Video 06"></a></td>
<td><b>06 · Single page, GANs model</b> (0:36)<br>The Single Image tab: one page as a PNG, colored in 1.6 s and shown inline.<br><a href="https://shivankxd.github.io/Irozuki-demo/#v06">▶ Watch</a></td>
</tr>
<tr>
<td width="380"><a href="https://shivankxd.github.io/Irozuki-demo/#v07"><img src="thumbnails/07_Colorize_Single_Image_SEGMENT.jpg" width="360" alt="Video 07"></a></td>
<td><b>07 · Single page, SEGMENT model</b> (0:34)<br>The same flow with the SEGMENT option, which is a placeholder (a plain color tint), not a neural network. See <a href="#the-three-models-on-the-site">the three models</a>.<br><a href="https://shivankxd.github.io/Irozuki-demo/#v07">▶ Watch</a></td>
</tr>
</table>

### Part 4: The results

The original PDF on the left and the colored output on the right, scrolled through the same pages in the browser's PDF viewer.

<table>
<tr>
<td width="380"><a href="https://shivankxd.github.io/Irozuki-demo/#v08"><img src="thumbnails/08_Original_vs_Colorized_Dandadan_v15.jpg" width="360" alt="Video 08"></a></td>
<td><b>08 · Original vs colored: Dandadan v15</b> (0:37)<br><a href="https://shivankxd.github.io/Irozuki-demo/#v08">▶ Watch</a></td>
</tr>
<tr>
<td width="380"><a href="https://shivankxd.github.io/Irozuki-demo/#v09"><img src="thumbnails/09_Original_vs_Colorized_Gachiakuta_001-004.jpg" width="360" alt="Video 09"></a></td>
<td><b>09 · Original vs colored: Gachiakuta 1 to 4</b> (0:37)<br><a href="https://shivankxd.github.io/Irozuki-demo/#v09">▶ Watch</a></td>
</tr>
<tr>
<td width="380"><a href="https://shivankxd.github.io/Irozuki-demo/#v10"><img src="thumbnails/10_Original_vs_Colorized_DemonSlayer_Another_Story.jpg" width="360" alt="Video 10"></a></td>
<td><b>10 · Original vs colored: Demon Slayer, Another Story</b> (0:37)<br><a href="https://shivankxd.github.io/Irozuki-demo/#v10">▶ Watch</a></td>
</tr>
<tr>
<td width="380"><a href="https://shivankxd.github.io/Irozuki-demo/#v11"><img src="thumbnails/11_Output_Files_Terminal.jpg" width="360" alt="Video 11"></a></td>
<td><b>11 · The output files</b> (0:39)<br>A terminal listing of the original and colored PDFs and the recordings.<br><a href="https://shivankxd.github.io/Irozuki-demo/#v11">▶ Watch</a></td>
</tr>
</table>

**A note on how these were recorded:** the screen is captured with ffmpeg, and the mouse and typing inside the browser and terminals were driven by scripts (the scripts are in [`recording_scripts/`](recording_scripts)) so each run could be repeated cleanly. The software output in the videos (logs, progress, GPU usage, the colored pages) is real.

---

## What it does

- Upload a **manga PDF** (up to 300 MB) or a **single image** (PNG, JPEG, WebP), pick a model, press colorize.
- The backend colors every page and builds a new PDF with the **same page sizes** as the original.
- The site around it is a full product page: landing page, studio, model explainer, gallery, pricing, API page, beta sign-up form and a sign in / sign up window.

The Beta Access form and the Sign in / Sign up window are front-end only. They show the interface and the success states, but there is no account system or database behind them.

## What it is built with

| Layer | Technology |
| --- | --- |
| Website | One HTML file, plain JavaScript (`fetch` + `FormData`), Tailwind CSS (CDN), Google Fonts (Space Grotesk, Inter), Material Symbols icons |
| API | Python 3.12, FastAPI, Uvicorn, python-multipart |
| Endpoints | `POST /api/colorize` (file + model name), `GET /health`, and `/outputs/...` for downloading results |
| Coloring model | Manga Colorization v2, a **generative adversarial network (GAN)**, run with PyTorch 2.14 on CUDA 12.6 |
| Denoising | FFDNet denoiser, run before coloring |
| PDF handling | pypdfium2 (render pages and rebuild the PDF), Pillow, OpenCV, NumPy |
| Second model (wired in, not run in the demo) | AnimeColorDeOldify "Sketch", a DeOldify-style model built on fastai 1.x |
| Hardware used for the recordings | Laptop with an NVIDIA GeForce RTX 4060 Laptop GPU |
| Used to make the videos | ffmpeg (screen capture, x264), Windows Terminal and PowerShell, Playwright driving Microsoft Edge |

## How the coloring works

```mermaid
flowchart LR
    A[Browser: Studio page] -->|POST /api/colorize<br>file + model| B[FastAPI backend]
    B --> C[Render each PDF page<br>pypdfium2, 2x scale]
    C --> D[Composite on white<br>shrink to 1190 px max]
    D --> E[FFDNet denoise]
    E --> F[GAN generator<br>colors the page at 576 px]
    F --> G[Resize back to<br>original page size]
    G --> H[JPEG q95 into a new PDF<br>same page dimensions]
    H -->|output_url| A
```

Step by step, as implemented in `backend/utils/colorizer.py`:

1. The upload is validated (type and size) and saved with a short job id.
2. Each PDF page is rendered to an image at 2x scale (about 144 DPI).
3. Transparency is flattened onto white, and the page is shrunk so its long side is at most 1190 px. This keeps the denoiser from resizing on its own and swapping color channels, a bug that produced orange-tinted pages early on.
4. The FFDNet denoiser cleans scan noise (sigma 25).
5. The page goes through the GAN **generator** at 576 px, which outputs a color image.
6. The result is scaled back up to the original page resolution (Lanczos) and written into a new PDF as a JPEG (quality 95, no chroma subsampling) at the original page size in points. Letting Pillow write the PDF would silently drop it to 72 DPI, which is why pypdfium2 builds the output.

### What a GAN is, briefly

A generative adversarial network trains two networks against each other. A **generator** tries to produce realistic images (here: a colored page from a black and white one). A **discriminator** tries to tell the generator's output apart from real colored artwork. Each improves by beating the other. After training only the generator is kept and run at inference time, which is the part this app uses.

The generator in Manga Colorization v2 has an **SE-ResNeXt encoder** that reads the black and white page (1 channel), a **U-Net style decoder** that upsamples with **PixelShuffle** layers, and **spectral normalization** for stable training. It also accepts optional color hints; this app does not use them, so the model chooses all colors by itself.

## The three models on the site

| Site option | Backend name | What it really is | In the demo |
| --- | --- | --- | --- |
| **GANs** (Manga Colorization V2) | `manga_v2` | The GAN described above | Used for every PDF and for video 06 |
| **STYLIZE** (AnimeColorDeOldify) | `stylize` | A DeOldify-style model (fastai 1.x) with "Sketch" weights. Implemented in the backend | Not run: fastai was not installed on the machine used for the recordings |
| **SEGMENT** | `mock` | A placeholder: it scales the red/green/blue channels and sharpens. No neural network. The site describes a segmentation approach that was never built | Shown in video 07 |

## Measured results

From the recorded runs on the laptop GPU (the GPU sat near full load during runs):

| File | Pages | Time | Roughly |
| --- | --- | --- | --- |
| Dandadan v15 | 187 | 148 s | 0.8 s per page |
| Gachiakuta chapters 1 to 4 | 194 | 146 s | 0.75 s per page |
| Demon Slayer: Another Story | 172 | 160 s | 0.93 s per page |
| Single page image (GANs) | 1 | 1.6 s | |
| Single page image (SEGMENT) | 1 | 0.25 s | |

## Known limits

- **Every page is colored on its own.** The model has no memory between pages, so a character's hair or clothes can come out in different colors from one page to the next.
- **Colors are the model's guess.** Without hints it cannot know the official color scheme of a series.
- **Output files are large.** Pages are re-encoded as high-quality JPEG, so a PDF can grow a lot (the 8.7 MB Dandadan volume became 178 MB).
- **Only the GAN path is real.** STYLIZE was not run in this demo and SEGMENT is a placeholder.
- **No accounts, billing or job queue.** One request colors one file and blocks until it is done. The progress bar on the page moves in steps; the page-by-page progress is only in the server log.

## Why I didn't turn this into a business

I built Irozuke with the plan of charging for it. The pricing page was real: a free tier with a few credits a day, Pro at $5 a month and Pro Max at $20 a month. I decided not to launch, for three reasons.

1. **Running the processing is expensive.** Coloring needs a GPU, and a hosted service needs GPU servers running and ready whether or not anyone is using them. The recordings above show what one job looks like: a 190-page volume keeps an entire GPU busy for around two and a half minutes. Serving many users means paying for that hardware (and the storage for 100 to 300 MB PDFs going in and out) all month, before the first sale.
2. **Very few people would pay for it.** Manga colorization is a nice-to-have for most readers. At the prices needed to cover GPU costs, I did not expect enough paying users to cover them.
3. **General-purpose AI caught up.** The project is from late 2025. By 2026, LLMs and image models can color manga pages directly, with no dedicated pipeline, and people already have access to them. A single-purpose colorizer has a hard time competing with something that comes bundled into tools people already use.

So the numbers did not work: high fixed costs, a small group of buyers, and an alternative that keeps getting better. I would rather keep this as a working demo of what I built than run a service that loses money. Writing it up here is the point of this repo.

## Running it yourself

You need an NVIDIA GPU for reasonable speed (it also runs on CPU, much more slowly).

```bash
git clone https://github.com/ShivankXD/Irozuke
cd Irozuke

# the model code is a separate repo (a git link in the main repo, not copied into it)
git clone https://github.com/qweasdd/manga-colorization-v2 backend/manga_colorization_v2

cd backend
python -m venv venv
venv\Scripts\activate            # Windows (source venv/bin/activate on Linux/macOS)

pip install torch torchvision --index-url https://download.pytorch.org/whl/cu126
pip install fastapi "uvicorn[standard]" python-multipart pillow pypdfium2 opencv-python numpy matplotlib
```

The model weights are not in either repo. Download the generator and the denoiser and put them here:

- generator: <https://drive.google.com/file/d/1qmxUEKADkEM4iYLp1fpPLLKnfZ6tcF-t/view> → `backend/manga_colorization_v2/networks/generator.zip`
- denoiser: <https://drive.google.com/file/d/161oyQcYpdkVdw8gKz_MA8RD-Wtg9XDp3/view> → `backend/manga_colorization_v2/denoising/models/net_rgb.pth`

Then start the two servers in separate terminals:

```bash
# in Irozuke/backend
python -m uvicorn main:app --port 8000

# in Irozuke/
python -m http.server 5500
```

Open <http://localhost:5500/5_9_connected.html>, go to Studio, and upload a PDF. The site has to be opened through the local server, not by double-clicking the file, because browsers block API calls from `file://` pages. On Windows, set `PYTHONUTF8=1` if the server log fails with a `charmap` error.

## Repo layout

| Path | Contents |
| --- | --- |
| [`videos/`](videos) | The 11 recordings, numbered 01 to 11 in watching order (play them on the [player page](https://shivankxd.github.io/Irozuki-demo/)) |
| [`index.html`](index.html) | The player page itself (served by GitHub Pages) |
| [`thumbnails/`](thumbnails) | One still frame per video, used above |
| [`recording_scripts/`](recording_scripts) | The scripts that placed the windows, drove the browser and terminals, and recorded the screen |

The manga PDFs (originals and colored outputs) are not in this repo.

## Credits and notices

- **Manga Colorization v2** by qweasdd: <https://github.com/qweasdd/manga-colorization-v2>. Its generator design follows **AlacGAN** (orashi). Denoising uses **FFDNet**.
- **DeOldify** (Jason Antic) and the anime-sketch variant used for the STYLIZE option.
- **Manga shown in the videos:** Dandadan, Gachiakuta and Demon Slayer: Another Story are commercial works. They appear only to demonstrate how the software behaves on real chapters. All rights belong to their creators and publishers, and none of those manga files are in this repository. If you are a rights holder and want a video taken down, open an issue and I will remove it.
