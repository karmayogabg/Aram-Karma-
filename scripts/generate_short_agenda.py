import json
import os


def generate_rishi_annexure_rows(rishis):
    rows = []
    for r in rishis:
        rows.append(f"""
        <tr>
            <td style="text-align:center; font-weight:bold;">{r['id']}</td>
            <td><strong>{r['name_ta']}</strong><br><small style="color:#444;">{r['name_en']}</small></td>
            <td><span class="annex-cat-badge">{r['category_ta']}</span></td>
            <td>{r['contrib_ta']}<br><small style="color:#555;">{r['contrib_en']}</small></td>
            <td style="text-align:center;"><input type="checkbox" style="transform:scale(1.25);"></td>
            <td style="text-align:center;"><input type="checkbox" style="transform:scale(1.25);"></td>
        </tr>
        """)
    return "".join(rows)


def get_one_pager_inner_html():
    return """
                    <div class="one-pager-header">
                        <div style="font-size:0.75rem; font-weight:800; letter-spacing:1px; color:var(--saffron-primary);">
                            Aram Karma Yogam — 5 மணி நேரப் பயிற்சிப் பட்டறை • அன்றாட வாழ்வியல் கையேடு (ONE-PAGER TAKEAWAY)
                        </div>
                        <h3 style="font-family:var(--font-heading); font-size:1.38rem; font-weight:900; margin:4px 0;">
                            “செயல் உடலால்; நோக்கம் மனதால்; பற்றின்மை கர்ம யோகத்தால்!”
                        </h3>
                        <div style="font-size:0.8rem; color:var(--text-muted);">
                            5 மணி நேரத்தின் சாரம் ஒரே பக்கத்தில் — வீட்டில் / மேசையில் வைத்து தினமும் 2 நிமிடம் பார்க்க வேண்டிய திசைகாட்டி
                        </div>
                    </div>

                    <!-- Row 1: Mind & Karma Bandham -->
                    <div class="one-pager-grid-2">
                        <div class="one-pager-box" style="border-left:4px solid var(--saffron-primary);">
                            <h4>1. கர்மாவின் அடிப்படை: இந்திரியம் அல்ல, மனமே!</h4>
                            <p>
                                • 5 கர்மேந்திரியங்கள் &amp; 5 ஞானேந்திரியங்களுக்குப் பின்னால் <strong>மனம்</strong> இருந்தாலே செயல்.<br>
                                • புறச் செயல் ஒன்றாக இருந்தாலும், <strong>மனதின் நோக்கமே (சங்கல்பம்)</strong> புண்ணிய-பாவத்தைத் தீர்மானிக்கிறது (மருத்துவர் vs திருடன்).<br>
                                • <strong>பயிற்சி:</strong> செயலின் முன் 3 நொடி நின்று <em>“என் மன நோக்கம் தூயதா?”</em> எனச் சோதிக்கவும்.
                            </p>
                        </div>
                        <div class="one-pager-box" style="border-left:4px solid #ef4444;">
                            <h4>2. கர்ம பந்த விடுதலை: ‘நான் &amp; எனது’ நீக்கு!</h4>
                            <p>
                                • <strong>16-இணைப்பு உண்மை:</strong> ஒரு பிடி சோற்றிற்குக் கூட கோடிப் பேரும் இயற்கையும் தேவை — <strong>“நான் தனியாக எதுவும் முடியாது!”</strong><br>
                                • செயலில் குற்றமில்லை; <strong>“நான் செய்தேன், எனக்குப் பலன் வேண்டும்”</strong> என்ற பந்தமே துன்பம்.<br>
                                • <strong>பயிற்சி:</strong> கடமையை 100% செய்; பலனை ஈஸ்வரனிடம் விட்டுவிடு!
                            </p>
                        </div>
                    </div>

                    <!-- Row 2: 6 Karmas Quick Compass -->
                    <div style="margin-bottom:6px; font-weight:800; font-size:0.86rem; color:var(--saffron-primary);">
                        3. ஷட் கருமங்கள் — 6 வகைச் செயல் திசைகாட்டி (What to Do &amp; Avoid):
                    </div>
                    <div class="one-pager-karma-strip">
                        <div class="one-pager-karma-pill"><strong>1. நித்யம் (தினசரி செய்):</strong> விழிப்பு, தூய்மை, பிரார்த்தனை, 5 யக்ஞம்.</div>
                        <div class="one-pager-karma-pill"><strong>2. நைமித்திகம் (காலக் கடமை):</strong> அமாவாசை தர்ப்பணம், பண்டிகைகள்.</div>
                        <div class="one-pager-karma-pill"><strong>3. காம்யம் (சுருக்கிக் கொள்):</strong> சுய லாப ஆசைக் கர்மாக்கள்.</div>
                        <div class="one-pager-karma-pill"><strong>4. நிஷ்காம்யம் (இலக்கு!):</strong> பலன் பாராத ஈஸ்வர அர்ப்பணச் சேவை.</div>
                        <div class="one-pager-karma-pill"><strong>5. பிராயச்சித்தம் (திருத்து):</strong> தவறுக்கு வருந்தி மன்னிப்பு, தானம், மரம் நடுதல்.</div>
                        <div class="one-pager-karma-pill"><strong>6. நிஷித்தம் (அறவே தவிர்):</strong> வன்முறை, பொய், களவு, லஞ்சம், துரோகம்.</div>
                    </div>

                    <!-- Row 3: Daily Pancha Maha Yagnam Checklist + Morning/Night Anchor -->
                    <div class="one-pager-grid-2">
                        <div class="one-pager-box" style="border-left:4px solid #3b82f6;">
                            <h4>4. அன்றாட பஞ்ச மகா யக்ஞச் சரிபார்ப்பு (Daily 5 Debts)</h4>
                            <p>
                                ☐ <strong>பித்ரு யக்ஞம்:</strong> பெற்றோர் / பெரியோரை இன்முகத்தோடு நலம் விசாரித்துப் பணிவிடை செய்வேன்.<br>
                                ☐ <strong>பூத யக்ஞம்:</strong> நீரைச் சேமிப்பேன்; பிளாஸ்டிக் தவிர்ப்பேன்; பறவை/எறும்புக்கு உணவிடுவேன்.<br>
                                ☐ <strong>நர / மனுஷ்ய யக்ஞம்:</strong> உதவும் தொழிலாளர்களிடம் புன்னகை, மரியாதை, கருணை காட்டுவேன்.<br>
                                ☐ <strong>ரிஷி யக்ஞம்:</strong> என் 2 வழிகாட்டி ரிஷிகளின் நற்போதனையைத் தினம் 5 நிமிடம் சிந்திப்பேன்.<br>
                                ☐ <strong>தெய்வ யக்ஞம்:</strong> தினம் 1 நிமிடம் மௌனமாக அமர்ந்து <em>“தத்துவமசி”</em> என பிரபஞ்சத்திற்கு நன்றி கூறுவேன்.
                            </p>
                        </div>
                        <div class="one-pager-box" style="border-left:4px solid #10b981;">
                            <h4>5. காலை &amp; இரவு 2-நிமிடப் பயிற்சி + என் தனிப்பட்ட சங்கல்பம்</h4>
                            <p style="margin-bottom:6px;">
                                🌅 <strong>காலை விழித்தவுடன்:</strong> கைகளைப் பார்த்து <em>“இக்கைகளால் இன்று பிறருக்கு நன்மையே செய்வேன்”</em> என 1 நிமிடம் அமைதி.<br>
                                🌙 <strong>இரவு உறங்கும் முன்:</strong> <em>“காயேன வாசா மனஸேந்திரியைர்வா... நாராயணாயேதி ஸமர்ப்பயாமி”</em> — இன்றைய செயல்களையும் பலன்களையும் இறைவனிடம் ஒப்படைத்தல்.
                            </p>
                            <div style="border-top:1px dashed #888; padding-top:6px; font-size:0.81rem; line-height:1.7;">
                                <strong>✍️ ஈஸ்வர சமர்ப்பண சங்கல்பம் (பற்று நீக்குதல்):</strong><br>
                                என் மனதை வாட்டும் <strong>அகந்தை / பாராட்டு எதிர்பார்ப்பு / கோபம் / கவலை:</strong>
                                <div style="border-bottom:1.2px dashed #888; margin:12px 0 8px 0;"></div>
                                <div>
                                    <strong>“நான்</strong>
                                    <span style="display:inline-block; min-width:110px; border-bottom:1.2px dashed #666; margin:0 3px;">&nbsp;</span>
                                    <small style="color:var(--text-dim);">(பெயர் / Name)</small>,
                                    <strong>இதை எனது குலதெய்வம் / இஷ்டதெய்வம்</strong>
                                    <span style="display:inline-block; min-width:120px; border-bottom:1.2px dashed #666; margin:0 3px;">&nbsp;</span>
                                    <small style="color:var(--text-dim);">(Kuladeivam / Ishtadeivam)</small>
                                    <strong>திருவடிகளில் சமர்ப்பித்து, என் இரு கைகளையும் சேவைக்கு விடுவிக்கிறேன்!”</strong>
                                </div>
                                <div style="font-size:0.74rem; color:var(--text-muted); margin-top:2px;">
                                    (I <span style="display:inline-block; min-width:85px; border-bottom:1px dashed #888; margin:0 2px;">&nbsp;</span> give this to God <span style="display:inline-block; min-width:95px; border-bottom:1px dashed #888; margin:0 2px;">&nbsp;</span> [Kuladeivam / Ishtadeivam] and free both hands for selfless service!)
                                </div>
                            </div>
                        </div>
                    </div>

                    <div style="text-align:center; font-size:0.78rem; color:var(--text-dim); border-top:1px solid var(--border-color); padding-top:6px;">
                        பெயர்: _______________________ | நாள்: ____________ | <em>“கடமையை முழுமையாகச் செய்; பலனை ஈஸ்வரனிடம் அர்ப்பணி — அதுவே நிஷ்காமிய ஆனந்தம்!”</em>
                    </div>
    """


def build_html(rishis, rishi_rows_html, rishis_json_str, printable_mode=False, base_prefix=""):
    one_pager_inner = get_one_pager_inner_html()
    body_class = ' class="light-theme printable-edition"' if printable_mode else ''
    page_title = (
        "அச்சுப் பதிப்பு — 5 மணி நேர சுருக்கப் பயிற்சிப் பட்டறை & 1-பக்க கையேடு | அறம் ஷட் கருமங்கள்"
        if printable_mode
        else "5 மணி நேர சுருக்கப் பயிற்சிப் பட்டறை வழிகாட்டி (Agenda & Teaching Short) — அறம் ஷட் கருமங்கள்"
    )

    printable_banner = ""
    if printable_mode:
        printable_banner = f"""
    <!-- Print Edition Control Bar (Hidden when printing) -->
    <div class="print-edition-bar no-print">
        <div class="container" style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:10px;">
            <div>
                <strong style="color:#b45309; font-size:1rem;">🖨️ அச்சுப் பதிப்பு (Print-Ready Edition — Light Theme)</strong>
                <span style="font-size:0.84rem; color:#475569; display:block;">A4 தாளில் தெளிவாக அச்சிடவும் PDF ஆக சேமிக்கவும் ஏற்ற வடிவமைப்பு.</span>
            </div>
            <div style="display:flex; gap:8px; flex-wrap:wrap;">
                <a href="{base_prefix}AgendaAndTeachingShort.html" class="btn-nav"><i data-lucide="arrow-left" style="width:15px; height:15px;"></i> ஊடாடும் பதிப்பு (Interactive)</a>
                <button class="btn-nav" onclick="printOnlySection('agenda')" style="border-color:#f59e0b; color:#b45309;"><i data-lucide="calendar-check" style="width:15px; height:15px;"></i> 1-பக்க அட்டவணை மட்டும் (1-Pager Agenda)</button>
                <button class="btn-nav" onclick="printOnlySection('annexures')" style="border-color:#8b5cf6; color:#6d28d9;"><i data-lucide="paperclip" style="width:15px; height:15px;"></i> அனுபந்தங்கள் மட்டும்</button>
                <button class="btn-nav" onclick="printOnlySection('takeaway')" style="border-color:#10b981; color:#047857;"><i data-lucide="file-check" style="width:15px; height:15px;"></i> 1-பக்க கையேடு மட்டும் (1-Pager Takeaway)</button>
                <button class="btn-nav btn-nav-primary" onclick="printAll()"><i data-lucide="printer" style="width:15px; height:15px;"></i> முழுப் பக்கத்தையும் அச்சிடுக</button>
            </div>
        </div>
    </div>
"""

    navbar_html = f"""
    <!-- Navbar Header -->
    <header class="navbar">
        <div class="container">
            <div class="navbar-inner">
                <a href="#hero" class="brand">
                    <div class="brand-logo">
                        <i data-lucide="sun"></i>
                    </div>
                    <div class="brand-text">
                        <h1>அறம் — ஷட் கருமங்கள் சுருக்கப் பயிற்சிப் பட்டறை (5 மணி நேரம்)</h1>
                        <p>AgendaAndTeachingShort • கர்மா &amp; பந்தம் (1h) • ஷட் கருமம் (1h) • பஞ்ச யக்ஞம் (2h) • நிஷ்காமியம் (30m) • நிறைவு (30m)</p>
                    </div>
                </a>

                <div class="nav-actions">
                    <a href="{base_prefix}index.html" class="btn-nav" title="ஷட் கருமங்கள் முகப்பு பக்கம்">
                        <i data-lucide="home" style="width:16px; height:16px;"></i> முதன்மை முகப்பு
                    </a>
                    <a href="{base_prefix}AgendaAndTeaching.html" class="btn-nav" title="முழு விரிவான 5 மணி நேர வழிகாட்டி">
                        <i data-lucide="book-open" style="width:16px; height:16px;"></i> முழுப் பதிப்பு
                    </a>
                    <button class="btn-nav" onclick="toggleTheme()" id="btn-theme" title="பின்னணி நிறத்தை மாற்றுக">
                        <i data-lucide="sun" id="theme-icon" style="width:16px; height:16px;"></i>
                        <span id="theme-label">Bright Theme</span>
                    </button>
                    <button class="btn-nav" onclick="printOnlySection('agenda')" style="border-color:#f59e0b; color:#f59e0b;" title="5 மணி நேர அட்டவணையை மட்டும் 1 பக்கத்தில் அச்சிட">
                        <i data-lucide="calendar-check" style="width:16px; height:16px;"></i> 1-பக்க அட்டவணை அச்சிடு
                    </button>
                    <button class="btn-nav" onclick="printOnlySection('takeaway')" style="border-color:#10b981; color:#10b981;" title="1-பக்க கையேட்டை மட்டும் அச்சிட">
                        <i data-lucide="file-check" style="width:16px; height:16px;"></i> 1-பக்க கையேடு அச்சிடு
                    </button>
                    <a href="{base_prefix}AgendaAndTeachingShort-Printable.html" class="btn-nav" style="border-color:#8b5cf6; color:#8b5cf6;" title="தனி அச்சுப் பதிப்பு பக்கம்">
                        <i data-lucide="file-text" style="width:16px; height:16px;"></i> அச்சுப் பதிப்பு
                    </a>
                    <button class="btn-nav btn-nav-primary" onclick="printAll()" title="முழுப் பக்கத்தையும் அச்சிட அல்லது PDF சேமிக்க">
                        <i data-lucide="printer" style="width:16px; height:16px;"></i> அச்சிடுக (Print All)
                    </button>
                </div>
            </div>
        </div>
    </header>
"""

    html = f"""<!DOCTYPE html>
<html lang="ta">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{page_title}</title>
    <meta name="description" content="5 மணி நேர சுருக்கப் பயிற்சிப் பட்டறை: கர்மா & கர்ம பந்தம் (1 மணி), ஷட் கருமங்கள் (1 மணி), பஞ்ச மகா யக்ஞம் (2 மணி), நிஷ்காமியம் (30 நிமி), நிறைவு & 1-பக்க கையேடு (30 நிமி) + 9 அச்சுப் பிரதிகள்.">

    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800;900&family=Mukta+Malar:wght@400;500;600;700;800&family=Noto+Sans+Tamil:wght@300;400;500;600;700;800&family=Outfit:wght@400;500;600;700;800&display=swap" rel="stylesheet">

    <!-- Lucide Icons -->
    <script src="https://unpkg.com/lucide@latest"></script>

    <style>
        :root {{
            --bg-base: #07090e;
            --bg-surface: #0f141f;
            --bg-card: #141c2c;
            --bg-card-hover: #1b263b;
            --border-color: rgba(255, 255, 255, 0.12);
            --border-focus: #f59e0b;
            --text-main: #f8fafc;
            --text-muted: #94a3b8;
            --text-dim: #64748b;

            --saffron-primary: #f59e0b;
            --saffron-hover: #d97706;
            --saffron-glow: rgba(245, 158, 11, 0.28);

            --karma-nitya: #10b981;
            --karma-nitya-bg: rgba(16, 185, 129, 0.12);
            --karma-naimittika: #3b82f6;
            --karma-naimittika-bg: rgba(59, 130, 246, 0.12);
            --karma-kamya: #f59e0b;
            --karma-kamya-bg: rgba(245, 158, 11, 0.12);
            --karma-nishkamya: #8b5cf6;
            --karma-nishkamya-bg: rgba(139, 92, 246, 0.12);
            --karma-prayaschitta: #06b6d4;
            --karma-prayaschitta-bg: rgba(6, 182, 212, 0.12);
            --karma-nishiddha: #ef4444;
            --karma-nishiddha-bg: rgba(239, 68, 68, 0.12);

            --font-heading: 'Outfit', 'Cinzel', 'Noto Sans Tamil', sans-serif;
            --font-tamil: 'Noto Sans Tamil', 'Mukta Malar', sans-serif;
            --radius-sm: 8px;
            --radius-md: 14px;
            --radius-lg: 20px;
            --shadow-md: 0 10px 30px rgba(0,0,0,0.4);
            --shadow-lg: 0 16px 40px rgba(0,0,0,0.6);
        }}

        body.light-theme {{
            --bg-base: #f8fafc;
            --bg-surface: #ffffff;
            --bg-card: #f1f5f9;
            --bg-card-hover: #e2e8f0;
            --border-color: rgba(0, 0, 0, 0.12);
            --text-main: #0f172a;
            --text-muted: #334155;
            --text-dim: #64748b;
            --saffron-glow: rgba(217, 119, 6, 0.15);
            --karma-nitya-bg: #ecfdf5;
            --karma-naimittika-bg: #eff6ff;
            --karma-kamya-bg: #fffbeb;
            --karma-nishkamya-bg: #f5f3ff;
            --karma-prayaschitta-bg: #ecfeff;
            --karma-nishiddha-bg: #fef2f2;
            --shadow-md: 0 8px 24px rgba(0,0,0,0.06);
            --shadow-lg: 0 16px 36px rgba(0,0,0,0.09);
        }}

        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        html {{
            scroll-behavior: smooth;
        }}

        body {{
            font-family: var(--font-tamil);
            background-color: var(--bg-base);
            color: var(--text-main);
            line-height: 1.75;
            -webkit-font-smoothing: antialiased;
            transition: background-color 0.3s ease, color 0.3s ease;
        }}

        .container {{
            max-width: 1320px;
            margin: 0 auto;
            padding: 0 24px;
        }}

        /* Print Edition Top Bar */
        .print-edition-bar {{
            background: #fef3c7;
            border-bottom: 2px solid #f59e0b;
            padding: 12px 0;
            position: sticky;
            top: 0;
            z-index: 1010;
        }}
        body.printable-edition .navbar,
        body.printable-edition .sticky-agenda-wrap,
        body.printable-edition .timer-strip {{
            display: none;
        }}

        /* Navbar */
        .navbar {{
            position: sticky;
            top: 0;
            z-index: 1000;
            background: rgba(15, 20, 31, 0.94);
            backdrop-filter: blur(16px);
            border-bottom: 1px solid var(--border-color);
            padding: 12px 0;
            transition: all 0.3s ease;
        }}
        body.light-theme .navbar {{
            background: rgba(255, 255, 255, 0.95);
        }}
        .navbar-inner {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 16px;
            flex-wrap: wrap;
        }}
        .brand {{
            display: flex;
            align-items: center;
            gap: 12px;
            text-decoration: none;
            color: var(--text-main);
        }}
        .brand-logo {{
            width: 48px;
            height: 48px;
            border-radius: 12px;
            background: linear-gradient(135deg, #f59e0b, #b45309);
            display: flex;
            align-items: center;
            justify-content: center;
            color: #ffffff;
            box-shadow: 0 4px 16px var(--saffron-glow);
            font-size: 1.4rem;
            flex-shrink: 0;
        }}
        .brand-text h1 {{
            font-family: var(--font-heading);
            font-size: 1.1rem;
            font-weight: 800;
            line-height: 1.25;
            color: var(--text-main);
        }}
        .brand-text p {{
            font-size: 0.74rem;
            color: var(--saffron-primary);
            font-weight: 700;
            letter-spacing: 0.3px;
        }}

        .nav-actions {{
            display: flex;
            align-items: center;
            gap: 8px;
            flex-wrap: wrap;
        }}
        .btn-nav {{
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 8px 13px;
            border-radius: var(--radius-sm);
            font-size: 0.82rem;
            font-weight: 700;
            text-decoration: none;
            cursor: pointer;
            transition: all 0.2s ease;
            border: 1px solid var(--border-color);
            background: var(--bg-surface);
            color: var(--text-main);
        }}
        .btn-nav:hover {{
            border-color: var(--saffron-primary);
            color: var(--saffron-primary);
            transform: translateY(-1px);
        }}
        .btn-nav-primary {{
            background: linear-gradient(135deg, #f59e0b, #d97706);
            color: #000;
            border-color: var(--saffron-primary);
            font-weight: 800;
        }}
        .btn-nav-primary:hover {{
            background: #d97706;
            color: #000;
            box-shadow: 0 4px 14px var(--saffron-glow);
        }}

        /* Hero Banner */
        .hero {{
            padding: 40px 0 28px 0;
            text-align: center;
            background: radial-gradient(circle at 50% 15%, rgba(245, 158, 11, 0.16), transparent 70%);
            border-bottom: 1px solid var(--border-color);
            position: relative;
        }}
        .hero-badge-wrap {{
            display: flex;
            justify-content: center;
            gap: 10px;
            flex-wrap: wrap;
            margin-bottom: 16px;
        }}
        .hero-badge {{
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background: rgba(245, 158, 11, 0.14);
            border: 1px solid rgba(245, 158, 11, 0.4);
            color: var(--saffron-primary);
            padding: 6px 16px;
            border-radius: 999px;
            font-size: 0.82rem;
            font-weight: 800;
            letter-spacing: 0.4px;
        }}
        .hero-title {{
            font-family: var(--font-heading);
            font-size: 2.25rem;
            font-weight: 800;
            line-height: 1.3;
            margin-bottom: 14px;
        }}
        .hero-title span {{
            background: linear-gradient(135deg, #f59e0b, #fbbf24);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }}
        .hero-quote {{
            max-width: 960px;
            margin: 0 auto 24px auto;
            font-size: 1.02rem;
            color: var(--text-muted);
            line-height: 1.8;
            padding: 0 16px;
        }}

        /* Master 5-Hour Agenda Table */
        .agenda-table-card {{
            background: var(--bg-surface);
            border: 2px solid var(--border-color);
            border-radius: var(--radius-md);
            padding: 24px;
            margin: 0 auto 24px auto;
            max-width: 1280px;
            box-shadow: var(--shadow-md);
            text-align: left;
        }}
        .agenda-table-header-wrap {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 16px;
            flex-wrap: wrap;
            gap: 10px;
        }}
        .agenda-table-title {{
            font-family: var(--font-heading);
            font-size: 1.22rem;
            font-weight: 800;
            color: var(--saffron-primary);
            display: flex;
            align-items: center;
            gap: 8px;
        }}
        .agenda-master-table-wrap {{
            width: 100%;
            overflow-x: auto;
            border-radius: var(--radius-sm);
            border: 1px solid var(--border-color);
        }}
        .agenda-master-table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 0.91rem;
            text-align: left;
        }}
        .agenda-master-table th {{
            background: var(--bg-card);
            color: var(--saffron-primary);
            font-family: var(--font-heading);
            font-weight: 800;
            padding: 13px 15px;
            border-bottom: 2px solid var(--border-color);
            border-right: 1px solid var(--border-color);
            white-space: nowrap;
        }}
        .agenda-master-table td {{
            padding: 13px 15px;
            border-bottom: 1px solid var(--border-color);
            border-right: 1px solid var(--border-color);
            vertical-align: top;
            background: var(--bg-surface);
            line-height: 1.65;
        }}
        .agenda-master-table tr:hover td {{
            background: var(--bg-card-hover);
        }}
        .agenda-master-table .col-title {{
            width: 24%;
            min-width: 195px;
        }}
        .agenda-master-table .col-brief {{
            width: 39%;
            min-width: 280px;
        }}
        .agenda-master-table .col-activities {{
            width: 37%;
            min-width: 270px;
        }}
        .session-badge-tag {{
            display: inline-block;
            background: rgba(245, 158, 11, 0.15);
            color: var(--saffron-primary);
            border: 1px solid var(--saffron-primary);
            padding: 3px 8px;
            border-radius: 4px;
            font-size: 0.75rem;
            font-weight: 800;
            margin-bottom: 6px;
        }}
        .time-pill-tag {{
            display: inline-flex;
            align-items: center;
            gap: 4px;
            background: rgba(59, 130, 246, 0.12);
            color: #3b82f6;
            border: 1px solid rgba(59, 130, 246, 0.3);
            padding: 2px 7px;
            border-radius: 4px;
            font-size: 0.72rem;
            font-weight: 700;
            margin-bottom: 4px;
        }}
        .annex-ref-pill {{
            display: inline-flex;
            align-items: center;
            gap: 4px;
            background: rgba(139, 92, 246, 0.15);
            color: #8b5cf6;
            border: 1px solid rgba(139, 92, 246, 0.4);
            padding: 2px 8px;
            border-radius: 999px;
            font-size: 0.74rem;
            font-weight: 800;
            text-decoration: none;
            transition: all 0.2s;
        }}
        .annex-ref-pill:hover {{
            background: #8b5cf6;
            color: #fff;
        }}
        .activity-bullet {{
            margin-bottom: 10px;
            padding-left: 18px;
            position: relative;
        }}
        .activity-bullet::before {{
            content: "•";
            position: absolute;
            left: 4px;
            color: var(--saffron-primary);
            font-weight: bold;
        }}

        /* Session Master Timer Bar */
        .timer-strip {{
            background: linear-gradient(90deg, rgba(245, 158, 11, 0.12), rgba(139, 92, 246, 0.12));
            border: 1px solid var(--border-color);
            border-radius: var(--radius-md);
            padding: 14px 20px;
            margin: 0 auto 20px auto;
            max-width: 1280px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 14px;
        }}
        .timer-display {{
            display: flex;
            align-items: center;
            gap: 10px;
            font-family: var(--font-heading);
            font-size: 1.35rem;
            font-weight: 800;
            color: var(--saffron-primary);
        }}
        .timer-controls {{
            display: flex;
            align-items: center;
            gap: 8px;
            flex-wrap: wrap;
        }}
        .btn-timer {{
            padding: 6px 14px;
            border-radius: var(--radius-sm);
            border: 1px solid var(--border-color);
            background: var(--bg-card);
            color: var(--text-main);
            font-size: 0.82rem;
            font-weight: 700;
            cursor: pointer;
            transition: all 0.2s;
            display: inline-flex;
            align-items: center;
            gap: 6px;
            text-decoration: none;
        }}
        .btn-timer:hover {{
            border-color: var(--saffron-primary);
            color: var(--saffron-primary);
        }}
        .btn-timer-primary {{
            background: var(--saffron-primary);
            color: #000;
            border-color: var(--saffron-primary);
        }}
        .btn-timer-primary:hover {{
            background: #d97706;
            color: #000;
        }}

        /* Sticky Agenda Bar */
        .sticky-agenda-wrap {{
            position: sticky;
            top: 73px;
            z-index: 990;
            background: var(--bg-surface);
            border-bottom: 2px solid var(--saffron-primary);
            box-shadow: 0 8px 24px rgba(0,0,0,0.3);
            padding: 10px 0;
            transition: all 0.3s;
        }}
        .agenda-cards-grid {{
            display: grid;
            grid-template-columns: repeat(5, 1fr);
            gap: 10px;
        }}
        .agenda-card-btn {{
            background: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: var(--radius-sm);
            padding: 8px 12px;
            text-decoration: none;
            color: var(--text-main);
            display: flex;
            flex-direction: column;
            gap: 4px;
            transition: all 0.25s ease;
            position: relative;
            cursor: pointer;
        }}
        .agenda-card-btn:hover, .agenda-card-btn.active {{
            border-color: var(--saffron-primary);
            background: var(--bg-card-hover);
            transform: translateY(-2px);
            box-shadow: 0 4px 14px var(--saffron-glow);
        }}
        .agenda-card-btn.active {{
            border-left: 4px solid var(--saffron-primary);
        }}
        .agenda-card-btn .top-row {{
            display: flex;
            align-items: center;
            justify-content: space-between;
        }}
        .agenda-card-btn .hour-tag {{
            font-size: 0.72rem;
            font-weight: 800;
            text-transform: uppercase;
            color: var(--saffron-primary);
        }}
        .agenda-card-btn .dur-tag {{
            font-size: 0.7rem;
            color: var(--text-dim);
            font-weight: 700;
        }}
        .agenda-card-btn .topic-name {{
            font-family: var(--font-heading);
            font-size: 0.84rem;
            font-weight: 800;
            line-height: 1.25;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }}
        .agenda-card-btn .activity-peek {{
            font-size: 0.71rem;
            color: var(--text-muted);
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }}

        /* Section Block */
        .section-block {{
            padding: 52px 0 38px 0;
            border-bottom: 1px solid var(--border-color);
        }}
        .section-title-wrap {{
            margin-bottom: 28px;
        }}
        .section-badge {{
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background: rgba(245, 158, 11, 0.12);
            color: var(--saffron-primary);
            border: 1px solid rgba(245, 158, 11, 0.3);
            padding: 5px 14px;
            border-radius: 999px;
            font-size: 0.8rem;
            font-weight: 800;
            letter-spacing: 0.4px;
            margin-bottom: 12px;
        }}
        .section-heading {{
            font-family: var(--font-heading);
            font-size: 1.82rem;
            font-weight: 800;
            color: var(--text-main);
            line-height: 1.3;
            margin-bottom: 8px;
        }}
        .section-lead {{
            font-size: 1rem;
            color: var(--text-muted);
            max-width: 980px;
            line-height: 1.72;
        }}

        /* Card Grids */
        .card-grid-2 {{
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 22px;
            margin-top: 20px;
        }}
        .card-grid-3 {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 20px;
            margin-top: 20px;
        }}
        .card-grid-4 {{
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 16px;
            margin-top: 20px;
        }}

        /* Base Card */
        .base-card {{
            background: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: var(--radius-md);
            padding: 22px;
            transition: all 0.25s ease;
        }}
        .base-card:hover {{
            border-color: rgba(245, 158, 11, 0.4);
            transform: translateY(-2px);
            box-shadow: var(--shadow-md);
        }}

        /* Activity Card Accent */
        .activity-card-large {{
            background: var(--bg-surface);
            border: 2px solid rgba(245, 158, 11, 0.3);
            border-radius: var(--radius-lg);
            padding: 26px;
            margin: 24px 0;
            position: relative;
            box-shadow: var(--shadow-md);
        }}
        .activity-card-large::before {{
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            width: 8px;
            height: 100%;
            background: linear-gradient(to bottom, #f59e0b, #d97706);
            border-top-left-radius: var(--radius-lg);
            border-bottom-left-radius: var(--radius-lg);
        }}
        .activity-header {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 12px;
            margin-bottom: 16px;
            border-bottom: 1px solid var(--border-color);
            padding-bottom: 14px;
        }}
        .activity-title {{
            font-family: var(--font-heading);
            font-size: 1.32rem;
            font-weight: 800;
            color: var(--text-main);
            display: flex;
            align-items: center;
            gap: 10px;
        }}
        .activity-meta {{
            display: flex;
            align-items: center;
            gap: 10px;
            flex-wrap: wrap;
        }}
        .badge-pill {{
            padding: 4px 12px;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 800;
            display: inline-flex;
            align-items: center;
            gap: 5px;
        }}

        /* Step List */
        .step-list {{
            list-style: none;
            margin: 14px 0;
        }}
        .step-list li {{
            position: relative;
            padding-left: 32px;
            margin-bottom: 10px;
            line-height: 1.65;
        }}
        .step-list li::before {{
            content: attr(data-step);
            position: absolute;
            left: 0;
            top: 2px;
            width: 22px;
            height: 22px;
            border-radius: 50%;
            background: rgba(245, 158, 11, 0.15);
            color: var(--saffron-primary);
            border: 1px solid var(--saffron-primary);
            font-size: 0.75rem;
            font-weight: 800;
            display: flex;
            align-items: center;
            justify-content: center;
        }}

        /* Callouts */
        .quote-callout {{
            background: rgba(245, 158, 11, 0.08);
            border-left: 4px solid var(--saffron-primary);
            border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
            padding: 16px 20px;
            margin: 16px 0;
            font-style: italic;
        }}
        .debrief-box {{
            background: rgba(16, 185, 129, 0.08);
            border: 1px solid rgba(16, 185, 129, 0.3);
            border-radius: var(--radius-md);
            padding: 16px 20px;
            margin-top: 16px;
        }}
        .debrief-box strong {{
            color: #10b981;
        }}

        /* Interactive Widgets */
        .interactive-widget {{
            background: var(--bg-surface);
            border: 1px solid var(--border-color);
            border-radius: var(--radius-md);
            padding: 22px;
            margin: 18px 0;
        }}

        /* 1-Minute Padmasana Timer */
        .meditation-timer-box {{
            text-align: center;
            padding: 26px;
            background: radial-gradient(circle at center, rgba(139, 92, 246, 0.15), transparent 70%);
            border: 2px dashed rgba(139, 92, 246, 0.4);
            border-radius: var(--radius-lg);
            margin: 18px 0;
        }}
        .meditation-countdown {{
            font-family: var(--font-heading);
            font-size: 3.6rem;
            font-weight: 900;
            color: #8b5cf6;
            margin: 8px 0;
            letter-spacing: 2px;
        }}

        /* Grain of Rice Chain Network */
        .rice-chain-grid {{
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 12px;
            margin: 16px 0;
        }}
        .rice-chain-node {{
            background: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: var(--radius-sm);
            padding: 11px;
            font-size: 0.84rem;
            display: flex;
            align-items: center;
            gap: 10px;
            cursor: pointer;
            transition: all 0.2s;
        }}
        .rice-chain-node:hover {{
            border-color: var(--saffron-primary);
        }}
        .rice-chain-node.broken {{
            border-color: #ef4444;
            background: rgba(239, 68, 68, 0.15);
            text-decoration: line-through;
            opacity: 0.6;
        }}

        /* Star Board Widget */
        .star-board-wrap {{
            background: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: var(--radius-md);
            padding: 20px;
            margin: 20px 0;
        }}
        .star-columns-grid {{
            display: grid;
            grid-template-columns: repeat(5, 1fr);
            gap: 12px;
            margin: 16px 0;
        }}
        .star-col {{
            background: var(--bg-surface);
            border: 1px solid var(--border-color);
            border-radius: var(--radius-sm);
            padding: 14px 10px;
            text-align: center;
            display: flex;
            flex-direction: column;
            gap: 8px;
        }}
        .star-col-title {{
            font-weight: 800;
            font-size: 0.95rem;
            color: var(--saffron-primary);
        }}
        .star-count-display {{
            font-size: 1.5rem;
            font-weight: 800;
            color: var(--text-main);
            min-height: 38px;
        }}
        .star-action-btns {{
            display: flex;
            justify-content: center;
            gap: 6px;
        }}
        .btn-star-pm {{
            width: 30px;
            height: 30px;
            border-radius: 50%;
            border: 1px solid var(--border-color);
            background: var(--bg-card);
            color: var(--text-main);
            font-weight: 800;
            cursor: pointer;
            font-size: 1rem;
            display: flex;
            align-items: center;
            justify-content: center;
        }}
        .btn-star-pm:hover {{
            border-color: var(--saffron-primary);
            color: var(--saffron-primary);
        }}

        /* Top 50 Rishis Explorer */
        .rishi-toolbar {{
            display: flex;
            gap: 12px;
            flex-wrap: wrap;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 20px;
        }}
        .search-input-box {{
            flex: 1;
            min-width: 260px;
            position: relative;
        }}
        .search-input-box input {{
            width: 100%;
            padding: 12px 16px 12px 42px;
            border-radius: var(--radius-sm);
            border: 1px solid var(--border-color);
            background: var(--bg-card);
            color: var(--text-main);
            font-size: 0.95rem;
            outline: none;
            transition: border 0.2s;
        }}
        .search-input-box input:focus {{
            border-color: var(--saffron-primary);
        }}
        .search-input-box i {{
            position: absolute;
            left: 14px;
            top: 14px;
            color: var(--text-dim);
            width: 18px;
            height: 18px;
        }}
        .category-pill-group {{
            display: flex;
            gap: 8px;
            overflow-x: auto;
            padding-bottom: 4px;
        }}
        .btn-cat-pill {{
            padding: 7px 14px;
            border-radius: 999px;
            border: 1px solid var(--border-color);
            background: var(--bg-card);
            color: var(--text-main);
            font-size: 0.8rem;
            font-weight: 700;
            cursor: pointer;
            white-space: nowrap;
            transition: all 0.2s;
        }}
        .btn-cat-pill:hover, .btn-cat-pill.active {{
            background: var(--saffron-primary);
            color: #000;
            border-color: var(--saffron-primary);
        }}
        .rishi-list-scroll {{
            max-height: 520px;
            overflow-y: auto;
            border: 1px solid var(--border-color);
            border-radius: var(--radius-md);
            padding: 12px;
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 12px;
            background: var(--bg-surface);
        }}
        .rishi-item-card {{
            background: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: var(--radius-sm);
            padding: 14px;
            display: flex;
            flex-direction: column;
            gap: 6px;
            transition: all 0.2s;
        }}
        .rishi-item-card:hover {{
            border-color: var(--saffron-primary);
            background: var(--bg-card-hover);
        }}
        .rishi-top-row {{
            display: flex;
            align-items: center;
            justify-content: space-between;
        }}
        .rishi-num {{
            font-size: 0.72rem;
            font-weight: 800;
            color: var(--saffron-primary);
            background: rgba(245, 158, 11, 0.12);
            padding: 2px 8px;
            border-radius: 999px;
        }}
        .rishi-names {{
            font-family: var(--font-heading);
            font-size: 1.05rem;
            font-weight: 800;
            color: var(--text-main);
        }}
        .rishi-names small {{
            font-size: 0.8rem;
            color: var(--text-dim);
            font-weight: 500;
            margin-left: 6px;
        }}
        .rishi-category-tag {{
            font-size: 0.75rem;
            color: #8b5cf6;
            font-weight: 700;
        }}
        .rishi-desc {{
            font-size: 0.84rem;
            color: var(--text-muted);
            line-height: 1.5;
        }}

        /* Balloon Arpanam Widget */
        .balloon-stage {{
            position: relative;
            min-height: 310px;
            background: radial-gradient(circle at center bottom, rgba(245, 158, 11, 0.15), rgba(7, 9, 14, 0.95));
            border: 1px solid var(--border-color);
            border-radius: var(--radius-md);
            overflow: hidden;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: flex-end;
            padding: 22px;
            margin: 18px 0;
        }}
        .floating-balloon {{
            width: 110px;
            height: 136px;
            border-radius: 50% 50% 50% 50% / 40% 40% 60% 60%;
            background: linear-gradient(135deg, #ef4444, #f59e0b);
            display: flex;
            align-items: center;
            justify-content: center;
            color: #fff;
            font-weight: 800;
            font-size: 0.85rem;
            text-align: center;
            padding: 8px;
            box-shadow: 0 10px 25px rgba(245, 158, 11, 0.4);
            position: relative;
            transition: all 1.8s cubic-bezier(0.25, 1, 0.5, 1);
            cursor: pointer;
        }}
        .floating-balloon::after {{
            content: '';
            position: absolute;
            bottom: -10px;
            left: 50%;
            transform: translateX(-50%);
            border-left: 6px solid transparent;
            border-right: 6px solid transparent;
            border-bottom: 10px solid #ef4444;
        }}
        .floating-balloon.released {{
            transform: translateY(-240px) scale(0.35);
            opacity: 0;
        }}
        .divine-light-glow {{
            position: absolute;
            top: 20px;
            width: 140px;
            height: 140px;
            border-radius: 50%;
            background: radial-gradient(circle, rgba(245, 158, 11, 0.5), transparent 70%);
            animation: pulseGlow 3s infinite alternate;
        }}
        @keyframes pulseGlow {{
            0% {{ transform: scale(0.9); opacity: 0.6; }}
            100% {{ transform: scale(1.2); opacity: 0.9; }}
        }}

        /* One-Pager Takeaway Sheet Styles */
        .one-pager-sheet {{
            background: var(--bg-surface);
            border: 3px double var(--saffron-primary);
            border-radius: var(--radius-md);
            padding: 24px;
            margin: 24px 0;
            box-shadow: var(--shadow-lg);
        }}
        .one-pager-header {{
            text-align: center;
            border-bottom: 2px solid var(--saffron-primary);
            padding-bottom: 10px;
            margin-bottom: 14px;
        }}
        .one-pager-grid-2 {{
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 14px;
            margin-bottom: 12px;
        }}
        .one-pager-box {{
            background: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: var(--radius-sm);
            padding: 12px 14px;
            font-size: 0.86rem;
            line-height: 1.55;
        }}
        .one-pager-box h4 {{
            font-family: var(--font-heading);
            font-size: 0.96rem;
            margin-bottom: 6px;
            color: var(--saffron-primary);
        }}
        .one-pager-karma-strip {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 8px;
            margin-bottom: 12px;
        }}
        .one-pager-karma-pill {{
            background: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: 6px;
            padding: 7px 10px;
            font-size: 0.8rem;
            line-height: 1.4;
        }}

        /* Annexures Section Styles */
        .annexures-hub {{
            background: var(--bg-surface);
            border-top: 3px solid var(--saffron-primary);
            padding: 56px 0 40px 0;
            margin-top: 50px;
        }}
        .annexure-box {{
            background: var(--bg-card);
            border: 2px dashed rgba(245, 158, 11, 0.4);
            border-radius: var(--radius-md);
            padding: 26px;
            margin: 28px 0;
            position: relative;
        }}
        .annexure-header {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 16px;
            border-bottom: 1px solid var(--border-color);
            padding-bottom: 12px;
            flex-wrap: wrap;
            gap: 10px;
        }}
        .annexure-tag {{
            background: linear-gradient(135deg, #f59e0b, #d97706);
            color: #000;
            padding: 4px 12px;
            border-radius: 6px;
            font-weight: 800;
            font-size: 0.85rem;
            text-transform: uppercase;
        }}
        .annexure-title {{
            font-family: var(--font-heading);
            font-size: 1.28rem;
            font-weight: 800;
            color: var(--text-main);
        }}
        .annex-cat-badge {{
            display: inline-block;
            background: rgba(139, 92, 246, 0.15);
            color: #8b5cf6;
            padding: 2px 6px;
            border-radius: 4px;
            font-size: 0.72rem;
            font-weight: 700;
        }}
        .tear-off-border {{
            border: 2px dashed #f59e0b;
            padding: 16px;
            border-radius: 8px;
            background: rgba(245, 158, 11, 0.04);
            margin: 14px 0;
        }}

        /* Footer */
        .page-footer {{
            background: var(--bg-surface);
            border-top: 1px solid var(--border-color);
            padding: 36px 0;
            text-align: center;
            color: var(--text-dim);
            font-size: 0.9rem;
        }}
        .page-footer a {{
            color: var(--saffron-primary);
            text-decoration: none;
            font-weight: 700;
        }}

        @media (max-width: 1024px) {{
            .agenda-cards-grid {{
                grid-template-columns: repeat(3, 1fr);
            }}
            .card-grid-3, .card-grid-4, .one-pager-karma-strip {{
                grid-template-columns: repeat(2, 1fr);
            }}
            .rice-chain-grid {{
                grid-template-columns: repeat(2, 1fr);
            }}
            .rishi-list-scroll {{
                grid-template-columns: 1fr;
            }}
        }}

        @media (max-width: 768px) {{
            .navbar-inner {{
                flex-direction: column;
                align-items: flex-start;
            }}
            .nav-actions {{
                width: 100%;
                justify-content: flex-end;
            }}
            .hero-title {{
                font-size: 1.7rem;
            }}
            .agenda-cards-grid {{
                grid-template-columns: 1fr;
            }}
            .card-grid-2, .card-grid-3, .card-grid-4, .one-pager-grid-2, .one-pager-karma-strip {{
                grid-template-columns: 1fr;
            }}
            .star-columns-grid {{
                grid-template-columns: 1fr;
            }}
            .rice-chain-grid {{
                grid-template-columns: 1fr;
            }}
        }}

        /* ============================================================== */
        /* PRINT FORMAT STYLES — FULL EDITION, ANNEXURES & 1-PAGER MODE   */
        /* ============================================================== */
        @media print {{
            @page {{
                size: A4 portrait;
                margin: 6mm;
            }}
            .navbar, .sticky-agenda-wrap, .btn-nav, .timer-strip, .btn-timer, .rishi-toolbar,
            .category-pill-group, #ego-input, .search-input-box, #picked-rishis-display,
            .star-action-btns, button, a.btn-timer, .nav-actions, .no-print, .print-edition-bar {{
                display: none !important;
            }}
            body {{
                background: #ffffff !important;
                color: #000000 !important;
                font-size: 9.5pt !important;
                line-height: 1.4 !important;
            }}
            .container {{
                max-width: 100% !important;
                padding: 0 !important;
                margin: 0 !important;
                width: 100% !important;
            }}
            .hero {{
                padding: 6px 0 !important;
                background: none !important;
                border: none !important;
                text-align: left !important;
            }}
            .hero-badge-wrap {{
                display: none !important;
            }}
            .hero-title {{
                font-size: 1.45rem !important;
                color: #000 !important;
                margin-bottom: 4px !important;
                text-align: center !important;
            }}
            .hero-title span {{
                color: #000 !important;
                -webkit-text-fill-color: initial !important;
            }}
            .hero-quote {{
                font-size: 8.8pt !important;
                color: #222 !important;
                margin-bottom: 10px !important;
                padding: 0 !important;
                text-align: justify !important;
            }}

            .agenda-table-card {{
                background: #ffffff !important;
                border: 2px solid #222 !important;
                padding: 8px !important;
                box-shadow: none !important;
                page-break-inside: auto !important;
                break-inside: auto !important;
                margin: 8px 0 16px 0 !important;
                display: block !important;
                width: 100% !important;
            }}
            .agenda-table-title {{
                color: #000 !important;
                font-size: 11pt !important;
                font-weight: bold !important;
                margin-bottom: 6px !important;
            }}
            .agenda-master-table-wrap {{
                overflow: visible !important;
                border: 1px solid #333 !important;
                display: block !important;
                width: 100% !important;
            }}
            .agenda-master-table {{
                width: 100% !important;
                border-collapse: collapse !important;
                table-layout: fixed !important;
                display: table !important;
            }}
            .agenda-master-table thead {{
                display: table-header-group !important;
            }}
            .agenda-master-table tr {{
                page-break-inside: avoid !important;
                break-inside: avoid !important;
            }}
            .agenda-master-table th, .agenda-master-table td {{
                border: 1px solid #444 !important;
                background: #ffffff !important;
                color: #000000 !important;
                padding: 6px 8px !important;
                font-size: 8.2pt !important;
                word-wrap: break-word !important;
                overflow: visible !important;
                white-space: normal !important;
            }}
            .agenda-master-table th {{
                background: #f0f0f0 !important;
                font-weight: bold !important;
                color: #000 !important;
                border-bottom: 2px solid #000 !important;
            }}
            .session-badge-tag {{
                border: 1px solid #444 !important;
                color: #000 !important;
                background: #eee !important;
                padding: 2px 4px !important;
                font-size: 7.2pt !important;
            }}
            .row-title-text {{
                color: #000 !important;
                font-size: 9pt !important;
                font-weight: bold !important;
            }}
            .activity-bullet {{
                margin-bottom: 4px !important;
                font-size: 8pt !important;
                color: #111 !important;
            }}
            .activity-bullet::before {{
                color: #000 !important;
            }}
            .col-title {{ width: 24% !important; }}
            .col-brief {{ width: 39% !important; }}
            .col-activities {{ width: 37% !important; }}

            /* Clean Section & Card Pagination (No tall container page-break-inside: avoid!) */
            .section-block {{
                padding: 18px 0 !important;
                border-bottom: 1.5px solid #444 !important;
                page-break-inside: auto !important;
                break-inside: auto !important;
            }}
            .section-title-wrap {{
                page-break-inside: avoid !important;
                break-inside: avoid !important;
                page-break-after: avoid !important;
                break-after: avoid !important;
                margin-bottom: 12px !important;
            }}
            .section-badge, .badge-pill, .time-pill-tag, .annex-ref-pill {{
                background: #f3f4f6 !important;
                color: #000 !important;
                border: 1px solid #666 !important;
            }}
            .section-heading, .activity-title, h1, h2, h3, h4, h5 {{
                color: #000 !important;
            }}
            .section-lead, p, li, small {{
                color: #111 !important;
            }}
            .activity-card-large, .interactive-widget {{
                border: 1px solid #555 !important;
                background: #ffffff !important;
                color: #000000 !important;
                page-break-inside: auto !important;
                break-inside: auto !important;
                box-shadow: none !important;
                margin: 10px 0 !important;
                padding: 10px !important;
            }}
            .activity-header {{
                page-break-inside: avoid !important;
                break-inside: avoid !important;
                page-break-after: avoid !important;
                break-after: avoid !important;
                border-bottom: 1px solid #888 !important;
                padding-bottom: 8px !important;
                margin-bottom: 10px !important;
            }}
            .activity-card-large::before {{
                background: #444 !important;
                width: 4px !important;
            }}
            .base-card {{
                border: 1px solid #777 !important;
                background: #ffffff !important;
                color: #000000 !important;
                page-break-inside: avoid !important;
                break-inside: avoid !important;
                box-shadow: none !important;
                margin: 0 0 8px 0 !important;
                padding: 9px 11px !important;
            }}
            /* Convert multi-row grids to clean block flow in print to prevent Chromium grid overlap */
            .card-grid-2, .card-grid-3, #karma-scenario-list, #nara-chain-list {{
                display: block !important;
            }}
            .card-grid-4 {{
                display: grid !important;
                grid-template-columns: repeat(2, 1fr) !important;
                gap: 8px !important;
            }}
            .star-columns-grid {{
                display: grid !important;
                grid-template-columns: repeat(5, 1fr) !important;
                gap: 6px !important;
            }}
            .star-col, .rice-chain-node {{
                border: 1px solid #666 !important;
                background: #fff !important;
                color: #000 !important;
                page-break-inside: avoid !important;
                break-inside: avoid !important;
            }}
            .quote-callout, .debrief-box, .meditation-timer-box, .star-board-wrap {{
                background: #fafafa !important;
                border: 1px solid #666 !important;
                color: #000 !important;
                page-break-inside: avoid !important;
                break-inside: avoid !important;
                padding: 10px !important;
                margin: 10px 0 !important;
            }}
            .meditation-countdown {{
                font-size: 2rem !important;
                color: #000 !important;
            }}
            .balloon-stage {{
                background: #fafafa !important;
                border: 1px solid #666 !important;
                color: #000 !important;
                min-height: auto !important;
                padding: 10px !important;
                page-break-inside: avoid !important;
                break-inside: avoid !important;
            }}
            .divine-light-glow {{
                display: none !important;
            }}
            .floating-balloon {{
                width: auto !important;
                height: auto !important;
                border-radius: 10px !important;
                background: #fff !important;
                color: #000 !important;
                border: 1.5px solid #333 !important;
                padding: 6px 14px !important;
            }}
            .floating-balloon::after {{
                display: none !important;
            }}

            /* Fix Rishi Explorer in Print: remove 280px cap so all 50 cards flow naturally without overlapping Session 4 */
            .rishi-list-scroll {{
                max-height: none !important;
                height: auto !important;
                overflow: visible !important;
                display: block !important;
                border: 1px solid #777 !important;
                padding: 8px !important;
                background: #fff !important;
            }}
            .rishi-item-card {{
                display: block !important;
                page-break-inside: avoid !important;
                break-inside: avoid !important;
                margin-bottom: 6px !important;
                padding: 7px 10px !important;
                border: 1px solid #bbb !important;
                background: #fff !important;
                color: #000 !important;
            }}

            .annexures-hub {{
                border-top: 2px solid #000 !important;
                padding: 10px 0 !important;
                margin-top: 12px !important;
                page-break-before: always !important;
                break-before: page !important;
            }}
            .annexure-box {{
                border: 1.5px solid #000 !important;
                background: #fff !important;
                page-break-before: always !important;
                break-before: page !important;
                page-break-inside: auto !important;
                break-inside: auto !important;
                margin: 0 !important;
                padding: 8px 10px !important;
            }}
            #annexure-1 {{
                page-break-before: auto !important;
                break-before: auto !important;
            }}
            .annexure-header {{
                page-break-inside: avoid !important;
                break-inside: avoid !important;
                page-break-after: avoid !important;
                break-after: avoid !important;
                margin-bottom: 6px !important;
                padding-bottom: 5px !important;
            }}
            .annexure-title {{
                font-size: 10.5pt !important;
                margin-top: 2px !important;
            }}
            .annexure-tag {{
                background: #ddd !important;
                color: #000 !important;
                border: 1px solid #000 !important;
            }}
            .tear-off-border {{
                border: 2px dashed #000 !important;
                background: #fafafa !important;
                page-break-inside: avoid !important;
                break-inside: avoid !important;
            }}
            .rishi-annex-table {{
                width: 100% !important;
                border-collapse: collapse !important;
                font-size: 7.4pt !important;
            }}
            .rishi-annex-table thead {{
                display: table-header-group !important;
            }}
            .rishi-annex-table tr {{
                page-break-inside: avoid !important;
                break-inside: avoid !important;
            }}
            .rishi-annex-table th, .rishi-annex-table td {{
                border: 1px solid #666 !important;
                padding: 3px 5px !important;
                color: #000 !important;
            }}
            .rishi-annex-table th {{
                background: #e6e6e6 !important;
            }}

            /* One-Pager Takeaway Formatting (Fits strictly on 1 page for both A4 & US Letter) */
            #annexure-9 {{
                padding: 2px !important;
                border: none !important;
            }}
            #annexure-9 .annexure-header {{
                margin-bottom: 4px !important;
                padding-bottom: 3px !important;
            }}
            #annexure-9 .annexure-title {{
                font-size: 9pt !important;
                margin-top: 1px !important;
                display: inline !important;
                margin-left: 6px !important;
            }}
            #annexure-9 .annexure-tag {{
                font-size: 6.5pt !important;
                padding: 1px 6px !important;
            }}
            .one-pager-sheet {{
                border: 2px solid #000 !important;
                background: #fff !important;
                color: #000 !important;
                padding: 7px 9px !important;
                margin: 0 !important;
                page-break-inside: avoid !important;
                break-inside: avoid !important;
            }}
            .one-pager-header {{
                border-bottom: 1.5px solid #000 !important;
                padding-bottom: 3px !important;
                margin-bottom: 5px !important;
            }}
            .one-pager-header h3 {{
                font-size: 10pt !important;
                line-height: 1.2 !important;
                margin: 2px 0 !important;
            }}
            .one-pager-header div {{
                font-size: 6.4pt !important;
                line-height: 1.2 !important;
            }}
            .one-pager-grid-2 {{
                display: grid !important;
                grid-template-columns: 1fr 1fr !important;
                gap: 5px !important;
                margin-bottom: 5px !important;
            }}
            .one-pager-karma-strip {{
                display: grid !important;
                grid-template-columns: repeat(3, 1fr) !important;
                gap: 4px !important;
                margin-bottom: 5px !important;
            }}
            .one-pager-box, .one-pager-karma-pill {{
                background: #fff !important;
                border: 1px solid #444 !important;
                color: #000 !important;
                padding: 4px 6px !important;
                font-size: 6.7pt !important;
                line-height: 1.22 !important;
            }}
            .one-pager-box p, .one-pager-box div, .one-pager-box span, .one-pager-box small {{
                font-size: 6.6pt !important;
                line-height: 1.24 !important;
            }}
            .one-pager-box h4 {{
                color: #000 !important;
                font-size: 7.5pt !important;
                margin-bottom: 2px !important;
                border-bottom: 1px solid #ccc !important;
                padding-bottom: 2px !important;
            }}

            /* Mode: Print One-Pager Takeaway Only */
            body.print-takeaway-only .hero,
            body.print-takeaway-only .page-footer,
            body.print-takeaway-only #session-1,
            body.print-takeaway-only #session-2,
            body.print-takeaway-only #session-3,
            body.print-takeaway-only #session-4,
            body.print-takeaway-only #session-5 .section-title-wrap,
            body.print-takeaway-only #session-5-recap,
            body.print-takeaway-only #annexure-1,
            body.print-takeaway-only #annexure-2,
            body.print-takeaway-only #annexure-3,
            body.print-takeaway-only #annexure-4,
            body.print-takeaway-only #annexure-5,
            body.print-takeaway-only #annexure-6,
            body.print-takeaway-only #annexure-7,
            body.print-takeaway-only #annexure-8,
            body.print-takeaway-only #annexure-9,
            body.print-takeaway-only #annexures-section .section-title-wrap {{
                display: none !important;
            }}
            body.print-takeaway-only #session-5 {{
                border: none !important;
                padding: 0 !important;
                margin: 0 !important;
            }}
            body.print-takeaway-only #one-pager-takeaway {{
                display: block !important;
                page-break-before: auto !important;
                page-break-after: auto !important;
            }}

            /* Mode: Print Annexures Only */
            body.print-annexures-only .hero,
            body.print-annexures-only .main-layout,
            body.print-annexures-only .page-footer {{
                display: none !important;
            }}
            body.print-annexures-only #annexures-section {{
                margin-top: 0 !important;
                padding-top: 0 !important;
                border-top: none !important;
            }}

            /* Mode: Print 1-Page Agenda Only */
            body.print-agenda-only .main-layout,
            body.print-agenda-only #annexures-section,
            body.print-agenda-only .page-footer,
            body.print-agenda-only .hero-quote,
            body.print-agenda-only .hero-badge-wrap,
            body.print-agenda-only .agenda-table-header-wrap a {{
                display: none !important;
            }}
            body.print-agenda-only .hero {{
                padding: 0 !important;
                margin: 0 !important;
            }}
            body.print-agenda-only .hero-title {{
                font-size: 1.06rem !important;
                line-height: 1.2 !important;
                margin-bottom: 6px !important;
            }}
            body.print-agenda-only .agenda-table-card {{
                padding: 6px !important;
                margin: 0 !important;
                border: 1.5px solid #000 !important;
                page-break-inside: avoid !important;
                break-inside: avoid !important;
            }}
            body.print-agenda-only .agenda-table-header-wrap {{
                margin-bottom: 4px !important;
            }}
            body.print-agenda-only .agenda-table-title {{
                font-size: 9.2pt !important;
                margin-bottom: 2px !important;
            }}
            body.print-agenda-only .agenda-master-table th,
            body.print-agenda-only .agenda-master-table td {{
                padding: 4px 6px !important;
                font-size: 6.9pt !important;
                line-height: 1.26 !important;
            }}
            body.print-agenda-only .agenda-master-table ul {{
                margin: 2px 0 0 0 !important;
                padding-left: 12px !important;
            }}
            body.print-agenda-only .agenda-master-table li {{
                margin-bottom: 1.5px !important;
            }}
            body.print-agenda-only .row-title-text {{
                font-size: 7.8pt !important;
                margin-top: 2px !important;
                margin-bottom: 2px !important;
            }}
            body.print-agenda-only .activity-bullet {{
                margin-bottom: 2.5px !important;
                padding-left: 12px !important;
                font-size: 6.8pt !important;
                line-height: 1.24 !important;
            }}
            body.print-agenda-only .session-badge-tag,
            body.print-agenda-only .time-pill-tag,
            body.print-agenda-only .annex-ref-pill {{
                font-size: 6.2pt !important;
                padding: 1px 4px !important;
                margin-bottom: 2px !important;
            }}

            * {{
                overflow: visible !important;
                box-shadow: none !important;
                text-shadow: none !important;
            }}
        }}
    </style>
</head>
<body{body_class}>
{printable_banner}
{navbar_html}

    <!-- Hero Banner -->
    <section class="hero" id="hero">
        <div class="container">
            <div class="hero-badge-wrap">
                <span class="hero-badge"><i data-lucide="flame" style="width:14px; height:14px;"></i> சனாதன தர்ம வாழ்வியல் தத்துவம்</span>
                <span class="hero-badge" style="border-color:#10b981; color:#10b981; background:rgba(16,185,129,0.12);"><i data-lucide="clock" style="width:14px; height:14px;"></i> 5 மணி நேர சுருக்கப் பட்டறை (300 நிமிடங்கள்)</span>
                <span class="hero-badge" style="border-color:#8b5cf6; color:#8b5cf6; background:rgba(139,92,246,0.12);"><i data-lucide="paperclip" style="width:14px; height:14px;"></i> 9 அச்சுப் பிரதிகள் + 1-பக்க கையேடு</span>
            </div>

            <h1 class="hero-title">
                கர்மா முதல் <span>நிஷ்காமியம்</span> வரை<br>
                5 மணி நேர சுருக்கப் பயிற்சிப் பட்டறை &amp; பஞ்ச மகா யக்ஞ வழிகாட்டி
            </h1>

            <p class="hero-quote">
                <strong>“செயல் வெறும் உடலாலும் இந்திரியங்களாலும் மட்டுமன்று — மனமும் சங்கல்பமுமே கர்மாவின் அடிப்படை! ‘நான்’, ‘எனது’ எனும் பந்தத்தைக் களைந்து பஞ்ச மகா யக்ஞங்கள் வழி நிஷ்காமிய வாழ்விற்குத் திரும்பும் 5 மணி நேரப் பயிற்சி!”</strong><br>
                புத்தாக்க அமர்வு (1 மணி) ➔ ஷட் கருமங்கள் (1 மணி) ➔ பஞ்ச மகா யக்ஞம் (2 மணி — முழுமையாக) ➔ நிஷ்காமியம் (30 நிமி) ➔ நிறைவு &amp; 1-பக்க கையேடு (30 நிமி).
            </p>

            <!-- 5-Hour Master Agenda Table -->
            <div class="agenda-table-card" id="agenda-table-section">
                <div class="agenda-table-header-wrap">
                    <div class="agenda-table-title">
                        <i data-lucide="calendar-check"></i>
                        <span>5 மணி நேர சுருக்கப் பாடத்திட்ட அட்டவணை (5-Hour Short Format Curriculum Table)</span>
                    </div>
                    <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
                        <button class="btn-timer btn-timer-primary no-print" onclick="printOnlySection('agenda')" style="font-size:0.8rem;">
                            <i data-lucide="printer"></i> 1-பக்க அட்டவணை மட்டும் அச்சிடுக (Print 1-Pager Agenda)
                        </button>
                        <a href="#one-pager-takeaway" class="btn-timer" style="border-color:#10b981; color:#10b981; font-size:0.8rem;">
                            <i data-lucide="file-check"></i> 1-பக்க கையேடு (Takeaway) ➔
                        </a>
                        <a href="#annexures-section" class="btn-timer" style="border-color:#8b5cf6; color:#8b5cf6; font-size:0.8rem;">
                            <i data-lucide="paperclip"></i> 9 அச்சுப் பிரதிகள் (Annexures) ➔
                        </a>
                    </div>
                </div>

                <div class="agenda-master-table-wrap">
                    <table class="agenda-master-table">
                        <thead>
                            <tr>
                                <th class="col-title"><i data-lucide="clock" style="width:14px; height:14px; display:inline;"></i> அமர்வு &amp; நேரம் (Session &amp; Time)</th>
                                <th class="col-brief"><i data-lucide="book-open" style="width:14px; height:14px; display:inline;"></i> பாடச் சுருக்கம் (What is Covered)</th>
                                <th class="col-activities"><i data-lucide="play-circle" style="width:14px; height:14px; display:inline;"></i> நேரடிச் செயல்பாடுகள் &amp; அச்சுப் பிரதிகள்</th>
                            </tr>
                        </thead>
                        <tbody>
                            <!-- Session 1: 1 Hour -->
                            <tr>
                                <td class="col-title">
                                    <span class="session-badge-tag">அமர்வு 1 • 1 மணி நேரம்</span><br>
                                    <span class="time-pill-tag"><i data-lucide="clock" style="width:12px; height:12px;"></i> 00:00 - 01:00 (60 நிமி)</span>
                                    <h4 class="row-title-text" style="font-family:var(--font-heading); color:var(--saffron-primary); font-size:1.02rem; margin-top:4px;">
                                        1. புத்தாக்க அமர்வு: கர்மா &amp; கர்ம பந்தம்
                                    </h4>
                                    <small style="color:var(--text-dim); font-size:0.8rem;">இந்திரியம் அல்ல, மனமே கர்மா • ‘நான் &amp; எனது’ பந்தத்தின் சிக்கல்</small><br>
                                    <a href="#session-1" class="btn-timer" style="margin-top:8px; display:inline-flex; font-size:0.75rem; padding:3px 8px;">
                                        அமர்விற்குச் செல்க ➔
                                    </a>
                                </td>
                                <td class="col-brief">
                                    <div style="margin-bottom:6px;">
                                        <span class="time-pill-tag">00:00 - 00:25 (25 நிமி)</span>
                                        <strong>புத்தாக்க உரை (Refresh Talk):</strong>
                                    </div>
                                    <ul style="margin:0; padding-left:16px;">
                                        <li><strong>இந்திரியம் அல்ல, மனமே அடிப்படை:</strong> 5 கர்மேந்திரியங்கள் &amp; 5 ஞானேந்திரியங்களுக்குப் பின்னால் <strong>மனம் &amp; சங்கல்பம்</strong> இயங்கினால்தான் கர்மா (மாணவன், சினிமா தியேட்டர், மருத்துவர் vs திருடன்).</li>
                                        <li><strong>கர்ம பந்தத்தின் சிக்கல்:</strong> செயலில் குற்றமில்லை; <strong>“நான்” (அகந்தை) &amp; “எனது” (மமகாரம்)</strong> + எதிர்பார்ப்பு சேரும்போது துன்பம்.</li>
                                        <li><strong>“நான் தனியாக முடியாது”:</strong> எதுவுமே தனி மனிதனால் இயலாது; ஆயினும் நாம் எப்போதும் <em>‘நான், எனது’</em> என்றே நினைக்கிறோம்.</li>
                                    </ul>
                                </td>
                                <td class="col-activities">
                                    <div class="activity-bullet">
                                        <span class="time-pill-tag">00:25 - 00:35 (10 நிமி)</span><br>
                                        <strong>செயல்பாடு 1.1 — 1-நிமிட பத்மாசன மௌனம் &amp; இந்திரிய-மன ஆய்வு:</strong> புலன்கள் அசைவற்று நின்றாலும் மனம் ஓடுவதை உணர்தல்.<br>
                                        <a href="#annexure-1" class="annex-ref-pill"><i data-lucide="paperclip" style="width:11px; height:11px;"></i> அனுபந்தம் 1 காண்க</a>
                                    </div>
                                    <div class="activity-bullet">
                                        <span class="time-pill-tag">00:35 - 01:00 (25 நிமி)</span><br>
                                        <strong>செயல்பாடு 1.2 — ஒரு பிடி சோற்றின் 16 இணைப்புகள் &amp; சங்கிலி முறிவு:</strong> “நான் தனியாக சாதிக்க முடியாது; ‘நான்-எனது’ மாயை” என உணரும் சுருக்கப் பயிற்சி.<br>
                                        <a href="#annexure-2" class="annex-ref-pill"><i data-lucide="paperclip" style="width:11px; height:11px;"></i> அனுபந்தம் 2 காண்க</a>
                                    </div>
                                </td>
                            </tr>

                            <!-- Session 2: 1 Hour -->
                            <tr>
                                <td class="col-title">
                                    <span class="session-badge-tag" style="border-color:#10b981; color:#10b981; background:rgba(16,185,129,0.12);">அமர்வு 2 • 1 மணி நேரம்</span><br>
                                    <span class="time-pill-tag" style="border-color:#10b981; color:#10b981; background:rgba(16,185,129,0.1);"><i data-lucide="clock" style="width:12px; height:12px;"></i> 01:00 - 02:00 (60 நிமி)</span>
                                    <h4 class="row-title-text" style="font-family:var(--font-heading); color:#10b981; font-size:1.02rem; margin-top:4px;">
                                        2. ஷட் கருமங்கள் விளக்கம் &amp; செயல்பாடு
                                    </h4>
                                    <small style="color:var(--text-dim); font-size:0.8rem;">6 வகை கர்மாக்களின் துல்லிய ஆய்வு</small><br>
                                    <a href="#session-2" class="btn-timer" style="margin-top:8px; display:inline-flex; font-size:0.75rem; padding:3px 8px;">
                                        அமர்விற்குச் செல்க ➔
                                    </a>
                                </td>
                                <td class="col-brief">
                                    <div style="margin-bottom:6px;">
                                        <span class="time-pill-tag">01:00 - 01:30 (30 நிமி)</span>
                                        <strong>ஷட் கரும விளக்க உரை:</strong>
                                    </div>
                                    <ul style="margin:0; padding-left:16px;">
                                        <li><strong>நித்ய &amp; நைமித்திக கர்மா:</strong> தினசரி கட்டாயக் கடமைகள் &amp; கால நிகழ்வு/பண்டிகைக் கடமைகள்.</li>
                                        <li><strong>காம்ய &amp; நிஷ்காம்ய கர்மா:</strong> சுய விருப்பக் கர்மா vs பலன் எதிர்பாராத ஈஸ்வர அர்ப்பணம்.</li>
                                        <li><strong>பிராயச்சித்த &amp; நிஷித்த கர்மா:</strong> தவறுகளுக்கான மனச்சுத்திப் பரிகாரங்கள் &amp; தவிர்க்கப்பட வேண்டிய தீய செயல்கள்.</li>
                                    </ul>
                                </td>
                                <td class="col-activities">
                                    <div class="activity-bullet">
                                        <span class="time-pill-tag">01:30 - 01:50 (20 நிமி)</span><br>
                                        <strong>செயல்பாடு 2.1 — 12 நிஜ வாழ்க்கைச் சூழல் வகைப்பாட்டுப் போட்டி:</strong> அன்றாட நிகழ்வுகளை 6 கர்மாக்களாகப் பிரிக்கும் குழு வினாடி வினா.<br>
                                        <a href="#annexure-3" class="annex-ref-pill"><i data-lucide="paperclip" style="width:11px; height:11px;"></i> அனுபந்தம் 3 காண்க</a>
                                    </div>
                                    <div class="activity-bullet">
                                        <span class="time-pill-tag">01:50 - 02:00 (10 நிமி)</span><br>
                                        <strong>செயல்பாடு 2.2 — காம்ய ➔ நிஷ்காமிய மனமாற்றப் பயிற்சி:</strong> சமையல், தொழில், கல்வியை இறைப் பணியாக மாற்றும் சுருக்கப் பயிற்சி.
                                    </div>
                                </td>
                            </tr>

                            <!-- Session 3: 2 Hours (Pancha Maha Yagnam - Unchanged) -->
                            <tr>
                                <td class="col-title">
                                    <span class="session-badge-tag" style="border-color:#3b82f6; color:#3b82f6; background:rgba(59,130,246,0.12);">அமர்வு 3 • 2 மணி நேரம்</span><br>
                                    <span class="time-pill-tag" style="border-color:#3b82f6; color:#3b82f6; background:rgba(59,130,246,0.1);"><i data-lucide="clock" style="width:12px; height:12px;"></i> 02:00 - 04:00 (120 நிமி)</span>
                                    <h4 class="row-title-text" style="font-family:var(--font-heading); color:#3b82f6; font-size:1.02rem; margin-top:4px;">
                                        3. பஞ்ச மகா யக்ஞம் வழி கர்ம யோகம்
                                    </h4>
                                    <small style="color:var(--text-dim); font-size:0.8rem;">முழு விளக்கவுரை &amp; 5 செயல்பாடுகள் (மாற்றமின்றி)</small><br>
                                    <a href="#session-3" class="btn-timer" style="margin-top:8px; display:inline-flex; font-size:0.75rem; padding:3px 8px;">
                                        அமர்விற்குச் செல்க ➔
                                    </a>
                                </td>
                                <td class="col-brief">
                                    <div style="margin-bottom:6px;">
                                        <span class="time-pill-tag">02:00 - 02:10 (10 நிமி)</span>
                                        <strong>அறிமுக உரை (Briefing) &amp; 5 யக்ஞங்கள்:</strong>
                                    </div>
                                    <ul style="margin:0; padding-left:16px;">
                                        <li><strong>பித்ரு யக்ஞம்:</strong> பெற்றோர் வழிபாடு; Hardware &amp; Software; முதுமையில் காக்கும் கடன்.</li>
                                        <li><strong>பூத யக்ஞம்:</strong> இயற்கையின் 10 கொடைகள்; ஆவுரஞ்சிக் கல்; 10 மில்லியன் உயிரினங்கள்.</li>
                                        <li><strong>நர / மனுஷ்ய யக்ஞம்:</strong> சமுதாயத் தொழிலாளர்களுக்கு நன்றி, கருணை, அதிதி உபசரிப்பு.</li>
                                        <li><strong>ரிஷி யக்ஞம்:</strong> நைமிசாரண்ய மாநாடு; 16 சம்ஸ்காரங்கள்; 50 முக்கிய ரிஷிகள் களஞ்சியம்.</li>
                                        <li><strong>தெய்வ யக்ஞம்:</strong> சிவபுராணம்; உடலின் 4 தானியங்கி அதிசயங்கள்; பிரபஞ்ச ஜூம் &amp; தத்துவமசி.</li>
                                    </ul>
                                </td>
                                <td class="col-activities">
                                    <div class="activity-bullet">
                                        <span class="time-pill-tag">02:10 - 02:32</span> <strong>3.1 பித்ரு:</strong> நட்சத்திர நினைவுக் கட்டம் <a href="#annexure-4" class="annex-ref-pill">அனுபந்தம் 4</a>
                                    </div>
                                    <div class="activity-bullet">
                                        <span class="time-pill-tag">02:32 - 02:54</span> <strong>3.2 பூத:</strong> இயற்கையின் 10 கொடைகள் ஆய்வு
                                    </div>
                                    <div class="activity-bullet">
                                        <span class="time-pill-tag">02:54 - 03:16</span> <strong>3.3 நர:</strong> இரு அணிகள் ஆதரவுச் சங்கிலி <a href="#annexure-5" class="annex-ref-pill">அனுபந்தம் 5</a>
                                    </div>
                                    <div class="activity-bullet">
                                        <span class="time-pill-tag">03:16 - 03:38</span> <strong>3.4 ரிஷி:</strong> 50 முக்கிய ரிஷிகள் தேடல் &amp; 2 தேர்வு <a href="#annexure-6" class="annex-ref-pill">அனுபந்தம் 6</a>
                                    </div>
                                    <div class="activity-bullet">
                                        <span class="time-pill-tag">03:38 - 04:00</span> <strong>3.5 தெய்வ:</strong> சிவபுராணம் &amp; பிரபஞ்ச ஜூம் <a href="#annexure-7" class="annex-ref-pill">அனுபந்தம் 7</a>
                                    </div>
                                </td>
                            </tr>

                            <!-- Session 4: 30 Mins -->
                            <tr>
                                <td class="col-title">
                                    <span class="session-badge-tag" style="border-color:#8b5cf6; color:#8b5cf6; background:rgba(139,92,246,0.12);">அமர்வு 4 • 30 நிமிடங்கள்</span><br>
                                    <span class="time-pill-tag" style="border-color:#8b5cf6; color:#8b5cf6; background:rgba(139,92,246,0.1);"><i data-lucide="clock" style="width:12px; height:12px;"></i> 04:00 - 04:30 (30 நிமி)</span>
                                    <h4 class="row-title-text" style="font-family:var(--font-heading); color:#8b5cf6; font-size:1.02rem; margin-top:4px;">
                                        4. நிஷ்காம்ய கர்மா &amp; சுருக்கச் செயல்பாடு
                                    </h4>
                                    <small style="color:var(--text-dim); font-size:0.8rem;">பற்று நீக்கிச் சேவைக்கரங்களை விடுவித்தல்</small><br>
                                    <a href="#session-4" class="btn-timer" style="margin-top:8px; display:inline-flex; font-size:0.75rem; padding:3px 8px;">
                                        அமர்விற்குச் செல்க ➔
                                    </a>
                                </td>
                                <td class="col-brief">
                                    <div style="margin-bottom:6px;">
                                        <span class="time-pill-tag">04:00 - 04:15 (15 நிமி)</span>
                                        <strong>நிஷ்காம்ய விளக்க உரை:</strong>
                                    </div>
                                    <ul style="margin:0; padding-left:16px;">
                                        <li><strong>4 ஆசிரமப் படிகள்:</strong> பிரம்மச்சர்யம் ➔ கிரஹஸ்தம் ➔ வானபிரஸ்தம் ➔ சன்யாசம்.</li>
                                        <li><strong>குடும்ப உலைக்களம்:</strong> <em>நான் ➔ குடும்பம் ➔ சமுதாயம் ➔ தேசம் ➔ பிரபஞ்சம்</em> என அன்பை விரித்தல்.</li>
                                        <li><strong>பற்றின்மை:</strong> பலனை ஈஸ்வரனிடம் சமர்ப்பித்தால் மட்டுமே கைகள் பிறர் சேவைக்கு விடுபடும்.</li>
                                    </ul>
                                </td>
                                <td class="col-activities">
                                    <div class="activity-bullet">
                                        <span class="time-pill-tag">04:15 - 04:30 (15 நிமி)</span><br>
                                        <strong>செயல்பாடு 4.1 — ஈஸ்வர சமர்ப்பண பலூன் / காகிதப் பற்று நீக்கும் பயிற்சி:</strong> தன் அகந்தை, பாராட்டு எதிர்பார்ப்பு, கோபத்தை எழுதி ஈஸ்வரனிடம் அர்ப்பணித்தல்.<br>
                                        <a href="#annexure-8" class="annex-ref-pill"><i data-lucide="paperclip" style="width:11px; height:11px;"></i> அனுபந்தம் 8 காண்க</a>
                                    </div>
                                </td>
                            </tr>

                            <!-- Session 5: 30 Mins -->
                            <tr>
                                <td class="col-title">
                                    <span class="session-badge-tag" style="border-color:#06b6d4; color:#06b6d4; background:rgba(6,182,212,0.12);">அமர்வு 5 • 30 நிமிடங்கள்</span><br>
                                    <span class="time-pill-tag" style="border-color:#06b6d4; color:#06b6d4; background:rgba(6,182,212,0.1);"><i data-lucide="clock" style="width:12px; height:12px;"></i> 04:30 - 05:00 (30 நிமி)</span>
                                    <h4 class="row-title-text" style="font-family:var(--font-heading); color:#06b6d4; font-size:1.02rem; margin-top:4px;">
                                        5. நிறைவுரை &amp; 1-பக்க கையேடு (Takeaway)
                                    </h4>
                                    <small style="color:var(--text-dim); font-size:0.8rem;">வாழ்நாள் சங்கல்பம் &amp; அன்றாடப் பயிற்சித் தாள்</small><br>
                                    <a href="#session-5" class="btn-timer" style="margin-top:8px; display:inline-flex; font-size:0.75rem; padding:3px 8px;">
                                        அமர்விற்குச் செல்க ➔
                                    </a>
                                </td>
                                <td class="col-brief">
                                    <div style="margin-bottom:6px;">
                                        <span class="time-pill-tag">04:30 - 04:45 (15 நிமி)</span>
                                        <strong>5 மணி நேரத் தொகுப்பு &amp; நிறைவுச் சங்கல்பம்:</strong>
                                    </div>
                                    <ul style="margin:0; padding-left:16px;">
                                        <li>கர்மா (மனம்) ➔ கர்ம பந்தம் (‘நான்’ அழிப்பு) ➔ ஷட் கருமம் ➔ பஞ்ச மகா யக்ஞம் ➔ நிஷ்காமியம் ஆகிய ஐந்தின் ஒருங்கிணைந்த சாரம்.</li>
                                        <li>பங்கேற்பாளர்களின் கேள்வி-பதில் &amp; 5-அம்ச வாழ்நாள் உறுதிமொழி ஏற்பு.</li>
                                    </ul>
                                </td>
                                <td class="col-activities">
                                    <div class="activity-bullet">
                                        <span class="time-pill-tag">04:45 - 05:00 (15 நிமி)</span><br>
                                        <strong>1-பக்க அச்சுக் கையேடு (One-Pager Printout Takeaway):</strong> வீட்டிற்கு எடுத்துச் சென்று தினமும் கடைப்பிடிக்கக்கூடிய A4 1-பக்க வாழ்வியல் திசைகாட்டி வழங்குதல் &amp; நிரப்புதல்.<br>
                                        <a href="#one-pager-takeaway" class="annex-ref-pill"><i data-lucide="file-check" style="width:11px; height:11px;"></i> 1-பக்க கையேடு காண்க</a>
                                    </div>
                                </td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>

            <!-- Master Session Timer Widget -->
            <div class="timer-strip">
                <div class="timer-display">
                    <i data-lucide="timer" style="width:24px; height:24px;"></i>
                    <span id="session-clock">05:00:00</span>
                    <span style="font-size:0.8rem; color:var(--text-muted); font-weight:600;">(5 மணி நேர அமர்வுக் கடிகாரம்)</span>
                </div>
                <div class="timer-controls">
                    <button class="btn-timer btn-timer-primary" onclick="toggleSessionTimer()" id="btn-session-timer">
                        <i data-lucide="play" style="width:14px; height:14px;" id="timer-btn-icon"></i>
                        <span id="timer-btn-text">டைமர் தொடங்கு</span>
                    </button>
                    <button class="btn-timer" onclick="resetSessionTimer()">
                        <i data-lucide="rotate-ccw" style="width:14px; height:14px;"></i> மீட்டமை
                    </button>
                    <button class="btn-timer" onclick="playTempleBellSound()" title="ஆலய மணி ஒலி சோதிக்க">
                        <i data-lucide="bell" style="width:14px; height:14px;"></i> மணி ஒலி
                    </button>
                </div>
            </div>
        </div>
    </section>

    <!-- Sticky Agenda Interactive Navigator -->
    <div class="sticky-agenda-wrap">
        <div class="container">
            <div class="agenda-cards-grid">
                <a href="#session-1" class="agenda-card-btn active" id="agenda-link-1">
                    <div class="top-row">
                        <span class="hour-tag">அமர்வு 1</span>
                        <span class="dur-tag">1 மணி (60 நிமி)</span>
                    </div>
                    <div class="topic-name">1. கர்மா &amp; கர்ம பந்தம் (புத்தாக்கம்)</div>
                    <div class="activity-peek">🧠 மனமே கர்மா • 🌾 16-இணைப்பு சோற்று வலை</div>
                </a>

                <a href="#session-2" class="agenda-card-btn" id="agenda-link-2">
                    <div class="top-row">
                        <span class="hour-tag">அமர்வு 2</span>
                        <span class="dur-tag">1 மணி (60 நிமி)</span>
                    </div>
                    <div class="topic-name">2. ஷட் கருமங்கள் விளக்கம்</div>
                    <div class="activity-peek">📊 12 சூழல் வினாடி வினா • 🔄 காம்ய ➔ நிஷ்காமியம்</div>
                </a>

                <a href="#session-3" class="agenda-card-btn" id="agenda-link-3">
                    <div class="top-row">
                        <span class="hour-tag">அமர்வு 3</span>
                        <span class="dur-tag">2 மணி (120 நிமி)</span>
                    </div>
                    <div class="topic-name">3. பஞ்ச மகா யக்ஞம்</div>
                    <div class="activity-peek">⭐ பித்ரு • 🌿 பூத • 🤝 நர • 📜 50 ரிஷி • 🌌 தெய்வ</div>
                </a>

                <a href="#session-4" class="agenda-card-btn" id="agenda-link-4">
                    <div class="top-row">
                        <span class="hour-tag">அமர்வு 4</span>
                        <span class="dur-tag">30 நிமி</span>
                    </div>
                    <div class="topic-name">4. நிஷ்காம்ய கர்மா</div>
                    <div class="activity-peek">🏡 4 ஆசிரமம் • 🎈 பற்று நீக்கும் பலூன்</div>
                </a>

                <a href="#session-5" class="agenda-card-btn" id="agenda-link-5">
                    <div class="top-row">
                        <span class="hour-tag">அமர்வு 5</span>
                        <span class="dur-tag">30 நிமி</span>
                    </div>
                    <div class="topic-name">5. நிறைவு &amp; 1-பக்க கையேடு</div>
                    <div class="activity-peek">📜 5-அம்ச சங்கல்பம் • 📄 A4 1-பக்க Takeaway</div>
                </a>
            </div>
        </div>
    </div>

    <main class="main-layout">
        <div class="container">

            <!-- ========================================================================= -->
            <!-- SESSION 1: 1 HOUR REFRESH — KARMA (MIND) & KARMA BANDHAM (ME & MINE)      -->
            <!-- ========================================================================= -->
            <section class="section-block" id="session-1">
                <div class="section-title-wrap">
                    <span class="section-badge"><i data-lucide="refresh-cw"></i> அமர்வு 1 • முதல் 1 மணி நேரம் • 00:00 - 01:00 (60 நிமிடங்கள்)</span>
                    <h2 class="section-heading">1. புத்தாக்க அமர்வு: கர்மா என்றால் என்ன? கர்ம பந்தத்தின் சிக்கல் என்ன?</h2>
                    <p class="section-lead">
                        இந்த 1 மணி நேரப் புத்தாக்க அமர்வின் முதன்மை நோக்கம்: <strong>(அ)</strong> கர்மா என்பது வெறும் உடலாலும் இந்திரியங்களாலும் செய்யப்படுவது மட்டுமல்ல — அது <strong>மனதையும் சங்கல்பத்தையும் அடிப்படையாகக் கொண்டது</strong> என்பதைப் புரியவைத்தல்; <strong>(ஆ)</strong> கர்ம பந்தம் (<em>“நான்”</em> &amp; <em>“எனது”</em>) எவ்வாறு செயலைத் துன்பமாக மாற்றுகிறது என்பதையும், <strong>“நான் தனியாக எதையும் செய்துவிட முடியாது”</strong> என்ற பேருண்மையையும் உணர்த்துதல்.
                    </p>
                </div>

                <!-- PART A: KARMA IS BASED ON MIND, NOT JUST INDRIYAM -->
                <div class="card-grid-2">
                    <div class="base-card" style="border-top: 4px solid var(--saffron-primary);">
                        <span class="time-pill-tag">பகுதி அ • 00:00 - 00:12 (12 நிமி)</span>
                        <h3 style="font-family:var(--font-heading); color:var(--saffron-primary); margin-bottom:10px;">
                            <i data-lucide="brain"></i> 1. கர்மா என்பது வெறும் இந்திரியச் செயல் அல்ல — மனமே கர்மா!
                        </h3>
                        <p style="font-size:0.9rem; color:var(--text-muted); margin-bottom:10px;">
                            நமது ஸ்தூல உடலில் <strong>5 கர்மேந்திரியங்கள்</strong> (கை, கால், வாய்/வாக்கு, பாயு, உபஸ்தம்) மற்றும் <strong>5 ஞானேந்திரியங்கள்</strong> (கண், காது, மூக்கு, நாக்கு, தோல்) உள்ளன. ஆனால் இவை அனைத்திற்கும் பின்னால் <strong>மனம் (Mind)</strong> இயங்கினால் மட்டுமே செயல் முழுமையடைகிறது.
                        </p>
                        <ul class="step-list">
                            <li data-step="1"><strong>வகுப்பறை மாணவன்:</strong> கண்களும் காதுகளும் திறந்திருந்தாலும், மனம் மைதானத்தில் இருந்தால் பாடம் உள்ளே போகாது.</li>
                            <li data-step="2"><strong>சினிமா தியேட்டர்:</strong> காட்சியில் மனம் மூழ்கியிருந்தால் AC நின்ற வெப்பம் கூட புலன்களுக்குத் தெரியாது.</li>
                            <li data-step="3"><strong>மருத்துவர் vs திருடன் கத்தி:</strong> இருவரும் ஒரே கத்தியால் உடலைக் கிழிக்கிறார்கள்; புறச் செயல் ஒன்றுதான். ஆனால் <strong>மனதின் நோக்கமே (சங்கல்பம்)</strong> மருத்துவரைப் புண்ணியமாகவும் திருடனைப் பாவமாகவும் மாற்றுகிறது!</li>
                        </ul>
                    </div>

                    <!-- PART B: PROBLEM OF KARMA BANDHAM -->
                    <div class="base-card" style="border-top: 4px solid #ef4444;">
                        <span class="time-pill-tag" style="border-color:#ef4444; color:#ef4444; background:rgba(239,68,68,0.1);">பகுதி ஆ • 00:12 - 00:25 (13 நிமி)</span>
                        <h3 style="font-family:var(--font-heading); color:#ef4444; margin-bottom:10px;">
                            <i data-lucide="link"></i> 2. கர்ம பந்தத்தின் சிக்கல்: “நான் தனியாக முடியாது, ஆனாலும் ‘நான் &amp; எனது’!”
                        </h3>
                        <p style="font-size:0.9rem; color:var(--text-muted); margin-bottom:10px;">
                            நெருப்பு சுடுவது போலச் செயலில் எந்தக் குற்றமும் இல்லை. ஆனால் அச்செயலோடு <strong>கர்ம பந்தம் (Attachment)</strong> சேரும்போதே துன்பமும் வினைச்சுமையும் பிறக்கின்றன.
                        </p>
                        <ul class="step-list">
                            <li data-step="1"><strong>பந்தத்தின் இரு தூண்கள்:</strong> <strong>“நான்” (அகந்தை / Ahankara)</strong> மற்றும் <strong>“எனது” (மமகாரம் / Mamakara)</strong> — இதன் வேர் <em>காமமும் எதிர்பார்ப்பும்</em>.</li>
                            <li data-step="2"><strong>மகா பொய்:</strong> இந்த பிரபஞ்சத்தில் <strong>“நான் தனியாக எதையுமே செய்துவிட முடியாது”</strong>. நம் உணவு முதல் உடை வரை கோடிப் பேரின் கூட்டுழைப்பு; ஆயினும் நாம் எப்போதும் <em>“நான் சம்பாதித்தேன், எனது வீடு, எனது வெற்றி”</em> என மமதை கொள்கிறோம்.</li>
                            <li data-step="3"><strong>குடும்ப பந்தம்:</strong> அன்பு செலுத்திவிட்டு பதிலுக்கு மரியாதையையும் பலனையும் எதிர்பார்க்கும்போது மனக்கசப்பு பிறக்கிறது; <strong>கடமையை 100% செய்து பலனை ஈஸ்வரனிடம் விடுவதே விடுதலை!</strong></li>
                        </ul>
                    </div>
                </div>

                <!-- SHORT ACTIVITY 1.1: 1-MIN PADMASANA STILLNESS & QUICK INDRIYAM-MIND CHECK -->
                <div class="activity-card-large" id="activity-1-1" style="border-color:#8b5cf6;">
                    <div class="activity-header">
                        <div class="activity-title" style="color:#8b5cf6;">
                            <i data-lucide="brain"></i>
                            செயல்பாடு 1.1: 1-நிமிட பத்மாசன மௌனமும் இந்திரிய-மன விரைவுப் பரிசோதனையும்
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(59,130,246,0.15); color:#3b82f6;"><i data-lucide="clock"></i> 00:25 - 00:35 (10 நிமிடங்கள்)</span>
                            <span class="badge-pill" style="background:rgba(139,92,246,0.15); color:#8b5cf6;"><i data-lucide="zap"></i> இந்திரியம் vs மனம்</span>
                            <a href="#annexure-1" class="annex-ref-pill"><i data-lucide="paperclip" style="width:12px; height:12px;"></i> அச்சுப் பிரதி: அனுபந்தம் 1</a>
                        </div>
                    </div>

                    <p style="margin-bottom:10px;">
                        <strong>சுருக்கமான நேரடிச் செயல்முறை (10 நிமிடங்களில் முடிக்க):</strong>
                    </p>
                    <ul class="step-list">
                        <li data-step="1"><strong>விரைவு இந்திரியச் சோதனை (3 நிமி):</strong> பயிற்றுநர் முதல் வரிசையில் 5 பேரிடம் <em>“ஒரு மனிதன் கோயிலுக்குள் செல்கிறான்; முதலில் தன்னையே அறிகிறான்...”</em> என்ற ரகசிய வாக்கியத்தைக் காதில் ஓதச் சொல்லி (அல்லது கைதட்டல்/சந்தன நறுமண சோதனை நடத்தி), புலன்கள் எப்படிச் செயல்படுகின்றன என்பதைக் காட்டுவார்.</li>
                        <li data-step="2"><strong>1-நிமிட முழு அமைதி (2 நிமி):</strong> இப்போது அனைவரும் பத்மாசனம்/சுகாசனத்தில் அமர்ந்து கைகளைக் கூப்பி, கண்களை மூடி, <strong>அனைத்து 10 இந்திரியங்களையும் அசைவின்றி நிறுத்தி</strong> 60 நொடிகள் மௌனமாக இருக்க வேண்டும்.</li>
                        <li data-step="3"><strong>நேரடி விவாதம் (5 நிமி):</strong> <em>“உடலின் இந்திரியங்கள் அனைத்தும் நின்றுவிட்டன; ஆனால் உங்களுக்குள் கர்மா நடந்ததா?”</em> ➔ அனைவரும் <strong>“ஆம்! மனம் ஓடிக்கொண்டே இருந்தது!”</strong> என உணர்வார்கள்.</li>
                    </ul>

                    <!-- Interactive 1-Minute Meditation Timer Widget -->
                    <div class="meditation-timer-box">
                        <p style="font-size:0.95rem; font-weight:700; color:var(--text-muted);">🧘 1 நிமிட பத்மாசன மௌன தியான டைமர் (இந்திரியங்கள் நின்றாலும் மனம் ஓடுவதை அறியும் சோதனை)</p>
                        <div class="meditation-countdown" id="meditation-timer-display">01:00</div>
                        <div style="display:flex; justify-content:center; gap:10px;">
                            <button class="btn-timer btn-timer-primary" onclick="startMeditationTimer()" id="btn-med-timer">
                                <i data-lucide="play" style="width:14px; height:14px;"></i> 1 நிமிடம் தொடங்கு
                            </button>
                            <button class="btn-timer" onclick="resetMeditationTimer()">
                                <i data-lucide="rotate-ccw" style="width:14px; height:14px;"></i> மீட்டமை
                            </button>
                        </div>
                    </div>

                    <div class="debrief-box" style="border-color:#8b5cf6; background:rgba(139,92,246,0.08);">
                        <strong style="color:#8b5cf6;">🎯 அமர்வு 1.1 சாராம்சம்:</strong><br>
                        கண், காது, கை, கால் நின்றாலும் <strong>மனம் (Mind)</strong> எண்ணங்களை உருவாக்கிக்கொண்டே இருக்கிறது. எனவே <strong>கர்மா என்பது வெறும் புற உடல் உறுப்புகளின் இயக்கம் அல்ல; மனதின் எண்ணமும் சங்கல்பமுமே கர்மா!</strong>
                    </div>
                </div>

                <!-- SHORT ACTIVITY 1.2: 16-LINK RICE CHAIN & "ME ALONE IS NOT POSSIBLE" -->
                <div class="activity-card-large" id="activity-1-2" style="border-color:var(--saffron-primary);">
                    <div class="activity-header">
                        <div class="activity-title">
                            <i data-lucide="network" style="color:var(--saffron-primary);"></i>
                            செயல்பாடு 1.2: “நான் தனியாக முடியாது!” — ஒரு பிடி சோற்றின் 16 இணைப்புகள் &amp; சங்கிலி முறிவுப் பயிற்சி
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(59,130,246,0.15); color:#3b82f6;"><i data-lucide="clock"></i> 00:35 - 01:00 (25 நிமிடங்கள்)</span>
                            <span class="badge-pill" style="background:rgba(239,68,68,0.15); color:#ef4444;"><i data-lucide="unlink"></i> ‘நான் &amp; எனது’ பந்த ஆய்வு</span>
                            <a href="#annexure-2" class="annex-ref-pill"><i data-lucide="paperclip" style="width:12px; height:12px;"></i> அச்சுப் பிரதி: அனுபந்தம் 2</a>
                        </div>
                    </div>

                    <p style="margin-bottom:12px;">
                        <strong>சுருக்கமான செயல்பாட்டு முறை (25 நிமிடங்கள்):</strong>
                        பங்கேற்பாளர்களைக் குழுக்களாகப் பிரித்து, <strong>“தட்டில் உள்ள ஒரு பிடி சோறு நம்மை அடைய எத்தனை பேர்/சக்திகள் தேவை?”</strong> என்று 5 நிமிடத்தில் பட்டியலிடச் சொல்லவும். பின்னர் கீழே உள்ள 16 இணைப்புகளில் ஒன்றிரண்டைத் துண்டித்துச் சோதிக்கவும்:
                    </p>

                    <!-- Interactive Broken Link Simulator -->
                    <div class="interactive-widget">
                        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:12px;">
                            <h4 style="color:var(--saffron-primary); font-family:var(--font-heading);">
                                🌾 ஒரு பிடி சோற்றின் 16 கூட்டு ஆதரவுச் சங்கிலிகள் (கிளிக் செய்து சங்கிலியை உடைத்துப் பாருங்கள்)
                            </h4>
                            <button class="btn-timer" onclick="resetRiceChain()"><i data-lucide="refresh-cw"></i> அனைத்தையும் மீட்டமை</button>
                        </div>
                        <div class="rice-chain-grid" id="rice-chain-container">
                            <!-- Populated by JS -->
                        </div>
                        <div id="rice-chain-status" style="margin-top:14px; padding:12px; border-radius:var(--radius-sm); background:rgba(16,185,129,0.12); color:#10b981; font-weight:700; font-size:0.9rem;">
                            ✅ அனைத்து 16 சங்கிலிகளும் இணைந்து இயங்குகின்றன — ஒரு பிடி சோறு உங்கள் தட்டிற்கு வெற்றிகரமாக வந்து சேர்கிறது!
                        </div>
                    </div>

                    <div class="debrief-box">
                        <strong>🎯 கர்ம பந்த விடுதலை ஆய்வு (Me &amp; Mine Reality Check):</strong><br>
                        1. மண்புழு, மழை, உழவர், லாரி டிரைவர், உப்பு காய்ச்சுபவர்... இதில் <strong>ஒரு இணைப்பு முறிந்தாலும்</strong> நம் தட்டில் சோறு வராது! கோடீஸ்வரனாக இருந்தாலும் பணத்தைத் தின்ன முடியுமா?<br>
                        2. அப்படியிருக்க <em>“நான் உழைத்தேன், எனது பணம், எனது வெற்றி”</em> என்று <strong>‘நான்’ (Me) மற்றும் ‘எனது’ (Mine)</strong> என்று பிடித்துத் தொங்குவதே கர்ம பந்தம்!<br>
                        3. <strong>நடைமுறைப் பாடம்:</strong> கடமையை முழு அர்ப்பணிப்புடன் செய்யுங்கள்; ஆனால் <em>“நான் மட்டுமே செய்தேன்”</em> என்ற அகந்தையையும், <em>“எனக்குப் பலன் வேண்டும்”</em> என்ற எதிர்பார்ப்பையும் விட்டுவிடுங்கள்.
                    </div>
                </div>
            </section>

            <!-- ========================================================================= -->
            <!-- SESSION 2: 1 HOUR — SHAD KARMAS TALK & ACTIVITY                           -->
            <!-- ========================================================================= -->
            <section class="section-block" id="session-2">
                <div class="section-title-wrap">
                    <span class="section-badge"><i data-lucide="layers"></i> அமர்வு 2 • 1 மணி நேரம் • 01:00 - 02:00 (60 நிமிடங்கள்)</span>
                    <h2 class="section-heading">2. ஷட் கருமங்களின் விளக்கம் &amp; செயல்பாடு (Shad Karmas Talk &amp; Activity)</h2>
                    <p class="section-lead">
                        கர்மா &amp; கர்ம பந்தத்தை அறிந்தபின், சனாதன தர்மம் நமது அன்றாடச் செயல்களை <strong>6 துல்லிய வகைகளாக (ஷட் கருமங்கள்)</strong> எவ்வாறு பிரித்துக் கற்றுத் தருகிறது என்பதை 30 நிமிட உரையிலும், 30 நிமிடச் செயல்பாட்டிலும் ஆராய்வோம்.
                    </p>
                </div>

                <!-- 6 Karmas Detailed Cards Grid (30 Min Talk) -->
                <div class="card-grid-3">
                    <div class="base-card" style="border-top: 4px solid var(--karma-nitya);">
                        <span class="badge-pill" style="background:var(--karma-nitya-bg); color:var(--karma-nitya); margin-bottom:8px;">1. கட்டாயக் கடமை</span>
                        <h3 style="color:var(--karma-nitya); font-family:var(--font-heading); margin-bottom:6px;">நித்ய கர்மா (Nitya)</h3>
                        <p style="font-size:0.88rem; color:var(--text-muted); line-height:1.6;">
                            தினந்தோறும் தவறாமல் செய்ய வேண்டிய கடமைகள். செய்தால் தனிப் புண்ணியமில்லை; செய்யாவிட்டால் பிரத்யவாய தோஷம் (எ.கா: காலை விழிப்பு, உடல்தூய்மை, சூரிய நமஸ்காரம், சந்தியாவந்தனம், பஞ்ச யக்ஞம்).
                        </p>
                    </div>

                    <div class="base-card" style="border-top: 4px solid var(--karma-naimittika);">
                        <span class="badge-pill" style="background:var(--karma-naimittika-bg); color:var(--karma-naimittika); margin-bottom:8px;">2. கால நிகழ்வுக் கடமை</span>
                        <h3 style="color:var(--karma-naimittika); font-family:var(--font-heading); margin-bottom:6px;">நைமித்திக கர்மா (Naimittika)</h3>
                        <p style="font-size:0.88rem; color:var(--text-muted); line-height:1.6;">
                            குறிப்பிட்ட காலங்கள் அல்லது நிகழ்வுகளில் செய்ய வேண்டிய கடமைகள் (எ.கா: அமாவாசை பித்ரு தர்ப்பணம், திதி, தீபாவளி, பொங்கல், கிரகண ஸ்நானம், 16 ஷோடச சம்ஸ்காரங்கள்).
                        </p>
                    </div>

                    <div class="base-card" style="border-top: 4px solid var(--karma-kamya);">
                        <span class="badge-pill" style="background:var(--karma-kamya-bg); color:var(--karma-kamya); margin-bottom:8px;">3. ஆசை சார்ந்த செயல்</span>
                        <h3 style="color:var(--karma-kamya); font-family:var(--font-heading); margin-bottom:6px;">காம்ய கர்மா (Kamya)</h3>
                        <p style="font-size:0.88rem; color:var(--text-muted); line-height:1.6;">
                            சுய ஆசை அல்லது குறிப்பிட்ட பலனை எதிர்பார்த்துச் செய்யப்படும் விருப்பக் கர்மாக்கள் (எ.கா: பதவி உயர்வு யாகம், தேர்வில் வெற்றி பெற அர்ச்சனை, வீடு கட்ட நோன்பு). <em>இதுவே பந்தத்தை வளர்க்கும்!</em>
                        </p>
                    </div>

                    <div class="base-card" style="border-top: 4px solid var(--karma-nishkamya);">
                        <span class="badge-pill" style="background:var(--karma-nishkamya-bg); color:var(--karma-nishkamya); margin-bottom:8px;">4. தன்னலமற்ற தியாகம்</span>
                        <h3 style="color:var(--karma-nishkamya); font-family:var(--font-heading); margin-bottom:6px;">நிஷ்காம்ய கர்மா (Nishkamya)</h3>
                        <p style="font-size:0.88rem; color:var(--text-muted); line-height:1.6;">
                            எந்தவொரு சுய பலனையும் எதிர்பாராமல், லோக க்ஷேமத்திற்காகவும் ஈஸ்வர அர்ப்பணமாகவும் செய்யப்படும் தூய சேவை. கர்ம பந்தத்தை அறுத்துச் சித்த சுத்தி தரும் உன்னத வழி.
                        </p>
                    </div>

                    <div class="base-card" style="border-top: 4px solid var(--karma-prayaschitta);">
                        <span class="badge-pill" style="background:var(--karma-prayaschitta-bg); color:var(--karma-prayaschitta); margin-bottom:8px;">5. பரிகாரச் சுத்தி</span>
                        <h3 style="color:var(--karma-prayaschitta); font-family:var(--font-heading); margin-bottom:6px;">பிராயச்சித்த கர்மா (Prayaschitta)</h3>
                        <p style="font-size:0.88rem; color:var(--text-muted); line-height:1.6;">
                            தெரிந்தோ தெரியாமலோ செய்த தவறுகள் &amp; குற்றங்களுக்கு உளப்பூர்வமாக வருந்தி, மனச்சுத்தி பெறச் செய்யும் ஆக்கபூர்வ பரிகாரங்கள் (எ.கா: விரதம், தானம், மன்னிப்பு, மரம் நடுதல், குளம் வெட்டுதல்).
                        </p>
                    </div>

                    <div class="base-card" style="border-top: 4px solid var(--karma-nishiddha);">
                        <span class="badge-pill" style="background:var(--karma-nishiddha-bg); color:var(--karma-nishiddha); margin-bottom:8px;">6. விலக்கப்பட்ட தீமைகள்</span>
                        <h3 style="color:var(--karma-nishiddha); font-family:var(--font-heading); margin-bottom:6px;">நிஷித்த கர்மா (Nishiddha)</h3>
                        <p style="font-size:0.88rem; color:var(--text-muted); line-height:1.6;">
                            சாஸ்திரங்களாலும் தர்மத்தாலும் அறவே தடைசெய்யப்பட்ட கொடிய தீய செயல்கள் (எ.கா: பிறரை வதைத்தல், களவு, பொய் சாட்சி, லஞ்சம், துரோகம், வள்ளலாரின் மனுமுறை 44 பாவங்கள்).
                        </p>
                    </div>
                </div>

                <!-- ACTIVITY 2.1: 12 SCENARIO MATRIX -->
                <div class="activity-card-large" id="activity-2-1">
                    <div class="activity-header">
                        <div class="activity-title">
                            <i data-lucide="check-square" style="color:var(--saffron-primary);"></i>
                            செயல்பாடு 2.1: 12 வாழ்க்கைச் சூழல் கர்ம வகைப்பாட்டுப் போட்டி (20 நிமி) + 2.2 காம்ய ➔ நிஷ்காமிய மாற்றம் (10 நிமி)
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(59,130,246,0.15); color:#3b82f6;"><i data-lucide="clock"></i> 01:30 - 02:00 (30 நிமிடங்கள்)</span>
                            <a href="#annexure-3" class="annex-ref-pill"><i data-lucide="paperclip" style="width:12px; height:12px;"></i> அச்சுப் பிரதி: அனுபந்தம் 3</a>
                        </div>
                    </div>

                    <p style="margin-bottom:14px;">
                        <strong>பகுதி 1 (20 நிமி):</strong> கீழே உள்ள 12 நிஜ வாழ்க்கைச் சூழல்களைப் படித்து, அவை எந்தக் கர்மா வகையைச் சேர்ந்தவை எனத் தேர்வு செய்யுங்கள்:
                    </p>

                    <!-- Interactive Quiz Area -->
                    <div class="interactive-widget" id="karma-matrix-box">
                        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:16px;">
                            <span style="font-weight:800; color:var(--saffron-primary);">மதிப்பெண்: <span id="matrix-score">0</span> / 12 புள்ளிகள்</span>
                            <button class="btn-timer" onclick="resetKarmaMatrix()"><i data-lucide="rotate-ccw"></i> வினாடி வினா மீட்டமை</button>
                        </div>
                        <div id="karma-scenario-list" style="display:grid; grid-template-columns:repeat(2, 1fr); gap:14px;">
                            <!-- Populated by JS -->
                        </div>
                    </div>

                    <!-- Activity 2.2: Kamya to Nishkamya Reframing -->
                    <div class="debrief-box" style="border-color:var(--karma-nishkamya); background:rgba(139,92,246,0.08); margin-top:18px;">
                        <strong style="color:#8b5cf6;">🔄 செயல்பாடு 2.2 — காம்யத்திலிருந்து நிஷ்காமியத்திற்கு மாற்றும் பயிற்சி (10 நிமி):</strong><br>
                        ஒவ்வொரு குழுவும் ஒரு அன்றாடச் செயலை (<em>சமையல், அலுவலக வேலை, கல்வி, தொழில்</em>) எடுத்து, அதைப் பலன் எதிர்பார்க்கும் காம்ய நிலையிலிருந்து இறை அர்ப்பண நிஷ்காமியமாக எவ்வாறு மாற்றலாம் என்பதை 1 வரியில் கூறவும்:<br>
                        • <em>உதாரணம்:</em> “என் குடும்பத்திற்கு மட்டும் சுவையாகச் சமைக்கிறேன்” (காம்யம்) ➔ <strong>“அனைவர் பசியும் ஆற இறைப் பிரசாதமாகச் சமைத்து, ஒரு பிடி உயிரினங்களுக்கும் தருகிறேன்”</strong> (நிஷ்காமியம்)!
                    </div>
                </div>
            </section>

            <!-- ========================================================================= -->
            <!-- SESSION 3: 2 HOURS — PANCHA MAHA YAGNAM (UNCHANGED BRIEFING & ACTIVITIES) -->
            <!-- ========================================================================= -->
            <section class="section-block" id="session-3">
                <div class="section-title-wrap">
                    <span class="section-badge"><i data-lucide="flame"></i> அமர்வு 3 • 2 மணி நேரம் • 02:00 - 04:00 (120 நிமிடங்கள்)</span>
                    <h2 class="section-heading">3. பஞ்ச மகா யக்ஞம் வழி கர்ம யோகம் (Karma as Karma Yoga by Pancha Maha Yagnam)</h2>
                    <p class="section-lead">
                        செயல் எவ்வாறு யோகமாக மாறுகிறது? தான் மட்டுமே வாழ வேண்டும் என்ற சுயநலத்திலிருந்து விடுபட்டு, தன்னுடைய உடலையும் செல்வத்தையும் அறிவையும் 5 பெரும் பிரபஞ்சக் கடமைகளாக அர்ப்பணிப்பதே கர்ம யோகம்!
                        இதற்காக நமது ரிஷிகள் வகுத்துக் கொடுத்ததே <strong>பஞ்ச மகா யக்ஞங்கள்</strong>.
                    </p>
                </div>

                <!-- 10-Min Briefing Overview Card -->
                <div class="quote-callout" style="border-left-color:#3b82f6; background:rgba(59,130,246,0.08);">
                    <span class="time-pill-tag">அறிமுக உரை (Briefing) • 02:00 - 02:10 (10 நிமிடங்கள்)</span>
                    <h4 style="color:#3b82f6; font-size:1.12rem; margin-bottom:6px;">
                        🔥 ஏன் பஞ்ச மகா யக்ஞம்? (5 பிரபஞ்சக் கடன்கள்)
                    </h4>
                    <p style="font-size:0.94rem; line-height:1.7;">
                        மனிதன் பிறக்கும்போதே 5 பெருங்கடன்களோடு பிறக்கிறான்: <strong>(1) பித்ரு யக்ஞம்</strong> (பெற்றோர் &amp; முன்னோர் கடன்), <strong>(2) பூத யக்ஞம்</strong> (இயற்கை &amp; சக உயிரினக் கடன்), <strong>(3) நர / மனுஷ்ய யக்ஞம்</strong> (சமுதாய மனிதர்களின் கடன்), <strong>(4) ரிஷி யக்ஞம்</strong> (ஞானம் தந்த ரிஷிகளின் கடன்), <strong>(5) தெய்வ யக்ஞம்</strong> (பிரபஞ்சப் பரம்பொருள் கடன்). இனி இந்த 5 யக்ஞங்களையும் நேரடிச் செயல்பாடுகளோடு முழுமையாகப் பயிற்சி செய்வோம்!
                    </p>
                </div>

                <!-- ================= 3.1 PITRU YAGNAM (EXACT FROM SITE) ================= -->
                <div class="activity-card-large" style="border-color:#3b82f6;" id="activity-3-1">
                    <div class="activity-header">
                        <div class="activity-title" style="color:#3b82f6;">
                            <i data-lucide="users"></i>
                            3.1 பித்ரு யக்ஞம் &amp; நட்சத்திர நினைவுக் கட்ட செயல்முறை (Pitru Yagnam &amp; The 5-Stage Life Star Matrix)
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(59,130,246,0.15); color:#3b82f6;"><i data-lucide="clock"></i> 02:10 - 02:32 (22 நிமிடங்கள்)</span>
                            <a href="#annexure-4" class="annex-ref-pill"><i data-lucide="paperclip" style="width:12px; height:12px;"></i> அச்சுப் பிரதி: அனுபந்தம் 4</a>
                        </div>
                    </div>

                    <p style="margin-bottom:12px;">
                        <strong>செயல்முறை விளக்கம்:</strong> போர்டில் 5 வயதுப் பிரிவுகள் வரையப்பட்டுள்ளன (0-5 வயது | 5-10 வயது | 10-18 வயது | 18-60 வயது | 60 வயதுக்கு மேல்).
                        பயிற்சியில் உள்ள ஒவ்வொருவருக்கும் தலா 10 நட்சத்திரங்கள் (⭐) வழங்கப்படுகின்றன. உங்கள் வாழ்க்கையில் நடந்த நிகழ்வுகள் எந்த வயதில் உங்களுக்கு மிகவும் தெளிவாக நினைவிருக்கிறதோ அங்கு உங்கள் 10 நட்சத்திரங்களைப் பகிர்ந்து வைக்க வேண்டும்.
                    </p>

                    <!-- Interactive Star Board -->
                    <div class="star-board-wrap">
                        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
                            <h4 style="color:#3b82f6; font-family:var(--font-heading);">⭐ ஊடாடும் நட்சத்திர நினைவுக் கட்டப் பலகை</h4>
                            <span style="font-weight:700; font-size:0.85rem; color:var(--text-muted);">மீதமுள்ள நட்சத்திரங்கள்: <span id="stars-remaining" style="color:var(--saffron-primary); font-size:1.1rem; font-weight:800;">0</span></span>
                        </div>
                        <div class="star-columns-grid">
                            <div class="star-col">
                                <div class="star-col-title">0 - 5 வயது</div>
                                <div class="star-count-display" id="star-count-0">⭐ 0</div>
                                <div class="star-action-btns">
                                    <button class="btn-star-pm" onclick="changeStar(0, 1)">+</button>
                                    <button class="btn-star-pm" onclick="changeStar(0, -1)">-</button>
                                </div>
                                <small style="color:var(--text-dim); font-size:0.75rem;">குழந்தைப் பருவம்</small>
                            </div>
                            <div class="star-col">
                                <div class="star-col-title">5 - 10 வயது</div>
                                <div class="star-count-display" id="star-count-1">⭐ 1</div>
                                <div class="star-action-btns">
                                    <button class="btn-star-pm" onclick="changeStar(1, 1)">+</button>
                                    <button class="btn-star-pm" onclick="changeStar(1, -1)">-</button>
                                </div>
                                <small style="color:var(--text-dim); font-size:0.75rem;">பள்ளித் தொடக்கம்</small>
                            </div>
                            <div class="star-col">
                                <div class="star-col-title">10 - 18 வயது</div>
                                <div class="star-count-display" id="star-count-2">⭐ 3</div>
                                <div class="star-action-btns">
                                    <button class="btn-star-pm" onclick="changeStar(2, 1)">+</button>
                                    <button class="btn-star-pm" onclick="changeStar(2, -1)">-</button>
                                </div>
                                <small style="color:var(--text-dim); font-size:0.75rem;">இளமைப் பருவம்</small>
                            </div>
                            <div class="star-col">
                                <div class="star-col-title">18 - 60 வயது</div>
                                <div class="star-count-display" id="star-count-3">⭐ 6</div>
                                <div class="star-action-btns">
                                    <button class="btn-star-pm" onclick="changeStar(3, 1)">+</button>
                                    <button class="btn-star-pm" onclick="changeStar(3, -1)">-</button>
                                </div>
                                <small style="color:var(--text-dim); font-size:0.75rem;">செயல் வாழ்வு</small>
                            </div>
                            <div class="star-col">
                                <div class="star-col-title">&gt; 60 வயது</div>
                                <div class="star-count-display" id="star-count-4">⭐ 0</div>
                                <div class="star-action-btns">
                                    <button class="btn-star-pm" onclick="changeStar(4, 1)">+</button>
                                    <button class="btn-star-pm" onclick="changeStar(4, -1)">-</button>
                                </div>
                                <small style="color:var(--text-dim); font-size:0.75rem;">முதுமைப் பருவம்</small>
                            </div>
                        </div>
                    </div>

                    <div class="debrief-box" style="border-color:#3b82f6; background:rgba(59,130,246,0.08);">
                        <strong style="color:#3b82f6;">🎯 வியப்பூட்டும் முடிவு &amp; மனிதப் பிறவியின் உண்மை:</strong><br>
                        போர்டில் பார்த்தால் <strong>0-5 வயது மற்றும் &gt;60 வயது கட்டங்கள் முற்றிலும் காலியாக அல்லது மிகக் குறைந்த நட்சத்திரங்களோடு இருக்கும்!</strong><br><br>
                        • <strong>மனிதன் பிறக்கும் போது வெறும் வன்பொருள் மட்டுமே (Born as Hardware without Software):</strong><br>
                        மனிதக் குழந்தைக்குப் பிறக்கும்போது எச்சில் துப்பத் தெரியாது, மலம் கழிக்கத் தெரியாது, நடக்கவோ பேசவோ தெரியாது. பெற்றோர் இரவு பகல் பாராமல் தன் மடியில் சுமந்து, மலம் அள்ளி, உணவூட்டி மென்பொருளை (Software) ஏற்றுகிறார்கள்.<br><br>
                        • <strong>விலங்கு உலகத்தோடு ஒப்பிடுங்கள்:</strong><br>
                        - பூனை (Cat): 6 முதல் 8 வாரங்கள் மட்டுமே குட்டியைப் பராமரிக்கும்; பின் பிரிந்துவிடும்.<br>
                        - நாய் (Dog): 7 முதல் 8 வாரங்களில் குட்டியைத் தானாகத் திரிய விட்டுவிடும்.<br>
                        - கழுகு (Eagle): 10 முதல் 12 வாரங்களில் கூட்டிலிருந்து வெளியே தள்ளிவிடும்.<br>
                        - குதிரை (Horse): பிறந்த 1 முதல் 2 மணி நேரத்திலேயே எழுந்து ஓடத் தொடங்கும்!<br>
                        - யானை (Elephant): 3 முதல் 5 ஆண்டுகள் வரை மட்டுமே தாயுடன் இருக்கும்.<br>
                        <strong>ஆனால் மனிதன் மட்டுமே தன் குழந்தையை 25 ஆண்டுகள், ஏன் தன் வாழ்நாள் இறுதி வரை கண்ணின் இமைபோல் காக்கிறான்!</strong><br><br>
                        • <strong>இரண்டாம் குழந்தைப் பருவம் (&gt;60 வயது):</strong><br>
                        60-70 வயதுக்கு மேல் பெற்றோரின் உடலும் மனமும் மீண்டும் 0-5 வயதுக் குழந்தையாகவே மாறி நினைவுகள் மங்கிச் சுருங்கி விடுகின்றன.
                        குழந்தையாய் இருந்த நம்மைப் பெற்றோர்கள் காப்பாற்றியது போல, முதுமையில் குழந்தையாக மாறும் பெற்றோரைப் பாதுகாப்பதே நமது முதன்மையான <strong>பித்ரு யக்ஞமாகும் (Pitru Yagnam)</strong>!
                    </div>
                </div>

                <!-- ================= 3.2 BHUTA YAGNAM (EXACT FROM SITE) ================= -->
                <div class="activity-card-large" style="border-color:#10b981;" id="activity-3-2">
                    <div class="activity-header">
                        <div class="activity-title" style="color:#10b981;">
                            <i data-lucide="trees"></i>
                            3.2 பூத யக்ஞம் &amp; இயற்கையின் 10 கண்ணுக்குத் தெரியாத கொடைகள் (Bhuta Yagnam &amp; The 10 Ecological Debts)
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(59,130,246,0.15); color:#3b82f6;"><i data-lucide="clock"></i> 02:32 - 02:54 (22 நிமிடங்கள்)</span>
                            <span class="badge-pill" style="background:rgba(16,185,129,0.15); color:#10b981;"><i data-lucide="globe"></i> 10 மில்லியன் உயிரினங்கள்</span>
                        </div>
                    </div>

                    <p style="margin-bottom:12px;">
                        நாம் சுவாசிக்கும் ஒவ்வொரு மூச்சிலும் பருகும் ஒவ்வொரு சொட்டு நீரிலும் இயற்கையின் பல்லாயிரம் உயிரினங்கள் நமக்கு ஓயாது சேவை செய்கின்றன. நாம் அவற்றைத் துன்புறுத்தினாலும் அவை நமக்கு நன்மையே செய்கின்றன:
                    </p>

                    <!-- 10 Invisible Gifts Grid -->
                    <div class="card-grid-2">
                        <div class="base-card">
                            <h4 style="color:#10b981; margin-bottom:8px;">1. மரங்கள் (Trees): CO2 உட்கொண்டு O2 தருதல்</h4>
                            <p style="font-size:0.86rem; color:var(--text-muted);">மனிதன் வெளியேற்றும் நச்சு கரியமில வாயுவை உறிஞ்சி, மனித குலம் வாழ பிராண வாயுவை (Oxygen) இலவசமாகத் தருகின்றன.</p>
                        </div>
                        <div class="base-card">
                            <h4 style="color:#10b981; margin-bottom:8px;">2. தேனீக்கள் (Bees): அயல் மகரந்தச் சேர்க்கை</h4>
                            <p style="font-size:0.86rem; color:var(--text-muted);">பூக்களிடையே மகரந்தத்தைச் சுமந்து பயிர்களைப் பெருக்குகின்றன. தேனீக்கள் அழிந்தால் மனித குலம் 4 ஆண்டுகளில் பட்டினியால் அழியும்!</p>
                        </div>
                        <div class="base-card">
                            <h4 style="color:#10b981; margin-bottom:8px;">3. பறவைகள் (Birds): விதைகளைப் பரப்புதல்</h4>
                            <p style="font-size:0.86rem; color:var(--text-muted);">காட்டுப் பழங்களைத் தின்று மலைகளிலும் காடுகளிலும் எச்சமிட்டு அடர்ந்த காடுகளை உருவாக்குகின்றன.</p>
                        </div>
                        <div class="base-card">
                            <h4 style="color:#10b981; margin-bottom:8px;">4. சூரியன் &amp; பெருங்கடல் (Sun &amp; Sea): மழைச் சுழற்சி</h4>
                            <p style="font-size:0.86rem; color:var(--text-muted);">குடிக்க முடியாத உப்புநீரை ஆவியாக்கி, மேகங்களாக்கி, தித்திக்கும் நன்னீராக மழையாகப் பொழிகின்றன.</p>
                        </div>
                        <div class="base-card">
                            <h4 style="color:#10b981; margin-bottom:8px;">5. மண்புழுக்கள் (Earthworms): நிலத்தின் உழவர்கள்</h4>
                            <p style="font-size:0.86rem; color:var(--text-muted);">மண்ணைத் தின்று செரித்து, பூமிக்குள் துளையிட்டு காற்றோட்டம் தந்து, உலகிலேயே சிறந்த இயற்கை உரத்தை உருவாக்குகின்றன.</p>
                        </div>
                        <div class="base-card">
                            <h4 style="color:#10b981; margin-bottom:8px;">6. அலையாத்திக் காடுகள் (Mangroves): சுனாமி அரண்</h4>
                            <p style="font-size:0.86rem; color:var(--text-muted);">ஆழ்கடலின் ராட்சத அலைகளையும் சுனாமியையும் தடுத்து கடற்கரை ஊர்களைக் காக்கும் இயற்கை மதில்சுவர்.</p>
                        </div>
                        <div class="base-card">
                            <h4 style="color:#10b981; margin-bottom:8px;">7. பசு &amp; காளை (Cow &amp; Bullock): அமுதப் பால் &amp; உரம்</h4>
                            <p style="font-size:0.86rem; color:var(--text-muted);">புல்லைத் தின்று மனிதனுக்கு அமிர்தமாகப் பால் தருகிறது; சாணமும் கோமியமும் பூமியை மலடாக்காமல் காக்கும் பஞ்சகவ்யம்.</p>
                        </div>
                        <div class="base-card">
                            <h4 style="color:#10b981; margin-bottom:8px;">8. ஆறுகள் (Rivers): வண்டல் மண் &amp; நாகரிகம்</h4>
                            <p style="font-size:0.86rem; color:var(--text-muted);">இமயத்திலும் மேற்குத் தொடர்ச்சி மலையிலும் தோன்றி தாதுக்கள் நிறைந்த வண்டல் மண்ணைச் சுமந்து வந்து சோறூட்டுகின்றன.</p>
                        </div>
                        <div class="base-card">
                            <h4 style="color:#10b981; margin-bottom:8px;">9. நுண்ணுயிரிகள் (Microbes &amp; Fungi): கழிவுச் சிதைவு</h4>
                            <p style="font-size:0.86rem; color:var(--text-muted);">இறந்த இலைகள், குப்பைகளை மக்கச்செய்து மீண்டும் உரமாக மாற்றி பூமியை நாற்றமெடுக்காமல் தூய்மைப்படுத்துகின்றன.</p>
                        </div>
                        <div class="base-card">
                            <h4 style="color:#10b981; margin-bottom:8px;">10. ஓசோன் படலம் (Ozone Layer): கதிர்வீச்சுப் பாதுகாப்பு</h4>
                            <p style="font-size:0.86rem; color:var(--text-muted);">விண்ணிலிருந்து வரும் கொடிய புற ஊதாக் கதிர்களிடமிருந்து (UV rays) பூமியில் உள்ள அனைத்து ஜீவராசிகளையும் காக்கும் குடை.</p>
                        </div>
                    </div>

                    <!-- Ancient Reverence vs Modern Exploitation -->
                    <div class="quote-callout" style="border-left-color:#10b981; background:rgba(16,185,129,0.08); margin-top:20px;">
                        <h4 style="color:#10b981; font-size:1.1rem; margin-bottom:8px;">
                            🏛️ பண்டைய பாரதத்தின் பூத மரியாதை vs நவீனச் சுரண்டல்:
                        </h4>
                        <p style="font-size:0.95rem; line-height:1.7;">
                            • <strong>மரம் வெட்டும் சடங்கு:</strong> முற்காலத்தில் கோயில் அல்லது வாழ்வாதாரத்திற்கு ஒரு மரத்தை வெட்ட வேண்டியிருந்தால் கூட, முதலில் அந்த மரத்திடம் மன்னிப்பு வேண்டிப் பிரார்த்தித்து, 5 முதல் 10 மரக்கன்றுகளை நட்டு, அவை ஒரு மனித உயரம் வளரும் வரை காத்திருந்து பின்னரே அந்த ஒரு மரத்தை வெட்டுவார்கள்!<br>
                            • <strong>ஆவுரஞ்சிக் கல் (Cow Rubbing Stone):</strong> மாடுகள் தனது கழுத்திலும் முதுகிலும் ஏற்படும் அரிப்பைப் போக்கிக் கொள்ள வழியெங்கும் <em>'ப' வடிவக் கற்களை</em> நட்டு வைத்த தமிழர்களின் கருணையை எண்ணிப் பாருங்கள்!<br>
                            • <strong>திருக்கோயில் குளங்கள்:</strong> ஊரெங்கும் நிலத்தடி நீரைச் சேமித்து சகல உயிர்களுக்கும் தாகம் தீர்த்தன.<br>
                            👉 <strong>பூத யக்ஞ உறுதிமொழி:</strong> பூமி மனிதனுக்கு மட்டுமே சொந்தமானது அல்ல; 10 மில்லியன் வகை உயிரினங்களுக்கும் (84 லட்சம் ஜீவராசிகள்) சொந்தமானது. நீரை வீணாக்க மாட்டோம், பிளாஸ்டிக் எறிய மாட்டோம், பறவைகளுக்கும் எறும்புகளுக்கும் உணவிடுவோம், மரங்களை நடுவோம்!
                        </p>
                    </div>
                </div>

                <!-- ================= 3.3 NARA / MANUSHYA YAGNAM (EXACT FROM SITE) ================= -->
                <div class="activity-card-large" style="border-color:#f59e0b;" id="activity-3-3">
                    <div class="activity-header">
                        <div class="activity-title" style="color:var(--saffron-primary);">
                            <i data-lucide="handshake"></i>
                            3.3 நர / மனுஷ்ய யக்ஞம்: மனித ஆதரவுச் சங்கிலி விவாதம் (Human Support Chain Challenge)
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(59,130,246,0.15); color:#3b82f6;"><i data-lucide="clock"></i> 02:54 - 03:16 (22 நிமிடங்கள்)</span>
                            <span class="badge-pill" style="background:rgba(59,130,246,0.15); color:#3b82f6;"><i data-lucide="users"></i> இரு அணிகள் போட்டி</span>
                            <a href="#annexure-5" class="annex-ref-pill"><i data-lucide="paperclip" style="width:12px; height:12px;"></i> அச்சுப் பிரதி: அனுபந்தம் 5</a>
                        </div>
                    </div>

                    <p style="margin-bottom:12px;">
                        <strong>விளையாட்டு முறை:</strong> அரங்கம் இரண்டு அணிகளாகப் பிரிக்கப்படுகிறது (அணி 'அ' &amp; அணி 'ஆ').
                        அணி 'அ' சமுதாயத்தில் உள்ள ஒரு தொழிலாளி/மனிதரின் பெயரைக் கூற வேண்டும் (எ.கா: <em>ஆசிரியர்</em>).
                        அணி 'ஆ' அவர் மனித குலத்திற்குச் செய்யும் நன்மையை உடனே கூற வேண்டும் (எ.கா: <em>அறிவையும் ஒழுக்கத்தையும் புகட்டுகிறார்</em>).
                        பின் அணி 'ஆ' அடுத்த மனிதரைக் கூறும் (எ.கா: <em>துப்புரவுப் பணியாளர்</em>); அணி 'அ' அதற்கான நன்மையைச் சொல்லும் (எ.கா: <em>குப்பைகளை அகற்றி தொற்றுநோய் வராமல் நம்மைக் காப்பவர்</em>).
                        ஒரு அணி விடையளிக்கத் திணறும் வரை சங்கிலி தொடரும்!
                    </p>

                    <!-- Interactive Score Keeper -->
                    <div class="interactive-widget">
                        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:12px;">
                            <h4 style="color:var(--saffron-primary); font-family:var(--font-heading);">
                                📋 நர யக்ஞ நேரடி விவாதப் பலகை (Live Match Logger)
                            </h4>
                            <div style="display:flex; gap:10px;">
                                <button class="btn-timer" onclick="addNaraChainItem()"><i data-lucide="plus"></i> புதிய தொழில் சேர்</button>
                                <button class="btn-timer" onclick="resetNaraChain()"><i data-lucide="rotate-ccw"></i> மீட்டமை</button>
                            </div>
                        </div>
                        <div id="nara-chain-list" style="display:grid; grid-template-columns:repeat(2, 1fr); gap:10px;">
                            <!-- Populated by JS -->
                        </div>
                    </div>

                    <div class="debrief-box">
                        <strong>🎯 தத்துவ முடிவு:</strong><br>
                        போர்டில் நூற்றுக்கணக்கான மனிதர்களின் பெயர்கள் நிறையும் போது நாம் உணர்வது: <strong>நாம் யாருமே தற்சார்பு கொண்ட தனித்தீவுகள் அல்ல!</strong>
                        விவசாயி, டிரைவர், தையல்காரர், மருத்துவர், ராணுவ வீரர், எலக்ட்ரீசியன் என சமுதாயமே நம்மைத் தாங்குகிறது.
                        எனவே சக மனிதர்களிடம் கடுகடுப்பின்றி <strong>கருணை (Karunai)</strong>, புன்னகை, இன்சொல், நியாயமான ஊதியம், அதிதி உபசரிப்பு செய்வதே மனுஷ்ய யக்ஞம்!
                    </div>
                </div>

                <!-- ================= 3.4 RISHI YAGNAM (EXACT FROM SITE) ================= -->
                <div class="activity-card-large" style="border-color:#8b5cf6;" id="activity-3-4">
                    <div class="activity-header">
                        <div class="activity-title" style="color:#8b5cf6;">
                            <i data-lucide="scroll"></i>
                            3.4 ரிஷி யக்ஞம்: பாரதத்தின் 50 முக்கிய ரிஷிகள் &amp; நைமிசாரண்ய மகா சபை (Rishi Yagnam &amp; Top 50 Rishis)
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(59,130,246,0.15); color:#3b82f6;"><i data-lucide="clock"></i> 03:16 - 03:38 (22 நிமிடங்கள்)</span>
                            <span class="badge-pill" style="background:rgba(16,185,129,0.15); color:#10b981;"><i data-lucide="book-open"></i> 50 முக்கிய ரிஷிகள் களஞ்சியம்</span>
                            <a href="#annexure-6" class="annex-ref-pill"><i data-lucide="paperclip" style="width:12px; height:12px;"></i> அச்சுப் பிரதி: அனுபந்தம் 6</a>
                        </div>
                    </div>

                    <!-- Naimisharanya Teaching -->
                    <div class="quote-callout" style="border-left-color:#8b5cf6; background:rgba(139,92,246,0.08);">
                        <h4 style="color:#8b5cf6; font-size:1.15rem; margin-bottom:8px;">
                            🌲 நைமிசாரண்யத்தில் 100 ஆண்டுகளுக்கு ஒருமுறை கூடிய முனிவர்கள் மாநாடு:
                        </h4>
                        <p style="font-size:0.95rem; line-height:1.7;">
                            பண்டைய பாரதத்தில் ஒவ்வொரு 100 ஆண்டுகளுக்கும் ஒருமுறை பாரதத்தின் நான்கு மூலைகளிலிருந்தும் பல்லாயிரக்கணக்கான ரிஷிகள் <strong>நைமிசாரண்யம்</strong> (Naimisharanya) புனிதக் காட்டில் ஒன்று கூடுவார்கள்.
                            சௌனக மகரிஷி, சூத பௌராணிகர், வியாசர் தலைமையில் கூடி கால மாற்றங்களை விவாதித்து சமுதாய ஒழுங்கை வகுப்பார்கள்.<br>
                            நாம் கொண்டாடும் <strong>தீபாவளி, பொங்கல், சிவராத்திரி, நவராத்திரி, திருக்கோயில் திருவிழாக்கள்</strong>, இல்லற தர்மம் மற்றும் மனிதனின் பிறப்பு முதல் இறப்பு வரையிலான <strong>16 சம்ஸ்காரங்கள் (16 Rites of Passage)</strong> அனைத்தும் அந்த ரிஷிகள் கூடித் திட்டமிட்டுக் கொடுத்த கொடையே ஆகும்!<br>
                            இன்று நாம் அமைதியாகக் கூடி தர்மத்தைப் பேசுகிறோம் என்றால் அது அவர்கள் செய்த கடும் தவத்தின் பலனே.
                            <strong>ரிஷி யக்ஞம் என்பது:</strong> ஏதேனும் 1 அல்லது 2 ரிஷிகளின் போதனைகளைத் தேர்ந்தெடுத்து, படித்து, நம் வாழ்க்கையில் நடைமுறைப்படுத்துவதே ஆகும்!
                        </p>
                    </div>

                    <!-- Top 50 Rishis Interactive Database -->
                    <div class="interactive-widget" style="margin-top:20px;">
                        <div class="rishi-toolbar">
                            <div class="search-input-box">
                                <i data-lucide="search"></i>
                                <input type="text" id="rishi-search-box" placeholder="ரிஷியின் பெயர் அல்லது பங்களிப்பைத் தேடுக (Search by Name or Wisdom)..." oninput="filterRishis()">
                            </div>
                            <span style="font-size:0.85rem; font-weight:700; color:var(--saffron-primary);" id="rishi-counter-text">
                                காண்கிறது: 50 / 50 ரிஷிகள்
                            </span>
                        </div>

                        <!-- Category Filter Pills -->
                        <div class="category-pill-group" id="rishi-cat-pills">
                            <button class="btn-cat-pill active" onclick="setRishiCategory('all', this)">அனைத்தும் (Top 50)</button>
                            <button class="btn-cat-pill" onclick="setRishiCategory('saptarishi', this)">சப்தரிஷிகள் &amp; பிரஜாபதிகள்</button>
                            <button class="btn-cat-pill" onclick="setRishiCategory('vedic', this)">வேத ரிஷிகள்</button>
                            <button class="btn-cat-pill" onclick="setRishiCategory('rishika', this)">வேத ரிஷிகைகள் (பெண் ஞானிகள்)</button>
                            <button class="btn-cat-pill" onclick="setRishiCategory('upanishad', this)">உபநிடத ரிஷிகள்</button>
                            <button class="btn-cat-pill" onclick="setRishiCategory('siddha', this)">18 தமிழ் சித்தர்கள் &amp; அருளாளர்கள்</button>
                            <button class="btn-cat-pill" onclick="setRishiCategory('shastra', this)">சாஸ்திர &amp; விஞ்ஞானிகள்</button>
                        </div>

                        <!-- Rishi Scroll Cards Container -->
                        <div class="rishi-list-scroll" id="rishi-list-container">
                            <!-- Populated by JS -->
                        </div>

                        <!-- Pick 2 Rishis Generator Tool -->
                        <div style="background:var(--bg-card); border:1px solid var(--border-color); border-radius:var(--radius-sm); padding:16px; margin-top:16px; display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:12px;">
                            <div>
                                <h4 style="color:var(--saffron-primary); font-size:1rem; margin-bottom:4px;">🌟 என் வாழ்விற்கான 2 வழிகாட்டி ரிஷிகள் (My 2 Guiding Rishis)</h4>
                                <p style="font-size:0.82rem; color:var(--text-muted);">ஏதேனும் இரண்டு ரிஷிகளைத் தேர்ந்தெடுத்து வாழ்க்கையில் அவர்கள் கொள்கையைக் கடைப்பிடிக்க உறுதி எடுங்கள்.</p>
                            </div>
                            <button class="btn-timer btn-timer-primary" onclick="randomPickTwoRishis()">
                                <i data-lucide="sparkles"></i> எனக்குரிய 2 ரிஷிகளைப் பரிந்துரை செய்
                            </button>
                        </div>
                        <div id="picked-rishis-display" style="display:none; margin-top:12px; padding:14px; border-radius:var(--radius-sm); background:rgba(139,92,246,0.12); border:1px solid #8b5cf6;">
                            <!-- Populated when clicked -->
                        </div>
                    </div>
                </div>

                <!-- ================= 3.5 DEIVA YAGNAM (EXACT FROM SITE) ================= -->
                <div class="activity-card-large" style="border-color:#06b6d4;" id="activity-3-5">
                    <div class="activity-header">
                        <div class="activity-title" style="color:#06b6d4;">
                            <i data-lucide="sun-medium"></i>
                            3.5 தெய்வ யக்ஞம்: சிவபுராண பாராயணம், உடலின் அற்புதம் &amp; பிரபஞ்ச ஜூம் (Deiva Yagnam &amp; The Cosmic Wonder)
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(59,130,246,0.15); color:#3b82f6;"><i data-lucide="clock"></i> 03:38 - 04:00 (22 நிமிடங்கள்)</span>
                            <span class="badge-pill" style="background:rgba(245,158,11,0.15); color:var(--saffron-primary);"><i data-lucide="star"></i> தத்துவமசி</span>
                            <a href="#annexure-7" class="annex-ref-pill"><i data-lucide="paperclip" style="width:12px; height:12px;"></i> அச்சுப் பிரதி: அனுபந்தம் 7</a>
                        </div>
                    </div>

                    <!-- Shiva Puranam Group Chanting -->
                    <div class="quote-callout" style="border-left-color:#06b6d4; background:rgba(6,182,212,0.08);">
                        <h4 style="color:#06b6d4; font-size:1.15rem; margin-bottom:8px;">
                            🕉️ மாணிக்கவாசகரின் சிவபுராண கூட்டுப் பாராயணம் (அனைவரும் இணைந்து ஓதுதல்):
                        </h4>
                        <p style="font-size:1.05rem; line-height:1.9; font-family:var(--font-heading); color:var(--text-main);">
                            “புல்லாகிப் பூடாய்ப் புழுவாய் மரமாகிப்<br>
                            பல்விருக மாகிப் பறவையாய்ப் பாம்பாகிக்<br>
                            கல்லாய் மனிதராய்ப் பேயாய்க் கணங்களாய்<br>
                            வல்லசுர ராகி முனிவராய்த் தேவராய்ச்<br>
                            செல்லாஅ நின்றஇத் தாவர சங்கமத்துள்<br>
                            எல்லாப் பிறப்பும் பிறந்திளைத்தேன் எம்பெருமான்<br>
                            மெய்யேஉன் பொன்னடிகள் கண்டின்று வீடுற்றேன்!”
                        </p>
                        <p style="font-size:0.88rem; color:var(--text-dim); margin-top:8px;">
                            <em>விளக்கம்:</em> புல், செடி, புழு, மரம், பல்வேறு விலங்குகள், பறவை, பாம்பு, கல், மனிதர் என 84 லட்சம் யோனிப் பிறவிகளிலும் பிறந்து இளைத்த எனக்கு, மெய்யான மனிதப் பிறவியையும் நற்புத்தியையும் தந்த இறைவா, உன் பொன்னடிகளைச் சரணடைந்து முக்தி அடைகிறேன்!
                        </p>
                    </div>

                    <!-- Complex Human Body Miracle -->
                    <div class="interactive-widget">
                        <h4 style="color:var(--saffron-primary); font-family:var(--font-heading); margin-bottom:8px;">
                            🫀 உடலின் உள்ளே நடக்கும் தானியங்கி அற்புதங்கள் (The Involuntary Miracle Engine)
                        </h4>
                        <p style="font-size:0.9rem; color:var(--text-muted); margin-bottom:14px;">
                            நம் உடலில் நடக்கும் கணக்கற்ற இயக்கங்களில் ஏதேனும் ஒன்றை 'நான்' செய்கிறேனா?
                        </p>
                        <div class="card-grid-4">
                            <div class="base-card">
                                <h5 style="color:#ef4444;"><i data-lucide="heart"></i> இரத்த ஓட்ட மண்டலம்</h5>
                                <p style="font-size:0.8rem; color:var(--text-muted); margin-top:4px;">இதயம் தினமும் 1,00,000 முறை தானாகவே துடிக்கிறது. நாம் தூங்கினாலும் ஒரு நொடி நிற்காது.</p>
                            </div>
                            <div class="base-card">
                                <h5 style="color:#f59e0b;"><i data-lucide="utensils"></i> செரிமான மண்டலம்</h5>
                                <p style="font-size:0.8rem; color:var(--text-muted); margin-top:4px;">நாம் விழுங்கும் சோற்றை இரத்தமாகவும் சதையாகவும் எலும்பாகவும் மாற்றும் அமில ரசவாதம் தானாக நடக்கிறது.</p>
                            </div>
                            <div class="base-card">
                                <h5 style="color:#8b5cf6;"><i data-lucide="activity"></i> நரம்பு மண்டலம்</h5>
                                <p style="font-size:0.8rem; color:var(--text-muted); margin-top:4px;">வினாடிக்கு கோடிக்கணக்கான மின் சமிக்ஞைகளை மூளை அனுப்பி உடலை இயக்குகிறது.</p>
                            </div>
                            <div class="base-card">
                                <h5 style="color:#06b6d4;"><i data-lucide="droplet"></i> கழிவுநீக்க மண்டலம்</h5>
                                <p style="font-size:0.8rem; color:var(--text-muted); margin-top:4px;">சிறுநீரகங்கள் தினமும் 180 லிட்டர் இரத்தத்தைச் சுத்திகரித்து நச்சை வெளியேற்றுகின்றன.</p>
                            </div>
                        </div>
                        <p style="font-size:0.92rem; color:var(--text-main); font-weight:700; margin-top:14px; text-align:center;">
                            👉 இதில் எதையாவது 'நான்' இயக்குகிறேனா? இல்லை! அனைத்தும் பிரபஞ்ச சக்தியின் இயக்கம். பிறகு எதற்கு இந்த வீண் கர்வம்?
                        </p>
                    </div>

                    <!-- Cosmic Zoom Out Explorer -->
                    <div class="interactive-widget" style="margin-top:20px;">
                        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:12px;">
                            <h4 style="color:#06b6d4; font-family:var(--font-heading);">
                                🌌 பிரபஞ்ச அளவுகோல் ஜூம்: "நாம் தூசு கூட அல்ல!" (Cosmic Scale Explorer)
                            </h4>
                            <span style="font-size:0.85rem; color:var(--text-dim);">நிலையை நகர்த்தி பிரபஞ்சப் பிரம்மாண்டத்தைக் காண்க</span>
                        </div>
                        <input type="range" min="1" max="8" value="1" id="cosmic-slider" oninput="updateCosmicScale(this.value)" style="width:100%; accent-color:#06b6d4; margin-bottom:14px;">

                        <div id="cosmic-display-card" class="base-card" style="text-align:center; padding:24px; border:2px solid #06b6d4; background:rgba(6,182,212,0.06);">
                            <div style="font-size:2.4rem; margin-bottom:8px;" id="cosmic-icon">🏛️</div>
                            <h3 style="font-family:var(--font-heading); color:#06b6d4; margin-bottom:6px;" id="cosmic-title">நிலை 1: இந்தப் பயிற்சி அரங்கம் (This Workshop Hall)</h3>
                            <p style="font-size:0.95rem; color:var(--text-muted); max-width:700px; margin:0 auto;" id="cosmic-desc">
                                நாம் தற்போது அமர்ந்திருக்கும் சில நூறு சதுர அடி அறை. இங்கு அமர்ந்து கொண்டு நாம் நம்மைப் பேரறிவாளியாக நினைக்கிறோம்.
                            </p>
                        </div>
                    </div>

                    <div class="debrief-box" style="border-color:#06b6d4; background:rgba(6,182,212,0.08); margin-top:20px;">
                        <strong style="color:#06b6d4;">🎯 தெய்வ யக்ஞம் &amp; தத்துவமசி (Tat Tvam Asi):</strong><br>
                        1. தினமும் 1 நிமிடம் அமைதியாக அமர்ந்து இந்த பிரபஞ்ச சக்தியை மனதார நன்றியோடு நினையுங்கள்.<br>
                        2. <strong>“தத்துவமசி”</strong> — இந்த அண்டத்தில் பரவியுள்ள அதே பரம்பொருளின் ஒரு நுண்ணிய ஒளிக் கீற்றே எனக்குள்ளும் ஆத்மாவாக ஒளிர்கிறது என்பதை உணர்வதே மெய்ஞானம்!
                    </div>
                </div>
            </section>

            <!-- ========================================================================= -->
            <!-- SESSION 4: 30 MINS — NISHKAMYA KARMA TALK & BRIEF ACTIVITY                -->
            <!-- ========================================================================= -->
            <section class="section-block" id="session-4">
                <div class="section-title-wrap">
                    <span class="section-badge"><i data-lucide="feather"></i> அமர்வு 4 • அரை மணி நேரம் • 04:00 - 04:30 (30 நிமிடங்கள்)</span>
                    <h2 class="section-heading">4. நிஷ்காம்ய கர்மா விளக்கம் &amp; சுருக்கமான செயல்பாடு (Nishkamya &amp; Brief Activity)</h2>
                    <p class="section-lead">
                        பஞ்ச மகா யக்ஞங்களால் பண்பட்ட மனம் எவ்வாறு மெல்ல மெல்லப் பலன் எதிர்பாராத <strong>நிஷ்காம்ய கர்மாவிற்கு (Nishkamya)</strong> உயர்கிறது? 15 நிமிட விளக்கவுரையும் 15 நிமிட நேரடிச் செயல்பாடும்.
                    </p>
                </div>

                <!-- 4 Ashrama Stages Cards (15 Min Talk) -->
                <div class="card-grid-4">
                    <div class="base-card" style="border-top:4px solid #10b981;">
                        <span class="badge-pill" style="background:var(--karma-nitya-bg); color:#10b981; margin-bottom:6px;">படி 1</span>
                        <h4 style="color:#10b981; font-family:var(--font-heading);">பிரம்மச்சர்யம் (Brahmacharya)</h4>
                        <p style="font-size:0.84rem; color:var(--text-muted); margin-top:6px;">
                            கல்வி, ஒழுக்கம், புலனடக்கம் மற்றும் குருபக்தி வளர்க்கும் இளமைப் பருவம்.
                        </p>
                    </div>

                    <div class="base-card" style="border-top:4px solid var(--saffron-primary);">
                        <span class="badge-pill" style="background:var(--karma-kamya-bg); color:var(--saffron-primary); margin-bottom:6px;">படி 2</span>
                        <h4 style="color:var(--saffron-primary); font-family:var(--font-heading);">கிரஹஸ்தம் (Grihastha)</h4>
                        <p style="font-size:0.84rem; color:var(--text-muted); margin-top:6px;">
                            இல்லறம் — சுயநலத்தை உருக்கும் உலைக்களம்! குடும்பத்திற்காகத் தியாகம் செய்து ‘நான்’ என்பதை விரிக்கும் களம்.
                        </p>
                    </div>

                    <div class="base-card" style="border-top:4px solid #3b82f6;">
                        <span class="badge-pill" style="background:var(--karma-naimittika-bg); color:#3b82f6; margin-bottom:6px;">படி 3</span>
                        <h4 style="color:#3b82f6; font-family:var(--font-heading);">வானபிரஸ்தம் (Vanaprastha)</h4>
                        <p style="font-size:0.84rem; color:var(--text-muted); margin-top:6px;">
                            பற்றுகளைத் தளர்த்தி, இளையோர்க்கு வழிகாட்டி, தியானத்திலும் சமுதாயப் பொதுப்பணியிலும் ஈடுபடுதல்.
                        </p>
                    </div>

                    <div class="base-card" style="border-top:4px solid #8b5cf6;">
                        <span class="badge-pill" style="background:var(--karma-nishkamya-bg); color:#8b5cf6; margin-bottom:6px;">படி 4</span>
                        <h4 style="color:#8b5cf6; font-family:var(--font-heading);">சன்யாசம் (Sannyasa)</h4>
                        <p style="font-size:0.84rem; color:var(--text-muted); margin-top:6px;">
                            அகில உலக அன்பு; சர்வ ஜீவ தயவு; அனைத்தும் இறைவடிவம் என உணரும் பற்றற்ற முக்தி நிலை.
                        </p>
                    </div>
                </div>

                <div class="quote-callout" style="border-left-color:var(--saffron-primary); background:rgba(245,158,11,0.08); margin:20px 0;">
                    <h4 style="color:var(--saffron-primary); font-size:1.1rem; margin-bottom:6px;">
                        🏡 இல்லறத்திலிருந்து பிரபஞ்சம் வரை (Expanding Love Without Expectation):
                    </h4>
                    <p style="font-size:0.94rem; line-height:1.7;">
                        <strong>நான் ➔ குடும்பம் ➔ சமுதாயம் ➔ தேசம் ➔ அகில பிரபஞ்சம்</strong> என அன்பின் எல்லை விரிய வேண்டும்.
                        கர்மாவை 100% நேர்த்தியாகச் செய்து, <em>“எனக்குப் பாராட்டு வேண்டும், பலன் வேண்டும்”</em> என்ற பிடிப்பை ஈஸ்வரனிடம் விட்டுவிடும்போது மட்டுமே நமது <strong>இரு கைகளும் பிறருக்குச் சேவை செய்யத் திறந்துகொள்ளும்!</strong>
                    </p>
                </div>

                <!-- BRIEF ACTIVITY 4.1: BALLOON / PAPER ARPANAM -->
                <div class="activity-card-large" style="border-color:#ef4444;" id="activity-4-1">
                    <div class="activity-header">
                        <div class="activity-title" style="color:#ef4444;">
                            <i data-lucide="cloud-rain"></i>
                            செயல்பாடு 4.1: ஈஸ்வர சமர்ப்பண பலூன் / காகிதப் பற்று நீக்கும் செயல்முறை (15 நிமிடங்கள்)
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(59,130,246,0.15); color:#3b82f6;"><i data-lucide="clock"></i> 04:15 - 04:30 (15 நிமிடங்கள்)</span>
                            <a href="#annexure-8" class="annex-ref-pill"><i data-lucide="paperclip" style="width:12px; height:12px;"></i> அச்சுப் பிரதி: அனுபந்தம் 8</a>
                        </div>
                    </div>

                    <p style="margin-bottom:12px;">
                        <strong>சுருக்கமான செயல்பாடு:</strong> பங்கேற்பாளர்கள் ஒவ்வொருவரும் ஒரு பலூன் அல்லது காகிதத் துண்டில் (அனுபந்தம் 8) தன் மனதை வாட்டும் <em>அகந்தை, கோபம், பாராட்டு ஆசை, எதிர்பார்ப்பு</em> ஆகியவற்றை எழுதிக் கொள்ளவும். அதை இறுக்கமாகப் பிடித்திருக்கும் வரை கைகள் அடைபட்டிருக்கும்; ஈஸ்வர சமர்ப்பண குண்டத்தில் இடும்போது (அல்லது பலூனை விடும்போது) கைகள் சேவைக்கு விடுபடுகின்றன!
                    </p>

                    <!-- Interactive Balloon Release Simulator -->
                    <div class="balloon-stage">
                        <div class="divine-light-glow"></div>
                        <div class="floating-balloon" id="interactive-balloon">
                            <span id="balloon-text">நான் &amp; எனது</span>
                        </div>
                        <div style="margin-top:16px; z-index:10; display:flex; gap:10px; width:100%; max-width:480px;">
                            <input type="text" id="ego-input" placeholder="உங்கள் பற்று/எதிர்பார்ப்பை உள்ளிடுக (எ.கா: பாராட்டு ஆசை)..." style="flex:1; padding:8px 12px; border-radius:var(--radius-sm); border:1px solid var(--border-color); background:var(--bg-card); color:var(--text-main); font-size:0.85rem;">
                            <button class="btn-timer btn-timer-primary" onclick="releaseBalloon()"><i data-lucide="send"></i> சமர்ப்பணம் செய்</button>
                        </div>
                    </div>
                </div>
            </section>

            <!-- ========================================================================= -->
            <!-- SESSION 5: 30 MINS — CONCLUSION, SANKALPAM & ONE-PAGER PRINTABLE TAKEAWAY -->
            <!-- ========================================================================= -->
            <section class="section-block" id="session-5">
                <div class="section-title-wrap">
                    <span class="section-badge"><i data-lucide="award"></i> அமர்வு 5 • இறுதி அரை மணி நேரம் • 04:30 - 05:00 (30 நிமிடங்கள்)</span>
                    <h2 class="section-heading">5. நிறைவுரை, வாழ்நாள் சங்கல்பம் &amp; 1-பக்க வாழ்வியல் கையேடு (Conclusion &amp; 1-Pager Takeaway)</h2>
                    <p class="section-lead">
                        5 மணி நேரப் பயிற்சியின் மொத்த சாரத்தையும் ஒன்றிணைத்து, ஒவ்வொரு பங்கேற்பாளரும் வீட்டிற்கு எடுத்துச் சென்று அன்றாடம் பின்பற்றக்கூடிய <strong>சுருக்கமான 1-பக்க அச்சுக் கையேட்டை (Brief Printout One-Pager Takeaway)</strong> வழங்கி நிறைவு செய்கிறோம்.
                    </p>
                </div>

                <!-- 15-Min Synthesis & Sankalpam -->
                <div class="interactive-widget" id="session-5-recap" style="border:2px solid var(--saffron-primary); background:rgba(245,158,11,0.05);">
                    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:12px;">
                        <h3 style="font-family:var(--font-heading); color:var(--saffron-primary); font-size:1.35rem;">
                            🧭 04:30 - 04:45 (15 நிமி): 5 மணி நேரத் தொகுப்பு &amp; நிறைவுச் சங்கல்பம்
                        </h3>
                        <span class="time-pill-tag">15 நிமிடங்கள் • தொகுப்பு &amp; கேள்வி-பதில்</span>
                    </div>
                    <div class="card-grid-4">
                        <div class="base-card">
                            <h4 style="color:var(--saffron-primary); margin-bottom:4px;">1. கர்மா (அமர்வு 1)</h4>
                            <p style="font-size:0.83rem; color:var(--text-muted);">இந்திரியச் செயல் மட்டுமல்ல; <strong>மனமும் சங்கல்பமுமே</strong> கர்மாவைத் தீர்மானிக்கிறது.</p>
                        </div>
                        <div class="base-card">
                            <h4 style="color:#ef4444; margin-bottom:4px;">2. பந்தம் (அமர்வு 1)</h4>
                            <p style="font-size:0.83rem; color:var(--text-muted);">நான் தனியாக முடியாது; <strong>‘நான் &amp; எனது’</strong> அகந்தையை விடுப்பதே அமைதி.</p>
                        </div>
                        <div class="base-card">
                            <h4 style="color:#10b981; margin-bottom:4px;">3. ஷட் கருமம் &amp; யக்ஞம் (2-3)</h4>
                            <p style="font-size:0.83rem; color:var(--text-muted);">6 கர்மா விவேகம் + தினசரி <strong>5 மகா யக்ஞங்கள்</strong> மூலம் கடனைத் தீர்த்தல்.</p>
                        </div>
                        <div class="base-card">
                            <h4 style="color:#8b5cf6; margin-bottom:4px;">4. நிஷ்காமியம் (அமர்வு 4)</h4>
                            <p style="font-size:0.83rem; color:var(--text-muted);">பலனை ஈஸ்வரனிடம் அர்ப்பணித்து, திறந்த கரங்களால் <strong>உலகுக்குச் சேவை செய்தல்</strong>.</p>
                        </div>
                    </div>
                </div>

                <!-- 15-Min ONE-PAGER PRINTOUT TAKEAWAY -->
                <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin:28px 0 8px 0;" class="no-print">
                    <div>
                        <h3 style="font-family:var(--font-heading); color:#10b981; font-size:1.3rem;">
                            📄 04:45 - 05:00 (15 நிமி): பங்கேற்பாளர்களுக்கு வழங்க வேண்டிய 1-பக்க அச்சுக் கையேடு (One-Pager Printout Takeaway)
                        </h3>
                        <p style="font-size:0.86rem; color:var(--text-muted);">
                            கீழே உள்ள அட்டை <strong>சரியாக 1 A4 பக்கத்தில் (Single Page Printout)</strong> அடங்கும் வகையில் வடிவமைக்கப்பட்டுள்ளது.
                        </p>
                    </div>
                    <button class="btn-nav btn-nav-primary" onclick="printOnlySection('takeaway')" style="background:linear-gradient(135deg,#10b981,#059669); border-color:#10b981; color:#fff;">
                        <i data-lucide="printer" style="width:16px; height:16px;"></i> இந்த 1-பக்க கையேட்டை மட்டும் அச்சிடுக
                    </button>
                </div>

                <div class="one-pager-sheet" id="one-pager-takeaway">
                    {one_pager_inner}
                </div>
            </section>

        </div>
    </main>

    <!-- ========================================================================= -->
    <!-- ANNEXURES SECTION: PRINTABLE HANDOUTS & WORKSHEETS (ANNEXURES 1 - 9)      -->
    <!-- ========================================================================= -->
    <section class="annexures-hub" id="annexures-section">
        <div class="container">
            <div class="section-title-wrap" style="text-align:center;">
                <span class="section-badge" style="border-color:#8b5cf6; color:#8b5cf6; background:rgba(139,92,246,0.12);">
                    <i data-lucide="paperclip"></i> பயிற்சிப் பட்டறை அச்சுப் பிரதிகள் (Required Workshop Annexures)
                </span>
                <h2 class="section-heading">தேவையான அனுபந்தங்கள் (Annexures 1 - 9)</h2>
                <p class="section-lead" style="margin:0 auto;">
                    5 மணி நேர சுருக்கப் பட்டறையின் அனைத்துச் செயல்பாடுகளுக்கும் தேவையான அச்சுப் பிரதிகள் (இரகசிய வாக்கியச் சீட்டு, 16-இணைப்பு சோற்று வலை, 12-சூழல் பணித்தாள், 5 யக்ஞ அட்டைகள், 50 முக்கிய ரிஷிகள் பதிவேடு, பற்று நீக்கும் சீட்டு மற்றும் 1-பக்க கையேடு).
                </p>
                <div style="margin-top:16px; display:flex; justify-content:center; gap:10px; flex-wrap:wrap;" class="no-print">
                    <button class="btn-timer btn-timer-primary" onclick="printOnlySection('annexures')">
                        <i data-lucide="printer"></i> அனுபந்தங்கள் மட்டும் அச்சிடுக (Print Annexures)
                    </button>
                    <button class="btn-timer" onclick="printOnlySection('takeaway')" style="border-color:#10b981; color:#10b981;">
                        <i data-lucide="file-check"></i> 1-பக்க கையேடு மட்டும் அச்சிடுக (Print 1-Pager)
                    </button>
                </div>
            </div>

            <!-- ANNEXURE 1: WHISPER / SENSORY & 1-MIN MIND LOG (SESSION 1.1) -->
            <div class="annexure-box" id="annexure-1">
                <div class="annexure-header">
                    <div>
                        <span class="annexure-tag">அனுபந்தம் 1 (Annexure 1)</span>
                        <h3 class="annexure-title" style="margin-top:6px;">இரகசிய வாக்கியச் சீட்டு &amp; இந்திரிய-மன ஆய்வுப் பதிவேடு</h3>
                    </div>
                    <a href="#activity-1-1" class="annex-ref-pill" style="font-size:0.8rem;">🔗 செயல்பாடு 1.1 (அமர்வு 1) காண்க ↗</a>
                </div>

                <div class="tear-off-border">
                    <span style="font-size:0.75rem; font-weight:800; color:#d97706; text-transform:uppercase;">✂️ கத்தரித்து முதல் நபரிடம் தர வேண்டிய ரகசிய வாக்கியச் சீட்டு</span>
                    <div style="font-size:1.12rem; font-weight:bold; color:var(--text-main); margin-top:6px; line-height:1.6; font-family:var(--font-heading);">
                        “ஒரு மனிதன் கோயிலுக்குள் செல்கிறான்; முதலில் தன்னையே அறிகிறான், பின் மெல்ல மெல்ல இறைவனோடு இரண்டறக் கலக்கிறான்.”
                    </div>
                </div>

                <div class="agenda-master-table-wrap">
                    <table class="agenda-master-table">
                        <thead>
                            <tr>
                                <th style="width:28%;">ஆய்வுப் படிநிலை</th>
                                <th style="width:42%;">அவதானிப்புக் கேள்வி</th>
                                <th style="width:30%;">என் அனுபவப் பதிவு</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td><strong>1. இந்திரிய சோதனை</strong></td>
                                <td>கண்/காது/கை நின்றாலும் கவனக்குறைவால் எது மாறியது?</td>
                                <td>___________________________</td>
                            </tr>
                            <tr>
                                <td><strong>2. 1-நிமிட பத்மாசன மௌனம்</strong></td>
                                <td>இந்திரியங்கள் நின்றபின்பும் மனம் ஓடியதா? (ஆம் / இல்லை)</td>
                                <td>[ ] ஆம்   [ ] இல்லை</td>
                            </tr>
                            <tr>
                                <td><strong>3. மருத்துவர் vs திருடன்</strong></td>
                                <td>புறச் செயல் ஒன்றாயினும் கர்மாவைத் தீர்மானித்தது எது?</td>
                                <td>மனதின் நோக்கம் (சங்கல்பம்)</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>

            <!-- ANNEXURE 2: 16-LINK RICE DEPENDENCY CHAIN (SESSION 1.2) -->
            <div class="annexure-box" id="annexure-2">
                <div class="annexure-header">
                    <div>
                        <span class="annexure-tag">அனுபந்தம் 2 (Annexure 2)</span>
                        <h3 class="annexure-title" style="margin-top:6px;">ஒரு பிடி சோற்றின் 16 கூட்டு ஆதரவுச் சங்கிலி &amp; ‘நான்-எனது’ ஆய்வு</h3>
                    </div>
                    <a href="#activity-1-2" class="annex-ref-pill" style="font-size:0.8rem;">🔗 செயல்பாடு 1.2 (அமர்வு 1) காண்க ↗</a>
                </div>

                <div style="display:grid; grid-template-columns:repeat(4, 1fr); gap:8px; margin-bottom:14px;">
                    <div style="border:1px solid var(--border-color); padding:8px; border-radius:4px; font-size:0.82rem;">1. பூமி &amp; மண்</div>
                    <div style="border:1px solid var(--border-color); padding:8px; border-radius:4px; font-size:0.82rem;">2. சூரிய வெப்பம்</div>
                    <div style="border:1px solid var(--border-color); padding:8px; border-radius:4px; font-size:0.82rem;">3. மழை / நீர்</div>
                    <div style="border:1px solid var(--border-color); padding:8px; border-radius:4px; font-size:0.82rem;">4. நிலத்து மண்புழு</div>
                    <div style="border:1px solid var(--border-color); padding:8px; border-radius:4px; font-size:0.82rem;">5. உழவு மாடு / பசு</div>
                    <div style="border:1px solid var(--border-color); padding:8px; border-radius:4px; font-size:0.82rem;">6. உழைத்த விவசாயி</div>
                    <div style="border:1px solid var(--border-color); padding:8px; border-radius:4px; font-size:0.82rem;">7. கால்வாய்ப் பொறியாளர்</div>
                    <div style="border:1px solid var(--border-color); padding:8px; border-radius:4px; font-size:0.82rem;">8. அறுவடைத் தொழிலாளர்</div>
                    <div style="border:1px solid var(--border-color); padding:8px; border-radius:4px; font-size:0.82rem;">9. சாக்கு நெய்தவர்</div>
                    <div style="border:1px solid var(--border-color); padding:8px; border-radius:4px; font-size:0.82rem;">10. லாரி ஓட்டுநர்</div>
                    <div style="border:1px solid var(--border-color); padding:8px; border-radius:4px; font-size:0.82rem;">11. மொத்த மண்டி</div>
                    <div style="border:1px solid var(--border-color); padding:8px; border-radius:4px; font-size:0.82rem;">12. சில்லறை மளிகைக் கடை</div>
                    <div style="border:1px solid var(--border-color); padding:8px; border-radius:4px; font-size:0.82rem;">13. பாத்திரக் கொல்லர்</div>
                    <div style="border:1px solid var(--border-color); padding:8px; border-radius:4px; font-size:0.82rem;">14. தூத்துக்குடி உப்பு</div>
                    <div style="border:1px solid var(--border-color); padding:8px; border-radius:4px; font-size:0.82rem;">15. சமையல் எரிவாயு</div>
                    <div style="border:1px solid var(--border-color); padding:8px; border-radius:4px; font-size:0.82rem;">16. சமைத்தவர்</div>
                </div>

                <div class="tear-off-border">
                    <strong>✍️ பங்கேற்பாளர் சுயசிந்தனைப் பகுதி:</strong><br>
                    1. “நான் தனியாக இதைச் சாதித்தேன்” என்ற கூற்று உண்மையா? மேலே உள்ள 2 இணைப்புகளை வெட்டிப் பாருங்கள்: ___________________<br>
                    2. குடும்பத்தில்/பணியில் நான் விடும் ஒரு எதிர்பார்ப்பு (பந்தம்): _________________________________________________
                </div>
            </div>

            <!-- ANNEXURE 3: 12 SCENARIOS WORKSHEET (SESSION 2.1) -->
            <div class="annexure-box" id="annexure-3">
                <div class="annexure-header">
                    <div>
                        <span class="annexure-tag">அனுபந்தம் 3 (Annexure 3)</span>
                        <h3 class="annexure-title" style="margin-top:6px;">ஷட் கர்ம 12 வாழ்க்கைச் சூழல் வகைப்பாட்டுப் பணித்தாள்</h3>
                    </div>
                    <a href="#activity-2-1" class="annex-ref-pill" style="font-size:0.8rem;">🔗 செயல்பாடு 2.1 (அமர்வு 2) காண்க ↗</a>
                </div>

                <div class="agenda-master-table-wrap">
                    <table class="agenda-master-table">
                        <thead>
                            <tr>
                                <th style="width:5%;">#</th>
                                <th style="width:40%;">அன்றாட வாழ்க்கை நிகழ்வு</th>
                                <th style="width:10%; text-align:center;">நித்யம்</th>
                                <th style="width:10%; text-align:center;">நைமித்திகம்</th>
                                <th style="width:10%; text-align:center;">காம்யம்</th>
                                <th style="width:10%; text-align:center;">நிஷ்காம்யம்</th>
                                <th style="width:15%; text-align:center;">பிராயச்சித்தம் / நிஷித்தம்</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr><td>1</td><td>காலை விழிப்பு, நீராடல், சூரிய நமஸ்காரம்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                            <tr><td>2</td><td>அமாவாசை தோறும் முன்னோர்களுக்கு தர்ப்பணம்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                            <tr><td>3</td><td>வியாபாரத்தில் பெருலாபம் அடைய சிறப்பு யாகம்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                            <tr><td>4</td><td>விபத்தில் காயம்பட்டவருக்கு பெயர் சொல்லாமல் உதவி</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                            <tr><td>5</td><td>கோபத்தில் திட்டியதற்காக வருந்தி விரதம் இருத்தல்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                            <tr><td>6</td><td>அரசு வேலைக்காக லஞ்சம் கொடுத்தல்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                            <tr><td>7</td><td>தினமும் சமைத்த பின் காக்கை, எறும்புக்கு உணவிடல்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                            <tr><td>8</td><td>சூரிய கிரகணத்தின் போது நதியில் நீராடி தியானித்தல்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                            <tr><td>9</td><td>பரீட்சை வெற்றிக்கு 108 தேங்காய் உடைத்து வேண்டுதல்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                            <tr><td>10</td><td>தெருவோர ஏழை முதியோருக்கு அமைதியாக உணவளித்தல்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                            <tr><td>11</td><td>முறிந்த மரத்திற்குப் பதிலாக 5 மரக்கன்றுகள் நடுதல்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                            <tr><td>12</td><td>பொய் சாட்சி கூறி ஒருவரை சிறைக்கு அனுப்புதல்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                        </tbody>
                    </table>
                </div>
            </div>

            <!-- ANNEXURE 4: PITRU YAGNAM STAR MATRIX (SESSION 3.1) -->
            <div class="annexure-box" id="annexure-4">
                <div class="annexure-header">
                    <div>
                        <span class="annexure-tag">அனுபந்தம் 4 (Annexure 4)</span>
                        <h3 class="annexure-title" style="margin-top:6px;">பித்ரு யக்ஞ 5-வயது நட்சத்திர நினைவுக் கட்டப் பலகை அட்டை</h3>
                    </div>
                    <a href="#activity-3-1" class="annex-ref-pill" style="font-size:0.8rem;">🔗 செயல்பாடு 3.1 (பித்ரு யக்ஞம்) காண்க ↗</a>
                </div>

                <p style="font-size:0.88rem; color:var(--text-muted); margin-bottom:12px;">
                    உங்களிடம் உள்ள 10 நட்சத்திரங்களை (⭐) நீங்கள் அதிகம் நினைவுகூரும் வயதுப் பிரிவுகளில் வரைந்து / ஒட்டி வையுங்கள்:
                </p>

                <div style="display:grid; grid-template-columns:repeat(5, 1fr); gap:10px; text-align:center; margin-bottom:14px;">
                    <div style="border:2px solid var(--border-color); padding:14px 8px; border-radius:6px; min-height:110px;">
                        <strong>0 - 5 வயது</strong><br><small style="color:var(--text-dim);">(குழந்தை)</small>
                    </div>
                    <div style="border:2px solid var(--border-color); padding:14px 8px; border-radius:6px; min-height:110px;">
                        <strong>5 - 10 வயது</strong><br><small style="color:var(--text-dim);">(பள்ளி)</small>
                    </div>
                    <div style="border:2px solid var(--border-color); padding:14px 8px; border-radius:6px; min-height:110px;">
                        <strong>10 - 18 வயது</strong><br><small style="color:var(--text-dim);">(இளமை)</small>
                    </div>
                    <div style="border:2px solid var(--border-color); padding:14px 8px; border-radius:6px; min-height:110px;">
                        <strong>18 - 60 வயது</strong><br><small style="color:var(--text-dim);">(செயல்)</small>
                    </div>
                    <div style="border:2px solid var(--border-color); padding:14px 8px; border-radius:6px; min-height:110px;">
                        <strong>&gt; 60 வயது</strong><br><small style="color:var(--text-dim);">(முதுமை)</small>
                    </div>
                </div>

                <div class="tear-off-border">
                    <strong>🐾 விலங்கு vs மனிதப் பராமரிப்பு ஒப்பீட்டுக் குறிப்பு:</strong><br>
                    • பூனை: 6-8 வாரம் | நாய்: 7-8 வாரம் | கழுகு: 10-12 வாரம் | குதிரை: 1-2 மணி நேரத்தில் நடக்கும் | யானை: 3-5 ஆண்டுகள்.<br>
                    👉 <strong>மனிதன் மட்டுமே 25 ஆண்டுகள் வளர்த்து, வாழ்நாள் முழுவதும் காக்கிறான்!</strong> முதுமையில் குழந்தையாகும் பெற்றோரைப் பாதுகாப்பதே பித்ரு கடன்!
                </div>
            </div>

            <!-- ANNEXURE 5: NARA YAGNAM SCORECARD (SESSION 3.3) -->
            <div class="annexure-box" id="annexure-5">
                <div class="annexure-header">
                    <div>
                        <span class="annexure-tag">அனுபந்தம் 5 (Annexure 5)</span>
                        <h3 class="annexure-title" style="margin-top:6px;">நர / மனுஷ்ய யக்ஞ சமுதாய ஆதரவுப் பதிவேடு</h3>
                    </div>
                    <a href="#activity-3-3" class="annex-ref-pill" style="font-size:0.8rem;">🔗 செயல்பாடு 3.3 (மனுஷ்ய யக்ஞம்) காண்க ↗</a>
                </div>

                <div class="agenda-master-table-wrap">
                    <table class="agenda-master-table">
                        <thead>
                            <tr>
                                <th style="width:8%;">எண்</th>
                                <th style="width:28%;">தொழில் / மனிதர் (Profession)</th>
                                <th style="width:48%;">சமுதாயத்திற்குச் செய்யும் சேவை (Contribution)</th>
                                <th style="width:16%; text-align:center;">கூறிய அணி</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr><td>1</td><td>ஆசிரியர்</td><td>அறிவையும் ஒழுக்கத்தையும் போதிக்கிறார்</td><td style="text-align:center;">அணி அ</td></tr>
                            <tr><td>2</td><td>துப்புரவுப் பணியாளர்</td><td>குப்பைகளை அகற்றி நோய்களிலிருந்து காக்கிறார்</td><td style="text-align:center;">அணி ஆ</td></tr>
                            <tr><td>3</td><td>விவசாயி</td><td>சேற்றில் உழுது உலகுக்கு சோறூட்டுகிறார்</td><td style="text-align:center;">அணி அ</td></tr>
                            <tr><td>4</td><td>பேருந்து ஓட்டுநர்</td><td>மழை வெயிலில் மக்களைச் சேர்க்கிறார்</td><td style="text-align:center;">அணி ஆ</td></tr>
                            <tr><td>5</td><td>மின்வாரிய ஊழியர்</td><td>புயலிலும் ஆபத்தான மின்கம்பங்களைச் சீரமைக்கிறார்</td><td style="text-align:center;">அணி அ</td></tr>
                            <tr><td>6</td><td>____________________</td><td>________________________________________</td><td style="text-align:center;">[  ]</td></tr>
                            <tr><td>7</td><td>____________________</td><td>________________________________________</td><td style="text-align:center;">[  ]</td></tr>
                            <tr><td>8</td><td>____________________</td><td>________________________________________</td><td style="text-align:center;">[  ]</td></tr>
                        </tbody>
                    </table>
                </div>
            </div>

            <!-- ANNEXURE 6: TOP 50 RISHIS ROSTER (SESSION 3.4) -->
            <div class="annexure-box" id="annexure-6">
                <div class="annexure-header">
                    <div>
                        <span class="annexure-tag">அனுபந்தம் 6 (Annexure 6)</span>
                        <h3 class="annexure-title" style="margin-top:6px;">பாரதத்தின் 50 முக்கிய ரிஷிகள் அச்சுப் பதிவேடு &amp; வழிகாட்டி தேர்வுப் படிவம்</h3>
                    </div>
                    <a href="#activity-3-4" class="annex-ref-pill" style="font-size:0.8rem;">🔗 செயல்பாடு 3.4 (ரிஷி யக்ஞம்) காண்க ↗</a>
                </div>
                <p style="font-size:0.88rem; color:var(--text-muted); margin-bottom:14px;">
                    <strong>பயிற்றுநர் குறிப்பு:</strong> ஒவ்வொரு அணிக்கும் இந்த 50 முக்கிய ரிஷிகள் பட்டியலை வழங்கவும். உங்களுக்கு ஏற்கனவே தெரிந்த ரிஷிகளுக்கு நேராக [✔] செய்யவும். இறுதியில் ஒவ்வொருவரும் தங்கள் வாழ்நாளில் படிக்க வேண்டிய 2 ரிஷிகளைத் தேர்ந்தெடுத்து [★] குறியிட வேண்டும்.
                </p>

                <div class="agenda-master-table-wrap">
                    <table class="agenda-master-table rishi-annex-table">
                        <thead>
                            <tr>
                                <th style="width:5%; text-align:center;">#</th>
                                <th style="width:25%;">ரிஷியின் பெயர் (Name)</th>
                                <th style="width:20%;">மரபு / வகை (Category)</th>
                                <th style="width:36%;">மகத்தான பங்களிப்பு &amp; நூல் (Key Legacy)</th>
                                <th style="width:7%; text-align:center;">தெரியும் [✔]</th>
                                <th style="width:7%; text-align:center;">தேர்வு [★]</th>
                            </tr>
                        </thead>
                        <tbody>
                            {rishi_rows_html}
                        </tbody>
                    </table>
                </div>
            </div>

            <!-- ANNEXURE 7: SHIVA PURANAM & COSMIC SCALE (SESSION 3.5) -->
            <div class="annexure-box" id="annexure-7">
                <div class="annexure-header">
                    <div>
                        <span class="annexure-tag">அனுபந்தம் 7 (Annexure 7)</span>
                        <h3 class="annexure-title" style="margin-top:6px;">மாணிக்கவாசகரின் சிவபுராணப் பாடல் &amp; பிரபஞ்ச அளவுகோல் அட்டை</h3>
                    </div>
                    <a href="#activity-3-5" class="annex-ref-pill" style="font-size:0.8rem;">🔗 செயல்பாடு 3.5 (தெய்வ யக்ஞம்) காண்க ↗</a>
                </div>

                <div class="tear-off-border" style="text-align:center;">
                    <h4 style="color:var(--saffron-primary); margin-bottom:8px;">🕉️ திருவாசகம் • சிவபுராணப் பாராயணம்</h4>
                    <p style="font-size:1.05rem; line-height:1.95; font-family:var(--font-heading); color:var(--text-main);">
                        “புல்லாகிப் பூடாய்ப் புழுவாய் மரமாகிப்<br>
                        பல்விருக மாகிப் பறவையாய்ப் பாம்பாகிக்<br>
                        கல்லாய் மனிதராய்ப் பேயாய்க் கணங்களாய்<br>
                        வல்லசுர ராகி முனிவராய்த் தேவராய்ச்<br>
                        செல்லாஅ நின்றஇத் தாவர சங்கமத்துள்<br>
                        எல்லாப் பிறப்பும் பிறந்திளைத்தேன் எம்பெருமான்<br>
                        மெய்யேஉன் பொன்னடிகள் கண்டின்று வீடுற்றேன்!”
                    </p>
                </div>

                <h4 style="margin:14px 0 8px 0; color:#06b6d4; font-size:1rem;">🌌 8-நிலை பிரபஞ்ச அளவுகோல் தியான ஏணி (Cosmic Scale Ladder)</h4>
                <div style="font-size:0.85rem; line-height:1.7; background:rgba(6,182,212,0.06); padding:12px; border-radius:6px;">
                    1. அரங்கம் (சில நூறு அடி) ➔ 2. ஊர் ➔ 3. தமிழ்நாடு (8 கோடி) ➔ 4. பாரதம் (140 கோடி) ➔ 5. பூமி (800 கோடி மனிதர்கள்) ➔ 6. சூரியக் குடும்பம் (13 லட்சம் பூமிகள் அடங்கும் சூரியன்) ➔ 7. பால்வெளி அண்டம் (10,000 கோடி விண்மீன்கள்) ➔ 8. காணக்கூடிய பேரண்டம் (2 லட்சம் கோடி விண்மீன் மண்டலங்கள்).<br>
                    👉 <strong>நாம் பிரபஞ்சத்தில் ஒரு துளி தூசு கூட அல்ல; பிறகு எதற்கு அகந்தை? (தத்துவமசி!)</strong>
                </div>
            </div>

            <!-- ANNEXURE 8: EGO RELEASE SLIP (SESSION 4.1) -->
            <div class="annexure-box" id="annexure-8">
                <div class="annexure-header">
                    <div>
                        <span class="annexure-tag">அனுபந்தம் 8 (Annexure 8)</span>
                        <h3 class="annexure-title" style="margin-top:6px;">ஈஸ்வர சமர்ப்பண சீட்டு (Ego &amp; Expectation Release Slip)</h3>
                    </div>
                    <a href="#activity-4-1" class="annex-ref-pill" style="font-size:0.8rem;">🔗 செயல்பாடு 4.1 (நிஷ்காமியம்) காண்க ↗</a>
                </div>

                <div class="tear-off-border">
                    <span style="font-size:0.75rem; font-weight:800; color:#ef4444; text-transform:uppercase;">✂️ கத்தரித்து சமர்ப்பண குண்டத்தில் இட / பலூனில் கட்ட வேண்டிய பற்று நீக்கும் சீட்டு</span>
                    <div style="margin-top:12px; font-size:0.96rem; line-height:2.1;">
                        <div style="margin-bottom:8px;">
                            என் மனதை வாட்டும் <strong>அகந்தை / பாராட்டு எதிர்பார்ப்பு / கோபம் / கவலை:</strong>
                            <div style="border-bottom:1.5px dashed #888; margin:20px 0 14px 0;"></div>
                            <div style="border-bottom:1.5px dashed #888; margin:18px 0 12px 0;"></div>
                        </div>
                        <div style="margin-top:10px;">
                            <strong>“நான்</strong>
                            <span style="display:inline-block; min-width:200px; border-bottom:1.5px dashed #666; margin:0 6px; vertical-align:baseline;">&nbsp;</span>
                            <small style="color:var(--text-dim);">(பெயர் / Name)</small>,
                            <strong>இதை எனது குலதெய்வம் / இஷ்டதெய்வம்</strong>
                            <span style="display:inline-block; min-width:220px; border-bottom:1.5px dashed #666; margin:0 6px; vertical-align:baseline;">&nbsp;</span>
                            <small style="color:var(--text-dim);">(Kuladeivam / Ishtadeivam)</small>
                            <strong>திருவடிகளில் சமர்ப்பித்து, என் இரு கைகளையும் சேவைக்கு விடுவிக்கிறேன்!”</strong>
                        </div>
                        <div style="margin-top:4px; font-size:0.82rem; color:var(--text-muted);">
                            (I <span style="display:inline-block; min-width:150px; border-bottom:1px dashed #888; margin:0 4px;">&nbsp;</span> give this to God <span style="display:inline-block; min-width:170px; border-bottom:1px dashed #888; margin:0 4px;">&nbsp;</span> [Kuladeivam / Ishtadeivam] and free both hands for selfless service!)
                        </div>
                    </div>
                </div>
            </div>

            <!-- ANNEXURE 9: FULL ONE-PAGER TAKEAWAY PRINTOUT (EMBEDDED DIRECTLY FOR PRINT ALL / ANNEXURES) -->
            <div class="annexure-box" id="annexure-9">
                <div class="annexure-header">
                    <div>
                        <span class="annexure-tag">அனுபந்தம் 9 (Annexure 9)</span>
                        <h3 class="annexure-title" style="margin-top:6px;">நிறைவு 1-பக்க கையேடு (One-Pager Printout Takeaway)</h3>
                    </div>
                    <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;" class="no-print">
                        <button class="btn-timer btn-timer-primary" onclick="printOnlySection('takeaway')" style="background:#10b981; border-color:#10b981; color:#fff;">
                            <i data-lucide="printer"></i> 1-பக்க கையேடு மட்டும் அச்சிடுக
                        </button>
                        <a href="#one-pager-takeaway" class="annex-ref-pill" style="font-size:0.8rem;">🔗 அமர்வு 5 • 1-பக்க கையேட்டிற்குச் செல்க ↗</a>
                    </div>
                </div>
                <div class="one-pager-sheet" style="margin:0;">
                    {one_pager_inner}
                </div>
            </div>

        </div>
    </section>

    <!-- Page Footer -->
    <footer class="page-footer">
        <div class="container">
            <p style="font-family:var(--font-heading); font-size:1.1rem; color:var(--text-main); margin-bottom:8px;">
                அறம் — ஷட் கருமங்கள் 5 மணி நேர சுருக்கப் பயிற்சிப் பட்டறை வழிகாட்டி
            </p>
            <p style="margin-bottom:12px;">
                ஸ்ரீ பாலசுந்தரம் அவர்களின் அருளுரை &amp; சனாதன தர்ம சாஸ்திரங்களின் அடிப்படையில் வடிவமைக்கப்பட்டது.
            </p>
            <div style="display:flex; justify-content:center; gap:16px; flex-wrap:wrap;">
                <a href="{base_prefix}index.html">← முகப்பு (Home Page)</a>
                <a href="{base_prefix}AgendaAndTeaching.html">📖 முழு விரிவான பதிப்பு</a>
                <a href="{base_prefix}AgendaAndTeachingShort-Printable.html">🖨️ அச்சுப் பதிப்பு (Printable)</a>
                <a href="#one-pager-takeaway">📄 1-பக்க கையேடு (Takeaway)</a>
                <a href="#annexures-section">📋 அனுபந்தங்கள் (Annexures 1-9)</a>
            </div>
            <p style="margin-top:16px; font-size:0.8rem; color:var(--text-dim);">
                © சனாதன தர்ம ஷட் கருமங்கள் வழிகாட்டி திட்டம் • அனைத்து உரிமைகளும் உலக நன்மைக்கு சமர்ப்பணம்.
            </p>
        </div>
    </footer>

    <!-- Embedded Top 50 Rishis Data & Interactive Scripts -->
    <script>
        const RISHIS_DATA = {rishis_json_str};

        document.addEventListener('DOMContentLoaded', () => {{
            lucide.createIcons();
            initRiceChain();
            initKarmaMatrix();
            renderRishis(RISHIS_DATA);
            initNaraChain();
            if (!document.body.classList.contains('printable-edition') && localStorage.getItem('aram_theme') === 'light') {{
                document.body.classList.add('light-theme');
                updateThemeButton(true);
            }}
        }});

        // 1. Bright / Dark Theme Toggle
        function toggleTheme() {{
            document.body.classList.toggle('light-theme');
            const isLight = document.body.classList.contains('light-theme');
            localStorage.setItem('aram_theme', isLight ? 'light' : 'dark');
            updateThemeButton(isLight);
        }}

        function updateThemeButton(isLight) {{
            const label = document.getElementById('theme-label');
            const icon = document.getElementById('theme-icon');
            if (label) label.innerText = isLight ? 'Dark Theme' : 'Bright Theme';
            if (icon) icon.setAttribute('data-lucide', isLight ? 'moon' : 'sun');
            lucide.createIcons();
        }}

        // 2. Targeted Print Helpers (Full, 1-Pager Agenda Only, 1-Pager Takeaway Only, Annexures Only)
        function clearPrintModes() {{
            document.body.classList.remove('print-agenda-only', 'print-takeaway-only', 'print-annexures-only');
        }}
        window.addEventListener('afterprint', clearPrintModes);

        function printAll() {{
            clearPrintModes();
            window.print();
        }}

        function printOnlySection(mode) {{
            clearPrintModes();
            if (mode === 'agenda') {{
                document.body.classList.add('print-agenda-only');
            }} else if (mode === 'takeaway') {{
                document.body.classList.add('print-takeaway-only');
            }} else if (mode === 'annexures') {{
                document.body.classList.add('print-annexures-only');
            }}
            window.print();
            setTimeout(clearPrintModes, 1000);
        }}

        // 3. Master Session 5-Hour Timer
        let sessionSeconds = 5 * 3600;
        let sessionTimerInterval = null;
        let isSessionRunning = false;

        function toggleSessionTimer() {{
            const btnText = document.getElementById('timer-btn-text');
            const btnIcon = document.getElementById('timer-btn-icon');
            if (isSessionRunning) {{
                clearInterval(sessionTimerInterval);
                isSessionRunning = false;
                btnText.innerText = 'டைமர் தொடங்கு';
                btnIcon.setAttribute('data-lucide', 'play');
            }} else {{
                isSessionRunning = true;
                btnText.innerText = 'இடைநிறுத்து (Pause)';
                btnIcon.setAttribute('data-lucide', 'pause');
                sessionTimerInterval = setInterval(() => {{
                    if (sessionSeconds > 0) {{
                        sessionSeconds--;
                        updateSessionClock();
                    }} else {{
                        clearInterval(sessionTimerInterval);
                        isSessionRunning = false;
                        playTempleBellSound();
                        alert('5 மணி நேர சுருக்கப் பயிற்சிப் பட்டறை அமர்வு நிறைவு பெற்றது!');
                    }}
                }}, 1000);
            }}
            lucide.createIcons();
        }}

        function resetSessionTimer() {{
            clearInterval(sessionTimerInterval);
            isSessionRunning = false;
            sessionSeconds = 5 * 3600;
            updateSessionClock();
            const btnText = document.getElementById('timer-btn-text');
            const btnIcon = document.getElementById('timer-btn-icon');
            if (btnText) btnText.innerText = 'டைமர் தொடங்கு';
            if (btnIcon) btnIcon.setAttribute('data-lucide', 'play');
            lucide.createIcons();
        }}

        function updateSessionClock() {{
            const h = Math.floor(sessionSeconds / 3600);
            const m = Math.floor((sessionSeconds % 3600) / 60);
            const s = sessionSeconds % 60;
            const el = document.getElementById('session-clock');
            if (el) el.innerText = `${{String(h).padStart(2, '0')}}:${{String(m).padStart(2, '0')}}:${{String(s).padStart(2, '0')}}`;
        }}

        // 4. Audio Synthesizer (Temple Bell Gong)
        function playTempleBellSound() {{
            try {{
                const audioCtx = new (window.AudioContext || window.webkitAudioContext)();
                const now = audioCtx.currentTime;
                const freqs = [432, 864, 1296, 1728];
                freqs.forEach((freq, idx) => {{
                    const osc = audioCtx.createOscillator();
                    const gain = audioCtx.createGain();
                    osc.type = 'sine';
                    osc.frequency.setValueAtTime(freq, now);
                    gain.gain.setValueAtTime(0.3 / (idx + 1), now);
                    gain.gain.exponentialRampToValueAtTime(0.0001, now + 3.5);
                    osc.connect(gain);
                    gain.connect(audioCtx.destination);
                    osc.start(now);
                    osc.stop(now + 3.6);
                }});
            }} catch (e) {{
                console.log('AudioContext blocked', e);
            }}
        }}

        // 5. 1-Minute Padmasana Meditation Timer
        let medSeconds = 60;
        let medInterval = null;

        function startMeditationTimer() {{
            if (medInterval) clearInterval(medInterval);
            medSeconds = 60;
            document.getElementById('btn-med-timer').disabled = true;
            playTempleBellSound();

            medInterval = setInterval(() => {{
                medSeconds--;
                const m = Math.floor(medSeconds / 60);
                const s = medSeconds % 60;
                document.getElementById('meditation-timer-display').innerText =
                    `${{String(m).padStart(2, '0')}}:${{String(s).padStart(2, '0')}}`;
                if (medSeconds <= 0) {{
                    clearInterval(medInterval);
                    document.getElementById('btn-med-timer').disabled = false;
                    playTempleBellSound();
                    setTimeout(() => {{
                        alert('1 நிமிட மௌனம் நிறைவு பெற்றது! உங்கள் இந்திரியங்கள் நின்றாலும் மனம் இயங்கியதா?');
                    }}, 200);
                }}
            }}, 1000);
        }}

        function resetMeditationTimer() {{
            if (medInterval) clearInterval(medInterval);
            medSeconds = 60;
            document.getElementById('meditation-timer-display').innerText = '01:00';
            document.getElementById('btn-med-timer').disabled = false;
        }}

        // 6. Rice Dependency Chain Simulator
        const RICE_NODES = [
            '1. பூமித் தாய் & வண்டல் மண்', '2. சூரிய பகவான் (வெப்பம்)', '3. வருண பகவான் (மழை/நீர்)',
            '4. நிலத்து மண்புழுக்கள்', '5. நிலத்தை உழுத காளை/பசு', '6. வியர்வை சிந்திய உழவர்',
            '7. கால்வாய் பாசனப் பொறியாளர்', '8. அறுவடை & நெற்கதிர் பிரிப்பாளர்', '9. சணல் சாக்கு நெய்தவர்',
            '10. 500 கிமீ ஏற்றிவந்த லாரி ஓட்டுநர்', '11. மொத்த விற்பனை மண்டி', '12. சில்லறை மளிகைக் கடை',
            '13. இரும்பு பாத்திரம் செய்த கொல்லர்', '14. தூத்துக்குடி உப்பு காய்ச்சியவர்', '15. சமையல் எரிவாயு சிலிண்டர்',
            '16. அன்பு கூர்ந்து சமைத்தவர்'
        ];
        let brokenNodes = new Set();

        function initRiceChain() {{
            const c = document.getElementById('rice-chain-container');
            if (!c) return;
            c.innerHTML = '';
            RICE_NODES.forEach((name, idx) => {{
                const div = document.createElement('div');
                div.className = 'rice-chain-node';
                div.id = `rice-node-${{idx}}`;
                div.innerHTML = `<i data-lucide="link"></i> <span>${{name}}</span>`;
                div.onclick = () => toggleRiceNode(idx);
                c.appendChild(div);
            }});
            lucide.createIcons();
        }}

        function toggleRiceNode(idx) {{
            const node = document.getElementById(`rice-node-${{idx}}`);
            if (brokenNodes.has(idx)) {{
                brokenNodes.delete(idx);
                node.classList.remove('broken');
            }} else {{
                brokenNodes.add(idx);
                node.classList.add('broken');
            }}
            updateRiceStatus();
        }}

        function resetRiceChain() {{
            brokenNodes.clear();
            document.querySelectorAll('.rice-chain-node').forEach(n => n.classList.remove('broken'));
            updateRiceStatus();
        }}

        function updateRiceStatus() {{
            const s = document.getElementById('rice-chain-status');
            if (brokenNodes.size > 0) {{
                s.style.background = 'rgba(239, 68, 68, 0.15)';
                s.style.color = '#ef4444';
                s.innerHTML = `❌ <strong>சங்கிலி முறிந்தது (${{brokenNodes.size}} இணைப்புகள் துண்டிக்கப்பட்டன)!</strong> ஒரு பிடி சோறு உங்கள் தட்டை வந்து சேர முடியாது! 'நான் தனியாக' என்பது மாயை!`;
            }} else {{
                s.style.background = 'rgba(16, 185, 129, 0.12)';
                s.style.color = '#10b981';
                s.innerHTML = `✅ அனைத்து 16 சங்கிலிகளும் இணைந்து இயங்குகின்றன — ஒரு பிடி சோறு உங்கள் தட்டிற்கு வெற்றிகரமாக வந்து சேர்கிறது!`;
            }}
        }}

        // 7. Interactive 12-Scenario Karma Classification Matrix
        const SCENARIOS = [
            {{ q: "காலையில் எழுந்து பல் துலக்கி, நீராடி சூரிய நமஸ்காரம் செய்தல்", ans: "nitya", exp: "தினந்தோறும் செய்ய வேண்டிய உடல்தூய்மை & நித்ய கடமை." }},
            {{ q: "அமாவாசை தோறும் மறைந்த முன்னோர்களுக்கு எள், தண்ணீர் இறைத்து தர்ப்பணம் செய்தல்", ans: "naimittika", exp: "அமாவாசை எனும் கால நிகழ்வை முன்னிட்டுச் செய்யும் கடமை." }},
            {{ q: "புதிய வியாபாரத்தில் கோடிக்கணக்கில் லாபம் ஈட்ட வேண்டும் என்று சிறப்பு யாகம் நடத்துதல்", ans: "kamya", exp: "சுய லாப ஆசையை முன்னிறுத்திச் செய்யப்படும் காம்ய கர்மா." }},
            {{ q: "விபத்தில் காயமடைந்த ஒருவருக்கு பெயர் கூடச் சொல்லாமல் முதலுதவி செய்து காப்பாற்றுதல்", ans: "nishkamya", exp: "எந்தப் பலனும் பாராது இறை அர்ப்பணமாகச் செய்யும் தூய சேவை." }},
            {{ q: "கோபத்தில் ஒருவரைத் தவறாகப் பேசிவிட்டதால் மனம் வருந்தி மன்னிப்புக் கேட்டு 1 நாள் விரதம் இருத்தல்", ans: "prayaschitta", exp: "செய்த குற்றத்திற்கு வருந்தி மனச்சுத்தி தேடும் பிராயச்சித்தம்." }},
            {{ q: "அரசு அலுவலகத்தில் காரியம் நடக்க லஞ்சம் கொடுத்தல் அல்லது பிறர் நிலத்தை அபகரித்தல்", ans: "nishiddha", exp: "சாஸ்திரத்தாலும் நீதியாலும் முற்றிலும் தடைசெய்யப்பட்ட கொடும் பாவம்." }},
            {{ q: "வீட்டில் தினமும் சமையல் செய்த பின் காக்கை மற்றும் எறும்புகளுக்கு உணவிடுதல்", ans: "nitya", exp: "நித்ய பஞ்ச மகா யக்ஞத்தில் பூத யக்ஞக் கடமை." }},
            {{ q: "சூரிய கிரகணம் அல்லது சந்திர கிரகணத்தின் போது நதியில் நீராடி தியானித்தல்", ans: "naimittika", exp: "கிரகணம் எனும் வானியல் கால நிகழ்வுக் கடமை." }},
            {{ q: "பரீட்சையில் முதல் ரேங்க் வர வேண்டும் என்பதற்காக 108 தேங்காய் உடைத்து வேண்டுதல்", ans: "kamya", exp: "சுய வெற்றிப் பலனை எதிர்பார்த்துச் செய்யப்படும் காம்யம்." }},
            {{ q: "தெருவோரக் குழந்தைகளுக்கும் முதியோருக்கும் புகழின்றி அமைதியாக உணவளித்தல்", ans: "nishkamya", exp: "ஈஸ்வர சமர்ப்பண லோக க்ஷேம சேவை." }},
            {{ q: "தெரியாமல் மரக்கிளையை முறித்துவிட்டதற்காக 5 புதிய மரக்கன்றுகளை நட்டு வளர்த்தல்", ans: "prayaschitta", exp: "பூத துரோகத்திற்கான பசுமைப் பிராயச்சித்தம்." }},
            {{ q: "பொய் சாட்சி கூறி ஒரு அப்பாவிக்குச் சிறை தண்டனை பெற்றுத் தருதல்", ans: "nishiddha", exp: "வள்ளலார் எச்சரிக்கும் 44 மாபாவங்களில் ஒன்று." }}
        ];
        let userKarmaScore = 0;
        let answeredScenarios = new Set();

        function initKarmaMatrix() {{
            const c = document.getElementById('karma-scenario-list');
            if (!c) return;
            c.innerHTML = '';
            userKarmaScore = 0;
            answeredScenarios.clear();
            document.getElementById('matrix-score').innerText = '0';

            SCENARIOS.forEach((item, idx) => {{
                const div = document.createElement('div');
                div.className = 'base-card';
                div.id = `scenario-card-${{idx}}`;
                div.innerHTML = `
                    <div style="font-weight:700; font-size:0.9rem; margin-bottom:10px;">${{idx + 1}}. ${{item.q}}</div>
                    <div style="display:flex; flex-wrap:wrap; gap:6px; margin-bottom:8px;">
                        <button class="btn-timer" onclick="submitKarmaAnswer(${{idx}}, 'nitya')">நித்யம்</button>
                        <button class="btn-timer" onclick="submitKarmaAnswer(${{idx}}, 'naimittika')">நைமித்திகம்</button>
                        <button class="btn-timer" onclick="submitKarmaAnswer(${{idx}}, 'kamya')">காம்யம்</button>
                        <button class="btn-timer" onclick="submitKarmaAnswer(${{idx}}, 'nishkamya')">நிஷ்காம்யம்</button>
                        <button class="btn-timer" onclick="submitKarmaAnswer(${{idx}}, 'prayaschitta')">பிராயச்சித்தம்</button>
                        <button class="btn-timer" onclick="submitKarmaAnswer(${{idx}}, 'nishiddha')">நிஷித்தம்</button>
                    </div>
                    <div id="scenario-feedback-${{idx}}" style="font-size:0.8rem; display:none; padding:6px; border-radius:4px;"></div>
                `;
                c.appendChild(div);
            }});
        }}

        function submitKarmaAnswer(idx, chosen) {{
            if (answeredScenarios.has(idx)) return;
            answeredScenarios.add(idx);
            const item = SCENARIOS[idx];
            const fb = document.getElementById(`scenario-feedback-${{idx}}`);
            fb.style.display = 'block';
            if (chosen === item.ans) {{
                userKarmaScore++;
                fb.style.background = 'rgba(16,185,129,0.15)';
                fb.style.color = '#10b981';
                fb.innerHTML = `✅ <strong>மிகச் சரி!</strong> ${{item.exp}}`;
            }} else {{
                fb.style.background = 'rgba(239,68,68,0.15)';
                fb.style.color = '#ef4444';
                fb.innerHTML = `❌ <strong>தவறு!</strong> சரியான விடை: <strong>${{item.ans.toUpperCase()}}</strong> — ${{item.exp}}`;
            }}
            document.getElementById('matrix-score').innerText = userKarmaScore;
        }}

        function resetKarmaMatrix() {{
            initKarmaMatrix();
        }}

        // 8. Pitru Yagnam Star Board
        let starCounts = [0, 1, 3, 6, 0];

        function changeStar(colIdx, delta) {{
            const currentTotal = starCounts.reduce((a, b) => a + b, 0);
            if (delta > 0 && currentTotal >= 10) {{
                alert('அனைத்து 10 நட்சத்திரங்களும் பயன்படுத்தப்பட்டுவிட்டன! வேறு கட்டத்திலிருந்து குறைத்து மாற்றவும்.');
                return;
            }}
            if (delta < 0 && starCounts[colIdx] <= 0) return;

            starCounts[colIdx] += delta;
            document.getElementById(`star-count-${{colIdx}}`).innerText = `⭐ ${{starCounts[colIdx]}}`;
            const newTotal = starCounts.reduce((a, b) => a + b, 0);
            document.getElementById('stars-remaining').innerText = 10 - newTotal;
        }}

        // 9. Live Nara Yagnam Debate Logger
        const DEFAULT_NARA = [
            {{ role: "ஆசிரியர் (Teacher)", help: "ஞானம், கல்வி மற்றும் ஒழுக்கம் புகட்டுகிறார்" }},
            {{ role: "துப்புரவுப் பணியாளர் (Sanitation)", help: "குப்பைகளை அகற்றி தொற்றுநோய் வராமல் ஊரைக் காக்கிறார்" }},
            {{ role: "விவசாயி (Farmer)", help: "சேற்றில் கால் வைத்து சோறு தந்து உயிர் வளர்க்கிறார்" }},
            {{ role: "பேருந்து ஓட்டுநர் (Bus Driver)", help: "மழை, வெயில் பாராது மக்களைச் சேருமிடத்தில் சேர்க்கிறார்" }},
            {{ role: "தையல்காரர் (Tailor)", help: "மானத்தைக் காக்க உடைகளைத் தைத்துத் தருகிறார்" }},
            {{ role: "ராணுவ வீரர் (Soldier)", help: "எல்லையில் பனியில் கண்விழித்து நம் நிம்மதியைக் காக்கிறார்" }}
        ];

        function initNaraChain() {{
            const c = document.getElementById('nara-chain-list');
            if (!c) return;
            c.innerHTML = '';
            DEFAULT_NARA.forEach((item, idx) => {{
                const d = document.createElement('div');
                d.className = 'base-card';
                d.style.padding = '10px 14px';
                d.innerHTML = `<strong>${{idx + 1}}. ${{item.role}}</strong>: <span style="color:var(--text-muted); font-size:0.85rem;">${{item.help}}</span>`;
                c.appendChild(d);
            }});
        }}

        function addNaraChainItem() {{
            const role = prompt('மனிதரின் பணி/தொழில் என்ன? (எ.கா: மின்வாரிய ஊழியர்)');
            if (!role) return;
            const help = prompt('அவர் சமுதாயத்திற்கு என்ன உதவி செய்கிறார்? (எ.கா: புயலிலும் மின்சாரம் மீட்டெடுக்கிறார்)');
            if (!help) return;
            DEFAULT_NARA.push({{ role, help }});
            initNaraChain();
        }}

        function resetNaraChain() {{
            initNaraChain();
        }}

        // 10. Top 50 Rishis Search & Filter Engine
        let currentRishiCat = 'all';

        function renderRishis(list) {{
            const c = document.getElementById('rishi-list-container');
            if (!c) return;
            c.innerHTML = '';
            list.forEach(r => {{
                const card = document.createElement('div');
                card.className = 'rishi-item-card';
                card.innerHTML = `
                    <div class="rishi-top-row">
                        <span class="rishi-num">#${{r.id}}</span>
                        <span class="rishi-category-tag">${{r.category_ta}}</span>
                    </div>
                    <div class="rishi-names">
                        ${{r.name_ta}} <small>(${{r.name_en}})</small>
                    </div>
                    <p class="rishi-desc">${{r.contrib_ta}}</p>
                    <small style="color:var(--text-dim); font-size:0.75rem;">${{r.contrib_en}}</small>
                `;
                c.appendChild(card);
            }});
            document.getElementById('rishi-counter-text').innerText = `காண்கிறது: ${{list.length}} / 50 ரிஷிகள்`;
        }}

        function filterRishis() {{
            const query = (document.getElementById('rishi-search-box').value || '').toLowerCase().trim();
            const filtered = RISHIS_DATA.filter(r => {{
                const matchCat = (currentRishiCat === 'all') ||
                    (currentRishiCat === 'saptarishi' && (r.category_ta.includes('சப்தரிஷி') || r.category_ta.includes('பிரஜாபதி'))) ||
                    (currentRishiCat === 'vedic' && r.category_ta.includes('வேத')) ||
                    (currentRishiCat === 'rishika' && (r.category_ta.includes('ரிஷிகை') || r.category_ta.includes('பிரம்மவாதினி') || r.category_ta.includes('பெண்'))) ||
                    (currentRishiCat === 'upanishad' && r.category_ta.includes('உபநிடத')) ||
                    (currentRishiCat === 'siddha' && (r.category_ta.includes('சித்தர்') || r.category_ta.includes('நாயன்மார்') || (r.orig_id && r.orig_id >= 146))) ||
                    (currentRishiCat === 'shastra' && (r.category_ta.includes('சூத்திர') || r.category_ta.includes('சாஸ்திர') || r.category_ta.includes('விஞ்ஞான') || r.category_ta.includes('கணித') || r.category_ta.includes('தத்துவ') || r.category_ta.includes('ஆயுர்வேத') || r.category_ta.includes('அறுவை') || r.category_ta.includes('இலக்கண')));

                const matchQuery = !query ||
                    r.name_ta.toLowerCase().includes(query) ||
                    r.name_en.toLowerCase().includes(query) ||
                    r.contrib_ta.toLowerCase().includes(query) ||
                    r.contrib_en.toLowerCase().includes(query) ||
                    r.category_ta.toLowerCase().includes(query);

                return matchCat && matchQuery;
            }});
            renderRishis(filtered);
        }}

        function setRishiCategory(cat, btn) {{
            currentRishiCat = cat;
            document.querySelectorAll('#rishi-cat-pills button').forEach(b => b.classList.remove('active'));
            if (btn) btn.classList.add('active');
            filterRishis();
        }}

        function randomPickTwoRishis() {{
            const r1 = RISHIS_DATA[Math.floor(Math.random() * RISHIS_DATA.length)];
            let r2 = RISHIS_DATA[Math.floor(Math.random() * RISHIS_DATA.length)];
            while (r2.id === r1.id) {{
                r2 = RISHIS_DATA[Math.floor(Math.random() * RISHIS_DATA.length)];
            }}
            const disp = document.getElementById('picked-rishis-display');
            disp.style.display = 'block';
            disp.innerHTML = `
                <h4 style="color:#8b5cf6; margin-bottom:8px;">✨ உங்கள் வாழ்விற்கான 2 வழிகாட்டி ரிஷிகள் தேர்ந்தெடுக்கப்பட்டனர்:</h4>
                <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px;">
                    <div style="background:var(--bg-card); padding:10px; border-radius:6px;">
                        <strong style="color:var(--saffron-primary);">1. ${{r1.name_ta}} (${{r1.name_en}})</strong>
                        <p style="font-size:0.8rem; color:var(--text-muted); margin-top:4px;">${{r1.contrib_ta}}</p>
                    </div>
                    <div style="background:var(--bg-card); padding:10px; border-radius:6px;">
                        <strong style="color:var(--saffron-primary);">2. ${{r2.name_ta}} (${{r2.name_en}})</strong>
                        <p style="font-size:0.8rem; color:var(--text-muted); margin-top:4px;">${{r2.contrib_ta}}</p>
                    </div>
                </div>
                <p style="font-size:0.8rem; color:var(--text-main); margin-top:8px; font-weight:700;">
                    🎯 சங்கல்பம்: இந்த இரு ரிஷிகளின் நூல்களையோ அல்லது சரிதத்தையோ இந்த வருடம் படித்து வாழ்க்கையில் கடைப்பிடிப்பேன்!
                </p>
            `;
        }}

        // 11. Cosmic Zoom Out Slider
        const COSMIC_LEVELS = [
            {{ title: "நிலை 1: இந்தப் பயிற்சி அரங்கம் (This Workshop Hall)", icon: "🏛️", desc: "நாம் தற்போது அமர்ந்திருக்கும் சில நூறு சதுர அடி அறை. இங்கு அமர்ந்து கொண்டு நாம் நம்மைப் பேரறிவாளியாக நினைக்கிறோம்." }},
            {{ title: "நிலை 2: நமது கிராமம் / நகரம் (Village / Town)", icon: "🏡", desc: "நமது ஊரில் லட்சக்கணக்கான மக்கள் வாழ்கிறார்கள். அவர்களில் நாம் ஒரு சிறிய குடும்பம் மட்டுமே." }},
            {{ title: "நிலை 3: நமது மாவட்டம் & தமிழ்நாடு (Tamil Nadu)", icon: "🌾", desc: "8 கோடி தமிழர்கள் வாழும் நிலப்பரப்பு. இதில் நமது அடையாளம் ஒரு சிறு முகவரி மட்டுமே." }},
            {{ title: "நிலை 4: பாரத தேசம் (Bharata Varsha)", icon: "🇮🇳", desc: "140 கோடி மனிதர்கள், இமயமலை முதல் குமரி வரை விரிந்த புண்ணிய பூமி." }},
            {{ title: "நிலை 5: பூமிப் பந்து (Planet Earth)", icon: "🌍", desc: "800 கோடி மனிதர்கள், 10 மில்லியன் வகை உயிரினங்கள் வாழும் நீலக் கிரகம்." }},
            {{ title: "நிலை 6: சூரியக் குடும்பம் (Solar System)", icon: "☀️", desc: "பூமியைப் போல 13 லட்சம் பூமிகளைத் தனக்குள் அடக்கக்கூடிய சூரியனைச் சுற்றிச் சுழலும் சிறு கோள் நமது பூமி!" }},
            {{ title: "நிலை 7: பால்வெளி அண்டம் (Milky Way Galaxy)", icon: "🌀", desc: "நமது சூரியனைப் போல 10,000 கோடி (100 Billion) நட்சத்திரங்கள் அடங்கிய சுழல் விண்மீன் மண்டலம்!" }},
            {{ title: "நிலை 8: காணக்கூடிய பேரண்டம் (Observable Universe)", icon: "🌌", desc: "பால்வெளியைப் போல 2 லட்சம் கோடி (2 Trillion) விண்மீன் மண்டலங்கள்! இதில் மனிதன் என்பவன் ஒரு தூசிலும் தூசு! எதற்கு வீண் அகந்தை?" }}
        ];

        function updateCosmicScale(val) {{
            const idx = parseInt(val, 10) - 1;
            const item = COSMIC_LEVELS[idx];
            document.getElementById('cosmic-title').innerText = item.title;
            document.getElementById('cosmic-icon').innerText = item.icon;
            document.getElementById('cosmic-desc').innerText = item.desc;
        }}

        // 12. Nishkamya Balloon Release Simulator
        function releaseBalloon() {{
            const input = document.getElementById('ego-input');
            const balloon = document.getElementById('interactive-balloon');
            const balloonText = document.getElementById('balloon-text');
            const val = input.value.trim() || 'அகந்தை & எதிர்பார்ப்பு';

            balloonText.innerText = val;
            playTempleBellSound();
            balloon.classList.add('released');

            setTimeout(() => {{
                alert(`✨ அற்புதம்! '${{val}}' ஈஸ்வரனிடம் சமர்ப்பிக்கப்பட்டது! உங்கள் கைகளும் மனதும் பந்தங்களிலிருந்து விடுபட்டன!`);
                balloon.classList.remove('released');
                balloonText.innerText = 'நான் & எனது';
                input.value = '';
            }}, 2000);
        }}

        // 13. Active Agenda Link on Scroll
        window.addEventListener('scroll', () => {{
            const sessions = [1, 2, 3, 4, 5];
            const scrollPos = window.scrollY + 140;
            sessions.forEach(s => {{
                const sec = document.getElementById(`session-${{s}}`);
                const link = document.getElementById(`agenda-link-${{s}}`);
                if (sec && link) {{
                    const top = sec.offsetTop;
                    const height = sec.offsetHeight;
                    if (scrollPos >= top && scrollPos < top + height) {{
                        link.classList.add('active');
                    }} else {{
                        link.classList.remove('active');
                    }}
                }}
            }});
        }});
    </script>
</body>
</html>
"""
    return html


TOP50_RISHI_IDS = [
    1, 2, 3, 4, 5, 6, 7, 8, 14, 18, 25, 28, 29, 30, 31, 32, 34, 35, 37, 39, 41, 42,
    45, 55,
    71, 72, 73, 74, 78,
    91, 92, 94, 95, 101,
    125, 126, 127, 129, 132, 136,
    146, 147, 161, 162, 165, 172, 173, 195, 197, 198
]


def build():
    with open('scripts/rishis_data.json', 'r', encoding='utf-8') as f:
        all_rishis_by_id = {r['id']: r for r in json.load(f)}

    rishis = []
    for idx, orig_id in enumerate(TOP50_RISHI_IDS, start=1):
        entry = dict(all_rishis_by_id[orig_id])
        entry['orig_id'] = orig_id
        entry['id'] = idx
        rishis.append(entry)

    rishi_rows_html = generate_rishi_annexure_rows(rishis)
    rishis_json_str = json.dumps(rishis, ensure_ascii=False)

    interactive_html = build_html(rishis, rishi_rows_html, rishis_json_str, printable_mode=False, base_prefix="")
    subpath_html = build_html(rishis, rishi_rows_html, rishis_json_str, printable_mode=False, base_prefix="../")
    printable_html = build_html(rishis, rishi_rows_html, rishis_json_str, printable_mode=True, base_prefix="")

    with open('AgendaAndTeachingShort.html', 'w', encoding='utf-8') as f:
        f.write(interactive_html)

    os.makedirs('AgendaAndTeachingShort', exist_ok=True)
    with open('AgendaAndTeachingShort/index.html', 'w', encoding='utf-8') as f:
        f.write(subpath_html)

    with open('AgendaAndTeachingShort-Printable.html', 'w', encoding='utf-8') as f:
        f.write(printable_html)

    print(f"Generated AgendaAndTeachingShort.html ({len(interactive_html)} bytes)")
    print(f"Generated AgendaAndTeachingShort/index.html ({len(subpath_html)} bytes)")
    print(f"Generated AgendaAndTeachingShort-Printable.html ({len(printable_html)} bytes)")


if __name__ == '__main__':
    build()
