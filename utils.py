"""
Utility functions for OpenClip AI.
"""


def format_duration(seconds):
    """Convert seconds into a readable time format."""
    minutes = seconds // 60
    remaining_seconds = seconds % 60

    return f"{minutes:02d}:{remaining_seconds:02d}"


def get_supported_formats():
    """Return supported video file extensions."""
    return [".mp4", ".mov", ".mkv", ".avi"]


def display_project_info():
    print("OpenClip AI")
    print("Automated video clipping and content creation.")
