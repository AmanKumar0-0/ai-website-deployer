from bs4 import BeautifulSoup
import os

def analyze_html(site_path):

    index_path = os.path.join(site_path, "index.html")

    with open(index_path, encoding="utf-8") as f:
        html = f.read()

    soup = BeautifulSoup(html, "html.parser")

    images = soup.find_all("img")
    links = soup.find_all("a")

    missing_alt = 0

    for img in images:
        if not img.get("alt"):
            missing_alt += 1

    meta = soup.find("meta", attrs={"name": "description"})

    report = {

        "total_images": len(images),
        "missing_alt_tags": missing_alt,
        "total_links": len(links),
        "meta_description_present": meta is not None

    }

    return report
