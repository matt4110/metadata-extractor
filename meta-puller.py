from exiftool import ExifToolHelper
import os
import sys

tgt_file = sys.argv[1]

# Check that file isn't empty
if os.path.getsize(tgt_file) == 0:
    print("[[ERROR: File is empty]]")
    sys.exit(1)

# Use ExifTool to extract metadata
with ExifToolHelper() as et:
    for d in et.get_metadata(tgt_file):
        for key, value in d.items():
            print(f"{key}: {value}")