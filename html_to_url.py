from urllib.parse import urljoin

from debug import debug

def url_to_chapter_name(chapter_url, i_start, i_end=None):
	chapter = chapter_url[i_start:i_end]
	if "-" in chapter:
		x, y = chapter.split("-")
		y = f"-{y}"
	else:
		x = chapter
		y = ""
	return x.zfill(3)+y

def equal_until(chapter_urls):
	# INDEX UNTIL which all chapter_urls are equal
	i = -1
	while True:
		i += 1
		if i >= len(chapter_urls[0]):
			return i
		char = chapter_urls[0][i]
		for chap in chapter_urls:
			if i >= len(chap) or chap[i] != char:
				return i

def equal_since(chapter_urls):
	# INDEX SINCE which all chapter_urls are equal, or None, which works for string slice
	i = 0
	while True:
		i -= 1
		if abs(i) >= len(chapter_urls[0]):
			return i + 1 if i < -1 else None
		char = chapter_urls[0][i]
		for chap in chapter_urls:
			if abs(i) >= len(chap) or chap[i] != char:
				return i + 1 if i < -1 else None

def manga_sort_generator(i_start, i_end=None):
	def manga_sort(chapter_url):
		chapter = chapter_url[i_start:i_end]
		if "-" in chapter:
			x, y = chapter.split("-")
			return int(x)*10 + int(y)
		return int(chapter)*10
	return manga_sort

def chapter_to_urls_generator(url_chapter_common, ignore_chapters=[]):
	def chapters_html_to_chapter_urls(all_chapters_html):
		# set to remove duplicities
		chapter_urls = set(p.split("/")[0] for p in all_chapters_html.split(url_chapter_common)[1:])
		chapter_urls = [urljoin(url_chapter_common, ch) for ch in chapter_urls]
		if ignore_chapters:
			i_start = equal_until(chapter_urls)
			i_end = equal_since(chapter_urls)
			chapter_urls = [u for u in chapter_urls if u[i_start:i_end] not in ignore_chapters]
		# sort
		debug("chapter_urls", chapter_urls)
		return sorted(chapter_urls, key=manga_sort_generator(equal_until(chapter_urls), equal_since(chapter_urls)))
	return chapters_html_to_chapter_urls
