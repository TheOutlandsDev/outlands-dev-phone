#!/usr/bin/env python3
"""Store APK bytecode and native libraries before alignment and signing."""

import argparse
import re
from pathlib import Path
import zipfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("unsigned_apk", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.unsigned_apk.resolve() == args.output.resolve():
        parser.error("Input and output must be different files.")

    with zipfile.ZipFile(args.unsigned_apk) as source:
        source.fp.seek(source.start_dir - 16)
        if source.fp.read(16) == b"APK Sig Block 42":
            parser.error("Use an unsigned APK as input.")
        if any(re.fullmatch(r"META-INF/[^/]+\.(SF|RSA|DSA|EC)", name, re.IGNORECASE)
               for name in source.namelist()):
            parser.error("Use an unsigned APK as input.")

        with zipfile.ZipFile(args.output, "x") as output:
            for entry in source.infolist():
                store = entry.filename.endswith(".dex") or (
                    entry.filename.startswith("lib/") and entry.filename.endswith(".so")
                )
                compression = zipfile.ZIP_STORED if store else entry.compress_type
                output.writestr(entry, source.read(entry), compress_type=compression)


if __name__ == "__main__":
    main()
