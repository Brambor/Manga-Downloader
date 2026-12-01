import download_abstract
import html_to_url

url = "https://www.mgeko.cc/manga/ydyn-kaji-daikou-no-arubaito-wo-hajimetara-gakuen-ichi-no-bishoujo-no-kazoku-ni-kiniirarechaimashita/"
url_chapter_common = "/reader/en/"
folder = "Housekeeper"
ignore_chapters = (
	"5-1",  # 5 = 5-1 + 5-2
	"5-2",  # 5 = 5-1 + 5-2
	"7-1",  # 7 = 7-1 + ...
)

def img_srcs_from_page(webpage_read):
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
