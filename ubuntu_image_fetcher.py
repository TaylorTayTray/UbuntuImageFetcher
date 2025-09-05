import requests
import os
from urllib.parse import urlparse

def fetch_image(url, folder="Fetched_Images"):
    """Fetch a single image from a URL and save it to folder."""
    try:
        os.makedirs(folder, exist_ok=True)
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        if "image" not in response.headers.get("Content-Type", ""):
            print(f"⚠ Warning: URL does not appear to be an image: {url}")
            return None

        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path) or "downloaded_image.jpg"

        base, ext = os.path.splitext(filename)
        filepath = os.path.join(folder, filename)
        counter = 1
        while os.path.exists(filepath):
            filename = f"{base}_{counter}{ext}"
            filepath = os.path.join(folder, filename)
            counter += 1

        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        return filepath

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred for {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    urls_input = input("Enter image URLs (comma-separated for multiple): ")
    urls = [url.strip() for url in urls_input.split(",") if url.strip()]

    downloaded_files = set()

    for url in urls:
        filepath = fetch_image(url)
        if filepath and filepath not in downloaded_files:
            downloaded_files.add(filepath)
        elif filepath:
            print(f"⚠ Duplicate detected: {filepath} skipped.")

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()

