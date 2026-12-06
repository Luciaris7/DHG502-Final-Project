"""Download and verify the two fixed corpus versions."""
import csv
import hashlib
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]

def main():
    raw = ROOT / "data" / "raw"
    raw.mkdir(exist_ok=True)
    with (ROOT / "data/processed/source_manifest.csv").open(encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            path = raw / row["filename"]
            expected = row["sha256"]
            if path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() == expected:
                print(f"Verified {path.name}")
                continue
            if path.exists():
                raise ValueError(f"Move the unrecognized file {path} aside before fetching")
            req = Request(row["source_url"],headers={"User-Agent":"DHG502-corpus-reproduction/1.0"})
            with urlopen(req,timeout=90) as stream:
                data = stream.read()
            if hashlib.sha256(data).hexdigest() != expected or len(data) != int(row["bytes"]):
                raise ValueError(f"Upstream verification failed for {path.name}")
            pending = path.with_suffix(".download")
            pending.write_bytes(data)
            pending.replace(path)
            print(f"Downloaded and verified {path.name}")

if __name__=="__main__":
    main()
