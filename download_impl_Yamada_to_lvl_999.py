from urllib.parse import urljoin

import download_abstract
import html_to_url

url = "https://www.mgeko.cc/manga/yamada-kun-to-lv999-no-koi-wo-suru/all-chapters/"
url_chapter_common = "/reader/en/"
folder = "Yamada to lvl 999"
ignore_chapters = ("0-eng-li",)  # 0-eng-li = 28-eng-li

def img_srcs_from_page(webpage_read):
	# :-2 to exclude credits.jpg at the end
	parts = webpage_read.split('class="mgr-page" src="')[1:]
	pic_urls = tuple(p.split('"')[0] for p in parts)
	return pic_urls

download_abstract.program(
	url,
	folder,
	html_to_url.chapter_to_urls_generator(url_chapter_common, ignore_chapters),
	html_to_url.url_to_chapter_name,
	img_srcs_from_page
)
