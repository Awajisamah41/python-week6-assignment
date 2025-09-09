import os
import requests
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    """
    Extracts the filename from a URL.
    
    Args:
        url (str): The URL of the image.

    Returns:
        str: The filename, or a default name if not found.
    """
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    
    if not filename:
        # Generate a unique filename if none is present in the URL
        filename = hashlib.md5(url.encode('utf-8')).hexdigest() + '.jpg'
    
    return filename

def download_image(url, directory="Fetched_Images"):
    """
    Downloads an image from a URL and saves it to a specified directory.
    
    Args:
        url (str): The URL of the image to download.
        directory (str): The directory to save the image.
    """
    # Implement the core Ubuntu principle of Respect by handling errors gracefully.
    try:
        # Check for duplicate images before downloading
        filename = get_filename_from_url(url)
        filepath = os.path.join(directory, filename)
        
        if os.path.exists(filepath):
            print(f"✓ Skipped: {filename} already exists. No duplicate download.")
            return

        print(f"Initiating connection to fetch: {url}")
        
        # Use a User-Agent header to be a good community member.
        headers = {
            'User-Agent': 'Ubuntu-Requests-Fetcher/1.0',
        }
        
        # Implement a timeout to prevent the program from hanging.
        response = requests.get(url, headers=headers, stream=True, timeout=10)
        
        # Raise an HTTPError if the status code is a client or server error.
        response.raise_for_status()

        # Create the directory if it doesn't exist.
        # The 'exist_ok=True' argument prevents an error if the directory already exists.
        os.makedirs(directory, exist_ok=True)
        
        # Check headers to prevent downloading non-image files.
        # This is a security precaution and good practice.
        content_type = response.headers.get('Content-Type', '')
        if not content_type.startswith('image/'):
            print(f"✗ Skipping download: The URL does not point to a valid image file (Content-Type: {content_type}).")
            return

        # Save the image in binary write mode ('wb').
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
            
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.")
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    """
    Prompts the user for one or more URLs and downloads the images.
    """
    print("Welcome to the Ubuntu Image Fetcher!")
    print("Enter one or more image URLs, separated by a comma.")
    print("Type 'exit' or press Enter on an empty line to finish.")

    while True:
        user_input = input("\nEnter image URL(s): ")
        if not user_input or user_input.lower() == 'exit':
            break

        urls = [url.strip() for url in user_input.split(',')]
        
        for url in urls:
            if url:
                download_image(url)

if __name__ == "__main__":
    main()
