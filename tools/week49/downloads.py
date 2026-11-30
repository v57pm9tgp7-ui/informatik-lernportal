"""Generate the public download address for a prepared week 49 file."""
from pathlib import PurePosixPath
from urllib.parse import quote


def download_url(filename_or_asset_path):
    return '/download/woche49/' + quote(PurePosixPath(filename_or_asset_path).stem, safe='')
