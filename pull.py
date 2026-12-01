import http.client
import os
import sys
from pathlib import Path

AOC_DOMAIN = "adventofcode.com"
YEAR = 2026
OUTPUT_DIR = "inputs"

with open(".env") as f:
    for line in f:
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip().strip("'\"")

cookie = os.getenv("SESSION_COOKIE")

args = sys.argv
if len(args) < 2:
    print("Usage: python pull.py <day>")
    sys.exit(1)

day = int(args[1])
if day < 0 or day > 12:
    print(f"Advent of code only goes from December 1 to 12, got {day}")
    sys.exit(1)

endpoint = f"/{YEAR}/day/{day}/input"
header = {"Cookie": f"session={cookie}"}

conn = http.client.HTTPSConnection(AOC_DOMAIN)
conn.request("GET", endpoint, headers=header)
response = conn.getresponse()
if response.status != 200:
    print(f"Error fetching input. Status code: {response.status} {response.reason}")
    sys.exit(1)
input = response.read().decode("utf-8")

os.makedirs(OUTPUT_DIR, exist_ok=True)
output = Path(f"{OUTPUT_DIR}/day_{day}.txt")
with open(output, "+w") as f:
    _ = f.write(input)
