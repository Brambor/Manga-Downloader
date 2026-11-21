import download_abstract
import html_to_url

url = "https://villainsaredestinedtodie.org/"
url_chapter_common = f"{url}manga/"
folder = "Villains Are Destined to Die"
ignore_chapters = ("1624",)  # 162 = 1624

def img_srcs_from_page(webpage_read):
	url_1 = webpage_read.split('<img src="')[1].split('"')[0]
	parts = webpage_read.split('data-src="')[1:]
	pic_urls = (url_1,) + tuple(p.split('"')[0] for p in parts)
	return pic_urls

download_abstract.program(
	url,
	folder,
	html_to_url.chapter_to_urls_generator(url_chapter_common, ignore_chapters),
	html_to_url.url_to_chapter_name,
	img_srcs_from_page
)
