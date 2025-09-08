# Books-only Retrieval System

This repo demonstrates a simple Retrieval-Augmented pipeline that **only** searches your book PDFs and returns verbatim text with citations.

## Setup

```bash
python -m venv venv
source venv/bin/activate   # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

## Usage

1. Place PDF files into the `books/` folder.
2. Run ingestion:
   ```bash
   python ingest.py
   ```
3. Run CLI search:
   ```bash
   python search.py
   ```
4. Run Gradio web UI:
   ```bash
   python app.py
   ```

Open [http://127.0.0.1:7860](http://127.0.0.1:7860) to search.
