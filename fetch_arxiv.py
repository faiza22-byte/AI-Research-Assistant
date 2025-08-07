# modules/fetch_arxiv.py

import os
import arxiv

# Folder to save downloaded papers
DOWNLOAD_DIR = "data/arxiv_downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)


def fetch_papers_by_keyword(keyword: str, max_results: int = 3):
    """
    Search arXiv by keyword and download top N papers as PDFs.
    Returns metadata and file path for each paper.
    """
    print(f" Searching arXiv for: {keyword}")
    search = arxiv.Search(
        query=keyword,
        max_results=max_results,
        sort_by=arxiv.SortCriterion.SubmittedDate
    )

    papers = []
    for result in search.results():
        title = result.title
        url = result.pdf_url
        file_name = f"{title[:60].replace(' ', '_').replace('/', '')}.pdf"
        file_path = os.path.join(DOWNLOAD_DIR, file_name)
        try:
            print(f" Downloading: {title}")
            result.download_pdf(filename=file_path)
            papers.append({
                "title": title,
                "path": file_path,
                "summary": result.summary,
                "published": result.published
            })
        except Exception as e:
            print(f" Failed to download {title}: {e}")

    return papers


def fetch_paper_by_id(arxiv_id_or_url: str):
    """
    Download a single paper from arXiv by its ID or full URL.
    Returns metadata and file path.
    """
    # Extract arXiv ID from URL if needed
    if "arxiv.org" in arxiv_id_or_url:
        arxiv_id_or_url = arxiv_id_or_url.split("/")[-1]

    search = arxiv.Search(id_list=[arxiv_id_or_url])
    results = list(search.results())

    if not results:
        raise ValueError(" Paper not found on arXiv.")

    result = results[0]
    title = result.title
    file_name = f"{title[:60].replace(' ', '_').replace('/', '')}.pdf"
    file_path = os.path.join(DOWNLOAD_DIR, file_name)

    try:
        print(f" Downloading: {title}")
        result.download_pdf(filename=file_path)
        return {
            "title": title,
            "path": file_path,
            "summary": result.summary,
            "published": result.published
        }
    except Exception as e:
        print(f" Failed to download {title}: {e}")
        return None
