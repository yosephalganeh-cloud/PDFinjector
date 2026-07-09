# PDF Injector
A lightweight, cross-platform terminal utility that generates visually secure PDF documents containing embedded redirection payloads. Designed for seamless execution on both Kali Linux and Termux.

**Developer:** Yoseph Alganeh

## ⚙️ Features
- **Interactive CLI:** Beautiful terminal interface with colored outputs and animations.
- **Cross-Platform:** Works flawlessly on standard Linux distributions and Android (Termux).
- **Smart Pathing:** Automatically detects Termux environments and routes generated payloads directly to the Android `/sdcard/Download/` folder.
- **Custom Links:** Prompts the user for a specific target URL and custom PDF filename dynamically.

## 🚀 Installation & Setup

### For Kali Linux / Standard Linux
Open your terminal and run the following commands:
```bash
# Clone the repository
git clone https://github.com/yosephalganeh-cloud/PDFinjector.git

# Navigate into the directory
cd PDFinjector

# Install dependencies
pip install -r requirements.txt

# Run the tool
python pdf_injector.py
