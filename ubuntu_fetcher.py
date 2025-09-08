import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    """Extract filename from URL, or generate one if missing."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    if not filename:  # If no filename in the URL
        filename = "downloaded_image.jpg"

    return filename

def is_duplicate(file_path, content):
    """Check if file already exists with same content (avoid duplicates)."""
    if not os.path.exists(file_path):
        return False
    
    # Compare hash of existing file and new content
    with open(file_path, "rb") as f:
        existing_content = f.read()
        return hashlib.sha256(existing_content).hexdigest() == hashlib.sha256(content).hexdigest()

def fetch_image(url):
    """Fetch and save image from a given URL."""
    try:
        # Add headers to mimic a browser
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                          "AppleWebKit/537.36 (KHTML, like Gecko) "
                          "Chrome/120.0.0.0 Safari/537.36"
        }

        # Fetch the image with headers
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        # Check content type (basic security check)
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped: {url} (Not an image, Content-Type={content_type})")
            return

        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Determine filename
        filename = get_filename_from_url(url)
        filepath = os.path.join("Fetched_Images", filename)

        # Prevent duplicate downloads
        if is_duplicate(filepath, response.content):
            print(f"⚠ Duplicate skipped: {filename}")
            return

        # Save image
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error while fetching {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred with {url}: {e}")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Get multiple URLs from user (comma-separated)
    urls = input("Please enter one or more image URLs (separate by commas): ").split(",")

    for url in [u.strip() for u in urls if u.strip()]:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
