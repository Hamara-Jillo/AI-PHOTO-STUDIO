\# Project Handover: Local AI E-Commerce Bulk Background Remover



\## 1. Project Overview \& End Goal

The objective of this project is to build a self-hosted, local AI-powered bulk background removal application specifically optimized for e-commerce product photography.

\*   \*\*Guiding Principle:\*\* Maximum cutout quality first, processing speed second.

\*   \*\*End-State Features:\*\* Folder-based batch processing, automated web-downloading (JSON + scraping), visual QA previews, background replacement, ZIP export, and a clean local UI (Gradio MVP).



\## 2. Target Hardware \& Environment Constraints

\*   \*\*OS:\*\* Windows 10/11

\*   \*\*Processor:\*\* Intel Core i5-1145G7 (11th Gen, 4 cores)

\*   \*\*RAM:\*\* 16 GB DDR4

\*   \*\*Graphics:\*\* Intel Iris Xe integrated graphics (No dedicated NVIDIA GPU)

\*   \*\*Python Environment:\*\* Python 3.11 virtual environment (`.venv`)



\### Technical Stack

\*   \*\*Core AI Model:\*\* `ZhengPeng7/BiRefNet` (via Hugging Face `transformers`).

\*   \*\*Inference Runtime:\*\* PyTorch `2.15.0+cpu` (FP32 fallback) AND \*\*Intel OpenVINO\*\* (Primary backend for GPU acceleration).

\*   \*\*Image Processing:\*\* `Pillow`, `opencv-python`, `numpy`.

\*   \*\*Web \& CLI Tools:\*\* `requests`, `tqdm`, `argparse`, `beautifulsoup4`, `openvino`, `psutil`.

\*   \*\*UI:\*\* `Gradio` (MVP — fully functional with dark minimalist redesign).



\## 3. Current Project State (Where We Are Now)



\### ✅ Completed Milestones (MVP COMPLETE)

\*   \*\*Milestone 1-4:\*\* Environment, Single-Image Inference, Quality Gates, Bulk Processing Engine (COMPLETE).

\*   \*\*Milestone 6 — Local User Interface (COMPLETE):\*\* 

&#x20;   \*   3 Tabs: Single Image Studio, Bulk Processing, Catalog Downloader.

&#x20;   \*   Redesigned with a minimalist, dark-mode "Photoshop/VS Code" aesthetic.

&#x20;   \*   Added "View Rejected Images" gallery and "Clear Temp Files" functionality.

\*   \*\*Milestone 5 — Performance Optimization (OpenVINO) (COMPLETE):\*\*

&#x20;   \*   Successfully converted BiRefNet to OpenVINO IR format.

&#x20;   \*   \*\*Benchmark Results:\*\* PyTorch CPU (\~82s/image) vs. OpenVINO CPU (\~672s/image) vs. \*\*OpenVINO GPU (\~11s/image)\*\*.

&#x20;   \*   OpenVINO GPU is the default backend (\~7.5x speedup). Backend toggle implemented.

\*   \*\*Scraper Module (COMPLETE):\*\* Standalone `services/scraper.py` handling JSON parsing, URL scraping, classic pagination, and noise filtering.



\### 🔄 Active Work / Next Steps (Phase 2: Commercialization)

\*   \*\*Packaging:\*\* Compile the app into a standalone Windows executable (`.exe`) or installer for distribution.

\*   \*\*Monetization Strategy:\*\* Transition from a personal productivity tool to a commercial service or product for photographers and e-commerce sellers.



\### Current Project Directory Structure

```text

product-bg-remover/

&#x20;├── .venv/

&#x20;├── engine/ (model.py, inference.py, quality\_check.py, edge\_metrics.py, openvino\_inference.py)

&#x20;├── services/ (scraper.py)

&#x20;├── models/ (huggingface/, openvino/)

&#x20;├── input/ (benchmark/, web\_downloads/)

&#x20;├── output/ (single/, bulk/)

&#x20;├── downloads/

&#x20;├── quality\_reports/

&#x20;├── logs/

&#x20;├── temp/

&#x20;├── app.py (Gradio UI - Dark minimalist theme)

&#x20;├── remove\_background.py (CLI with --backend flag)

&#x20;├── convert\_to\_openvino.py

&#x20;├── benchmark\_openvino.py

&#x20;└── products.json

