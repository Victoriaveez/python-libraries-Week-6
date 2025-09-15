import os
import requests
from urllib.parse import urlparse
from hashlib import md5

def get_filename_from_url(url, content):
    # Try to extract filename from URL path
    parsed = urlparse(url)
    filename = os.path.basename(parsed.path)
    
    # If no filename or no extension, generate one based on content hash
    if not filename or '.' not in filename:
        file_hash = md5(content).hexdigest()
        filename = f"image_{file_hash[:8]}.jpg"  # default extension jpg
    return filename

def main():
    print("Ubuntu Image Fetcher - Connecting you to the web community 🌍")
    url = input("Please enter the URL of the image to download:\n").strip()
    
    if not url:
        print("⚠️ No URL provided, exiting.")
        return
    
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        print(f"Fetching image from: {url}")
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise HTTPError for bad responses

        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"🚫 The URL does not point to an image (Content-Type: {content_type})")
            return
        
        content = response.content
        filename = get_filename_from_url(url, content)
        filepath = os.path.join(save_dir, filename)

        with open(filepath, "wb") as f:
            f.write(content)
        
        print(f"✅ Image saved successfully to: {filepath}")
        print("Thank you for respecting the Ubuntu spirit by sharing responsibly!")
    
    except requests.exceptions.RequestException as e:
        print(f"❌ Failed to fetch image: {e}")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
