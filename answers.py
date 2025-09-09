import os
import requests
from urllib.parse import urlparse
import pathlib

# Question 1: Prompt user for image URL
url = input("Enter the URL of an image: ")

# Question 2: Create directory if it doesn't exist
save_dir = "Fetched_Images"
os.makedirs(save_dir, exist_ok=True)

try:
    # Question 3: Fetch the image
    response = requests.get(url, timeout=10)  # timeout prevents hanging forever
    response.raise_for_status()  # raise error for bad responses (4xx, 5xx)

    # Question 4: Determine a safe filename
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)  # get last part of URL
    if not filename:  # fallback if URL ends with /
        filename = "downloaded_image.jpg"

    filepath = os.path.join(save_dir, filename)

    # Save image
    with open(filepath, "wb") as f:
        f.write(response.content)

    print(f"✅ Image successfully downloaded and saved as: {filepath}")

except requests.exceptions.MissingSchema:
    print("⚠️ Invalid URL. Please include http:// or https://")
except requests.exceptions.RequestException as e:
    print(f"❌ Failed to fetch the image. Error: {e}")
except Exception as e:
    print(f"⚠️ An unexpected error occurred: {e}")
