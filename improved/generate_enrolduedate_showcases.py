import os
import subprocess

INPUT_DIR = "/home/mohammad/Dev/plugins/local/Assesment/enrolduedate/images"
OUTPUT_DIR = "/home/mohammad/Dev/image-for-plugins/improved/enrolduedate"
os.makedirs(OUTPUT_DIR, exist_ok=True)

SHOWCASES = [
    {
        "filename": "1.png",
        "tagline": "✦ RELATIVE DUE DATES FOR MOODLE • SELF-PACED DEADLINES",
        "title": "Automated <span>Per-Student</span> Due Dates",
        "subtitle": "Configure dynamic submission windows, due date offsets, cut-off dates, and late penalties—tailored to each learner's own timeline.",
        "img_width": 1120,
        "img_height": 620,
        "callouts": [
            {
                "title": "📅 Dynamic Date Offsets",
                "desc": "Set relative offsets in days for submission start, due date (e.g. 7 days), and cut-off date (e.g. 14 days).",
                "pos": "top: 40px; left: 15px; border-left: 4px solid #38bdf8;"
            },
            {
                "title": "⚖️ Late Grade Penalties",
                "desc": "Optionally apply automated late submission grade penalties based on each student's personal deadline.",
                "pos": "top: 150px; right: 15px; border-left: 4px solid #818cf8;"
            },
            {
                "title": "⚡ Zero Manual Overrides",
                "desc": "Eliminate per-user date overrides for rolling enrolments and self-paced cohorts.",
                "pos": "bottom: 40px; right: 60px; border-left: 4px solid #c084fc;"
            }
        ]
    },
    {
        "filename": "2.png",
        "tagline": "✦ EVENT-DRIVEN ANCHORS",
        "title": "Flexible <span>Anchor Trigger</span> Events",
        "subtitle": "Start the deadline clock from Course Enrolment, or chain deadlines to when a learner views or completes a reference activity.",
        "img_width": 1120,
        "img_height": 620,
        "callouts": [
            {
                "title": "🎓 Course Enrolment",
                "desc": "Automatically calculate due dates relative to the exact moment each student enrols.",
                "pos": "top: 50px; left: 15px; border-left: 4px solid #38bdf8;"
            },
            {
                "title": "✅ Reference Activity Completed",
                "desc": "Unlock and schedule follow-up assignments only after a prerequisite activity is completed.",
                "pos": "top: 160px; right: 15px; border-left: 4px solid #818cf8;"
            },
            {
                "title": "👁️ Reference Activity Viewed",
                "desc": "Trigger countdowns the moment a learner opens a key lesson, video, or resource.",
                "pos": "bottom: 40px; left: 80px; border-left: 4px solid #00C853;"
            }
        ]
    },
    {
        "filename": "3.png",
        "tagline": "✦ TIMEZONE-AWARE SCHEDULING",
        "title": "Smart <span>Time-of-Day</span> Snapping",
        "subtitle": "Respect global learners with automatic 23:59 end-of-day snapping in the student's local timezone, or exact-time anchor precision.",
        "img_width": 1120,
        "img_height": 620,
        "callouts": [
            {
                "title": "🌍 Student Timezone Snapping",
                "desc": "Snap deadlines to 23:59 in each student's own Moodle timezone for fair global cohorts.",
                "pos": "top: 40px; left: 15px; border-left: 4px solid #38bdf8;"
            },
            {
                "title": "⏱️ Exact Time from Anchor",
                "desc": "Need strict 24-hour or 72-hour windows? Calculate deadlines to the exact minute from the trigger.",
                "pos": "top: 150px; right: 15px; border-left: 4px solid #818cf8;"
            },
            {
                "title": "🎯 Consistent UX",
                "desc": "Integrates natively into Moodle activity settings with zero extra clicks for teachers.",
                "pos": "bottom: 40px; right: 60px; border-left: 4px solid #c084fc;"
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
    print(f"Starting showcase generation for {len(SHOWCASES)} enrolduedate screenshots...")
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

    print("\nAll 3 enrolduedate showcase images generated successfully!")


if __name__ == "__main__":
    run()
