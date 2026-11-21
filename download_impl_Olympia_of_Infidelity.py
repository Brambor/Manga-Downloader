from urllib.parse import urljoin

import download_abstract
import html_to_url

url = "https://www.mgeko.cc/manga/olympia-of-infidelity/"
url_chapter_common = "/reader/en/"
folder = "Olympia of Infidelity"

def img_srcs_from_page(webpage_read):
	parts = webpage_read.split('"mgr-page" src="')[1:]
	pic_urls = tuple(p.split('"')[0].strip() for p in parts)
	return pic_urls

download_abstract.program(
	url,
	folder,
	html_to_url.chapter_to_urls_generator(url_chapter_common),
	html_to_url.url_to_chapter_name,
	img_srcs_from_page
)
