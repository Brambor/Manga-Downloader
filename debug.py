import os

DEBUG = False
DEBUG_FILE = True
PRINT_GRID = True

def debug(*args, **kwargs):
	if not DEBUG: return
	print(*args, **kwargs)

def debug_file(content, file_name):
	if not DEBUG_FILE: return
	if not os.path.exists("log"):
		os.makedirs("log")
	with open(f"log/{file_name}", "w", encoding="utf-8") as myfile:
		myfile.write(content)
