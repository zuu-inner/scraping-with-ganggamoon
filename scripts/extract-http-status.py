import json
from pathlib import Path
import re


INPUT_PATH = Path.cwd() / 'data' / 'references' / 'http-status.md'
OUTPUT_PATH = Path.cwd() / 'data' / 'references' / 'http-status.json'

def main():
	status = {}

	with open(INPUT_PATH, 'r', encoding='utf-8') as fp:
		for line in fp.readlines(0):
			matched = re.match(r'^\|\s(\d{3})\s([\w\s]+)\|', line, re.RegexFlag.IGNORECASE)

			if matched:
				status[str(matched.group(1))] = str(matched.group(2))

	OUTPUT_PATH.write_bytes(json.dumps(status, indent=2).encode())

if __name__ == '__main__':
	main()