import download_abstract
import html_to_url

url = "https://ww3.mangafreak.me/Manga/Tomo_Chan_Wa_Onnanoko"
url_chapter_common = "/Read1_Tomo"
folder = "Tomo-chan is a Girl!"

def img_srcs_from_page(webpage_read):
	parts = webpage_read.split('id="gohere" src="')[1:]
	pic_urls = tuple(p.split('"')[0].strip() for p in parts)
	return pic_urls

download_abstract.program(
	url,
	folder,
	html_to_url.chapter_to_urls_generator(url_chapter_common),
	html_to_url.url_to_chapter_name,
	img_srcs_from_page
)
