"""Partition NSE 15-minute exports by exchange-local calendar month."""

import csv
import re
from contextlib import ExitStack
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parent
IST = timezone(timedelta(hours=5, minutes=30))
START = date(2023, 9, 1)
OUT_OF_SAMPLE = date(2025, 5, 1)
HOLDOUT = date(2026, 3, 1)
SYMBOLS = frozenset("""
    BSE COCHINSHIP KAYNES BHEL MCX HAL IRFC IREDA PAYTM CDSL LAURUSLABS
    HINDCOPPER PNB CANBK SAIL NMDC BANKBARODA IEX
""".split())
FIELDS = ("time", "open", "high", "low", "close", "volume")
PARTITIONS = ("in_sample", "out_of_sample", "holdout")


def split_symbol(source, staged):
    with ExitStack() as stack:
        file = stack.enter_context(source.open(encoding="utf-8-sig", newline=""))
        reader = csv.DictReader(file)
        columns = {name.lower(): name for name in (reader.fieldnames or [])}
        missing = set(FIELDS) - columns.keys()
        if missing:
            raise ValueError(f"{source.name}: missing columns {sorted(missing)}")

        writers = {}
        for partition in PARTITIONS:
            output = stack.enter_context(
                (staged / partition / source.name).open("x", encoding="utf-8", newline="")
            )
            writers[partition] = csv.writer(output)
            writers[partition].writerow(FIELDS)

        for row in reader:
            timestamp = row[columns["time"]]
            # Python 3.10 accepts a numeric UTC offset but rejects a trailing Z.
            if timestamp.endswith("Z"):
                timestamp = timestamp[:-1] + "+00:00"
            stamp = datetime.fromisoformat(timestamp)
            if stamp.utcoffset() is None:
                raise ValueError(f"{source.name}:{reader.line_num}: missing time zone")
            local_date = stamp.astimezone(IST).date()
            if local_date < START:
                raise ValueError(f"{source.name}:{reader.line_num}: date precedes {START}")
            if local_date < OUT_OF_SAMPLE:
                partition = "in_sample"
            elif local_date < HOLDOUT:
                partition = "out_of_sample"
            else:
                partition = "holdout"
            writers[partition].writerow(row[columns[field]] for field in FIELDS)


def main():
    sources = {}
    for source in ROOT.glob("NSE_*, 15.csv"):
        match = re.fullmatch(r"NSE_([A-Z0-9]+), 15\.csv", source.name)
        if not match:
            raise ValueError(f"Unexpected NSE export filename: {source.name}")
        sources[match[1]] = source

    missing = SYMBOLS - sources.keys()
    extra = sources.keys() - SYMBOLS
    if missing or extra:
        raise ValueError(f"Missing symbols: {sorted(missing)}. Extra symbols: {sorted(extra)}")

    destination = ROOT / "data"
    if destination.exists():
        raise FileExistsError(f"Destination already exists: {destination}")
    with TemporaryDirectory(prefix=".split-", dir=ROOT) as temporary:
        staged = Path(temporary) / "data"
        for partition in PARTITIONS:
            (staged / partition).mkdir(parents=True)
        for symbol in sorted(SYMBOLS):
            split_symbol(sources[symbol], staged)
        staged.rename(destination)
    print(f"Created three partitions for {len(SYMBOLS)} NSE symbols.")


if __name__ == "__main__":
    main()
