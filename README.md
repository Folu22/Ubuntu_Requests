# Ubuntu Image Fetcher 🖼️

In the spirit of Ubuntu – *"I am because we are"* – I built this Python program that fetches images from the web and organizes them neatly in a folder. The project is inspired by Ubuntu principles of **community, respect, and sharing**, while also being a practical exercise in using Python libraries like `requests` and `os`.

---

## ✨ Features
- Download one or multiple images from the internet  
- Automatically creates a folder called **Fetched_Images**  
- Saves each image with its correct filename (or generates one if missing)  
- Checks HTTP headers to confirm the file is really an image  
- Prevents duplicate downloads by comparing file contents  
- Handles errors gracefully without crashing  

---

## 🖥️ How to Run
1. Clone the repository:  
    ```bash
    git clone https://github.com/your-username/Ubuntu_Requests.git
    cd Ubuntu_Requests

## Install the required library:
pip install requests

## Run the script:
python ubuntu_fetcher.py

## 📸 Example Run

Welcome to the Ubuntu Image Fetcher
A tool for mindfully collecting images from the web

Please enter one or more image URLs (separate by commas): https://upload.wikimedia.org/wikipedia/commons/4/47/PNG_transparency_demonstration_1.png, https://upload.wikimedia.org/wikipedia/commons/3/3a/Cat03.jpg
✓ Successfully fetched: PNG_transparency_demonstration_1.png
✓ Image saved to Fetched_Images/PNG_transparency_demonstration_1.png
✓ Successfully fetched: Cat03.jpg
✓ Image saved to Fetched_Images/Cat03.jpg

Connection strengthened. Community enriched.

## 📂 Project Structure

Ubuntu_Requests/
│
├── ubuntu_fetcher.py   # Main program
├── Fetched_Images/     # Folder for downloaded images (auto-created)
└── README.md           # Documentation

## 🌍 Reflection on Ubuntu Principles
* Community - The program connects to the wider web to fetch images.

* Respect - It handles errors gracefully and avoids duplicate downloads.

* Sharing - Images are neatly stored in one folder for reuse or sharing.

* Practicality - A simple but useful tool for mindful image collection.

## 📜 License
This project is under the MIT License.








