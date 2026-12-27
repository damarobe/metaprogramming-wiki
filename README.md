# Program specialization and metaprogramming — course wiki

A self-contained MkDocs Material project derived from eleven 2026 lectures by Prof. Robertas Damaševičius. The original PDFs are excluded; individual slide images and extracted text are retained for source traceability. Review rights before deploying original slide images publicly.

## Windows 11
Install Python 3.11+ and Git. Open PowerShell in the extracted folder:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m mkdocs serve
```

Open http://127.0.0.1:8000. To produce static files, run `.\.venv\Scripts\python.exe -m mkdocs build --strict`.

## GitHub Pages
Create an empty repository named `metaprogramming-wiki` on GitHub (change site_url/repo_url in mkdocs.yml if using another name).

```powershell
git init
git add .
git commit -m "Initial course wiki"
git branch -M main
git remote add origin https://github.com/damarobe/metaprogramming-wiki.git
git push -u origin main
```

In Settings → Pages → Build and deployment, choose GitHub Actions. The deployment workflow publishes the site on pushes to main.

## Maintenance
Edit Markdown in docs/lectures, definitions in docs/concepts, and update the metadata graph and navigation when adding chapters. Browser laboratories use local JavaScript computations and do not require a backend. Progress is local to the browser. Run scripts/validate.py before pushing.
The source audit is in metadata/AUDIT.md. OCR output is unverified, code examples are illustrative, and the labs are simplified models rather than real compilers or weavers. Course title/repository name and level were inferred; university intentionally unspecified.

### Private lecture conversion

Optional dependencies: `pip install pymupdf Pillow` and Tesseract installed on PATH. Keep PDFs outside the repository. Run `python scripts/convert_slides.py C:\private\lecture-pdfs` to regenerate the slide images and inventory. The utility performs batch OCR for low-text slides; chapter narrative and links are maintained separately. It does not copy PDFs, and it currently does not implement incremental caching.
