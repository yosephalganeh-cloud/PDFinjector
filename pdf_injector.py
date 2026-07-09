import os
import sys
import time
from fpdf import FPDF

try:
    from colorama import Fore, Style, init
    # Initialize colorama for cross-platform color support
    init(autoreset=True)
except ImportError:
    print("[!] Colorama module not found.")
    print("[!] Please run: pip install colorama fpdf2")
    sys.exit()

def banner():
    """Displays the tool banner and developer credit."""
    os.system('clear' if os.name == 'posix' else 'cls')
    print(Fore.RED + Style.BRIGHT + """
 ██████╗ ██████╗ ███████╗
 ██╔══██╗██╔══██╗██╔════╝
 ██████╔╝██║  ██║█████╗  
 ██╔═══╝ ██║  ██║██╔══╝  
 ██║     ██████╔╝██║     
 ╚═╝     ╚═════╝ ╚═╝     
    """)
    print(Fore.YELLOW + "      [ i n j e c t o r ]\n")
    print(Fore.CYAN + "   Developer: Yoseph Alganeh")
    # FIXED: Replaced DARKGRAY with LIGHTBLACK_EX to prevent the crash
    print(Fore.LIGHTBLACK_EX + "-" * 35)

def animate_loading(message):
    """Displays a simple terminal spinner animation."""
    chars = "/—\\|" 
    for i in range(25):
        time.sleep(0.1)
        sys.stdout.write(f'\r{Fore.GREEN}[*] {message} {chars[i % len(chars)]}')
        sys.stdout.flush()
    print(f"\r{Fore.GREEN}[+] {message} Done!     ")

def generate_payload():
    banner()
    
    # Get user input
    target_url = input(Fore.WHITE + Style.BRIGHT + "[?] Enter the target URL (e.g., https://...): " + Style.RESET_ALL)
    if not target_url.startswith("http"):
        target_url = "https://" + target_url

    pdf_name = input(Fore.WHITE + Style.BRIGHT + "[?] Enter the output PDF name (e.g., secure_file): " + Style.RESET_ALL)
    if not pdf_name.endswith('.pdf'):
        pdf_name += '.pdf'

    # Cross-platform path handling
    termux_download_path = "/sdcard/Download/"
    if os.path.exists(termux_download_path):
        # If running on Android/Termux, save to Downloads
        output_path = os.path.join(termux_download_path, pdf_name)
    else:
        # If running on Kali/Linux, save to current directory
        output_path = os.path.join(os.getcwd(), pdf_name)

    print() # Spacer
    animate_loading("Compiling PDF and injecting link...")

    # PDF Generation Logic
    pdf = FPDF()
    pdf.add_page()
    
    # Title
    pdf.set_font("Helvetica", "B", 18)
    pdf.set_text_color(30, 41, 59)
    pdf.cell(0, 20, "SECURE FILE GATEWAY", ln=True, align="C")
    pdf.ln(10)
    
    # Body Text
    pdf.set_font("Helvetica", "", 12)
    pdf.set_text_color(71, 85, 105)
    body_text = (
        "To access the required files, proceed to the secure verification page. "
        "You will be redirected to your browser to manually confirm the download."
    )
    pdf.multi_cell(0, 8, body_text, align="C")
    pdf.ln(30)
    
    # Clickable Link
    pdf.set_font("Helvetica", "B", 14)
    pdf.set_text_color(37, 99, 235)
    pdf.cell(0, 10, "[ CLICK HERE TO PROCEED TO DOWNLOAD ]", link=target_url, align="C", ln=True)
    
    # Save Output
    try:
        pdf.output(output_path)
        print(Fore.CYAN + Style.BRIGHT + f"\n[SUCCESS] Payload generated!")
        print(Fore.WHITE + f"[-] Saved to: {output_path}")
    except Exception as e:
        print(Fore.RED + f"\n[!] Error generating PDF: {e}")

if __name__ == "__main__":
    try:
        generate_payload()
    except KeyboardInterrupt:
        print(Fore.RED + "\n\n[!] Process interrupted by user. Exiting...")
        sys.exit()
