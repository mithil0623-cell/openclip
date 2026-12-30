"""
Video information utilities for OpenClip AI.
"""

import os


def check_video_file(file_path):
    """Check whether a file exists and has a supported extension."""

    supported_formats = (".mp4", ".mov", ".mkv", ".avi")

    if not os.path.isfile(file_path):
        return False

    return file_path.lower().endswith(supported_formats)


def get_file_size(file_path):
    """Return the file size in megabytes."""

    if not os.path.isfile(file_path):
        return None

    size = os.path.getsize(file_path)

    return round(size / (1024 * 1024), 2)
