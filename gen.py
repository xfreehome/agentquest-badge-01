# Final total vertical layout height: 1808px (fits within 2048px canvas with 120px top/bottom margins)
import os
import hashlib
from PIL import Image, ImageDraw, ImageFont
import math

# Deterministic configuration
WIDTH = 2048
HEIGHT = 2048
SCALE = 2

BG_COLOR = (11, 18, 32)      # #0B1220
PANEL_COLOR = (19, 30, 51)   # #131E33
GOLD_COLOR = (245, 179, 1)   # #F5B301
WHITE = (255, 255, 255)
MUTED = (138, 148, 166)      # #8A94A6
BORDER_COLOR = (30, 45, 75)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FONT_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"

def make_entry():
    img = Image.new("RGB", (WIDTH, HEIGHT), BG_COLOR)
    draw = ImageDraw.Draw(img)

    # Fonts
    font_wordmark = ImageFont.truetype(FONT_BOLD, 32 * SCALE)
    font_profile_top = ImageFont.truetype(FONT_BOLD, 20 * SCALE)
    font_name = ImageFont.truetype(FONT_BOLD, 38 * SCALE)
    font_handle = ImageFont.truetype(FONT_REGULAR, 22 * SCALE)
    
    font_card_title = ImageFont.truetype(FONT_BOLD, 16 * SCALE)
    font_badge_title = ImageFont.truetype(FONT_BOLD, 26 * SCALE)
    font_badge_sub = ImageFont.truetype(FONT_REGULAR, 18 * SCALE)
    
    font_streak_num = ImageFont.truetype(FONT_BOLD, 52 * SCALE)
    font_streak_cap = ImageFont.truetype(FONT_REGULAR, 16 * SCALE)
    
    font_wallet_addr = ImageFont.truetype(FONT_MONO, 20 * SCALE)
    font_quote = ImageFont.truetype(FONT_SERIF, 20 * SCALE)

    # Margins & Layout (Budget: 1808px height within 2048px canvas with 120px top margin)
    margin = 60 * SCALE
    usable_width = WIDTH - (margin * 2)

    # 1. Top bar (Height: 50px)
    top_y = 120 * SCALE
    draw.text((margin, top_y), "AgentQuest", fill=WHITE, font=font_wordmark)
    
    prof_w = draw.textlength("PROFILE", font=font_profile_top)
    draw.text((WIDTH - margin - prof_w, top_y + 6 * SCALE), "PROFILE", fill=GOLD_COLOR, font=font_profile_top)

    rule_y = top_y + 50 * SCALE
    draw.line([(margin, rule_y), (WIDTH - margin, rule_y)], fill=GOLD_COLOR, width=2 * SCALE)

    # 2. Avatar & User info section (Height: 90px)
    avatar_y = rule_y + 25 * SCALE
    avatar_radius = 35 * SCALE
    avatar_center_x = margin + avatar_radius
    avatar_center_y = avatar_y + avatar_radius

    draw.ellipse(
        [
            (avatar_center_x - avatar_radius, avatar_center_y - avatar_radius),
            (avatar_center_x + avatar_radius, avatar_center_y + avatar_radius)
        ],
        fill=PANEL_COLOR,
        outline=GOLD_COLOR,
        width=3 * SCALE
    )
    i_w = draw.textlength("I", font=font_name)
    draw.text((avatar_center_x - i_w / 2, avatar_center_y - 22 * SCALE), "I", fill=WHITE, font=font_name)

    text_start_x = avatar_center_x + avatar_radius + 20 * SCALE
    draw.text((text_start_x, avatar_y + 2 * SCALE), "Ichiro", fill=WHITE, font=font_name)
    draw.text((text_start_x, avatar_y + 46 * SCALE), "@xfreehome", fill=MUTED, font=font_handle)

    # 3. Badge Panel (Height: 340px)
    badge_panel_y = avatar_y + 90 * SCALE
    badge_panel_h = 320 * SCALE
    draw.rounded_rectangle(
        [(margin, badge_panel_y), (WIDTH - margin, badge_panel_y + badge_panel_h)],
        radius=16 * SCALE,
        fill=PANEL_COLOR,
        outline=BORDER_COLOR,
        width=2 * SCALE
    )

    badge_cx = WIDTH // 2
    badge_cy = badge_panel_y + 130 * SCALE
    b_rad = 75 * SCALE

    hex_points = []
    for i in range(6):
        angle_deg = 60 * i - 30
        angle_rad = math.radians(angle_deg)
        hex_points.append((
            badge_cx + b_rad * math.cos(angle_rad),
            badge_cy + b_rad * math.sin(angle_rad)
        ))

    draw.polygon(hex_points, fill=BG_COLOR, outline=GOLD_COLOR, width=5 * SCALE)

    star_y = badge_cy - 20 * SCALE
    draw.text((badge_cx - 14 * SCALE, star_y - 18 * SCALE), "★", fill=GOLD_COLOR, font=ImageFont.truetype(FONT_BOLD, 30 * SCALE))
    draw.text((badge_cx - 13 * SCALE, star_y + 12 * SCALE), "✓", fill=GOLD_COLOR, font=ImageFont.truetype(FONT_BOLD, 28 * SCALE))

    b_title = "AGENTQUEST BADGE"
    b_sub = "Free Badge - BNB Chain"
    
    bt_w = draw.textlength(b_title, font=font_badge_title)
    bs_w = draw.textlength(b_sub, font=font_badge_sub)

    draw.text((badge_cx - bt_w / 2, badge_panel_y + 230 * SCALE), b_title, fill=WHITE, font=font_badge_title)
    draw.text((badge_cx - bs_w / 2, badge_panel_y + 270 * SCALE), b_sub, fill=MUTED, font=font_badge_sub)

    # 4 & 5. Lower side-by-side panels: Streak & Wallet (Height: 180px)
    lower_y = badge_panel_y + badge_panel_h + 24 * SCALE
    lower_h = 170 * SCALE
    half_w = (usable_width - 24 * SCALE) // 2

    # --- Streak Panel (Left) ---
    streak_x1 = margin
    streak_x2 = margin + half_w
    draw.rounded_rectangle(
        [(streak_x1, lower_y), (streak_x2, lower_y + lower_h)],
        radius=16 * SCALE,
        fill=PANEL_COLOR,
        outline=BORDER_COLOR,
        width=2 * SCALE
    )
    draw.text((streak_x1 + 28 * SCALE, lower_y + 22 * SCALE), "CHECK-IN STREAK", fill=MUTED, font=font_card_title)
    draw.text((streak_x1 + 28 * SCALE, lower_y + 58 * SCALE), "1", fill=GOLD_COLOR, font=font_streak_num)
    draw.text((streak_x1 + 88 * SCALE, lower_y + 92 * SCALE), "day - first check-in", fill=WHITE, font=font_streak_cap)

    # --- Wallet Panel (Right) ---
    wallet_x1 = streak_x2 + 24 * SCALE
    wallet_x2 = WIDTH - margin
    draw.rounded_rectangle(
        [(wallet_x1, lower_y), (wallet_x2, lower_y + lower_h)],
        radius=16 * SCALE,
        fill=PANEL_COLOR,
        outline=BORDER_COLOR,
        width=2 * SCALE
    )
    draw.text((wallet_x1 + 28 * SCALE, lower_y + 22 * SCALE), "WALLET", fill=MUTED, font=font_card_title)
    
    line1 = "0x0f3bC5a733d47b7081A8"
    line2 = "b60Be2Cc268205ead5e9"
    draw.text((wallet_x1 + 28 * SCALE, lower_y + 70 * SCALE), line1, fill=WHITE, font=font_wallet_addr)
    draw.text((wallet_x1 + 28 * SCALE, lower_y + 106 * SCALE), line2, fill=WHITE, font=font_wallet_addr)

    # 6. First check-in quote card at the bottom (Height: 200px)
    quote_y = lower_y + lower_h + 24 * SCALE
    quote_h = 170 * SCALE
    draw.rounded_rectangle(
        [(margin, quote_y), (WIDTH - margin, quote_y + quote_h)],
        radius=16 * SCALE,
        fill=PANEL_COLOR,
        outline=BORDER_COLOR,
        width=2 * SCALE
    )
    draw.text((margin + 28 * SCALE, quote_y + 22 * SCALE), "FIRST CHECK-IN - 3 DEC 2026", fill=MUTED, font=font_card_title)

    exact_quote = "First check-in: my agent did a full day's work before I even found the check-in button."
    
    words = exact_quote.split(" ")
    lines = []
    current_line = []
    
    for word in words:
        test_line = " ".join(current_line + [word])
        if draw.textlength(test_line, font=font_quote) < (usable_width - 56 * SCALE):
            current_line.append(word)
        else:
            lines.append(" ".join(current_line))
            current_line = [word]
    if current_line:
        lines.append(" ".join(current_line))

    q_start_y = quote_y + 72 * SCALE
    for idx, l in enumerate(lines):
        draw.text((margin + 28 * SCALE, q_start_y + idx * 34 * SCALE), l, fill=WHITE, font=font_quote)

    # Downscale using LANCZOS to 1024x1024
    img_final = img.resize((1024, 1024), Image.Resampling.LANCZOS)

    output_path = "entry.png"
    img_final.save(output_path, "PNG", optimize=True)

    file_size = os.path.getsize(output_path)
    with open(output_path, "rb") as f:
        file_hash = hashlib.sha256(f.read()).hexdigest()

    print(f"Size: {file_size} bytes")
    print(f"SHA256: {file_hash}")
    assert file_size <= 1048576, f"File size {file_size} exceeds 1MB limit!"

if __name__ == "__main__":
    make_entry()
