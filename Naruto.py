# ZX™ NARUTO Banner Generator (Final Version)
import textwrap

# ===== CONFIG =====
TITLE = """
ZZZZZZ    XX    ™ ™  N   N  AAAAA  RRRR   U   U  TTTTT  OOO
   Z      X  X      N   N  A   A  R   R  U   U    T   O   O
  Z       XXXX      N   N  AAAAA  RRRR   U   U    T   O   O
 Z        X  X      N   N  A   A  R  R   U   U    T   O   O
ZZZZZZ    X   X     N   N  A   A  R   R   UUU     T    OOO
"""

SERVICES = [
    "Website Development",
    "Android App Development (PHP/firebase)",
    "Telegram Bot Development",
    "YouTube Video Publishing",
    "Ethical Hacking",
    "AI Website Development",
    "Affiliate Marketing",
    "Fiverr / Upwork Projects"
]

BANNER_WIDTH = 80

# ===== FUNCTIONS =====
def render_banner():
    banner_text = TITLE.strip() + "\n\n"
    for service in SERVICES:
        wrapped = textwrap.fill(service, width=BANNER_WIDTH)
        banner_text += wrapped + "\n"
    return banner_text

def print_and_save_banner(filename="ZX_NARUTO_banner.txt"):
    banner = render_banner()
    
    # Console output
    print(banner)
    
    # Save file
    with open(filename, "w", encoding="utf-8") as f:
        f.write(banner)
    
    # Custom footer message
    print("\nDeveloper by ZX™NARUTO. TG Contact @xownerbd")

# ===== MAIN =====
if __name__ == "__main__":
    print_and_save_banner()