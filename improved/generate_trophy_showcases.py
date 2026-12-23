import os
import subprocess

INPUT_DIR = "/home/mohammad/Dev/image-for-plugins/screenshoots/trophy"
OUTPUT_DIR = "/home/mohammad/Dev/image-for-plugins/improved/trophy"
os.makedirs(OUTPUT_DIR, exist_ok=True)

SHOWCASES = [
    {
        "filename": "1.png",
        "tagline": "✦ TROPHY FOR MOODLE • COURSE COMPLETION REWARDS",
        "title": "Unified Points, Trophies <span>&amp; Credit Hours</span>",
        "subtitle": "Configure automated course completion rewards in one clean Moodle settings panel—awarding points, custom trophies, and academic credit hours.",
        "img_width": 1120,
        "img_height": 620,
        "callouts": [
            {
                "title": "🏆 Triple Reward Engine",
                "desc": "Enable points, trophies/medals, and academic credit hours independently per course.",
                "pos": "top: 40px; left: 15px; border-left: 4px solid #38bdf8;"
            },
            {
                "title": "🎯 Category-Scoped",
                "desc": "Assign rewards to the course's category or a custom category scope for leaderboards.",
                "pos": "top: 150px; right: 15px; border-left: 4px solid #818cf8;"
            },
            {
                "title": "🎓 Academic Credit Hours",
                "desc": "Track and award precise decimal credit hours (e.g. 0.00+) upon course completion.",
                "pos": "bottom: 40px; right: 60px; border-left: 4px solid #c084fc;"
            }
        ]
    },
    {
        "filename": "2.png",
        "tagline": "✦ GRANULAR CATEGORY SCOPING",
        "title": "Flexible <span>Category-Level</span> Reward Scopes",
        "subtitle": "Target rewards to Universal/Global pools or specific Moodle course categories and subcategories—ideal for multi-department academies.",
        "img_width": 1120,
        "img_height": 620,
        "callouts": [
            {
                "title": "🌐 Universal / Global Scope",
                "desc": "Pool points across the entire Moodle site or keep them isolated to a single department.",
                "pos": "top: 50px; left: 15px; border-left: 4px solid #38bdf8;"
            },
            {
                "title": "🗂️ Nested Subcategories",
                "desc": "Supports deep category hierarchies like Programming / Web Development / Back End.",
                "pos": "top: 160px; right: 15px; border-left: 4px solid #818cf8;"
            },
            {
                "title": "⚡ Instant Default",
                "desc": "Automatically defaults to the current course's category with zero extra setup.",
                "pos": "bottom: 40px; left: 80px; border-left: 4px solid #00C853;"
            }
        ]
    },
    {
        "filename": "3.png",
        "tagline": "✦ CUSTOMIZABLE PRIZE TYPES",
        "title": "Rich Visual <span>Prizes &amp; Custom</span> Badges",
        "subtitle": "Motivate learners with built-in prize icons—from Trophies and Medals to Gems, Coins, and Course Passes—or define your own custom prize name.",
        "img_width": 1120,
        "img_height": 620,
        "callouts": [
            {
                "title": "🏅 7 Built-in Prize Types",
                "desc": "Choose from Trophy, Medal, Merit, Course Pass, Star, Gem, or Coin.",
                "pos": "top: 40px; left: 15px; border-left: 4px solid #fbbf24;"
            },
            {
                "title": "✏️ Custom Prize Names",
                "desc": "Select Custom Name to tailor rewards to your institution's branding or gamification theme.",
                "pos": "top: 150px; right: 15px; border-left: 4px solid #818cf8;"
            },
            {
                "title": "🔢 Quantity Control",
                "desc": "Award single or multiple prizes per completion with configurable quantity.",
                "pos": "bottom: 40px; right: 60px; border-left: 4px solid #38bdf8;"
            }
        ]
    }
]


def generate_html(item, img_path):
    callout_html = ""
    for c in item["callouts"]:
        callout_html += f"""
        <div class="callout-card" style="{c['pos']}">
            <div class="callout-title">{c['title']}</div>
            <div class="callout-desc">{c['desc']}</div>
        </div>
        """

    html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Outfit:wght@700;800&display=swap');
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1920px;
    height: 1080px;
    background: radial-gradient(ellipse 75% 55% at 50% -10%, rgba(139, 92, 246, 0.28), transparent),
                radial-gradient(circle at 15% 85%, rgba(56, 189, 248, 0.16), transparent 45%),
                radial-gradient(circle at 85% 85%, rgba(192, 132, 252, 0.16), transparent 45%),
                #060911;
    font-family: 'Inter', system-ui, -apple-system, sans-serif;
    color: white;
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 48px 80px;
    overflow: hidden;
    position: relative;
  }}
  .hero-top {{
    text-align: center;
    max-width: 1200px;
    margin-bottom: 36px;
    z-index: 2;
  }}
  .tagline {{
    font-size: 15px;
    font-weight: 700;
    letter-spacing: 3.5px;
    color: #38bdf8;
    text-transform: uppercase;
    margin-bottom: 12px;
  }}
  .hero-title {{
    font-family: 'Outfit', sans-serif;
    font-size: 54px;
    font-weight: 800;
    line-height: 1.1;
    margin-bottom: 14px;
    letter-spacing: -1px;
  }}
  .hero-title span {{
    background: linear-gradient(135deg, #38bdf8 0%, #818cf8 50%, #c084fc 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
  }}
  .hero-sub {{
    font-size: 20px;
    color: #94a3b8;
    line-height: 1.5;
  }}
  .showcase-wrapper {{
    position: relative;
    width: 1620px;
    height: 700px;
    display: flex;
    align-items: center;
    justify-content: center;
    z-index: 1;
  }}
  .main-screenshot {{
    max-width: {item['img_width']}px;
    max-height: {item['img_height']}px;
    width: auto;
    height: auto;
    border-radius: 18px;
    border: 1px solid rgba(255, 255, 255, 0.16);
    box-shadow: 0 35px 80px rgba(0,0,0,0.85), 0 0 60px rgba(56,189,248,0.18);
    object-fit: contain;
    background: #0f172a;
  }}
  .callout-card {{
    position: absolute;
    background: rgba(15, 23, 42, 0.95);
    backdrop-filter: blur(14px);
    border: 1px solid rgba(255, 255, 255, 0.22);
    border-radius: 16px;
    padding: 16px 20px;
    width: 290px;
    box-shadow: 0 25px 50px rgba(0,0,0,0.75), 0 0 30px rgba(139,92,246,0.25);
    z-index: 10;
  }}
  .callout-title {{
    font-size: 15px;
    font-weight: 700;
    color: #38bdf8;
    margin-bottom: 5px;
    display: flex;
    align-items: center;
    gap: 8px;
  }}
  .callout-desc {{
    font-size: 13px;
    color: #cbd5e1;
    line-height: 1.45;
  }}
</style>
</head>
<body>
  <div class="hero-top">
    <div class="tagline">{item['tagline']}</div>
    <div class="hero-title">{item['title']}</div>
    <div class="hero-sub">{item['subtitle']}</div>
  </div>
  <div class="showcase-wrapper">
    <img class="main-screenshot" src="file://{img_path}">
    {callout_html}
  </div>
</body>
</html>
"""
    return html


def run():
    print(f"Starting showcase generation for {len(SHOWCASES)} trophy screenshots...")
    for item in SHOWCASES:
        in_file = os.path.join(INPUT_DIR, item["filename"])
        out_file = os.path.join(OUTPUT_DIR, item["filename"])
        html_file = os.path.join(OUTPUT_DIR, item["filename"] + ".html")

        if not os.path.exists(in_file):
            print(f"ERROR: Input file not found: {in_file}")
            continue

        print(f" -> Generating HTML for: {item['filename']}")
        html_content = generate_html(item, in_file)
        with open(html_file, "w", encoding="utf-8") as f:
            f.write(html_content)

        print(f" -> Running headless Chrome to render PNG: {item['filename']}")
        cmd = [
            "google-chrome",
            "--headless",
            "--disable-gpu",
            f"--screenshot={out_file}",
            "--window-size=1920,1080",
            "--allow-file-access-from-files",
            html_file
        ]
        subprocess.run(cmd, check=True)
        if os.path.exists(out_file):
            size = os.path.getsize(out_file)
            print(f"    [OK] Saved {item['filename']} ({size // 1024} KB)")
        if os.path.exists(html_file):
            os.remove(html_file)

    print("\nAll 3 trophy showcase images generated successfully!")


if __name__ == "__main__":
    run()
