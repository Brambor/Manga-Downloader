import download_abstract

DOMAIN = "https://dynasty-scans.com"
url = DOMAIN + "/series/kimi_to_tsuzuru_utakata"
url_chapter_common = "/chapters/kimi_to_tsuzuru_utakata_ch"
folder = "The Summer You Were There"

# chapter suffixes look like "01", "10", "3_5", "25_6"
# ("_5" style half-chapters instead of the "-5" used on other sites)

def manga_sort(chapter_url, i_start):
	chapter = chapter_url[i_start:]
	if "_" in chapter:
		x, y = chapter.split("_")
		return int(x) * 10 + int(y)
	return int(chapter) * 10

def chapters_html_to_chapter_urls(all_chapters_html):
	suffixes = set(p.split('"')[0] for p in all_chapters_html.split(url_chapter_common)[1:])
	chapter_urls = [DOMAIN + url_chapter_common + s for s in suffixes]
	i_start = len(DOMAIN + url_chapter_common)
	return sorted(chapter_urls, key=lambda u: manga_sort(u, i_start))

def url_to_chapter_name(chapter_url, i_start, i_end=None):
	chapter = chapter_url[i_start:]
	if "_" in chapter:
		x, y = chapter.split("_")
		return x.zfill(3) + f"-{y}"
	return chapter.zfill(3)

def img_srcs_from_page(webpage_read):
	# images live in a `var pages = [{"image":"/system/releases/.../001.webp"}, ...]` array
	body = webpage_read.split("var pages = ")[1].split(";")[0]
	parts = body.split('"image":"')[1:]
	return tuple(DOMAIN + p.split('"')[0] for p in parts)

download_abstract.program(
	url,
	folder,
	chapters_html_to_chapter_urls,
	url_to_chapter_name,
	img_srcs_from_page,
	1, #workers_get_pic
)
