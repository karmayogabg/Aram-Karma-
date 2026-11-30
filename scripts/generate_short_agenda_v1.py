import json
import os


TOP50_RISHI_IDS = [
    1, 2, 3, 4, 5, 6, 7, 8, 14, 18, 25, 28, 29, 30, 31, 32, 34, 35, 37, 39, 41, 42,
    45, 55,
    71, 72, 73, 74, 78,
    91, 92, 94, 95, 101,
    125, 126, 127, 129, 132, 136,
    146, 147, 161, 162, 165, 172, 173, 195, 197, 198
]


SHODASHA_SAMSKARAS = [
    (1, "கர்ப்பாதானம்", "Garbhadhana", "குழந்தை உருவாவதற்கு முன்", "Pre-Conception", "தூய தெய்வீகக் குழந்தை வேண்டி கணவன்-மனைவி இருவரும் செய்யும் மன, உடல் சுத்தி மற்றும் வழிபாட்டுச் சடங்கு."),
    (2, "பும்ஸவனம்", "Pumsavana", "கர்ப்பத்தின் 3-4 ஆம் மாதம்", "3rd-4th Month Pregnancy", "கருவின் வலிமைக்காகவும், உருவாகும் சிசுவின் உடல் மற்றும் மன ஆரோக்கியத்திற்காகவும் செய்யப்படும் சடங்கு."),
    (3, "சீமந்தோந்நயனம் (வளைகாப்பு)", "Seemanthonnayana", "கர்ப்பத்தின் 6-8 ஆம் மாதம்", "6th-8th Month Pregnancy", "கருவிலுள்ள குழந்தையின் மனவளர்ச்சிக்கும், கருவுற்ற தாய்க்கு மன அமைதியும் மகிழ்ச்சியும் அளிக்கும் விழா."),
    (4, "ஜாதகர்மா", "Jatakarma", "குழந்தை பிறந்தவுடன்", "At Birth", "குழந்தை பிறந்த சில நாட்களில் நாக்கில் தேன், நெய் தொட்டுத் தடவி, ஆயுளும் புத்தியும் சிறக்க வேண்டி செய்யும் சடங்கு."),
    (5, "நாமகரணம்", "Namakarana", "பிறந்த 11 / 16 ஆம் நாள்", "11th/16th Day", "முறைப்படி மங்களகரமான இறைப் பெயரை குழந்தைக்கு சூட்டும் உன்னதமான பெயர் சூட்டு வைபவம்."),
    (6, "நிஷ்க்ரமணம்", "Nishkramana", "பிறந்த 4 ஆம் மாதம்", "4th Month", "குழந்தையை முதன்முறையாக இல்லத்திற்கு வெளியே கொண்டுவந்து சூரிய ஒளி மற்றும் நிலவொளியைப் பெறச் செய்தல்."),
    (7, "அன்னப்ராசனம்", "Annaprashana", "பிறந்த 6 ஆம் மாதம்", "6th Month", "இறைவனுக்குப் படைக்கப்பட்ட பாயசம், அன்னத்தை முதன்முறையாக குழந்தைக்கு ஊட்டும் தொடக்க விழா."),
    (8, "சூடாகரணம் (முடி காணிக்கை)", "Chudakarana", "1 அல்லது 3 ஆம் வயது", "1st/3rd Year", "குலதெய்வ சன்னதியில் குழந்தையின் தலைமுடியை இறக்கி மொட்டையடித்து முடி காணிக்கை செலுத்துதல்."),
    (9, "கர்ணவேதம் (காது குத்துதல்)", "Karnavedha", "குழந்தைப் பருவம்", "Childhood", "உடல் நரம்பு தூண்டுதலுக்கும் அழகிற்கும் முறைப்படி காது குத்தி தங்கக் காதணிகள் அணிவிக்கும் சடங்கு."),
    (10, "வித்யாரம்பம் (அக்ஷராப்யாசம்)", "Vidyarambha", "5 ஆம் வயதில்", "Age 5", "விஜயதசமி நாளில் குருவின் முன்னிலையில் நெல்லில் அல்லது அரிசியில் 'ஓம்' அல்லது அகரத்தை எழுதி கல்வி தொடங்குதல்."),
    (11, "உபநயனம்", "Upanayana", "7-8 வயது மாணவப் பருவம்", "Age 7-8", "வேதக் கல்வி பயில ஆரம்பிக்கும் முன் தந்தையால் காயத்ரி மந்திர உபதேசம் செய்து பூணூல் (யக்ஞோபவீதம்) அணிவித்தல்."),
    (12, "வேதாரம்பம்", "Vedarambha", "உபநயனத்திற்குப் பின்", "After Upanayana", "தகுதியான குருவின் முன்னிலையில் குருகுலத்தில் முறைப்படி வேத மந்திரங்களையும் உபநிடதங்களையும் கற்கத் தொடங்குதல்."),
    (13, "கேசாந்தம் (கோதானம்)", "Keshanta / Godana", "16 ஆம் வயதில்", "Age 16", "முதன்முறையாக சவரம் செய்துகொண்டு குடுமி வைத்தல்; குருவிற்கு பசுவை தானமாக வழங்கி ஆசி பெறுதல்."),
    (14, "சமாவர்த்தனம் (பட்டமளிப்பு)", "Samavarthana", "படிப்பு முடிந்தவுடன்", "Graduation", "குருகுலக் கல்வி நிறைவடைந்து பட்டம் பெற்று, இல்லறத்திற்குத் தயாராக குருவின் அனுமதியுடன் வீடு திரும்புதல்."),
    (15, "விவாஹம் (திருமணம்)", "Vivaha", "இல்லறத் தொடக்கம்", "Marriage", "அக்னி சாட்சியாக மாங்கல்ய தாரணம் செய்து இரு மனங்களையும் மந்திர சடங்குகள் மூலம் இணைக்கும் புனித பந்தம்."),
    (16, "அந்த்யேஷ்டி (இறுதி யாத்திரை)", "Antyeshti", "மரணத்தின் போது", "Final Rites", "காலமான பின் ஆன்மாவின் சாந்திக்காக மந்திர ரூபமாகச் செய்யப்படும் இறுதி யாத்திரை மற்றும் தகனச் சடங்குகள்."),
]


VALLALAR_44_SINS = [
    (1, "society", "நல்லோர் மனத்தை நடுங்கச் செய்தேனோ!", "சான்றோர்களையும் நற்குணமுடையோரையும் அச்சுறுத்தி பயமுறுத்துதல்."),
    (2, "society", "வலிய வழக்கிட்டு மானங் கெடுத்தேனோ!", "காரணமின்றி வலிந்து வழக்குப் போட்டு பிறரின் மானத்தை பொதுவில் பறித்தல்."),
    (3, "society", "தானங் கொடுப்போரைத் தடுத்து நின்றேனோ!", "ஒருவர் நற்காரியங்களுக்கு தானம் செய்வதைத் தடுத்து நிறுத்துதல்."),
    (4, "society", "கலந்த சிநேகரைக் கலகஞ் செய்தேனோ!", "ஒற்றுமையாக இணைந்திருக்கும் நண்பர்களிடையே குழப்பம் விளைவித்து பிரித்தல்."),
    (5, "society", "மனமொத்த நட்புக்கு வஞ்சகஞ் செய்தேனோ!", "உளப்பூர்வமாக நம்பிய நண்பனுக்கு முதுகில் குத்தி வஞ்சகம் செய்தல்."),
    (6, "society", "குடிவரி யுயர்த்திக் கொள்ளை கொண்டேனோ!", "அதிகார பலத்தால் அதிகப்படியான வரிகளைத் திணித்து மக்களைக் கொள்ளையடித்தல்."),
    (7, "society", "தருமம் பாராது தண்டஞ் செய்தேனோ!", "அறநெறியையும் நீதியையும் ஆராயாமல் அப்பாவி மக்களுக்கு தண்டனை விதித்தல்."),
    (8, "society", "மண்ணோரம் பேசி வாழ்வழித்தேனோ!", "நிலத்தின் எல்லைப் பிரச்சினையில் ஒருதலைப்பட்சமாகப் பேசி அடுத்தவர் வாழ்வை அழித்தல்."),
    (9, "society", "களவு செய்வோர்க்கு உளவு சொன்னேனோ!", "திருடர்களுக்கும் குற்றவாளிகளுக்கும் உடந்தையாக இருந்து உளவு தகவல்களைக் கூறுதல்."),
    (10, "society", "பொருளை இச்சித்துப் பொய் சொன்னேனோ!", "அடுத்தவர் செல்வத்தின் மீது கொண்ட பேராசையினால் பொய் பேசி ஏமாற்றுதல்."),
    (11, "society", "ஆசைகாட்டி மோசஞ் செய்தேனோ!", "போலி வாக்குறுதிகளை அள்ளிவீசி பேராசையைத் தூண்டி மோசடி செய்தல்."),
    (12, "society", "வரவுபோக்கு ஒழிய வழியடைத்தேனோ!", "பொதுமக்கள் சென்றுவரும் பொதுப் பாதைகளையும் நடைவழிகளையும் ஆக்கிரமித்து அடைத்தல்."),
    (13, "society", "கல்லும் நெல்லும் கலந்து விற்றேனோ!", "லாப வெறியினால் உணவுப் பொருட்களில் கலப்படம் செய்து விற்று மக்களின் உயிரைப் பறித்தல்."),
    (14, "society", "அன்புடையவர்க்குத் துன்பஞ் செய்தேனோ!", "நம்மிடம் மெய்யன்பும் பாசமும் கொண்டவர்களுக்கு வேதனையையும் துன்பத்தையும் தருதல்."),
    (15, "society", "கலங்கி பயாளித்தோரைக் காட்டிக்கொடுத்தேனோ!", "பயந்து அடைக்கலம் தேடி ஒளிந்திருப்பவர்களை எதிரிகளிடம் காட்டிக் கொடுத்தல்."),
    (16, "poor", "ஏழைகள் வயிறு எரியச் செய்தேனோ!", "ஆதரவற்ற ஏழைகளின் வயிற்றில் அடித்து அவர்களைப் பசியிலும் கண்ணீரிலும் ஆழ்த்துதல்."),
    (17, "poor", "வேலையிட்டுக் கூலி குறைத்தேனோ!", "உழைப்பாளிகளை கசக்கிப் பிழிந்துவிட்டு அவர்களின் வியர்வைக்குரிய நியாயமான கூலியைக் குறைத்தல்."),
    (18, "poor", "பசித்தோர் முகத்தைப் பாராதிருந்தேனோ!", "பசியோடு வந்து வாசலில் நிற்போரின் வாடிய முகத்தைப் பாராமல் உதாசீனப்படுத்துதல்."),
    (19, "poor", "இரப்போர்க்குப் பிச்சை இல்லையென்றேனோ!", "வீடு தேடி வந்து பிச்சை கேட்கும் வறியவர்களுக்கு இருந்தும் 'இல்லை' என்று விரட்டுதல்."),
    (20, "nature", "உயிர்க்கொலை செய்வோர்க்கு உபகாரஞ் செய்தேனோ!", "வாயில்லா பிராணிகளையும் ஜீவன்களையும் வதைத்துக் கொல்வோருக்கு உதவி செய்தல்."),
    (21, "nature", "பக்ஷியைக் கூண்டில் பதைக்க அடைத்தேனோ!", "வானில் சுதந்திரமாகப் பறக்கும் பறவைகளைப் பிடித்து கூண்டில் அடைத்து வேதனைப்படுத்துதல்."),
    (22, "nature", "கன்றுக்குப் பாலூட்டாது கட்டிவைத்தேனோ!", "தாய்ப் பசுவின் பாலை பசியோடிருக்கும் அதன் கன்றுக்கு ஊட்டவிடாமல் பேராசையினால் கட்டிவைத்தல்."),
    (23, "nature", "ஊன்சுவை யுண்டு உடல் வளர்த்தேனோ!", "நாக்கின் சுவைக்காக பிற உயிர்களைக் கொன்று அவற்றின் மாமிசத்தை உண்டு உடலை வளர்த்தல்."),
    (24, "nature", "குடிக்கின்ற நீருள்ள குளந் தூர்த்தேனோ!", "மக்களும் பிராணிகளும் குடிக்கும் நன்னீர் குளத்தை குப்பையைக் கொட்டி பாழாக்குதல்."),
    (25, "nature", "வெயிலுக் கொதுங்கும் விருக்ஷ மழித்தேனோ!", "கோடை வெயிலில் மக்கள் இளைப்பாறும் நிழல் தரும் ஆல, அரச மரங்களை வெட்டி அழித்தல்."),
    (26, "nature", "பகைகொண்டு அயலோர் பயிரழித்தேனோ!", "அக்கம்பக்கத்தினர் மீதான பொறாமையால் அவர்கள் கஷ்டப்பட்டு விளைவித்த பயிர்களை அழித்தல்."),
    (27, "nature", "பொதுமண்டபத்தைப் போயிடித்தேனோ!", "பொதுமக்கள் தங்கி இளைப்பாறும் சத்திரங்கள், மண்டபங்களை இடித்து பாழாக்குதல்."),
    (28, "family", "கோள் சொல்லிக் குடும்பங் குலைத்தேனோ!", "புறம்பேசி, கோள் மூட்டி ஒற்றுமையான குடும்பத்திற்குள் பிளவையும் பகையையும் உருவாக்குதல்."),
    (29, "family", "நட்டாற்றிற் கையை நழுவவிட்டேனோ!", "ஆபத்து காலத்தில் உடன் நின்று காப்பாற்றுவதாக வாக்களித்துவிட்டு நடுவழியில் கையை விடுதல்."),
    (30, "family", "கற்பழிந்தவளைக் கலந்திருந்தேனோ!", "ஒழுக்கக் கேடான வழிகளில் பெண்மையை இழிவுபடுத்தி சிற்றின்பத்தில் மூழ்குதல்."),
    (31, "family", "காவல் கொண்டிருந்த கன்னியை அழித்தேனோ!", "குடும்பக் காவலில் இருக்கும் பெண்களின் கற்பையும் பாதுகாப்பையும் சிதைத்தல்."),
    (32, "family", "கணவன்வழி நிற்போரைக் கற்பழித்தேனோ!", "கற்புநெறி தவறாது வாழும் இல்லத்தரசிகளை சீரழித்து துன்புறுத்துதல்."),
    (33, "family", "கருப்பமழித்துக் களித்திருந்தேனோ!", "கருவில் வளரும் குழந்தையை அழித்து (கருக்கலைப்பு) ஈவிரக்கமின்றி களிப்படைதல்."),
    (34, "family", "தந்தைதாய் மொழியைத் தள்ளி நடந்தேனோ!", "தாய் தந்தையரின் அனுபவமிக்க நல்லுரைகளையும் வழிகாட்டல்களையும் புறக்கணித்து நடத்தல்."),
    (35, "spiritual", "குருவை வணங்கக் கூசிநின்றேனோ!", "மெய்ஞ்ஞானம் போதித்த குருவின் பாதங்களை தலைவணங்க கர்வத்தால் கூசி நிற்றல்."),
    (36, "spiritual", "குருவின் காணிக்கை கொடுக்க மறந்தேனோ!", "கல்வியும் ஞானமும் தந்த ஆசானுக்குரிய நன்றிக் காணிக்கையை செலுத்த மறத்தல்."),
    (37, "spiritual", "கற்றவர் தம்மைக் கடுகடுத்தேனோ!", "நூற்களைக் கற்றுணர்ந்த அறிஞர்களைப் பார்த்து பொறாமையுடன் கடுகடுத்துப் பேசுதல்."),
    (38, "spiritual", "பெரியோர் பாட்டிற் பிழைசொன்னேனோ!", "அருளாளர்கள் பாடிய தெய்வீகப் பாடல்களில் அகந்தையால் குதர்க்கமாக குற்றம் காணுதல்."),
    (39, "spiritual", "ஆலயக் கதவை அடைத்து வைத்தேனோ!", "பக்தர்கள் இறைவனைத் தரிசிக்க முடியாதபடி ஆலயக் கதவுகளை காரணமின்றி மூடிவைத்தல்."),
    (40, "spiritual", "சிவனடியாரைச் சீறி வைதேனோ!", "இறைவனின் மெய்யடியார்களைக் கோபத்தோடு சீறித் திட்டி அவமானப்படுத்துதல்."),
    (41, "spiritual", "தவஞ் செய்வோரைத் தாழ்வு சொன்னேனோ!", "கடுந்தவம் செய்யும் ஆன்மீக சாதகர்களை இழிவாகப் பேசி பரிகசித்தல்."),
    (42, "spiritual", "சுத்த ஞானிகளைத் தூஷணஞ் செய்தேனோ!", "காமக்குரோதம் கடந்த பரிசுத்த ஞானிகளை அவதூறு பேசித் தூற்றுதல்."),
    (43, "spiritual", "தெய்வ மிகழ்ந்து செருக்கடைந்தேனோ!", "இறைவனை இகழ்ந்து, எல்லாம் நானே செய்கிறேன் என்ற மமதையோடு செருக்கடைதல்."),
    (44, "spiritual", "என்ன பாவம் செய்தேனோ! இன்னதென்றறியேனே!", "தெரிந்தோ தெரியாமலோ செய்த வினைகளை உணர்ந்து இறைவனிடம் சரணடைந்து மன்னிப்பு வேண்டுதல்."),
]


def generate_rishi_rows(rishis):
    rows = []
    for r in rishis:
        rows.append(f"""
        <tr>
            <td style="text-align:center; font-weight:bold;">{r['id']}</td>
            <td><strong>{r['name_ta']}</strong><br><small style="color:#444;">{r['name_en']}</small></td>
            <td><span class="annex-cat-badge">{r['category_ta']}</span></td>
            <td>{r['contrib_ta']}<br><small style="color:#555;">{r['contrib_en']}</small></td>
            <td style="text-align:center;"><input type="checkbox" style="transform:scale(1.1);"></td>
            <td style="text-align:center;"><input type="checkbox" style="transform:scale(1.1);"></td>
        </tr>""")
    return "".join(rows)


def generate_samskaras_grid():
    cards = []
    for num, ta, en, stage_ta, stage_en, desc in SHODASHA_SAMSKARAS:
        cards.append(f"""
                        <div class="samskara-card" data-samskara-id="{num}" onclick="toggleSamskaraDone(this)">
                            <div class="samskara-num-badge">{num}</div>
                            <div style="flex:1;">
                                <div style="display:flex; justify-content:space-between; align-items:flex-start; gap:6px;">
                                    <h4 style="font-size:0.94rem; font-weight:800; color:var(--text-main);">{ta}</h4>
                                    <span class="samskara-check-mark" title="நினைவுகூர / குறிக்க">&#9744;</span>
                                </div>
                                <div style="font-size:0.74rem; color:#3b82f6; font-weight:700; margin:2px 0;">{en} &bull; {stage_ta} ({stage_en})</div>
                                <p style="font-size:0.8rem; color:var(--text-muted); line-height:1.45;">{desc}</p>
                            </div>
                        </div>""")
    return "".join(cards)


def generate_vallalar_rows():
    rows = []
    for num, cat, line, desc in VALLALAR_44_SINS:
        badge_cls = "b-prayaschitta" if num == 44 else "b-nishiddha"
        badge_txt = "சரணாகதி" if num == 44 else "விலக்குக"
        rows.append(f"""
                            <tr data-cat="{cat}">
                                <td style="text-align:center; font-weight:800;">{num}</td>
                                <td><strong>{line}</strong></td>
                                <td>{desc}</td>
                                <td style="text-align:center;"><span class="karma-badge {badge_cls}">{badge_txt}</span></td>
                            </tr>""")
    return "".join(rows)


# ---------------------------------------------------------------------------
# EXPLANATORY INLINE SVG ILLUSTRATIONS (Crisp on Dark, Light & Print)
# ---------------------------------------------------------------------------

def svg_act_1_1_krishna_rama_hari():
    return """
                    <div class="activity-visual-box" style="border-color:rgba(245,158,11,0.4);">
                        <div class="visual-caption">🎨 பட விளக்கம்: உடல் &amp; இந்திரியங்களின் வழி இயங்கும் கர்மா (Krishna • Rama • Hari Game)</div>
                        <svg viewBox="0 0 820 190" class="activity-svg" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Krishna Rama Hari Body Karma Diagram">
                            <rect x="10" y="12" width="185" height="164" rx="14" fill="rgba(245,158,11,0.12)" stroke="#f59e0b" stroke-width="2.2"/>
                            <text x="102" y="42" text-anchor="middle" font-size="16" font-weight="800" fill="#f59e0b">1. “கிருஷ்ணா”</text>
                            <text x="102" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">அனைவரும் உட்காரவும்</text>
                            <circle cx="102" cy="96" r="14" fill="#f59e0b"/>
                            <path d="M84 128 L102 114 L120 128 L120 150 L84 150 Z" fill="none" stroke="#f59e0b" stroke-width="3"/>
                            <text x="102" y="166" text-anchor="middle" font-size="11" fill="currentColor">காது கேட்டல் + கால் மடக்குதல்</text>

                            <rect x="215" y="12" width="185" height="164" rx="14" fill="rgba(59,130,246,0.12)" stroke="#3b82f6" stroke-width="2.2"/>
                            <text x="307" y="42" text-anchor="middle" font-size="16" font-weight="800" fill="#3b82f6">2. “ராமா”</text>
                            <text x="307" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">அனைவரும் நிற்கவும்</text>
                            <circle cx="307" cy="90" r="13" fill="#3b82f6"/>
                            <line x1="307" y1="104" x2="307" y2="142" stroke="#3b82f6" stroke-width="3.5"/>
                            <line x1="289" y1="118" x2="325" y2="118" stroke="#3b82f6" stroke-width="3"/>
                            <line x1="307" y1="142" x2="293" y2="160" stroke="#3b82f6" stroke-width="3"/>
                            <line x1="307" y1="142" x2="321" y2="160" stroke="#3b82f6" stroke-width="3"/>

                            <rect x="420" y="12" width="195" height="164" rx="14" fill="rgba(16,185,129,0.12)" stroke="#10b981" stroke-width="2.2"/>
                            <text x="517" y="42" text-anchor="middle" font-size="16" font-weight="800" fill="#10b981">3. “ஹரி”</text>
                            <text x="517" y="64" text-anchor="middle" font-size="13" font-weight="700" fill="currentColor">இருவர் எதிரெதிர் நமஸ்தே</text>
                            <circle cx="485" cy="96" r="12" fill="#10b981"/>
                            <circle cx="550" cy="96" r="12" fill="#10b981"/>
                            <path d="M485 110 L506 122 L506 112" fill="none" stroke="#10b981" stroke-width="3"/>
                            <path d="M550 110 L529 122 L529 112" fill="none" stroke="#10b981" stroke-width="3"/>
                            <text x="517" y="148" text-anchor="middle" font-size="12" font-weight="700" fill="#10b981">🙏 கரம் கூப்பி வணக்கம்</text>
                            <text x="517" y="166" text-anchor="middle" font-size="11" fill="currentColor">தவறு செய்தால் Out (கடைசி 2 வரை)</text>

                            <path d="M622 94 L644 94" stroke="#f59e0b" stroke-width="3" marker-end="url(#arrowAmber)"/>
                            <rect x="650" y="12" width="160" height="164" rx="14" fill="rgba(245,158,11,0.16)" stroke="#f59e0b" stroke-width="2.5"/>
                            <text x="730" y="48" text-anchor="middle" font-size="14" font-weight="800" fill="#f59e0b">உடல் கர்மா</text>
                            <text x="730" y="74" text-anchor="middle" font-size="12" fill="currentColor">👂 காது கேட்டல்</text>
                            <text x="730" y="98" text-anchor="middle" font-size="12" fill="currentColor">👀 கண் பார்த்தல்</text>
                            <text x="730" y="122" text-anchor="middle" font-size="12" fill="currentColor">🙌 கை நமஸ்தே</text>
                            <text x="730" y="146" text-anchor="middle" font-size="12" fill="currentColor">🦵 கால் நிற்றல்</text>
                            <text x="730" y="167" text-anchor="middle" font-size="11" font-weight="700" fill="#f59e0b">= இந்திரியச் செயல்!</text>
                            <defs>
                                <marker id="arrowAmber" markerWidth="10" markerHeight="10" refX="7" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#f59e0b"/></marker>
                            </defs>
                        </svg>
                    </div>"""


def svg_act_1_2_mind_courtroom():
    return """
                    <div class="activity-visual-box" style="border-color:rgba(139,92,246,0.4);">
                        <div class="visual-caption">🎨 பட விளக்கம்: உடல் அசையாவிட்டாலும் மனம் இயங்குகிறது — செயலல்ல, மன நோக்கமே (Intention) தீர்ப்பளிக்கிறது!</div>
                        <svg viewBox="0 0 820 220" class="activity-svg" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Mind Silence and Courtroom Intention Comparison">
                            <rect x="10" y="12" width="220" height="196" rx="14" fill="rgba(139,92,246,0.12)" stroke="#8b5cf6" stroke-width="2.2"/>
                            <text x="120" y="38" text-anchor="middle" font-size="14" font-weight="800" fill="#8b5cf6">1 நிமிட நிமிர்ந்த மௌனம்</text>
                            <circle cx="120" cy="78" r="18" fill="none" stroke="#8b5cf6" stroke-width="2.5"/>
                            <text x="120" y="83" text-anchor="middle" font-size="15">🧘</text>
                            <text x="120" y="114" text-anchor="middle" font-size="11.5" font-weight="700" fill="currentColor">உடல்: அசைவின்றி அமர்ந்தது</text>
                            <text x="120" y="134" text-anchor="middle" font-size="11.5" fill="#ef4444" font-weight="700">பங்கேற்பாளர் பதில்: “செயலில்லை”</text>
                            <rect x="24" y="148" width="192" height="46" rx="8" fill="rgba(16,185,129,0.16)" stroke="#10b981" stroke-width="1.5"/>
                            <text x="120" y="167" text-anchor="middle" font-size="11.5" font-weight="800" fill="#10b981">உண்மை: மனம் 100 எண்ணங்கள்</text>
                            <text x="120" y="185" text-anchor="middle" font-size="11" fill="currentColor">ஓடியது! மனச் செயலே முதன்மை!</text>

                            <rect x="250" y="12" width="560" height="196" rx="14" fill="rgba(59,130,246,0.06)" stroke="#64748b" stroke-width="1.8"/>
                            <text x="530" y="36" text-anchor="middle" font-size="14" font-weight="800" fill="#f59e0b">⚖️ நீதிமன்ற ஒப்பீடு: ஒரே செயல் — இரு வேறு மன நோக்கம்!</text>

                            <rect x="266" y="50" width="256" height="70" rx="10" fill="rgba(239,68,68,0.12)" stroke="#ef4444" stroke-width="1.8"/>
                            <text x="394" y="70" text-anchor="middle" font-size="12.5" font-weight="800" fill="#ef4444">🧠 சதித் திட்டமிட்டவர் (Planner)</text>
                            <text x="394" y="88" text-anchor="middle" font-size="11" fill="currentColor">செயல்: மனதால் கொலைத் திட்டம்</text>
                            <text x="394" y="106" text-anchor="middle" font-size="11.5" font-weight="800" fill="#ef4444">விளைவு: ☠️ தூக்குத் தண்டனை!</text>

                            <rect x="538" y="50" width="256" height="70" rx="10" fill="rgba(16,185,129,0.12)" stroke="#10b981" stroke-width="1.8"/>
                            <text x="666" y="70" text-anchor="middle" font-size="12.5" font-weight="800" fill="#10b981">⚖️ நீதிபதி (Judge)</text>
                            <text x="666" y="88" text-anchor="middle" font-size="11" fill="currentColor">செயல்: மனதால் மரணத் தீர்ப்பு</text>
                            <text x="666" y="106" text-anchor="middle" font-size="11.5" font-weight="800" fill="#10b981">விளைவு: 🌟 பதவி உயர்வு (Promotion)!</text>

                            <rect x="266" y="128" width="256" height="70" rx="10" fill="rgba(245,158,11,0.12)" stroke="#f59e0b" stroke-width="1.8"/>
                            <text x="394" y="148" text-anchor="middle" font-size="12.5" font-weight="800" fill="#f59e0b">🔫 கொலையாளி (Killer)</text>
                            <text x="394" y="166" text-anchor="middle" font-size="11" fill="currentColor">செயல்: உடலால் உயிர் பறித்தல்</text>
                            <text x="394" y="184" text-anchor="middle" font-size="11.5" font-weight="800" fill="#f59e0b">விளைவு: 🔒 5 ஆண்டு சிறை!</text>

                            <rect x="538" y="128" width="256" height="70" rx="10" fill="rgba(6,182,212,0.12)" stroke="#06b6d4" stroke-width="1.8"/>
                            <text x="666" y="148" text-anchor="middle" font-size="12.5" font-weight="800" fill="#06b6d4">👮 காவலர் (Policeman)</text>
                            <text x="666" y="166" text-anchor="middle" font-size="11" fill="currentColor">செயல்: உடலால் தூக்கிலிடல்</text>
                            <text x="666" y="184" text-anchor="middle" font-size="11.5" font-weight="800" fill="#06b6d4">விளைவு: 💰 ஊதிய உயர்வு (Increment)!</text>
                        </svg>
                    </div>"""


def svg_shad_karma_flow():
    return """
                    <div class="activity-visual-box" style="border-color:rgba(16,185,129,0.45);">
                        <div class="visual-caption">🗺️ ஷட் கருமப் பாய்வுப் படம் (Shad Karma Flow): 2 தூண்கள் வழி இறுதி இலக்கான ‘நிஷ்காம்யம்’ நோக்கிய பயணம்</div>
                        <svg viewBox="0 0 860 270" class="activity-svg" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Shad Karma Grouping Flow Diagram">
                            <defs>
                                <marker id="arrFlow" markerWidth="10" markerHeight="10" refX="7" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#8b5cf6"/></marker>
                            </defs>
                            <!-- Group 1 -->
                            <rect x="12" y="14" width="355" height="114" rx="14" fill="rgba(16,185,129,0.1)" stroke="#10b981" stroke-width="2.4"/>
                            <text x="189" y="36" text-anchor="middle" font-size="13.5" font-weight="800" fill="#10b981">தொகுப்பு 1: வாழ்வியல் ஒழுங்கு &amp; வளர்ச்சி கர்மாக்கள்</text>
                            <text x="189" y="52" text-anchor="middle" font-size="10.5" fill="currentColor">(Dharmic Life-Journey &amp; Aspiration Karmas)</text>
                            <rect x="24" y="64" width="104" height="54" rx="8" fill="rgba(16,185,129,0.18)" stroke="#10b981"/>
                            <text x="76" y="83" text-anchor="middle" font-size="11.5" font-weight="800" fill="#10b981">1. நித்யம்</text>
                            <text x="76" y="100" text-anchor="middle" font-size="9.5" fill="currentColor">தினசரி பஞ்ச யக்ஞம்</text>
                            <text x="76" y="112" text-anchor="middle" font-size="9.5" fill="currentColor">பிரார்த்தனை, தூய்மை</text>

                            <rect x="137" y="64" width="104" height="54" rx="8" fill="rgba(59,130,246,0.18)" stroke="#3b82f6"/>
                            <text x="189" y="83" text-anchor="middle" font-size="11.5" font-weight="800" fill="#3b82f6">2. நைமித்திகம்</text>
                            <text x="189" y="100" text-anchor="middle" font-size="9.5" fill="currentColor">16 சம்ஸ்காரங்கள்</text>
                            <text x="189" y="112" text-anchor="middle" font-size="9.5" fill="currentColor">திதி, விரதம், விழா</text>

                            <rect x="250" y="64" width="104" height="54" rx="8" fill="rgba(245,158,11,0.18)" stroke="#f59e0b"/>
                            <text x="302" y="83" text-anchor="middle" font-size="11.5" font-weight="800" fill="#f59e0b">3. காம்யம்</text>
                            <text x="302" y="100" text-anchor="middle" font-size="9.5" fill="currentColor">தர்ம ஆசை, கல்வி</text>
                            <text x="302" y="112" text-anchor="middle" font-size="9.5" fill="currentColor">நேர்த்திக்கடன்</text>

                            <!-- Group 2 -->
                            <rect x="12" y="142" width="355" height="114" rx="14" fill="rgba(239,68,68,0.09)" stroke="#ef4444" stroke-width="2.4"/>
                            <text x="189" y="164" text-anchor="middle" font-size="13.5" font-weight="800" fill="#ef4444">தொகுப்பு 2: எச்சரிக்கை &amp; மனத்தூய்மைக் கர்மாக்கள்</text>
                            <text x="189" y="180" text-anchor="middle" font-size="10.5" fill="currentColor">(Guardrail &amp; Course-Correction Karmas)</text>
                            <rect x="28" y="192" width="152" height="54" rx="8" fill="rgba(239,68,68,0.16)" stroke="#ef4444"/>
                            <text x="104" y="211" text-anchor="middle" font-size="11.5" font-weight="800" fill="#ef4444">4. நிஷித்தம் (வேலி)</text>
                            <text x="104" y="227" text-anchor="middle" font-size="9.5" fill="currentColor">வள்ளலார் 44 பாவம் விலக்கல்</text>
                            <text x="104" y="239" text-anchor="middle" font-size="9.5" fill="currentColor">பொய், வன்முறை, லஞ்சம் தவிர்</text>

                            <rect x="195" y="192" width="156" height="54" rx="8" fill="rgba(6,182,212,0.16)" stroke="#06b6d4"/>
                            <text x="273" y="211" text-anchor="middle" font-size="11.5" font-weight="800" fill="#06b6d4">5. பிராயச்சித்தம் (மருந்து)</text>
                            <text x="273" y="227" text-anchor="middle" font-size="9.5" fill="currentColor">தவறு உணர்ந்து மரம் நடுதல்</text>
                            <text x="273" y="239" text-anchor="middle" font-size="9.5" fill="currentColor">அன்னதானம், விரதம், மன்னிப்பு</text>

                            <!-- Converging Arrows -->
                            <path d="M368 72 L462 124" stroke="#8b5cf6" stroke-width="3" marker-end="url(#arrFlow)"/>
                            <path d="M368 198 L462 146" stroke="#8b5cf6" stroke-width="3" marker-end="url(#arrFlow)"/>
                            <rect x="380" y="120" width="76" height="28" rx="14" fill="#8b5cf6"/>
                            <text x="418" y="138" text-anchor="middle" font-size="10.5" font-weight="800" fill="#fff">தூய நோக்கம்</text>

                            <!-- Final Destination -->
                            <rect x="470" y="34" width="376" height="202" rx="18" fill="rgba(139,92,246,0.16)" stroke="#8b5cf6" stroke-width="3"/>
                            <text x="658" y="68" text-anchor="middle" font-size="13" font-weight="800" fill="#8b5cf6">🏆 இறுதி இலக்கு (FINAL DESTINATION)</text>
                            <text x="658" y="96" text-anchor="middle" font-size="20" font-weight="900" fill="#f59e0b">6. நிஷ்காம்ய கர்மா</text>
                            <text x="658" y="118" text-anchor="middle" font-size="12" font-weight="700" fill="currentColor">Nishkamya Karma Yoga • பலன் பாராத சேவை</text>
                            <line x1="500" y1="132" x2="816" y2="132" stroke="rgba(139,92,246,0.4)" stroke-width="1.5"/>
                            <text x="658" y="154" text-anchor="middle" font-size="11.5" fill="currentColor">✔ “நான் செய்தேன்” என்ற அகந்தை இன்றி 100% செயல்</text>
                            <text x="658" y="176" text-anchor="middle" font-size="11.5" fill="currentColor">✔ பலனை ஈஸ்வரனிடம் சமர்ப்பணம் (ஈஸ்வரார்ப்பணம்)</text>
                            <text x="658" y="198" text-anchor="middle" font-size="11.5" fill="currentColor">✔ எ.கா: குளம் வெட்டல், ஏழைக்கு உணவு, சூழலியல் காத்தல்</text>
                            <text x="658" y="220" text-anchor="middle" font-size="11.5" font-weight="800" fill="#10b981">🕊️ விளைவு: மன அமைதி &amp; கர்ம பந்த விடுதலை!</text>
                        </svg>
                    </div>"""


def svg_yagnam_visual(title, color, boxes):
    # Clean 3-or-4 step inline SVG banner for Yagnam activities
    n = len(boxes)
    w = 780 // n
    parts = [f'<div class="activity-visual-box" style="border-color:{color};"><div class="visual-caption">{title}</div><svg viewBox="0 0 820 120" class="activity-svg" xmlns="http://www.w3.org/2000/svg">']
    for i, (icon, head, sub) in enumerate(boxes):
        x = 14 + i * (w + 10)
        parts.append(f'<rect x="{x}" y="12" width="{w}" height="96" rx="12" fill="rgba(148,163,184,0.08)" stroke="{color}" stroke-width="2"/>')
        parts.append(f'<text x="{x + w/2}" y="40" text-anchor="middle" font-size="22">{icon}</text>')
        parts.append(f'<text x="{x + w/2}" y="66" text-anchor="middle" font-size="12" font-weight="800" fill="{color}">{head}</text>')
        parts.append(f'<text x="{x + w/2}" y="88" text-anchor="middle" font-size="10.5" fill="currentColor">{sub}</text>')
    parts.append('</svg></div>')
    return "".join(parts)


def svg_samskaras_lifecycle():
    return """
                    <div class="activity-visual-box" style="border-color:rgba(59,130,246,0.45);">
                        <div class="visual-caption">🎨 பட விளக்கம்: பிறப்பிற்கு முன் முதல் இறுதி யாத்திரை வரை 16 ஷோடச சம்ஸ்காரப் படிக்கட்டுகள்</div>
                        <svg viewBox="0 0 820 140" class="activity-svg" xmlns="http://www.w3.org/2000/svg">
                            <line x1="60" y1="68" x2="760" y2="68" stroke="#3b82f6" stroke-width="4" stroke-dasharray="6,4"/>
                            <rect x="14" y="20" width="146" height="96" rx="12" fill="rgba(59,130,246,0.14)" stroke="#3b82f6" stroke-width="2"/>
                            <text x="87" y="46" text-anchor="middle" font-size="18">🤰</text>
                            <text x="87" y="68" text-anchor="middle" font-size="11.5" font-weight="800" fill="#3b82f6">1–3 கர்ப்ப காலம்</text>
                            <text x="87" y="88" text-anchor="middle" font-size="10" fill="currentColor">கர்ப்பாதானம் முதல்</text>
                            <text x="87" y="102" text-anchor="middle" font-size="10" fill="currentColor">சீமந்தம் (வளைகாப்பு)</text>

                            <rect x="176" y="20" width="146" height="96" rx="12" fill="rgba(16,185,129,0.14)" stroke="#10b981" stroke-width="2"/>
                            <text x="249" y="46" text-anchor="middle" font-size="18">👶</text>
                            <text x="249" y="68" text-anchor="middle" font-size="11.5" font-weight="800" fill="#10b981">4–9 குழந்தைப் பருவம்</text>
                            <text x="249" y="88" text-anchor="middle" font-size="10" fill="currentColor">நாமகரணம், அன்னம்,</text>
                            <text x="249" y="102" text-anchor="middle" font-size="10" fill="currentColor">முடி, காது குத்துதல்</text>

                            <rect x="338" y="20" width="146" height="96" rx="12" fill="rgba(245,158,11,0.14)" stroke="#f59e0b" stroke-width="2"/>
                            <text x="411" y="46" text-anchor="middle" font-size="18">📚</text>
                            <text x="411" y="68" text-anchor="middle" font-size="11.5" font-weight="800" fill="#f59e0b">10–14 கல்வி &amp; குருகுலம்</text>
                            <text x="411" y="88" text-anchor="middle" font-size="10" fill="currentColor">வித்யாரம்பம், உபநயனம்,</text>
                            <text x="411" y="102" text-anchor="middle" font-size="10" fill="currentColor">வேதம், சமாவர்த்தனம்</text>

                            <rect x="500" y="20" width="146" height="96" rx="12" fill="rgba(139,92,246,0.14)" stroke="#8b5cf6" stroke-width="2"/>
                            <text x="573" y="46" text-anchor="middle" font-size="18">💍</text>
                            <text x="573" y="68" text-anchor="middle" font-size="11.5" font-weight="800" fill="#8b5cf6">15 இல்லறம்</text>
                            <text x="573" y="88" text-anchor="middle" font-size="10" fill="currentColor">விவாஹம் (திருமணம்)</text>
                            <text x="573" y="102" text-anchor="middle" font-size="10" fill="currentColor">அக்னி சாட்சி பந்தம்</text>

                            <rect x="662" y="20" width="144" height="96" rx="12" fill="rgba(6,182,212,0.14)" stroke="#06b6d4" stroke-width="2"/>
                            <text x="734" y="46" text-anchor="middle" font-size="18">🕉️</text>
                            <text x="734" y="68" text-anchor="middle" font-size="11.5" font-weight="800" fill="#06b6d4">16 இறுதிப் பயணம்</text>
                            <text x="734" y="88" text-anchor="middle" font-size="10" fill="currentColor">அந்த்யேஷ்டி</text>
                            <text x="734" y="102" text-anchor="middle" font-size="10" fill="currentColor">ஆன்ம சாந்தி சடங்கு</text>
                        </svg>
                    </div>"""


def svg_kamya_filter():
    return """
                    <div class="activity-visual-box" style="border-color:rgba(245,158,11,0.45);">
                        <div class="visual-caption">🎨 பட விளக்கம்: காம்ய கர்ம தர்ம வடிப்பான் — ஆசையை அறவழியில் பரிசோதித்து இறையருளால் உயர்த்துதல்</div>
                        <svg viewBox="0 0 820 130" class="activity-svg" xmlns="http://www.w3.org/2000/svg">
                            <rect x="14" y="22" width="180" height="86" rx="12" fill="rgba(245,158,11,0.14)" stroke="#f59e0b" stroke-width="2"/>
                            <text x="104" y="50" text-anchor="middle" font-size="13" font-weight="800" fill="#f59e0b">🎯 தனிப்பட்ட விருப்பம்</text>
                            <text x="104" y="72" text-anchor="middle" font-size="11" fill="currentColor">கல்வி, வேலை, வீடு,</text>
                            <text x="104" y="90" text-anchor="middle" font-size="11" fill="currentColor">நல்ல ஆரோக்கியம்</text>

                            <text x="218" y="72" text-anchor="middle" font-size="22" fill="#f59e0b">➔</text>

                            <rect x="240" y="14" width="290" height="102" rx="12" fill="rgba(16,185,129,0.12)" stroke="#10b981" stroke-width="2.2"/>
                            <text x="385" y="38" text-anchor="middle" font-size="12.5" font-weight="800" fill="#10b981">🔍 3 தர்ம வடிப்பான்கள் (Dharma Filter)</text>
                            <text x="385" y="60" text-anchor="middle" font-size="11" fill="currentColor">1. நேர்மையான உழைப்பா? (Honest Effort)</text>
                            <text x="385" y="80" text-anchor="middle" font-size="11" fill="currentColor">2. பிறருக்குத் தீங்கில்லையா? (No Harm)</text>
                            <text x="385" y="100" text-anchor="middle" font-size="11" fill="currentColor">3. நிறைவேறினால் தானம் உண்டா? (Sharing)</text>

                            <text x="554" y="72" text-anchor="middle" font-size="22" fill="#8b5cf6">➔</text>

                            <rect x="576" y="22" width="230" height="86" rx="12" fill="rgba(139,92,246,0.14)" stroke="#8b5cf6" stroke-width="2"/>
                            <text x="691" y="50" text-anchor="middle" font-size="13" font-weight="800" fill="#8b5cf6">✨ தர்ம காம்யம் + நன்றி</text>
                            <text x="691" y="72" text-anchor="middle" font-size="11" fill="currentColor">தன்னம்பிக்கை வளர்ச்சி &amp;</text>
                            <text x="691" y="90" text-anchor="middle" font-size="11" fill="currentColor">அன்னதானம் / பகிர்வு</text>
                        </svg>
                    </div>"""


def svg_vallalar_prayaschitta():
    return """
                    <div class="activity-visual-box" style="border-color:rgba(239,68,68,0.45);">
                        <div class="visual-caption">🎨 பட விளக்கம்: வள்ளலாரின் 44 பாவக் கண்ணாடி ➔ மன வருத்தம் ➔ ஆக்கபூர்வ பசுமை &amp; தர்மப் பிராயச்சித்தம்</div>
                        <svg viewBox="0 0 820 130" class="activity-svg" xmlns="http://www.w3.org/2000/svg">
                            <rect x="14" y="18" width="236" height="94" rx="12" fill="rgba(239,68,68,0.12)" stroke="#ef4444" stroke-width="2.2"/>
                            <text x="132" y="44" text-anchor="middle" font-size="13" font-weight="800" fill="#ef4444">🪞 வள்ளலார் கண்ணாடி (நிஷித்தம்)</text>
                            <text x="132" y="66" text-anchor="middle" font-size="11" fill="currentColor">44 மனுமுறைப் பாவங்களை</text>
                            <text x="132" y="84" text-anchor="middle" font-size="11" fill="currentColor">மனதில் சோதித்து விலக்குதல்</text>

                            <text x="272" y="70" text-anchor="middle" font-size="22" fill="#f59e0b">➔</text>

                            <rect x="294" y="18" width="220" height="94" rx="12" fill="rgba(245,158,11,0.12)" stroke="#f59e0b" stroke-width="2.2"/>
                            <text x="404" y="44" text-anchor="middle" font-size="13" font-weight="800" fill="#f59e0b">💔 உள்ளூர உணர்தல்</text>
                            <text x="404" y="66" text-anchor="middle" font-size="11" fill="currentColor">“தெரிந்தோ தெரியாமலோ செய்த</text>
                            <text x="404" y="84" text-anchor="middle" font-size="11" fill="currentColor">தவறுக்கு மன்னிப்பு வேண்டுகிறேன்”</text>

                            <text x="536" y="70" text-anchor="middle" font-size="22" fill="#06b6d4">➔</text>

                            <rect x="558" y="18" width="248" height="94" rx="12" fill="rgba(6,182,212,0.14)" stroke="#06b6d4" stroke-width="2.2"/>
                            <text x="682" y="44" text-anchor="middle" font-size="13" font-weight="800" fill="#06b6d4">🌱 ஆக்கபூர்வ பிராயச்சித்தம்</text>
                            <text x="682" y="66" text-anchor="middle" font-size="11" fill="currentColor">மரம் நடுதல் • குளம் வெட்டுதல்</text>
                            <text x="682" y="84" text-anchor="middle" font-size="11" fill="currentColor">பசித்தோர்க்கு உணவு • தானம்</text>
                        </svg>
                    </div>"""


def svg_rice_chain_and_balloon():
    return """
                    <div class="activity-visual-box" style="border-color:rgba(245,158,11,0.45);">
                        <div class="visual-caption">🎨 பட விளக்கம்: “நான் தனியாகச் செய்தேன்” என்பது ஏன் தவறு? 16 பிரபஞ்ச &amp; மனித இணைப்புகள்!</div>
                        <svg viewBox="0 0 820 135" class="activity-svg" xmlns="http://www.w3.org/2000/svg">
                            <rect x="16" y="20" width="230" height="94" rx="12" fill="rgba(16,185,129,0.12)" stroke="#10b981" stroke-width="2"/>
                            <text x="131" y="46" text-anchor="middle" font-size="12.5" font-weight="800" fill="#10b981">🌍 இயற்கைச் சக்திகள் (1-5)</text>
                            <text x="131" y="68" text-anchor="middle" font-size="11" fill="currentColor">மண் • சூரியன் • மழை</text>
                            <text x="131" y="88" text-anchor="middle" font-size="11" fill="currentColor">மண்புழு • உழவுப் பசு/காளை</text>

                            <rect x="266" y="20" width="260" height="94" rx="12" fill="rgba(59,130,246,0.12)" stroke="#3b82f6" stroke-width="2"/>
                            <text x="396" y="46" text-anchor="middle" font-size="12.5" font-weight="800" fill="#3b82f6">🤝 சமுதாய மனிதர்கள் (6-16)</text>
                            <text x="396" y="68" text-anchor="middle" font-size="11" fill="currentColor">உழவர் • பொறியாளர் • சாக்கு • லாரி</text>
                            <text x="396" y="88" text-anchor="middle" font-size="11" fill="currentColor">மண்டி • கடை • உப்பு • எரிவாயு • சமையல்</text>

                            <text x="546" y="72" text-anchor="middle" font-size="22" fill="#f59e0b">➔</text>

                            <rect x="568" y="16" width="238" height="102" rx="14" fill="rgba(245,158,11,0.16)" stroke="#f59e0b" stroke-width="2.4"/>
                            <text x="687" y="44" text-anchor="middle" font-size="13" font-weight="800" fill="#f59e0b">🍚 ஒரு பிடி சோறு = கூட்டு அருள்</text>
                            <text x="687" y="68" text-anchor="middle" font-size="11" fill="currentColor">1 இணைப்பு அறுந்தாலும் சோறு இல்லை!</text>
                            <text x="687" y="88" text-anchor="middle" font-size="11" font-weight="800" fill="#ef4444">∴ “நான் மட்டுமே” என்பது மாயை!</text>
                            <text x="687" y="106" text-anchor="middle" font-size="10.5" font-weight="800" fill="#8b5cf6">➔ நிஷ்காம்ய சமர்ப்பணமே உண்மை!</text>
                        </svg>
                    </div>"""


def svg_ego_balloon():
    return """
                    <div class="activity-visual-box" style="border-color:rgba(239,68,68,0.45);">
                        <div class="visual-caption">🎨 பட விளக்கம்: இறுக்கிய கையைத் திறந்தால்தான் பிறருக்குச் சேவை செய்ய முடியும் (ஈஸ்வர சமர்ப்பணம்)</div>
                        <svg viewBox="0 0 820 120" class="activity-svg" xmlns="http://www.w3.org/2000/svg">
                            <rect x="20" y="16" width="240" height="88" rx="12" fill="rgba(239,68,68,0.12)" stroke="#ef4444" stroke-width="2"/>
                            <text x="140" y="44" text-anchor="middle" font-size="13" font-weight="800" fill="#ef4444">✊ அடைபட்ட கை (பந்தம்)</text>
                            <text x="140" y="66" text-anchor="middle" font-size="11" fill="currentColor">“நான் செய்தேன், பாராட்டு வேண்டும்”</text>
                            <text x="140" y="84" text-anchor="middle" font-size="10.5" fill="currentColor">பலூனைப் பிடித்திருப்பதால் சேவைக்கு வழியில்லை</text>

                            <text x="290" y="66" text-anchor="middle" font-size="22" fill="#f59e0b">➔</text>

                            <rect x="320" y="16" width="210" height="88" rx="12" fill="rgba(245,158,11,0.12)" stroke="#f59e0b" stroke-width="2"/>
                            <text x="425" y="44" text-anchor="middle" font-size="13" font-weight="800" fill="#f59e0b">🎈 ஈஸ்வர அர்ப்பணம்</text>
                            <text x="425" y="66" text-anchor="middle" font-size="11" fill="currentColor">அகந்தை &amp; எதிர்பார்ப்பை</text>
                            <text x="425" y="84" text-anchor="middle" font-size="11" fill="currentColor">குலதெய்வம் / இறைவனிடம் விடுதல்</text>

                            <text x="560" y="66" text-anchor="middle" font-size="22" fill="#10b981">➔</text>

                            <rect x="590" y="16" width="210" height="88" rx="12" fill="rgba(16,185,129,0.14)" stroke="#10b981" stroke-width="2.2"/>
                            <text x="695" y="44" text-anchor="middle" font-size="13" font-weight="800" fill="#10b981">🤲 திறந்த சேவைக் கரங்கள்</text>
                            <text x="695" y="66" text-anchor="middle" font-size="11" fill="currentColor">பயமின்றி, மன அழுத்தமின்றி</text>
                            <text x="695" y="84" text-anchor="middle" font-size="11" font-weight="800" fill="#10b981">உலகுக்கு ஆனந்தச் சேவை!</text>
                        </svg>
                    </div>"""


def svg_final_pledge_ancestors():
    return """
                    <div class="activity-visual-box" style="border-color:rgba(139,92,246,0.45);">
                        <div class="visual-caption">🎨 பட விளக்கம்: “என்னால் என்ன செய்ய முடியும்?” — நம் முன்னோர்களின் வழியில் கூடிச் சிந்தித்து, தூய நோக்கோடு இறைவனிடம் சரணடைதல்</div>
                        <svg viewBox="0 0 820 125" class="activity-svg" xmlns="http://www.w3.org/2000/svg">
                            <rect x="14" y="16" width="246" height="92" rx="12" fill="rgba(245,158,11,0.12)" stroke="#f59e0b" stroke-width="2"/>
                            <text x="137" y="42" text-anchor="middle" font-size="12.5" font-weight="800" fill="#f59e0b">🏛️ 1. முன்னோர் வழி கூட்டுச் சிந்தனை</text>
                            <text x="137" y="64" text-anchor="middle" font-size="11" fill="currentColor">இங்கு நாம் கூடித் தர்மத்தை</text>
                            <text x="137" y="84" text-anchor="middle" font-size="11" fill="currentColor">விவாதிப்பதே பெரிய அறப்பணி!</text>

                            <text x="278" y="68" text-anchor="middle" font-size="20" fill="#8b5cf6">➔</text>

                            <rect x="296" y="16" width="246" height="92" rx="12" fill="rgba(16,185,129,0.12)" stroke="#10b981" stroke-width="2"/>
                            <text x="419" y="42" text-anchor="middle" font-size="12.5" font-weight="800" fill="#10b981">💪 2. இயன்ற சிறந்த பங்களிப்பு</text>
                            <text x="419" y="64" text-anchor="middle" font-size="11" fill="currentColor">நம்மால் முடிந்ததை நேர்மையாகவும்</text>
                            <text x="419" y="84" text-anchor="middle" font-size="11" fill="currentColor">தூய மன நோக்கோடும் செய்தல்</text>

                            <text x="560" y="68" text-anchor="middle" font-size="20" fill="#8b5cf6">➔</text>

                            <rect x="578" y="16" width="228" height="92" rx="12" fill="rgba(139,92,246,0.16)" stroke="#8b5cf6" stroke-width="2.2"/>
                            <text x="692" y="42" text-anchor="middle" font-size="12.5" font-weight="800" fill="#8b5cf6">🙏 3. இறைவனிடம் சரணாகதி</text>
                            <text x="692" y="64" text-anchor="middle" font-size="11" fill="currentColor">செயலை விட மன நோக்கமே உயர்ந்தது!</text>
                            <text x="692" y="84" text-anchor="middle" font-size="11" font-weight="800" fill="#8b5cf6">பலனை ஈஸ்வரனிடம் ஒப்படைத்தல்</text>
                        </svg>
                    </div>"""


def svg_activity_7_1_summary_wheel():
    return """
                    <div class="activity-visual-box" style="border-color:rgba(6,182,212,0.45);">
                        <div class="visual-caption">🎨 பட விளக்கம்: 12 வாழ்க்கைச் சூழல் தொகுப்புச் சோதனை — 6 கர்மாக்களின் விரைவு அடையாளக் குறியீடு</div>
                        <svg viewBox="0 0 820 115" class="activity-svg" xmlns="http://www.w3.org/2000/svg">
                            <rect x="10" y="14" width="126" height="86" rx="10" fill="rgba(16,185,129,0.14)" stroke="#10b981" stroke-width="2"/>
                            <text x="73" y="40" text-anchor="middle" font-size="12" font-weight="800" fill="#10b981">1. நித்யம்</text>
                            <text x="73" y="60" text-anchor="middle" font-size="10" fill="currentColor">தினசரி கடமை</text>
                            <text x="73" y="78" text-anchor="middle" font-size="10" fill="currentColor">5 மகா யக்ஞம்</text>

                            <rect x="145" y="14" width="126" height="86" rx="10" fill="rgba(59,130,246,0.14)" stroke="#3b82f6" stroke-width="2"/>
                            <text x="208" y="40" text-anchor="middle" font-size="12" font-weight="800" fill="#3b82f6">2. நைமித்திகம்</text>
                            <text x="208" y="60" text-anchor="middle" font-size="10" fill="currentColor">திதி, பண்டிகை</text>
                            <text x="208" y="78" text-anchor="middle" font-size="10" fill="currentColor">16 சம்ஸ்காரம்</text>

                            <rect x="280" y="14" width="126" height="86" rx="10" fill="rgba(245,158,11,0.14)" stroke="#f59e0b" stroke-width="2"/>
                            <text x="343" y="40" text-anchor="middle" font-size="12" font-weight="800" fill="#f59e0b">3. காம்யம்</text>
                            <text x="343" y="60" text-anchor="middle" font-size="10" fill="currentColor">தர்ம ஆசை</text>
                            <text x="343" y="78" text-anchor="middle" font-size="10" fill="currentColor">பலன் நோக்கம்</text>

                            <rect x="415" y="14" width="126" height="86" rx="10" fill="rgba(239,68,68,0.14)" stroke="#ef4444" stroke-width="2"/>
                            <text x="478" y="40" text-anchor="middle" font-size="12" font-weight="800" fill="#ef4444">4. நிஷித்தம்</text>
                            <text x="478" y="60" text-anchor="middle" font-size="10" fill="currentColor">வள்ளலார் 44</text>
                            <text x="478" y="78" text-anchor="middle" font-size="10" fill="currentColor">பாவம் விலக்கல்</text>

                            <rect x="550" y="14" width="126" height="86" rx="10" fill="rgba(6,182,212,0.14)" stroke="#06b6d4" stroke-width="2"/>
                            <text x="613" y="40" text-anchor="middle" font-size="12" font-weight="800" fill="#06b6d4">5. பிராயச்சித்தம்</text>
                            <text x="613" y="60" text-anchor="middle" font-size="10" fill="currentColor">மரம், விரதம்</text>
                            <text x="613" y="78" text-anchor="middle" font-size="10" fill="currentColor">ஆக்கப் பரிகாரம்</text>

                            <rect x="685" y="14" width="126" height="86" rx="10" fill="rgba(139,92,246,0.18)" stroke="#8b5cf6" stroke-width="2.4"/>
                            <text x="748" y="40" text-anchor="middle" font-size="12" font-weight="800" fill="#8b5cf6">6. நிஷ்காம்யம்</text>
                            <text x="748" y="60" text-anchor="middle" font-size="10" fill="currentColor">பலன் எதிர்பாரா</text>
                            <text x="748" y="78" text-anchor="middle" font-size="10" font-weight="800" fill="#8b5cf6">ஈஸ்வர அர்ப்பணம்</text>
                        </svg>
                    </div>"""


def build_html(rishis, printable_mode=False, base_prefix=""):
    rishi_page1_rows = generate_rishi_rows(rishis[:25])
    rishi_page2_rows = generate_rishi_rows(rishis[25:])
    samskaras_html = generate_samskaras_grid()
    vallalar_rows_html = generate_vallalar_rows()
    rishis_json_str = json.dumps(rishis, ensure_ascii=False)

    body_class = ' class="light-theme printable-edition"' if printable_mode else ''
    page_title = (
        "அச்சுப் பதிப்பு (V1) — அறம் கர்ம யோகம் 5 மணி நேரப் பயிற்சிப் பட்டறை"
        if printable_mode
        else "அறம் கர்ம யோகம் (V1) — 5 மணி நேர மறுசீரமைக்கப்பட்ட பயிற்சிப் பட்டறை வழிகாட்டி"
    )

    printable_banner = ""
    if printable_mode:
        printable_banner = f"""
    <div class="print-edition-bar no-print">
        <div class="container" style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:10px;">
            <div>
                <strong style="color:#b45309; font-size:1rem;">🖨️ அச்சுப் பதிப்பு V1 (Print-Ready Edition — Light Theme)</strong>
                <span style="font-size:0.84rem; color:#475569; display:block;">A4 தாளில் தெளிவாக அச்சிடவும் PDF ஆக சேமிக்கவும் ஏற்ற வடிவமைப்பு (50 ரிஷிகள் — 2 பக்கங்கள் Front &amp; Back).</span>
            </div>
            <div style="display:flex; gap:8px; flex-wrap:wrap;">
                <a href="{base_prefix}AgendaAndTeachingShort-V1.html" class="btn-nav"><i data-lucide="arrow-left" style="width:15px; height:15px;"></i> ஊடாடும் V1 பதிப்பு</a>
                <button class="btn-nav" onclick="printOnlySection('agenda')" style="border-color:#f59e0b; color:#b45309;"><i data-lucide="calendar-check" style="width:15px; height:15px;"></i> 1-பக்க அட்டவணை மட்டும்</button>
                <button class="btn-nav" onclick="printOnlySection('annexures')" style="border-color:#8b5cf6; color:#6d28d9;"><i data-lucide="paperclip" style="width:15px; height:15px;"></i> அனுபந்தங்கள் மட்டும்</button>
                <button class="btn-nav" onclick="printOnlySection('rishi-2page')" style="border-color:#ec4899; color:#be185d;"><i data-lucide="scroll" style="width:15px; height:15px;"></i> 50 ரிஷிகள் (2 பக்கம் Front/Back)</button>
                <button class="btn-nav" onclick="printOnlySection('takeaway')" style="border-color:#10b981; color:#047857;"><i data-lucide="file-check" style="width:15px; height:15px;"></i> 1-பக்க கையேடு மட்டும்</button>
                <button class="btn-nav btn-nav-primary" onclick="printAll()"><i data-lucide="printer" style="width:15px; height:15px;"></i> முழுப் பக்கத்தையும் அச்சிடுக</button>
            </div>
        </div>
    </div>
"""

    css_text = """
        :root {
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
        }

        body.light-theme {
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
        }

        * { margin: 0; padding: 0; box-sizing: border-box; }
        html { scroll-behavior: smooth; }
        body {
            font-family: var(--font-tamil);
            background-color: var(--bg-base);
            color: var(--text-main);
            line-height: 1.75;
            -webkit-font-smoothing: antialiased;
            transition: background-color 0.3s ease, color 0.3s ease;
        }
        .container { max-width: 1320px; margin: 0 auto; padding: 0 24px; }

        /* Print Edition Top Bar */
        .print-edition-bar {
            background: #fef3c7; border-bottom: 2px solid #f59e0b;
            padding: 12px 0; position: sticky; top: 0; z-index: 1010;
        }
        body.printable-edition .navbar,
        body.printable-edition .sticky-agenda-wrap,
        body.printable-edition .timer-strip { display: none; }

        /* Navbar */
        .navbar {
            position: sticky; top: 0; z-index: 1000;
            background: rgba(15, 20, 31, 0.94); backdrop-filter: blur(16px);
            border-bottom: 1px solid var(--border-color); padding: 12px 0;
        }
        body.light-theme .navbar { background: rgba(255, 255, 255, 0.95); }
        .navbar-inner { display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap; }
        .brand { display: flex; align-items: center; gap: 12px; text-decoration: none; color: var(--text-main); }
        .brand-logo {
            width: 48px; height: 48px; border-radius: 12px;
            background: linear-gradient(135deg, #f59e0b, #b45309);
            display: flex; align-items: center; justify-content: center;
            color: #fff; box-shadow: 0 4px 16px var(--saffron-glow); flex-shrink: 0;
        }
        .brand-text h1 { font-family: var(--font-heading); font-size: 1.08rem; font-weight: 800; line-height: 1.25; }
        .brand-text p { font-size: 0.72rem; color: var(--saffron-primary); font-weight: 700; }
        .nav-actions { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
        .btn-nav {
            display: inline-flex; align-items: center; gap: 6px; padding: 8px 12px;
            border-radius: var(--radius-sm); font-size: 0.8rem; font-weight: 700;
            text-decoration: none; cursor: pointer; transition: all 0.2s ease;
            border: 1px solid var(--border-color); background: var(--bg-surface); color: var(--text-main);
        }
        .btn-nav:hover { border-color: var(--saffron-primary); color: var(--saffron-primary); transform: translateY(-1px); }
        .btn-nav-primary { background: linear-gradient(135deg, #f59e0b, #d97706); color: #000; border-color: var(--saffron-primary); font-weight: 800; }
        .btn-nav-primary:hover { background: #d97706; color: #000; }

        /* Hero */
        .hero {
            background: radial-gradient(circle at top center, rgba(245,158,11,0.16), transparent 60%);
            padding: 36px 0 28px 0; text-align: center; border-bottom: 1px solid var(--border-color);
        }
        .hero-badge-wrap { display: flex; justify-content: center; gap: 10px; flex-wrap: wrap; margin-bottom: 16px; }
        .hero-badge {
            display: inline-flex; align-items: center; gap: 6px; padding: 5px 14px;
            border-radius: 999px; font-size: 0.78rem; font-weight: 800;
            background: rgba(245,158,11,0.12); color: var(--saffron-primary);
            border: 1px solid rgba(245,158,11,0.35);
        }
        .hero-title { font-family: var(--font-heading); font-size: 2.25rem; font-weight: 900; line-height: 1.25; margin-bottom: 12px; }
        .hero-title span { color: var(--saffron-primary); }
        .hero-quote { max-width: 960px; margin: 0 auto 24px auto; font-size: 1rem; color: var(--text-muted); line-height: 1.75; }

        /* Master Agenda Table */
        .agenda-table-card {
            background: var(--bg-surface); border: 2px solid rgba(245,158,11,0.35);
            border-radius: var(--radius-lg); padding: 22px; text-align: left;
            box-shadow: var(--shadow-lg); margin-top: 12px;
        }
        .agenda-table-header-wrap {
            display: flex; align-items: center; justify-content: space-between;
            flex-wrap: wrap; gap: 12px; margin-bottom: 16px;
        }
        .agenda-table-title {
            display: flex; align-items: center; gap: 10px; font-family: var(--font-heading);
            font-size: 1.25rem; font-weight: 800; color: var(--saffron-primary);
        }
        .agenda-master-table-wrap { overflow-x: auto; border-radius: var(--radius-md); border: 1px solid var(--border-color); }
        .agenda-master-table { width: 100%; border-collapse: collapse; font-size: 0.88rem; }
        .agenda-master-table th {
            background: var(--bg-card); color: var(--saffron-primary); font-family: var(--font-heading);
            font-weight: 800; padding: 12px 14px; text-align: left; border-bottom: 2px solid var(--border-color);
        }
        .agenda-master-table td { padding: 14px; border-bottom: 1px solid var(--border-color); vertical-align: top; }
        .agenda-master-table tr:last-child td { border-bottom: none; }
        .col-title { width: 24%; }
        .col-brief { width: 38%; }
        .col-activities { width: 38%; }
        .session-badge-tag {
            display: inline-block; padding: 3px 9px; border-radius: 6px; font-size: 0.72rem;
            font-weight: 800; background: rgba(245,158,11,0.14); color: var(--saffron-primary);
            border: 1px solid rgba(245,158,11,0.35); margin-bottom: 4px;
        }
        .time-pill-tag {
            display: inline-flex; align-items: center; gap: 4px; padding: 2px 8px;
            border-radius: 999px; font-size: 0.72rem; font-weight: 700;
            background: rgba(59,130,246,0.12); color: #3b82f6; border: 1px solid rgba(59,130,246,0.3);
            margin-bottom: 4px;
        }
        .annex-ref-pill {
            display: inline-flex; align-items: center; gap: 4px; padding: 2px 8px;
            border-radius: 6px; font-size: 0.74rem; font-weight: 700; text-decoration: none;
            background: rgba(139,92,246,0.14); color: #8b5cf6; border: 1px solid rgba(139,92,246,0.35);
            margin-top: 4px;
        }
        .annex-ref-pill:hover { background: #8b5cf6; color: #fff; }
        .activity-bullet { position: relative; padding-left: 16px; margin-bottom: 8px; font-size: 0.84rem; }
        .activity-bullet::before { content: "▸"; position: absolute; left: 0; color: var(--saffron-primary); font-weight: 900; }

        /* Timer & Sticky Agenda Bar */
        .timer-strip {
            background: var(--bg-surface); border-bottom: 1px solid var(--border-color); padding: 10px 0;
        }
        .timer-inner { display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 12px; }
        .clock-box { display: flex; align-items: center; gap: 10px; font-family: var(--font-heading); font-weight: 800; }
        .clock-time { font-size: 1.35rem; color: var(--saffron-primary); letter-spacing: 1px; }
        .btn-timer {
            display: inline-flex; align-items: center; gap: 6px; padding: 6px 12px;
            border-radius: var(--radius-sm); border: 1px solid var(--border-color);
            background: var(--bg-card); color: var(--text-main); font-size: 0.8rem; font-weight: 700;
            cursor: pointer; text-decoration: none; transition: all 0.2s;
        }
        .btn-timer:hover { border-color: var(--saffron-primary); color: var(--saffron-primary); }
        .btn-timer-primary { background: linear-gradient(135deg, #f59e0b, #d97706); color: #000; border-color: var(--saffron-primary); font-weight: 800; }

        .sticky-agenda-wrap {
            position: sticky; top: 73px; z-index: 950;
            background: rgba(15,20,31,0.95); backdrop-filter: blur(12px);
            border-bottom: 1px solid var(--border-color); padding: 10px 0;
        }
        body.light-theme .sticky-agenda-wrap { background: rgba(255,255,255,0.95); }
        .agenda-cards-grid-7 { display: grid; grid-template-columns: repeat(7, 1fr); gap: 8px; }
        .agenda-card-btn {
            background: var(--bg-card); border: 1px solid var(--border-color); border-radius: var(--radius-sm);
            padding: 7px 9px; text-decoration: none; color: var(--text-main);
            display: flex; flex-direction: column; gap: 3px; transition: all 0.2s ease;
        }
        .agenda-card-btn:hover, .agenda-card-btn.active {
            border-color: var(--saffron-primary); background: var(--bg-card-hover); transform: translateY(-2px);
        }
        .agenda-card-btn.active { border-left: 4px solid var(--saffron-primary); }
        .agenda-card-btn .top-row { display: flex; align-items: center; justify-content: space-between; }
        .agenda-card-btn .hour-tag { font-size: 0.68rem; font-weight: 800; color: var(--saffron-primary); }
        .agenda-card-btn .dur-tag { font-size: 0.66rem; color: var(--text-dim); font-weight: 700; }
        .agenda-card-btn .topic-name { font-family: var(--font-heading); font-size: 0.78rem; font-weight: 800; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
        .agenda-card-btn .activity-peek { font-size: 0.67rem; color: var(--text-muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }

        /* Section Block */
        .section-block { padding: 48px 0 36px 0; border-bottom: 1px solid var(--border-color); }
        .section-title-wrap { margin-bottom: 24px; }
        .section-badge {
            display: inline-flex; align-items: center; gap: 8px;
            background: rgba(245, 158, 11, 0.12); color: var(--saffron-primary);
            border: 1px solid rgba(245, 158, 11, 0.35); padding: 5px 14px; border-radius: 999px;
            font-size: 0.8rem; font-weight: 800; margin-bottom: 10px;
        }
        .section-heading { font-family: var(--font-heading); font-size: 1.78rem; font-weight: 800; line-height: 1.3; margin-bottom: 8px; }
        .section-lead { font-size: 1rem; color: var(--text-muted); max-width: 1000px; line-height: 1.72; }

        /* Grids & Cards */
        .card-grid-2 { display: grid; grid-template-columns: repeat(2, 1fr); gap: 20px; margin-top: 18px; }
        .card-grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; margin-top: 18px; }
        .card-grid-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin-top: 18px; }
        .base-card {
            background: var(--bg-card); border: 1px solid var(--border-color);
            border-radius: var(--radius-md); padding: 18px; transition: all 0.25s ease;
        }
        .base-card:hover { border-color: rgba(245, 158, 11, 0.4); transform: translateY(-2px); box-shadow: var(--shadow-md); }

        /* Activity Card with Distinct Color Boundary */
        .activity-card-large {
            background: var(--bg-surface);
            border: 2.5px solid var(--act-color, #f59e0b);
            border-left-width: 10px;
            border-radius: var(--radius-lg);
            padding: 24px;
            margin: 24px 0;
            position: relative;
            box-shadow: var(--shadow-md);
        }
        .act-theme-amber { --act-color: #f59e0b; background: linear-gradient(180deg, rgba(245,158,11,0.06), transparent 160px), var(--bg-surface); }
        .act-theme-violet { --act-color: #8b5cf6; background: linear-gradient(180deg, rgba(139,92,246,0.06), transparent 160px), var(--bg-surface); }
        .act-theme-blue { --act-color: #3b82f6; background: linear-gradient(180deg, rgba(59,130,246,0.06), transparent 160px), var(--bg-surface); }
        .act-theme-emerald { --act-color: #10b981; background: linear-gradient(180deg, rgba(16,185,129,0.06), transparent 160px), var(--bg-surface); }
        .act-theme-cyan { --act-color: #06b6d4; background: linear-gradient(180deg, rgba(6,182,212,0.06), transparent 160px), var(--bg-surface); }
        .act-theme-crimson { --act-color: #ef4444; background: linear-gradient(180deg, rgba(239,68,68,0.06), transparent 160px), var(--bg-surface); }
        .act-theme-pink { --act-color: #ec4899; background: linear-gradient(180deg, rgba(236,72,153,0.06), transparent 160px), var(--bg-surface); }

        .activity-header {
            display: flex; align-items: center; justify-content: space-between;
            flex-wrap: wrap; gap: 12px; margin-bottom: 14px;
            border-bottom: 1.5px solid var(--border-color); padding-bottom: 12px;
        }
        .activity-title { font-family: var(--font-heading); font-size: 1.28rem; font-weight: 800; display: flex; align-items: center; gap: 10px; }
        .activity-meta { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
        .badge-pill { padding: 4px 12px; border-radius: 999px; font-size: 0.76rem; font-weight: 800; display: inline-flex; align-items: center; gap: 5px; }

        /* Activity Visual Box & Takeaway Summary Box */
        .activity-visual-box {
            background: var(--bg-card); border: 1.5px dashed rgba(245,158,11,0.45);
            border-radius: var(--radius-md); padding: 14px 16px; margin: 14px 0;
        }
        .visual-caption {
            font-size: 0.84rem; font-weight: 800; color: var(--saffron-primary);
            margin-bottom: 10px; text-align: center;
        }
        .activity-svg { width: 100%; max-width: 860px; height: auto; display: block; margin: 0 auto; color: var(--text-main); }

        .activity-takeaway-box {
            background: linear-gradient(135deg, rgba(16,185,129,0.12), rgba(59,130,246,0.08));
            border: 2px solid #10b981; border-radius: var(--radius-md);
            padding: 14px 18px; margin-top: 16px; font-size: 0.92rem; line-height: 1.65;
        }
        .activity-takeaway-box .takeaway-label {
            display: inline-block; background: #10b981; color: #fff; font-weight: 800;
            font-size: 0.74rem; padding: 2px 10px; border-radius: 999px; margin-bottom: 6px;
            letter-spacing: 0.4px;
        }

        /* Step list & Callouts */
        .step-list { list-style: none; margin: 12px 0; }
        .step-list li { position: relative; padding-left: 32px; margin-bottom: 9px; line-height: 1.65; }
        .step-list li::before {
            content: attr(data-step); position: absolute; left: 0; top: 2px; width: 22px; height: 22px;
            border-radius: 50%; background: rgba(245,158,11,0.15); color: var(--saffron-primary);
            border: 1px solid var(--saffron-primary); font-size: 0.75rem; font-weight: 800;
            display: flex; align-items: center; justify-content: center;
        }
        .quote-callout {
            background: rgba(245,158,11,0.08); border-left: 4px solid var(--saffron-primary);
            border-radius: 0 var(--radius-sm) var(--radius-sm) 0; padding: 15px 18px; margin: 14px 0;
        }
        .debrief-box {
            background: rgba(16,185,129,0.08); border: 1px solid rgba(16,185,129,0.3);
            border-radius: var(--radius-md); padding: 15px 18px; margin-top: 14px;
        }
        .debrief-box strong { color: #10b981; }
        .interactive-widget {
            background: var(--bg-surface); border: 1px solid var(--border-color);
            border-radius: var(--radius-md); padding: 20px; margin: 16px 0;
        }

        /* Karma Badges */
        .karma-badge { padding: 3px 10px; border-radius: 999px; font-size: 0.74rem; font-weight: 800; display: inline-block; }
        .b-nitya { background: var(--karma-nitya-bg); color: var(--karma-nitya); border: 1px solid rgba(16,185,129,0.35); }
        .b-naimittika { background: var(--karma-naimittika-bg); color: var(--karma-naimittika); border: 1px solid rgba(59,130,246,0.35); }
        .b-kamya { background: var(--karma-kamya-bg); color: var(--karma-kamya); border: 1px solid rgba(245,158,11,0.35); }
        .b-nishkamya { background: var(--karma-nishkamya-bg); color: var(--karma-nishkamya); border: 1px solid rgba(139,92,246,0.35); }
        .b-prayaschitta { background: var(--karma-prayaschitta-bg); color: var(--karma-prayaschitta); border: 1px solid rgba(6,182,212,0.35); }
        .b-nishiddha { background: var(--karma-nishiddha-bg); color: var(--karma-nishiddha); border: 1px solid rgba(239,68,68,0.35); }

        /* 16 Shodasha Samskaras Grid */
        .samskaras-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px; margin-top: 14px; }
        .samskara-card {
            background: var(--bg-card); border: 1.5px solid var(--border-color);
            border-radius: var(--radius-sm); padding: 12px 14px; display: flex; gap: 12px;
            cursor: pointer; transition: all 0.2s;
        }
        .samskara-card:hover { border-color: #3b82f6; transform: translateY(-1px); }
        .samskara-card.checked { border-color: #10b981; background: rgba(16,185,129,0.1); }
        .samskara-num-badge {
            width: 30px; height: 30px; border-radius: 50%; background: rgba(59,130,246,0.16);
            color: #3b82f6; font-weight: 900; font-size: 0.85rem; display: flex;
            align-items: center; justify-content: center; flex-shrink: 0; border: 1px solid #3b82f6;
        }
        .samskara-check-mark { font-size: 1.15rem; color: #10b981; font-weight: 800; }

        /* Vallalar Table */
        .vallalar-filter-bar { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 12px; }
        .btn-v-filter {
            padding: 6px 12px; border-radius: 999px; border: 1px solid var(--border-color);
            background: var(--bg-card); color: var(--text-main); font-size: 0.78rem; font-weight: 700; cursor: pointer;
        }
        .btn-v-filter.active, .btn-v-filter:hover { background: #ef4444; color: #fff; border-color: #ef4444; }
        .vallalar-table-wrap { max-height: 360px; overflow-y: auto; border: 1px solid var(--border-color); border-radius: var(--radius-sm); }
        .vallalar-table { width: 100%; border-collapse: collapse; font-size: 0.84rem; }
        .vallalar-table th {
            position: sticky; top: 0; background: var(--bg-card); color: #ef4444;
            padding: 10px; text-align: left; border-bottom: 2px solid var(--border-color); z-index: 2;
        }
        .vallalar-table td { padding: 8px 10px; border-bottom: 1px solid var(--border-color); }

        /* Meditation Timer */
        .meditation-timer-box {
            text-align: center; padding: 20px;
            background: radial-gradient(circle at center, rgba(139,92,246,0.15), transparent 70%);
            border: 2px dashed rgba(139,92,246,0.45); border-radius: var(--radius-lg); margin: 14px 0;
        }
        .meditation-countdown { font-family: var(--font-heading); font-size: 3.2rem; font-weight: 900; color: #8b5cf6; margin: 6px 0; }

        /* Rice Chain */
        .rice-chain-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; margin: 14px 0; }
        .rice-chain-node {
            background: var(--bg-card); border: 1px solid var(--border-color); border-radius: var(--radius-sm);
            padding: 10px; font-size: 0.82rem; display: flex; align-items: center; gap: 8px; cursor: pointer; transition: all 0.2s;
        }
        .rice-chain-node:hover { border-color: var(--saffron-primary); }
        .rice-chain-node.broken { border-color: #ef4444; background: rgba(239,68,68,0.15); text-decoration: line-through; opacity: 0.6; }

        /* Star Board */
        .star-board-wrap { background: var(--bg-card); border: 1px solid var(--border-color); border-radius: var(--radius-md); padding: 18px; margin: 16px 0; }
        .star-columns-grid { display: grid; grid-template-columns: repeat(5, 1fr); gap: 10px; margin: 12px 0; }
        .star-col { background: var(--bg-surface); border: 1px solid var(--border-color); border-radius: var(--radius-sm); padding: 12px 8px; text-align: center; display: flex; flex-direction: column; gap: 6px; }
        .star-col-title { font-weight: 800; font-size: 0.92rem; color: var(--saffron-primary); }
        .star-count-display { font-size: 1.4rem; font-weight: 800; }
        .star-action-btns { display: flex; justify-content: center; gap: 6px; }
        .btn-star-pm {
            width: 28px; height: 28px; border-radius: 50%; border: 1px solid var(--border-color);
            background: var(--bg-card); color: var(--text-main); font-weight: 800; cursor: pointer;
        }

        /* Rishis Explorer */
        .rishi-toolbar { display: flex; gap: 12px; flex-wrap: wrap; align-items: center; justify-content: space-between; margin-bottom: 14px; }
        .search-input-box { flex: 1; min-width: 260px; position: relative; }
        .search-input-box input {
            width: 100%; padding: 10px 14px 10px 38px; border-radius: var(--radius-sm);
            border: 1px solid var(--border-color); background: var(--bg-card); color: var(--text-main); font-size: 0.92rem;
        }
        .search-input-box i { position: absolute; left: 12px; top: 12px; color: var(--text-dim); width: 16px; height: 16px; }
        .category-pill-group { display: flex; gap: 8px; overflow-x: auto; padding-bottom: 6px; margin-bottom: 10px; }
        .btn-cat-pill {
            padding: 6px 12px; border-radius: 999px; border: 1px solid var(--border-color);
            background: var(--bg-card); color: var(--text-main); font-size: 0.78rem; font-weight: 700; cursor: pointer; white-space: nowrap;
        }
        .btn-cat-pill.active, .btn-cat-pill:hover { background: var(--saffron-primary); color: #000; border-color: var(--saffron-primary); }
        .rishi-list-scroll {
            max-height: 460px; overflow-y: auto; border: 1px solid var(--border-color); border-radius: var(--radius-md);
            padding: 12px; display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; background: var(--bg-surface);
        }
        .rishi-item-card { background: var(--bg-card); border: 1px solid var(--border-color); border-radius: var(--radius-sm); padding: 12px; }
        .rishi-top-row { display: flex; align-items: center; justify-content: space-between; margin-bottom: 4px; }
        .rishi-num { font-size: 0.72rem; font-weight: 800; color: var(--saffron-primary); background: rgba(245,158,11,0.12); padding: 2px 8px; border-radius: 999px; }
        .rishi-category-tag { font-size: 0.72rem; color: #8b5cf6; font-weight: 700; }
        .rishi-names { font-family: var(--font-heading); font-size: 1rem; font-weight: 800; }
        .rishi-desc { font-size: 0.82rem; color: var(--text-muted); margin-top: 3px; }

        /* Balloon Stage */
        .balloon-stage {
            position: relative; min-height: 270px;
            background: radial-gradient(circle at center bottom, rgba(245,158,11,0.15), rgba(7,9,14,0.95));
            border: 1px solid var(--border-color); border-radius: var(--radius-md); overflow: hidden;
            display: flex; flex-direction: column; align-items: center; justify-content: flex-end; padding: 20px; margin: 14px 0;
        }
        .floating-balloon {
            width: 108px; height: 130px; border-radius: 50% 50% 50% 50% / 40% 40% 60% 60%;
            background: linear-gradient(135deg, #ef4444, #f59e0b); display: flex; align-items: center; justify-content: center;
            color: #fff; font-weight: 800; font-size: 0.84rem; text-align: center; padding: 8px;
            transition: all 1.8s cubic-bezier(0.25,1,0.5,1); position: relative;
        }
        .floating-balloon.released { transform: translateY(-220px) scale(0.35); opacity: 0; }
        .divine-light-glow {
            position: absolute; top: 18px; width: 130px; height: 130px; border-radius: 50%;
            background: radial-gradient(circle, rgba(245,158,11,0.5), transparent 70%);
        }

        /* One-Pager Takeaway & Collective Pledge */
        .one-pager-sheet {
            background: var(--bg-surface); border: 3px double var(--saffron-primary);
            border-radius: var(--radius-md); padding: 22px; margin: 20px 0; box-shadow: var(--shadow-lg);
        }
        .one-pager-header { text-align: center; border-bottom: 2px solid var(--saffron-primary); padding-bottom: 10px; margin-bottom: 12px; }
        .one-pager-grid-2 { display: grid; grid-template-columns: repeat(2, 1fr); gap: 12px; margin-bottom: 10px; }
        .one-pager-box { background: var(--bg-card); border: 1px solid var(--border-color); border-radius: var(--radius-sm); padding: 11px 13px; font-size: 0.84rem; line-height: 1.5; }
        .one-pager-box h4 { font-family: var(--font-heading); font-size: 0.94rem; margin-bottom: 5px; color: var(--saffron-primary); }
        .one-pager-karma-strip { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-bottom: 10px; }
        .one-pager-karma-pill { background: var(--bg-card); border: 1px solid var(--border-color); border-radius: 6px; padding: 7px 9px; font-size: 0.78rem; line-height: 1.38; }

        .pledge-sacred-card {
            background: linear-gradient(135deg, rgba(245,158,11,0.12), rgba(139,92,246,0.12));
            border: 3px solid #f59e0b; border-radius: var(--radius-lg); padding: 26px; margin: 24px 0;
            box-shadow: var(--shadow-lg);
        }

        /* Annexures */
        .annexures-hub { background: var(--bg-surface); border-top: 3px solid var(--saffron-primary); padding: 50px 0 36px 0; margin-top: 40px; }
        .annexure-box {
            background: var(--bg-card); border: 2px dashed rgba(245,158,11,0.45);
            border-radius: var(--radius-md); padding: 24px; margin: 24px 0;
        }
        .annexure-header {
            display: flex; align-items: center; justify-content: space-between;
            margin-bottom: 14px; border-bottom: 1px solid var(--border-color); padding-bottom: 10px; flex-wrap: wrap; gap: 10px;
        }
        .annexure-tag { background: linear-gradient(135deg, #f59e0b, #d97706); color: #000; padding: 4px 12px; border-radius: 6px; font-weight: 800; font-size: 0.82rem; }
        .annexure-title { font-family: var(--font-heading); font-size: 1.22rem; font-weight: 800; }
        .annex-cat-badge { display: inline-block; background: rgba(139,92,246,0.15); color: #8b5cf6; padding: 2px 6px; border-radius: 4px; font-size: 0.7rem; font-weight: 700; }
        .tear-off-border { border: 2px dashed #f59e0b; padding: 14px; border-radius: 8px; background: rgba(245,158,11,0.04); margin: 12px 0; }
        .rishi-page-label {
            display: inline-block; background: rgba(236,72,153,0.15); color: #ec4899;
            border: 1px solid rgba(236,72,153,0.4); padding: 3px 10px; border-radius: 999px;
            font-size: 0.76rem; font-weight: 800; margin: 10px 0 6px 0;
        }

        /* Footer */
        .page-footer { background: var(--bg-surface); border-top: 1px solid var(--border-color); padding: 32px 0; text-align: center; color: var(--text-dim); font-size: 0.88rem; }
        .page-footer a { color: var(--saffron-primary); text-decoration: none; font-weight: 700; }

        @media (max-width: 1120px) {
            .agenda-cards-grid-7 { grid-template-columns: repeat(4, 1fr); }
            .card-grid-3, .card-grid-4, .one-pager-karma-strip { grid-template-columns: repeat(2, 1fr); }
            .rice-chain-grid { grid-template-columns: repeat(2, 1fr); }
        }
        @media (max-width: 768px) {
            .hero-title { font-size: 1.65rem; }
            .agenda-cards-grid-7, .card-grid-2, .card-grid-3, .card-grid-4,
            .samskaras-grid, .one-pager-grid-2, .one-pager-karma-strip,
            .star-columns-grid, .rice-chain-grid, .rishi-list-scroll { grid-template-columns: 1fr; }
        }

        /* ============================================================== */
        /* PRINT STYLES (FULL, 1-PAGE AGENDA, 1-PAGER TAKEAWAY, 2-PAGE RISHI) */
        /* ============================================================== */
        @media print {
            @page { size: A4 portrait; margin: 8mm; }
            .navbar, .sticky-agenda-wrap, .btn-nav, .timer-strip, .btn-timer, .rishi-toolbar,
            .category-pill-group, #ego-input, .search-input-box, #picked-rishis-display,
            .star-action-btns, button, a.btn-timer, .nav-actions, .no-print, .print-edition-bar,
            .vallalar-filter-bar { display: none !important; }

            body { background: #fff !important; color: #000 !important; font-size: 9pt !important; line-height: 1.38 !important; }
            .container { max-width: 100% !important; padding: 0 !important; margin: 0 !important; width: 100% !important; }
            .hero { padding: 4px 0 !important; background: none !important; border: none !important; }
            .hero-badge-wrap { display: none !important; }
            .hero-title { font-size: 1.35rem !important; color: #000 !important; margin-bottom: 4px !important; }
            .hero-title span { color: #000 !important; }
            .hero-quote { font-size: 8.4pt !important; color: #222 !important; margin-bottom: 8px !important; text-align: justify !important; }

            .agenda-table-card { border: 2px solid #000 !important; background: #fff !important; padding: 6px !important; box-shadow: none !important; }
            .agenda-master-table-wrap, .vallalar-table-wrap { max-height: none !important; overflow: visible !important; border: 1px solid #333 !important; }
            .agenda-master-table, .vallalar-table { width: 100% !important; border-collapse: collapse !important; table-layout: fixed !important; }
            .agenda-master-table thead, .vallalar-table thead { display: table-header-group !important; }
            .agenda-master-table tr, .vallalar-table tr { page-break-inside: avoid !important; break-inside: avoid !important; }
            .agenda-master-table th, .agenda-master-table td, .vallalar-table th, .vallalar-table td {
                border: 1px solid #444 !important; background: #fff !important; color: #000 !important;
                padding: 4px 6px !important; font-size: 7.8pt !important; word-wrap: break-word !important;
            }
            .agenda-master-table th, .vallalar-table th { background: #efefef !important; font-weight: bold !important; }

            .section-block { padding: 12px 0 !important; border-bottom: 1.5px solid #444 !important; }
            .section-title-wrap, .activity-header, .annexure-header { page-break-inside: avoid !important; break-inside: avoid !important; page-break-after: avoid !important; }
            .activity-card-large { border: 2px solid #333 !important; border-left-width: 7px !important; background: #fff !important; color: #000 !important; padding: 10px !important; margin: 10px 0 !important; box-shadow: none !important; }
            .activity-visual-box, .activity-takeaway-box, .quote-callout, .debrief-box, .pledge-sacred-card, .tear-off-border {
                background: #fafafa !important; border: 1.2px solid #444 !important; color: #000 !important;
                page-break-inside: avoid !important; break-inside: avoid !important; padding: 8px 10px !important; margin: 8px 0 !important;
            }
            .base-card, .samskara-card, .rishi-item-card { border: 1px solid #666 !important; background: #fff !important; color: #000 !important; page-break-inside: avoid !important; break-inside: avoid !important; padding: 7px !important; margin-bottom: 6px !important; }
            .card-grid-2, .card-grid-3, .samskaras-grid, #karma-scenario-list, #nara-chain-list { display: block !important; }
            .card-grid-4 { display: grid !important; grid-template-columns: repeat(2, 1fr) !important; gap: 6px !important; }
            .star-columns-grid { display: grid !important; grid-template-columns: repeat(5, 1fr) !important; gap: 6px !important; }
            .rice-chain-grid { display: grid !important; grid-template-columns: repeat(4, 1fr) !important; gap: 5px !important; }
            .rishi-list-scroll { max-height: none !important; overflow: visible !important; display: block !important; }

            .annexures-hub { border-top: 2px solid #000 !important; padding: 8px 0 !important; page-break-before: always !important; break-before: page !important; }
            .annexure-box { border: 1.5px solid #000 !important; background: #fff !important; page-break-before: always !important; break-before: page !important; padding: 10px !important; margin: 6px 0 !important; }
            #annexure-1 { page-break-before: auto !important; break-before: auto !important; }

            /* EXACT 2-PAGE FRONT & BACK RISHI ANNEXURE (25 per page) */
            .rishi-page-sheet { page-break-inside: avoid !important; break-inside: avoid !important; }
            .rishi-page-1 { page-break-after: always !important; break-after: page !important; }
            .rishi-annex-table { width: 100% !important; border-collapse: collapse !important; table-layout: fixed !important; font-size: 6.5pt !important; line-height: 1.16 !important; }
            .rishi-annex-table thead { display: table-header-group !important; }
            .rishi-annex-table tr { page-break-inside: avoid !important; break-inside: avoid !important; }
            .rishi-annex-table th, .rishi-annex-table td {
                border: 1px solid #555 !important; padding: 2px 4px !important; color: #000 !important; background: #fff !important;
                word-wrap: break-word !important;
            }
            .rishi-annex-table th { background: #e8e8e8 !important; font-weight: bold !important; }
            .rishi-annex-table small { font-size: 5.8pt !important; color: #333 !important; }
            .rishi-annex-table .annex-cat-badge { font-size: 5.8pt !important; padding: 1px 3px !important; background: #eee !important; color: #000 !important; border: 1px solid #999 !important; }

            /* 1-Pager Takeaway Sheet */
            .one-pager-sheet { border: 2px solid #000 !important; background: #fff !important; color: #000 !important; padding: 10px 12px !important; page-break-inside: avoid !important; break-inside: avoid !important; }
            .one-pager-grid-2 { display: grid !important; grid-template-columns: 1fr 1fr !important; gap: 6px !important; margin-bottom: 6px !important; }
            .one-pager-karma-strip { display: grid !important; grid-template-columns: repeat(3, 1fr) !important; gap: 5px !important; margin-bottom: 6px !important; }
            .one-pager-box, .one-pager-karma-pill { background: #fff !important; border: 1px solid #444 !important; color: #000 !important; padding: 6px 8px !important; font-size: 7.4pt !important; line-height: 1.3 !important; }

            /* Targeted Print Modes */
            body.print-takeaway-only .hero, body.print-takeaway-only .page-footer,
            body.print-takeaway-only #session-1, body.print-takeaway-only #session-2,
            body.print-takeaway-only #session-3, body.print-takeaway-only #session-4,
            body.print-takeaway-only #session-5, body.print-takeaway-only #session-6,
            body.print-takeaway-only #session-7 .section-title-wrap,
            body.print-takeaway-only #activity-7-1, body.print-takeaway-only #final-pledge-block,
            body.print-takeaway-only #annexures-section { display: none !important; }
            body.print-takeaway-only #session-7 { border: none !important; padding: 0 !important; margin: 0 !important; }

            body.print-annexures-only .hero, body.print-annexures-only .main-layout, body.print-annexures-only .page-footer { display: none !important; }
            body.print-annexures-only #annexures-section { margin-top: 0 !important; padding-top: 0 !important; border: none !important; }

            body.print-rishi-only .hero, body.print-rishi-only .main-layout, body.print-rishi-only .page-footer,
            body.print-rishi-only #annexures-section .section-title-wrap,
            body.print-rishi-only .annexure-box:not(#annexure-5) { display: none !important; }
            body.print-rishi-only #annexures-section { margin: 0 !important; padding: 0 !important; border: none !important; page-break-before: auto !important; }
            body.print-rishi-only #annexure-5 { page-break-before: auto !important; border: none !important; margin: 0 !important; padding: 0 !important; }

            body.print-agenda-only .main-layout, body.print-agenda-only #annexures-section, body.print-agenda-only .page-footer,
            body.print-agenda-only .hero-quote, body.print-agenda-only .hero-badge-wrap,
            body.print-agenda-only .agenda-table-header-wrap a { display: none !important; }
            body.print-agenda-only .hero { padding: 0 !important; }
            body.print-agenda-only .hero-title { font-size: 1rem !important; margin-bottom: 4px !important; }
            body.print-agenda-only .agenda-master-table th, body.print-agenda-only .agenda-master-table td { padding: 3px 5px !important; font-size: 6.5pt !important; line-height: 1.2 !important; }

            * { box-shadow: none !important; text-shadow: none !important; }
        }
    """

    js_text = """
        const RISHIS_DATA = __RISHIS_JSON__;

        document.addEventListener('DOMContentLoaded', () => {
            lucide.createIcons();
            initRiceChain();
            initKarmaMatrix();
            renderRishis(RISHIS_DATA);
            initNaraChain();
            if (!document.body.classList.contains('printable-edition') && localStorage.getItem('aram_theme') === 'light') {
                document.body.classList.add('light-theme');
                updateThemeButton(true);
            }
        });

        function toggleTheme() {
            document.body.classList.toggle('light-theme');
            const isLight = document.body.classList.contains('light-theme');
            localStorage.setItem('aram_theme', isLight ? 'light' : 'dark');
            updateThemeButton(isLight);
        }

        function updateThemeButton(isLight) {
            const label = document.getElementById('theme-label');
            const icon = document.getElementById('theme-icon');
            if (label) label.innerText = isLight ? 'Dark Theme' : 'Bright Theme';
            if (icon) icon.setAttribute('data-lucide', isLight ? 'moon' : 'sun');
            lucide.createIcons();
        }

        function clearPrintModes() {
            document.body.classList.remove('print-agenda-only', 'print-takeaway-only', 'print-annexures-only', 'print-rishi-only');
        }
        window.addEventListener('afterprint', clearPrintModes);

        function printAll() {
            clearPrintModes();
            window.print();
        }

        function printOnlySection(mode) {
            clearPrintModes();
            if (mode === 'agenda') document.body.classList.add('print-agenda-only');
            else if (mode === 'takeaway') document.body.classList.add('print-takeaway-only');
            else if (mode === 'annexures') document.body.classList.add('print-annexures-only');
            else if (mode === 'rishi-2page') document.body.classList.add('print-rishi-only');
            window.print();
            setTimeout(clearPrintModes, 1000);
        }

        // Master 5-Hour Session Timer
        let sessionSeconds = 5 * 3600;
        let sessionTimerInterval = null;
        let isSessionRunning = false;

        function toggleSessionTimer() {
            const btnText = document.getElementById('timer-btn-text');
            const btnIcon = document.getElementById('timer-btn-icon');
            if (isSessionRunning) {
                clearInterval(sessionTimerInterval);
                isSessionRunning = false;
                btnText.innerText = 'டைமர் தொடங்கு';
                btnIcon.setAttribute('data-lucide', 'play');
            } else {
                isSessionRunning = true;
                btnText.innerText = 'இடைநிறுத்து (Pause)';
                btnIcon.setAttribute('data-lucide', 'pause');
                sessionTimerInterval = setInterval(() => {
                    if (sessionSeconds > 0) {
                        sessionSeconds--;
                        const h = Math.floor(sessionSeconds / 3600);
                        const m = Math.floor((sessionSeconds % 3600) / 60);
                        const s = sessionSeconds % 60;
                        const el = document.getElementById('session-clock');
                        if (el) el.innerText = `${String(h).padStart(2,'0')}:${String(m).padStart(2,'0')}:${String(s).padStart(2,'0')}`;
                    } else {
                        clearInterval(sessionTimerInterval);
                        isSessionRunning = false;
                        playTempleBellSound();
                        alert('5 மணி நேரப் பயிற்சிப் பட்டறை நிறைவு பெற்றது!');
                    }
                }, 1000);
            }
            lucide.createIcons();
        }

        function resetSessionTimer() {
            clearInterval(sessionTimerInterval);
            isSessionRunning = false;
            sessionSeconds = 5 * 3600;
            const el = document.getElementById('session-clock');
            if (el) el.innerText = '05:00:00';
            const btnText = document.getElementById('timer-btn-text');
            if (btnText) btnText.innerText = 'டைமர் தொடங்கு';
        }

        function playTempleBellSound() {
            try {
                const audioCtx = new (window.AudioContext || window.webkitAudioContext)();
                const now = audioCtx.currentTime;
                [432, 864, 1296].forEach((freq, idx) => {
                    const osc = audioCtx.createOscillator();
                    const gain = audioCtx.createGain();
                    osc.type = 'sine';
                    osc.frequency.setValueAtTime(freq, now);
                    gain.gain.setValueAtTime(0.25 / (idx + 1), now);
                    gain.gain.exponentialRampToValueAtTime(0.0001, now + 3.0);
                    osc.connect(gain);
                    gain.connect(audioCtx.destination);
                    osc.start(now);
                    osc.stop(now + 3.1);
                });
            } catch (e) {}
        }

        // 1-Minute Silent Meditation Timer (Activity 1.2)
        let medSeconds = 60;
        let medInterval = null;

        function startMeditationTimer() {
            if (medInterval) clearInterval(medInterval);
            medSeconds = 60;
            document.getElementById('btn-med-timer').disabled = true;
            playTempleBellSound();
            medInterval = setInterval(() => {
                medSeconds--;
                const m = Math.floor(medSeconds / 60);
                const s = medSeconds % 60;
                document.getElementById('meditation-timer-display').innerText = `${String(m).padStart(2,'0')}:${String(s).padStart(2,'0')}`;
                if (medSeconds <= 0) {
                    clearInterval(medInterval);
                    document.getElementById('btn-med-timer').disabled = false;
                    playTempleBellSound();
                    setTimeout(() => {
                        alert('1 நிமிட மௌனம் நிறைவு! "நீங்கள் ஏதாவது செயல் செய்தீர்களா?" எனக் கேட்டு, மனச் செயலின் முக்கியத்துவத்தை விளக்குங்கள்!');
                    }, 200);
                }
            }, 1000);
        }

        function resetMeditationTimer() {
            if (medInterval) clearInterval(medInterval);
            medSeconds = 60;
            document.getElementById('meditation-timer-display').innerText = '01:00';
            document.getElementById('btn-med-timer').disabled = false;
        }

        // Pitru Yagnam Star Board (Agenda 2.1)
        let starCounts = [0, 1, 3, 6, 0];
        function changeStar(colIdx, delta) {
            const total = starCounts.reduce((a, b) => a + b, 0);
            if (delta > 0 && total >= 10) {
                alert('அனைத்து 10 நட்சத்திரங்களும் பயன்படுத்தப்பட்டுவிட்டன! வேறு கட்டத்திலிருந்து குறைத்து மாற்றவும்.');
                return;
            }
            if (delta < 0 && starCounts[colIdx] <= 0) return;
            starCounts[colIdx] += delta;
            document.getElementById(`star-count-${colIdx}`).innerText = `⭐ ${starCounts[colIdx]}`;
            document.getElementById('stars-remaining').innerText = 10 - starCounts.reduce((a, b) => a + b, 0);
        }

        // Nara Yagnam Live Match Logger (Agenda 2.3)
        const DEFAULT_NARA = [
            { role: "ஆசிரியர் (Teacher)", help: "ஞானம், கல்வி மற்றும் ஒழுக்கம் புகட்டுகிறார்" },
            { role: "துப்புரவுப் பணியாளர் (Sanitation)", help: "குப்பைகளை அகற்றி தொற்றுநோய் வராமல் ஊரைக் காக்கிறார்" },
            { role: "விவசாயி (Farmer)", help: "சேற்றில் கால் வைத்து சோறு தந்து உயிர் வளர்க்கிறார்" },
            { role: "பேருந்து ஓட்டுநர் (Bus Driver)", help: "மழை, வெயில் பாராது மக்களைச் சேருமிடத்தில் சேர்க்கிறார்" },
            { role: "தையல்காரர் (Tailor)", help: "மானத்தைக் காக்க உடைகளைத் தைத்துத் தருகிறார்" },
            { role: "ராணுவ வீரர் (Soldier)", help: "எல்லையில் பனியில் கண்விழித்து நம் நிம்மதியைக் காக்கிறார்" }
        ];
        function initNaraChain() {
            const c = document.getElementById('nara-chain-list');
            if (!c) return;
            c.innerHTML = '';
            DEFAULT_NARA.forEach((item, idx) => {
                const d = document.createElement('div');
                d.className = 'base-card';
                d.style.padding = '10px 14px';
                d.innerHTML = `<strong>${idx + 1}. ${item.role}</strong>: <span style="color:var(--text-muted); font-size:0.84rem;">${item.help}</span>`;
                c.appendChild(d);
            });
        }
        function addNaraChainItem() {
            const role = prompt('மனிதரின் பணி/தொழில் என்ன?');
            if (!role) return;
            const help = prompt('அவர் சமுதாயத்திற்கு என்ன உதவி செய்கிறார்?');
            if (!help) return;
            DEFAULT_NARA.push({ role, help });
            initNaraChain();
        }
        function resetNaraChain() { initNaraChain(); }

        // Top 50 Rishis Search & Filter (Agenda 2.4)
        let currentRishiCat = 'all';
        function renderRishis(list) {
            const c = document.getElementById('rishi-list-container');
            if (!c) return;
            c.innerHTML = '';
            list.forEach(r => {
                const card = document.createElement('div');
                card.className = 'rishi-item-card';
                card.innerHTML = `
                    <div class="rishi-top-row">
                        <span class="rishi-num">#${r.id}</span>
                        <span class="rishi-category-tag">${r.category_ta}</span>
                    </div>
                    <div class="rishi-names">${r.name_ta} <small style="font-size:0.78rem; color:var(--text-dim);">(${r.name_en})</small></div>
                    <p class="rishi-desc">${r.contrib_ta}</p>
                    <small style="color:var(--text-dim); font-size:0.74rem;">${r.contrib_en}</small>
                `;
                c.appendChild(card);
            });
            const cnt = document.getElementById('rishi-counter-text');
            if (cnt) cnt.innerText = `காண்கிறது: ${list.length} / 50 ரிஷிகள்`;
        }
        function filterRishis() {
            const query = (document.getElementById('rishi-search-box').value || '').toLowerCase().trim();
            const filtered = RISHIS_DATA.filter(r => {
                const matchCat = (currentRishiCat === 'all') ||
                    (currentRishiCat === 'saptarishi' && (r.category_ta.includes('சப்தரிஷி') || r.category_ta.includes('பிரஜாபதி'))) ||
                    (currentRishiCat === 'vedic' && r.category_ta.includes('வேத')) ||
                    (currentRishiCat === 'rishika' && (r.category_ta.includes('ரிஷிகை') || r.category_ta.includes('பிரம்மவாதினி') || r.category_ta.includes('பெண்'))) ||
                    (currentRishiCat === 'upanishad' && r.category_ta.includes('உபநிடத')) ||
                    (currentRishiCat === 'siddha' && (r.category_ta.includes('சித்தர்') || r.category_ta.includes('நாயன்மார்') || (r.orig_id && r.orig_id >= 146))) ||
                    (currentRishiCat === 'shastra' && (r.category_ta.includes('சூத்திர') || r.category_ta.includes('சாஸ்திர') || r.category_ta.includes('விஞ்ஞான') || r.category_ta.includes('கணித') || r.category_ta.includes('தத்துவ') || r.category_ta.includes('ஆயுர்வேத') || r.category_ta.includes('அறுவை') || r.category_ta.includes('இலக்கண')));
                const matchQuery = !query || r.name_ta.toLowerCase().includes(query) || r.name_en.toLowerCase().includes(query) || r.contrib_ta.toLowerCase().includes(query) || r.contrib_en.toLowerCase().includes(query);
                return matchCat && matchQuery;
            });
            renderRishis(filtered);
        }
        function setRishiCategory(cat, btn) {
            currentRishiCat = cat;
            document.querySelectorAll('#rishi-cat-pills button').forEach(b => b.classList.remove('active'));
            if (btn) btn.classList.add('active');
            filterRishis();
        }
        function randomPickTwoRishis() {
            const r1 = RISHIS_DATA[Math.floor(Math.random() * RISHIS_DATA.length)];
            let r2 = RISHIS_DATA[Math.floor(Math.random() * RISHIS_DATA.length)];
            while (r2.id === r1.id) r2 = RISHIS_DATA[Math.floor(Math.random() * RISHIS_DATA.length)];
            const disp = document.getElementById('picked-rishis-display');
            disp.style.display = 'block';
            disp.innerHTML = `
                <h4 style="color:#8b5cf6; margin-bottom:8px;">✨ உங்கள் வாழ்விற்கான 2 வழிகாட்டி ரிஷிகள்:</h4>
                <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px;">
                    <div style="background:var(--bg-card); padding:10px; border-radius:6px;">
                        <strong style="color:var(--saffron-primary);">1. ${r1.name_ta} (${r1.name_en})</strong>
                        <p style="font-size:0.8rem; color:var(--text-muted); margin-top:4px;">${r1.contrib_ta}</p>
                    </div>
                    <div style="background:var(--bg-card); padding:10px; border-radius:6px;">
                        <strong style="color:var(--saffron-primary);">2. ${r2.name_ta} (${r2.name_en})</strong>
                        <p style="font-size:0.8rem; color:var(--text-muted); margin-top:4px;">${r2.contrib_ta}</p>
                    </div>
                </div>`;
        }

        // Cosmic Scale Slider (Agenda 2.5)
        const COSMIC_LEVELS = [
            { title: "நிலை 1: இந்தப் பயிற்சி அரங்கம் (This Workshop Hall)", icon: "🏛️", desc: "நாம் தற்போது அமர்ந்திருக்கும் சில நூறு சதுர அடி அறை. இங்கு அமர்ந்து கொண்டு நாம் நம்மைப் பேரறிவாளியாக நினைக்கிறோம்." },
            { title: "நிலை 2: நமது கிராமம் / நகரம் (Village / Town)", icon: "🏡", desc: "நமது ஊரில் லட்சக்கணக்கான மக்கள் வாழ்கிறார்கள். அவர்களில் நாம் ஒரு சிறிய குடும்பம் மட்டுமே." },
            { title: "நிலை 3: நமது மாவட்டம் & தமிழ்நாடு (Tamil Nadu)", icon: "🌾", desc: "8 கோடி தமிழர்கள் வாழும் நிலப்பரப்பு. இதில் நமது அடையாளம் ஒரு சிறு முகவரி மட்டுமே." },
            { title: "நிலை 4: பாரத தேசம் (Bharata Varsha)", icon: "🇮🇳", desc: "140 கோடி மனிதர்கள், இமயமலை முதல் குமரி வரை விரிந்த புண்ணிய பூமி." },
            { title: "நிலை 5: பூமிப் பந்து (Planet Earth)", icon: "🌍", desc: "800 கோடி மனிதர்கள், 10 மில்லியன் வகை உயிரினங்கள் வாழும் நீலக் கிரகம்." },
            { title: "நிலை 6: சூரியக் குடும்பம் (Solar System)", icon: "☀️", desc: "பூமியைப் போல 13 லட்சம் பூமிகளைத் தனக்குள் அடக்கக்கூடிய சூரியனைச் சுற்றிச் சுழலும் சிறு கோள் நமது பூமி!" },
            { title: "நிலை 7: பால்வெளி அண்டம் (Milky Way Galaxy)", icon: "🌀", desc: "நமது சூரியனைப் போல 10,000 கோடி நட்சத்திரங்கள் அடங்கிய சுழல் விண்மீன் மண்டலம்!" },
            { title: "நிலை 8: காணக்கூடிய பேரண்டம் (Observable Universe)", icon: "🌌", desc: "பால்வெளியைப் போல 2 லட்சம் கோடி விண்மீன் மண்டலங்கள்! இதில் மனிதன் ஒரு தூசு கூட அல்ல! தத்துவமசி!" }
        ];
        function updateCosmicScale(val) {
            const item = COSMIC_LEVELS[parseInt(val, 10) - 1];
            document.getElementById('cosmic-title').innerText = item.title;
            document.getElementById('cosmic-icon').innerText = item.icon;
            document.getElementById('cosmic-desc').innerText = item.desc;
        }

        // Agenda 3: 16 Shodasha Samskaras Interactive Activity
        function toggleSamskaraDone(el) {
            el.classList.toggle('checked');
            const mark = el.querySelector('.samskara-check-mark');
            if (mark) mark.innerHTML = el.classList.contains('checked') ? '&#9745;' : '&#9744;';
            const count = document.querySelectorAll('.samskara-card.checked').length;
            const out = document.getElementById('samskara-checked-count');
            if (out) out.innerText = count;
        }

        // Agenda 4: Kamya Dharmic Filter Activity
        function evaluateKamyaWish() {
            const wish = (document.getElementById('kamya-wish-input').value || '').trim() || 'குடும்ப வளம் & புதிய தொழில் வெற்றி';
            const c1 = document.getElementById('kf-honest').checked;
            const c2 = document.getElementById('kf-noharm').checked;
            const c3 = document.getElementById('kf-share').checked;
            const res = document.getElementById('kamya-filter-result');
            res.style.display = 'block';
            if (c1 && c2 && c3) {
                res.style.background = 'rgba(16,185,129,0.14)';
                res.style.color = '#10b981';
                res.innerHTML = `✅ <strong>உன்னத தர்ம காம்யம்!</strong> “${wish}” என்பது நேர்மை, பிறருக்குத் தீங்கின்மை, மற்றும் சமூகப் பகிர்வுடன் இணைந்துள்ளதால் இறையருளும் மனநிறைவும் தரும்!`;
            } else {
                res.style.background = 'rgba(245,158,11,0.14)';
                res.style.color = '#f59e0b';
                res.innerHTML = `⚠️ <strong>வடிப்பான் எச்சரிக்கை:</strong> “${wish}” என்ற விருப்பத்துடன் 3 தர்ம நிபந்தனைகளையும் (நேர்மை, தீங்கின்மை, பகிர்வு) இணைத்தால்தான் அது காம்யத்திலிருந்து தர்மமாக உயரும்!`;
            }
        }

        // Agenda 5: Vallalar 44 Sins Filter & Search + Prayaschitta Pairing
        let currentVallalarCat = 'all';
        function filterVallalar(cat, btn) {
            currentVallalarCat = cat;
            document.querySelectorAll('.btn-v-filter').forEach(b => b.classList.remove('active'));
            if (btn) btn.classList.add('active');
            searchVallalar();
        }
        function searchVallalar() {
            const q = (document.getElementById('vallalar-search').value || '').toLowerCase().trim();
            document.querySelectorAll('#vallalar-table tbody tr').forEach(row => {
                const catOk = currentVallalarCat === 'all' || row.getAttribute('data-cat') === currentVallalarCat;
                const textOk = !q || row.innerText.toLowerCase().includes(q);
                row.style.display = (catOk && textOk) ? '' : 'none';
            });
        }
        function pairPrayaschitta() {
            const sel = document.getElementById('prayaschitta-mistake-select');
            const out = document.getElementById('prayaschitta-remedy-output');
            const map = {
                speech: "🙏 மனம் வருந்தி நேரடியாக மன்னிப்புக் கேட்டல் + 1 நாள் மௌன/அமைதி விரதம் + இனி இனிய சொல்லே பேசுவேன் என உறுதி.",
                nature: "🌱 முறித்த அல்லது சேதப்படுத்திய இயற்கைக்கு ஈடாக 5 புதிய மரக்கன்றுகள் நடுதல் + பிளாஸ்டிக் தவிர்த்து பறவைகளுக்கு நீர் வைத்தல்.",
                hungry: "🍚 பசித்த 5 ஏழைகளுக்கு அல்லது வறிய தொழிலாளர்களுக்கு மரியாதையுடன் அன்னதானம் & நியாயமான கூலி/உதவி வழங்குதல்.",
                trust: "🤝 நம்பிக்கையைக் காக்கத் தவறியதற்கு உள்ளூர வருந்தி, உரிய இழப்பீட்டைச் சரி செய்து சத்திய நெறிக்குத் திரும்புதல்."
            };
            out.style.display = 'block';
            out.innerHTML = `<strong>ஆக்கபூர்வ பிராயச்சித்தப் பரிந்துரை:</strong> ${map[sel.value] || ''}`;
        }

        // Agenda 6: 16-Link Rice Dependency Chain (Moved Activity 1.2)
        const RICE_NODES = [
            '1. பூமித் தாய் & வண்டல் மண்', '2. சூரிய பகவான் (வெப்பம்)', '3. வருண பகவான் (மழை/நீர்)',
            '4. நிலத்து மண்புழுக்கள்', '5. நிலத்தை உழுத காளை/பசு', '6. வியர்வை சிந்திய உழவர்',
            '7. கால்வாய் பாசனப் பொறியாளர்', '8. அறுவடை & நெற்கதிர் பிரிப்பாளர்', '9. சணல் சாக்கு நெய்தவர்',
            '10. 500 கிமீ ஏற்றிவந்த லாரி ஓட்டுநர்', '11. மொத்த விற்பனை மண்டி', '12. சில்லறை மளிகைக் கடை',
            '13. இரும்பு பாத்திரம் செய்த கொல்லர்', '14. தூத்துக்குடி உப்பு காய்ச்சியவர்', '15. சமையல் எரிவாயு சிலிண்டர்',
            '16. அன்பு கூர்ந்து சமைத்தவர்'
        ];
        let brokenNodes = new Set();
        function initRiceChain() {
            const c = document.getElementById('rice-chain-container');
            if (!c) return;
            c.innerHTML = '';
            RICE_NODES.forEach((name, idx) => {
                const div = document.createElement('div');
                div.className = 'rice-chain-node';
                div.id = `rice-node-${idx}`;
                div.innerHTML = `<i data-lucide="link"></i> <span>${name}</span>`;
                div.onclick = () => toggleRiceNode(idx);
                c.appendChild(div);
            });
            lucide.createIcons();
        }
        function toggleRiceNode(idx) {
            const node = document.getElementById(`rice-node-${idx}`);
            if (brokenNodes.has(idx)) { brokenNodes.delete(idx); node.classList.remove('broken'); }
            else { brokenNodes.add(idx); node.classList.add('broken'); }
            const s = document.getElementById('rice-chain-status');
            if (brokenNodes.size > 0) {
                s.style.background = 'rgba(239,68,68,0.15)'; s.style.color = '#ef4444';
                s.innerHTML = `❌ <strong>சங்கிலி முறிந்தது (${brokenNodes.size} இணைப்புகள் துண்டிக்கப்பட்டன)!</strong> ‘நான் மட்டுமே செய்தேன்’ என்பது உண்மையல்ல!`;
            } else {
                s.style.background = 'rgba(16,185,129,0.12)'; s.style.color = '#10b981';
                s.innerHTML = `✅ அனைத்து 16 சங்கிலிகளும் இணைந்து இயங்குகின்றன — ஒரு பிடி சோறு உங்கள் தட்டிற்கு வந்து சேர்கிறது!`;
            }
        }
        function resetRiceChain() {
            brokenNodes.clear();
            document.querySelectorAll('.rice-chain-node').forEach(n => n.classList.remove('broken'));
            const s = document.getElementById('rice-chain-status');
            if (s) {
                s.style.background = 'rgba(16,185,129,0.12)'; s.style.color = '#10b981';
                s.innerHTML = `✅ அனைத்து 16 சங்கிலிகளும் இணைந்து இயங்குகின்றன — ஒரு பிடி சோறு உங்கள் தட்டிற்கு வந்து சேர்கிறது!`;
            }
        }

        // Agenda 6: Balloon Release Simulator
        function releaseBalloon() {
            const input = document.getElementById('ego-input');
            const balloon = document.getElementById('interactive-balloon');
            const balloonText = document.getElementById('balloon-text');
            const val = input.value.trim() || 'அகந்தை & எதிர்பார்ப்பு';
            balloonText.innerText = val;
            playTempleBellSound();
            balloon.classList.add('released');
            setTimeout(() => {
                alert(`✨ '${val}' ஈஸ்வரனிடம் சமர்ப்பிக்கப்பட்டது! உங்கள் கைகள் சேவைக்கு விடுபட்டன!`);
                balloon.classList.remove('released');
                balloonText.innerText = 'நான் & எனது';
                input.value = '';
            }, 1800);
        }

        // Agenda 7: Activity 2.1 — 12-Scenario Summary Quiz
        const SCENARIOS = [
            { q: "காலையில் எழுந்து பல் துலக்கி, நீராடி சூரிய நமஸ்காரம் செய்தல்", ans: "nitya", exp: "தினந்தோறும் செய்ய வேண்டிய உடல்தூய்மை & நித்ய கடமை." },
            { q: "அமாவாசை தோறும் மறைந்த முன்னோர்களுக்கு எள், தண்ணீர் இறைத்து தர்ப்பணம் செய்தல்", ans: "naimittika", exp: "அமாவாசை எனும் கால நிகழ்வை முன்னிட்டுச் செய்யும் கடமை." },
            { q: "புதிய வியாபாரத்தில் கோடிக்கணக்கில் லாபம் ஈட்ட வேண்டும் என்று சிறப்பு யாகம் நடத்துதல்", ans: "kamya", exp: "சுய லாப ஆசையை முன்னிறுத்திச் செய்யப்படும் காம்ய கர்மா." },
            { q: "விபத்தில் காயமடைந்த ஒருவருக்கு பெயர் கூடச் சொல்லாமல் முதலுதவி செய்து காப்பாற்றுதல்", ans: "nishkamya", exp: "எந்தப் பலனும் பாராது இறை அர்ப்பணமாகச் செய்யும் தூய சேவை." },
            { q: "கோபத்தில் ஒருவரைத் தவறாகப் பேசிவிட்டதால் மனம் வருந்தி மன்னிப்புக் கேட்டு 1 நாள் விரதம் இருத்தல்", ans: "prayaschitta", exp: "செய்த குற்றத்திற்கு வருந்தி மனச்சுத்தி தேடும் பிராயச்சித்தம்." },
            { q: "அரசு அலுவலகத்தில் காரியம் நடக்க லஞ்சம் கொடுத்தல் அல்லது பிறர் நிலத்தை அபகரித்தல்", ans: "nishiddha", exp: "சாஸ்திரத்தாலும் நீதியாலும் முற்றிலும் தடைசெய்யப்பட்ட கொடும் பாவம்." },
            { q: "வீட்டில் தினமும் சமையல் செய்த பின் காக்கை மற்றும் எறும்புகளுக்கு உணவிடுதல்", ans: "nitya", exp: "நித்ய பஞ்ச மகா யக்ஞத்தில் பூத யக்ஞக் கடமை." },
            { q: "குழந்தைக்கு 5-ஆம் வயதில் விஜயதசமியில் வித்யாரம்பம் (அக்ஷராப்யாசம்) செய்தல்", ans: "naimittika", exp: "16 ஷோடச சம்ஸ்காரங்களில் ஒன்றான நைமித்திக கர்மா." },
            { q: "பரீட்சையில் முதல் ரேங்க் வர வேண்டும் என்பதற்காக 108 தேங்காய் உடைத்து வேண்டுதல்", ans: "kamya", exp: "சுய வெற்றிப் பலனை எதிர்பார்த்துச் செய்யப்படும் காம்யம்." },
            { q: "தெருவோரக் குழந்தைகளுக்கும் முதியோருக்கும் புகழின்றி அமைதியாக உணவளித்தல்", ans: "nishkamya", exp: "ஈஸ்வர சமர்ப்பண லோக க்ஷேம சேவை." },
            { q: "தெரியாமல் மரக்கிளையை முறித்துவிட்டதற்காக 5 புதிய மரக்கன்றுகளை நட்டு வளர்த்தல்", ans: "prayaschitta", exp: "பூத துரோகத்திற்கான ஆக்கபூர்வ பசுமைப் பிராயச்சித்தம்." },
            { q: "பொய் சாட்சி கூறி ஒரு அப்பாவிக்குச் சிறை தண்டனை பெற்றுத் தருதல்", ans: "nishiddha", exp: "வள்ளலார் எச்சரிக்கும் 44 மாபாவங்களில் ஒன்று." }
        ];
        let userKarmaScore = 0;
        let answeredScenarios = new Set();
        function initKarmaMatrix() {
            const c = document.getElementById('karma-scenario-list');
            if (!c) return;
            c.innerHTML = '';
            userKarmaScore = 0;
            answeredScenarios.clear();
            document.getElementById('matrix-score').innerText = '0';
            SCENARIOS.forEach((item, idx) => {
                const div = document.createElement('div');
                div.className = 'base-card';
                div.innerHTML = `
                    <div style="font-weight:700; font-size:0.88rem; margin-bottom:8px;">${idx + 1}. ${item.q}</div>
                    <div style="display:flex; flex-wrap:wrap; gap:5px; margin-bottom:8px;">
                        <button class="btn-timer" onclick="submitKarmaAnswer(${idx}, 'nitya')">நித்யம்</button>
                        <button class="btn-timer" onclick="submitKarmaAnswer(${idx}, 'naimittika')">நைமித்திகம்</button>
                        <button class="btn-timer" onclick="submitKarmaAnswer(${idx}, 'kamya')">காம்யம்</button>
                        <button class="btn-timer" onclick="submitKarmaAnswer(${idx}, 'nishkamya')">நிஷ்காம்யம்</button>
                        <button class="btn-timer" onclick="submitKarmaAnswer(${idx}, 'prayaschitta')">பிராயச்சித்தம்</button>
                        <button class="btn-timer" onclick="submitKarmaAnswer(${idx}, 'nishiddha')">நிஷித்தம்</button>
                    </div>
                    <div id="scenario-feedback-${idx}" style="font-size:0.8rem; display:none; padding:6px; border-radius:4px;"></div>`;
                c.appendChild(div);
            });
        }
        function submitKarmaAnswer(idx, chosen) {
            if (answeredScenarios.has(idx)) return;
            answeredScenarios.add(idx);
            const item = SCENARIOS[idx];
            const fb = document.getElementById(`scenario-feedback-${idx}`);
            fb.style.display = 'block';
            if (chosen === item.ans) {
                userKarmaScore++;
                fb.style.background = 'rgba(16,185,129,0.15)'; fb.style.color = '#10b981';
                fb.innerHTML = `✅ <strong>மிகச் சரி!</strong> ${item.exp}`;
            } else {
                fb.style.background = 'rgba(239,68,68,0.15)'; fb.style.color = '#ef4444';
                fb.innerHTML = `❌ <strong>தவறு!</strong> சரியான விடை: <strong>${item.ans.toUpperCase()}</strong> — ${item.exp}`;
            }
            document.getElementById('matrix-score').innerText = userKarmaScore;
        }
        function resetKarmaMatrix() { initKarmaMatrix(); }

        // Scroll spy for 7 Agenda sections
        window.addEventListener('scroll', () => {
            const scrollPos = window.scrollY + 150;
            [1, 2, 3, 4, 5, 6, 7].forEach(s => {
                const sec = document.getElementById(`session-${s}`);
                const link = document.getElementById(`agenda-link-${s}`);
                if (sec && link) {
                    if (scrollPos >= sec.offsetTop && scrollPos < sec.offsetTop + sec.offsetHeight) link.classList.add('active');
                    else link.classList.remove('active');
                }
            });
        });
    """.replace("__RISHIS_JSON__", rishis_json_str)

    html = f"""<!DOCTYPE html>
<html lang="ta">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{page_title}</title>
    <meta name="description" content="அறம் கர்ம யோகம் V1 — 5 மணி நேர மறுசீரமைக்கப்பட்ட பயிற்சிப் பட்டறை: உடல் vs மன நோக்கம், ஷட் கருமப் பாய்வு, நித்யம் & பஞ்ச மகா யக்ஞம், 16 சம்ஸ்காரம், காம்யம், வள்ளலார் 44 பாவங்கள் & பிராயச்சித்தம், நிஷ்காம்யம், நிறைவு 1-பக்க கையேடு & சங்கல்பம்.">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800;900&family=Mukta+Malar:wght@400;500;600;700;800&family=Noto+Sans+Tamil:wght@300;400;500;600;700;800&family=Outfit:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <script src="https://unpkg.com/lucide@latest"></script>
    <style>{css_text}</style>
</head>
<body{body_class}>
{printable_banner}

    <!-- Navbar Header -->
    <header class="navbar">
        <div class="container">
            <div class="navbar-inner">
                <a href="#hero" class="brand">
                    <div class="brand-logo"><i data-lucide="sun"></i></div>
                    <div class="brand-text">
                        <h1>அறம் கர்ம யோகம் — 5 மணி நேரப் பயிற்சிப் பட்டறை (V1)</h1>
                        <p>1. கர்மா &amp; நோக்கம் • 2. நித்யம் &amp; பஞ்ச யக்ஞம் • 3. 16 சம்ஸ்காரம் • 4. காம்யம் • 5. நிஷித்தம்/வள்ளலார் • 6. நிஷ்காம்யம் • 7. நிறைவு</p>
                    </div>
                </a>
                <div class="nav-actions">
                    <a href="{base_prefix}index.html" class="btn-nav"><i data-lucide="home" style="width:15px; height:15px;"></i> முகப்பு</a>
                    <a href="{base_prefix}AgendaAndTeachingShort.html" class="btn-nav"><i data-lucide="layers" style="width:15px; height:15px;"></i> முந்தைய பதிப்பு</a>
                    <button class="btn-nav" onclick="toggleTheme()" id="btn-theme">
                        <i data-lucide="sun" id="theme-icon" style="width:15px; height:15px;"></i>
                        <span id="theme-label">Bright Theme</span>
                    </button>
                    <button class="btn-nav" onclick="printOnlySection('agenda')" style="border-color:#f59e0b; color:#f59e0b;">
                        <i data-lucide="calendar-check" style="width:15px; height:15px;"></i> 1-பக்க அட்டவணை
                    </button>
                    <button class="btn-nav" onclick="printOnlySection('rishi-2page')" style="border-color:#ec4899; color:#ec4899;">
                        <i data-lucide="scroll" style="width:15px; height:15px;"></i> 50 ரிஷிகள் (2 பக்கம்)
                    </button>
                    <button class="btn-nav" onclick="printOnlySection('takeaway')" style="border-color:#10b981; color:#10b981;">
                        <i data-lucide="file-check" style="width:15px; height:15px;"></i> 1-பக்க கையேடு
                    </button>
                    <a href="{base_prefix}AgendaAndTeachingShort-V1-Printable.html" class="btn-nav" style="border-color:#8b5cf6; color:#8b5cf6;">
                        <i data-lucide="file-text" style="width:15px; height:15px;"></i> அச்சுப் பதிப்பு
                    </a>
                    <button class="btn-nav btn-nav-primary" onclick="printAll()">
                        <i data-lucide="printer" style="width:15px; height:15px;"></i> அச்சிடுக
                    </button>
                </div>
            </div>
        </div>
    </header>

    <!-- Hero Banner & Restructured 7-Part Agenda Master Table -->
    <section class="hero" id="hero">
        <div class="container">
            <div class="hero-badge-wrap">
                <span class="hero-badge"><i data-lucide="flame" style="width:14px; height:14px;"></i> Aram Karma Yogam • V1 Restructured Edition</span>
                <span class="hero-badge" style="border-color:#10b981; color:#10b981; background:rgba(16,185,129,0.12);"><i data-lucide="clock" style="width:14px; height:14px;"></i> 5 மணி நேரப் பயிற்சி (300 நிமிடங்கள்)</span>
                <span class="hero-badge" style="border-color:#8b5cf6; color:#8b5cf6; background:rgba(139,92,246,0.12);"><i data-lucide="paperclip" style="width:14px; height:14px;"></i> 10 அச்சுப் பிரதிகள் + 2-பக்க 50 ரிஷிகள் + 1-பக்க கையேடு</span>
            </div>

            <h1 class="hero-title">
                கர்மா, மன நோக்கம் &amp; <span>ஷட் கருமங்கள்</span><br>
                5 மணி நேர முழுமையான செயல்முறைப் பயிற்சிப் பட்டறை (V1)
            </h1>

            <p class="hero-quote">
                <strong>“செயல் உடலால் மட்டுமன்று; மன நோக்கமே (Intention) கர்மாவின் ஆணிவேர்! நாம் அனைத்து கர்மாக்களையும் சரிவரச் செய்கிறோமா? எனத் தொடங்கி, முன்னோர்கள் வகுத்த ஷட் கருமங்களைக் கற்று நிஷ்காம்ய சரணாகதியில் நிறைவு செய்யும் 7-படி பயிற்சி!”</strong>
            </p>

            <!-- 5-Hour Master Agenda Table -->
            <div class="agenda-table-card" id="agenda-table-section">
                <div class="agenda-table-header-wrap">
                    <div class="agenda-table-title">
                        <i data-lucide="calendar-check"></i>
                        <span>மறுசீரமைக்கப்பட்ட 5 மணி நேரப் பாடத்திட்ட அட்டவணை (V1 Curriculum Table — 7 Agendas)</span>
                    </div>
                    <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;" class="no-print">
                        <button class="btn-timer btn-timer-primary" onclick="printOnlySection('agenda')" style="font-size:0.78rem;">
                            <i data-lucide="printer"></i> 1-பக்க அட்டவணை மட்டும் அச்சிடு
                        </button>
                        <a href="#one-pager-takeaway" class="btn-timer" style="border-color:#10b981; color:#10b981; font-size:0.78rem;">
                            <i data-lucide="file-check"></i> 1-பக்க கையேடு ➔
                        </a>
                        <a href="#annexures-section" class="btn-timer" style="border-color:#8b5cf6; color:#8b5cf6; font-size:0.78rem;">
                            <i data-lucide="paperclip"></i> அனுபந்தங்கள் (1-10) ➔
                        </a>
                    </div>
                </div>

                <div class="agenda-master-table-wrap">
                    <table class="agenda-master-table">
                        <thead>
                            <tr>
                                <th class="col-title">அஜெண்டா &amp; நேரம் (Agenda &amp; Time)</th>
                                <th class="col-brief">பாட விளக்கம் (Key Teaching)</th>
                                <th class="col-activities">நேரடிச் செயல்பாடுகள் &amp; அனுபந்தங்கள்</th>
                            </tr>
                        </thead>
                        <tbody>
                            <tr>
                                <td class="col-title">
                                    <span class="session-badge-tag">அஜெண்டா 1 • 45 நிமி</span><br>
                                    <span class="time-pill-tag">00:00 - 00:45</span>
                                    <h4 style="color:var(--saffron-primary); font-size:0.98rem; margin-top:3px;">1. கர்மா, மன நோக்கம் &amp; ஷட் கரும அறிமுகம்</h4>
                                    <a href="#session-1" class="btn-timer" style="margin-top:6px; font-size:0.72rem; padding:2px 7px;">காண்க ➔</a>
                                </td>
                                <td class="col-brief">
                                    • <strong>உடல் கர்மா (இந்திரியம்):</strong> காது, கை, கால் மூலம் செயல்.<br>
                                    • <strong>மன கர்மா &amp; நோக்கம்:</strong> 1-நிமிட மௌனம் + நீதிபதி/திட்டமிட்டவர் vs காவலர்/கொலையாளி கதை.<br>
                                    • <strong>முடிவுக் கேள்வி:</strong> <em>“நாம் கர்மாவைச் சரிவரச் செய்கிறோமா?”</em> ➔ 2 குழுக்கள் + நிஷ்காம்ய பாய்வுப் படம்.
                                </td>
                                <td class="col-activities">
                                    <div class="activity-bullet"><strong>செயல்பாடு 1.1:</strong> கிருஷ்ணா (உட்கார்) • ராமா (நில்) • ஹரி (நமஸ்தே) நீக்கல் விளையாட்டு (2 பேர் மிஞ்சும் வரை).</div>
                                    <div class="activity-bullet"><strong>செயல்பாடு 1.2:</strong> 1-நிமிட நிமிர்ந்த மௌனம் &amp; நீதிமன்றக் கதை ஆய்வு. <a href="#annexure-1" class="annex-ref-pill">அனுபந்தம் 1 &amp; 2</a></div>
                                </td>
                            </tr>
                            <tr>
                                <td class="col-title">
                                    <span class="session-badge-tag" style="border-color:#10b981; color:#10b981;">அஜெண்டா 2 • 110 நிமி</span><br>
                                    <span class="time-pill-tag" style="border-color:#10b981; color:#10b981;">00:45 - 02:35</span>
                                    <h4 style="color:#10b981; font-size:0.98rem; margin-top:3px;">2. நித்ய கர்மா &amp; பஞ்ச மகா யக்ஞங்கள்</h4>
                                    <a href="#session-2" class="btn-timer" style="margin-top:6px; font-size:0.72rem; padding:2px 7px;">காண்க ➔</a>
                                </td>
                                <td class="col-brief">
                                    • <strong>நித்ய கர்மா:</strong> தினசரி கட்டாய ஒழுக்கம் (தவறினால் பிரத்யவாய தோஷம்).<br>
                                    • <strong>5 மகா யக்ஞங்கள் (முழுமையாக):</strong> பித்ரு, பூத, நர/மனுஷ்ய, ரிஷி (50 ரிஷிகள்), தெய்வ யக்ஞம் (சிவபுராணம் &amp; பிரபஞ்ச ஜூம்).
                                </td>
                                <td class="col-activities">
                                    <div class="activity-bullet"><strong>2.1 பித்ரு:</strong> 5-வயது நட்சத்திரக் கட்டம் <a href="#annexure-3" class="annex-ref-pill">அனுபந்தம் 3</a></div>
                                    <div class="activity-bullet"><strong>2.2 பூத:</strong> இயற்கையின் 10 கொடைகள் • <strong>2.3 நர:</strong> இரு அணிச் சங்கிலி <a href="#annexure-4" class="annex-ref-pill">அனுபந்தம் 4</a></div>
                                    <div class="activity-bullet"><strong>2.4 ரிஷி:</strong> 50 ரிஷிகள் (2-பக்க அச்சு) <a href="#annexure-5" class="annex-ref-pill">அனுபந்தம் 5</a> • <strong>2.5 தெய்வ:</strong> ஜூம் <a href="#annexure-6" class="annex-ref-pill">அனுபந்தம் 6</a></div>
                                </td>
                            </tr>
                            <tr>
                                <td class="col-title">
                                    <span class="session-badge-tag" style="border-color:#3b82f6; color:#3b82f6;">அஜெண்டா 3 • 30 நிமி</span><br>
                                    <span class="time-pill-tag" style="border-color:#3b82f6; color:#3b82f6;">02:35 - 03:05</span>
                                    <h4 style="color:#3b82f6; font-size:0.98rem; margin-top:3px;">3. நைமித்திகம் &amp; 16 சம்ஸ்காரங்கள்</h4>
                                    <a href="#session-3" class="btn-timer" style="margin-top:6px; font-size:0.72rem; padding:2px 7px;">காண்க ➔</a>
                                </td>
                                <td class="col-brief">
                                    • திதி, விரதங்கள், பண்டிகைகள் &amp; பித்ரு தர்ப்பணம்.<br>
                                    • கர்ப்பாதானம் முதல் அந்த்யேஷ்டி வரையிலான <strong>16 ஷோடச சம்ஸ்காரங்களின்</strong> முழு விளக்கம்.
                                </td>
                                <td class="col-activities">
                                    <div class="activity-bullet"><strong>செயல்பாடு 3:</strong> 16 வாழ்க்கைப் படிக்கட்டு மைல்கல் ஆய்வு &amp; குடும்ப நன்றிப் பகிர்வு. <a href="#annexure-7" class="annex-ref-pill">அனுபந்தம் 7</a></div>
                                </td>
                            </tr>
                            <tr>
                                <td class="col-title">
                                    <span class="session-badge-tag" style="border-color:#f59e0b; color:#f59e0b;">அஜெண்டா 4 • 25 நிமி</span><br>
                                    <span class="time-pill-tag">03:05 - 03:30</span>
                                    <h4 style="color:#f59e0b; font-size:0.98rem; margin-top:3px;">4. காம்ய கர்மா (தர்ம விருப்பம்)</h4>
                                    <a href="#session-4" class="btn-timer" style="margin-top:6px; font-size:0.72rem; padding:2px 7px;">காண்க ➔</a>
                                </td>
                                <td class="col-brief">
                                    • கல்வி, வீடு, வெற்றி போன்ற தர்ம ஆசைகள்; சுய முயற்சி + தெய்வ அனுக்ரஹம்; நேர்த்திக்கடன் &amp; தன்னம்பிக்கை வளர்ச்சி.
                                </td>
                                <td class="col-activities">
                                    <div class="activity-bullet"><strong>செயல்பாடு 4:</strong> தர்ம ஆசை vs சுயநலப் பேராசை (3 தர்ம வடிப்பான் சோதனை). <a href="#annexure-7" class="annex-ref-pill">அனுபந்தம் 7</a></div>
                                </td>
                            </tr>
                            <tr>
                                <td class="col-title">
                                    <span class="session-badge-tag" style="border-color:#ef4444; color:#ef4444;">அஜெண்டா 5 • 35 நிமி</span><br>
                                    <span class="time-pill-tag" style="border-color:#ef4444; color:#ef4444;">03:30 - 04:05</span>
                                    <h4 style="color:#ef4444; font-size:0.98rem; margin-top:3px;">5. நிஷித்தம், வள்ளலார் &amp; பிராயச்சித்தம்</h4>
                                    <a href="#session-5" class="btn-timer" style="margin-top:6px; font-size:0.72rem; padding:2px 7px;">காண்க ➔</a>
                                </td>
                                <td class="col-brief">
                                    • <strong>நிஷித்த கர்மா:</strong> வள்ளலாரின் ‘மனுமுறை கண்ட வாசகம்’ 44 பாவங்களின் முழுப் பட்டியல்.<br>
                                    • <strong>பிராயச்சித்தம்:</strong> மரம் நடுதல், குளம் வெட்டல், சாந்தி ஹோமம்.
                                </td>
                                <td class="col-activities">
                                    <div class="activity-bullet"><strong>செயல்பாடு 5:</strong> வள்ளலார் ஆன்மக் கண்ணாடி &amp; ஆக்கபூர்வ பசுமைப் பிராயச்சித்தப் பரிமாற்றம். <a href="#annexure-7" class="annex-ref-pill">அனுபந்தம் 7</a></div>
                                </td>
                            </tr>
                            <tr>
                                <td class="col-title">
                                    <span class="session-badge-tag" style="border-color:#8b5cf6; color:#8b5cf6;">அஜெண்டா 6 • 25 நிமி</span><br>
                                    <span class="time-pill-tag" style="border-color:#8b5cf6; color:#8b5cf6;">04:05 - 04:30</span>
                                    <h4 style="color:#8b5cf6; font-size:0.98rem; margin-top:3px;">6. நிஷ்காம்ய கர்மா (இறுதி இலக்கு)</h4>
                                    <a href="#session-6" class="btn-timer" style="margin-top:6px; font-size:0.72rem; padding:2px 7px;">காண்க ➔</a>
                                </td>
                                <td class="col-brief">
                                    • 4 ஆசிரமங்கள்; நான் ➔ பிரபஞ்சம் அன்பு விரிவு.<br>
                                    • “நான் தனியாகச் செய்தேன்” என்பது ஏன் தவறு? + ஈஸ்வர சமர்ப்பணம்.
                                </td>
                                <td class="col-activities">
                                    <div class="activity-bullet"><strong>செயல்பாடு 6A (பழைய 1.2):</strong> 16-இணைப்பு சோற்றுச் சங்கிலி முறிவுப் பயிற்சி.</div>
                                    <div class="activity-bullet"><strong>செயல்பாடு 6B:</strong> ஈஸ்வர சமர்ப்பண பலூன்/சீட்டு. <a href="#annexure-8" class="annex-ref-pill">அனுபந்தம் 8</a></div>
                                </td>
                            </tr>
                            <tr>
                                <td class="col-title">
                                    <span class="session-badge-tag" style="border-color:#06b6d4; color:#06b6d4;">அஜெண்டா 7 • 30 நிமி</span><br>
                                    <span class="time-pill-tag" style="border-color:#06b6d4; color:#06b6d4;">04:30 - 05:00</span>
                                    <h4 style="color:#06b6d4; font-size:0.98rem; margin-top:3px;">7. நிறைவுத் தொகுப்பு, வினா &amp; சங்கல்பம்</h4>
                                    <a href="#session-7" class="btn-timer" style="margin-top:6px; font-size:0.72rem; padding:2px 7px;">காண்க ➔</a>
                                </td>
                                <td class="col-brief">
                                    • 6 கர்மாக்களின் தொகுப்பு + மறுசீரமைக்கப்பட்ட 1-பக்க கையேடு.<br>
                                    • “என்னால் என்ன செய்ய முடியும்?” — முன்னோர் வழி கூட்டு சங்கல்பம்.
                                </td>
                                <td class="col-activities">
                                    <div class="activity-bullet"><strong>செயல்பாடு 7.1 (பழைய 2.1):</strong> 12 வாழ்க்கைச் சூழல் கர்ம வகைப்பாட்டுப் போட்டி! <a href="#annexure-9" class="annex-ref-pill">அனுபந்தம் 9</a></div>
                                    <div class="activity-bullet"><strong>நிறைவு:</strong> 1-பக்க கையேடு &amp; கூட்டு சங்கல்பம் <a href="#annexure-10" class="annex-ref-pill">அனுபந்தம் 10</a></div>
                                </td>
                            </tr>
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </section>

    <!-- Workshop Master Timer Strip -->
    <div class="timer-strip no-print">
        <div class="container">
            <div class="timer-inner">
                <div class="clock-box">
                    <i data-lucide="timer" style="color:var(--saffron-primary); width:22px; height:22px;"></i>
                    <span>பட்டறை நேரம்:</span>
                    <span class="clock-time" id="session-clock">05:00:00</span>
                    <button class="btn-timer btn-timer-primary" onclick="toggleSessionTimer()">
                        <i data-lucide="play" id="timer-btn-icon" style="width:14px; height:14px;"></i>
                        <span id="timer-btn-text">டைமர் தொடங்கு</span>
                    </button>
                    <button class="btn-timer" onclick="resetSessionTimer()"><i data-lucide="rotate-ccw" style="width:14px; height:14px;"></i></button>
                </div>
                <div style="display:flex; gap:8px; flex-wrap:wrap;">
                    <a href="#one-pager-takeaway" class="btn-timer" style="border-color:#10b981; color:#10b981;"><i data-lucide="file-check" style="width:14px;"></i> 1-பக்க கையேடு</a>
                    <a href="#annexure-5" class="btn-timer" style="border-color:#ec4899; color:#ec4899;"><i data-lucide="scroll" style="width:14px;"></i> 50 ரிஷிகள் (2 பக்கம்)</a>
                    <a href="#annexures-section" class="btn-timer" style="border-color:#8b5cf6; color:#8b5cf6;"><i data-lucide="paperclip" style="width:14px;"></i> அனுபந்தங்கள் (1-10)</a>
                </div>
            </div>
        </div>
    </div>

    <!-- Sticky 7-Agenda Navigator -->
    <div class="sticky-agenda-wrap no-print">
        <div class="container">
            <div class="agenda-cards-grid-7">
                <a href="#session-1" class="agenda-card-btn active" id="agenda-link-1">
                    <div class="top-row"><span class="hour-tag">அஜெண்டா 1</span><span class="dur-tag">45m</span></div>
                    <div class="topic-name">கர்மா &amp; நோக்கம்</div>
                    <div class="activity-peek">கிருஷ்ணா-ராமா-ஹரி &amp; கோர்ட்</div>
                </a>
                <a href="#session-2" class="agenda-card-btn" id="agenda-link-2">
                    <div class="top-row"><span class="hour-tag">அஜெண்டா 2</span><span class="dur-tag">110m</span></div>
                    <div class="topic-name">நித்யம் + 5 யக்ஞம்</div>
                    <div class="activity-peek">பித்ரு, பூத, நர, ரிஷி, தெய்வ</div>
                </a>
                <a href="#session-3" class="agenda-card-btn" id="agenda-link-3">
                    <div class="top-row"><span class="hour-tag">அஜெண்டா 3</span><span class="dur-tag">30m</span></div>
                    <div class="topic-name">நைமித்திகம் (16)</div>
                    <div class="activity-peek">16 ஷோடச சம்ஸ்காரங்கள்</div>
                </a>
                <a href="#session-4" class="agenda-card-btn" id="agenda-link-4">
                    <div class="top-row"><span class="hour-tag">அஜெண்டா 4</span><span class="dur-tag">25m</span></div>
                    <div class="topic-name">காம்ய கர்மா</div>
                    <div class="activity-peek">3 தர்ம வடிப்பான் பயிற்சி</div>
                </a>
                <a href="#session-5" class="agenda-card-btn" id="agenda-link-5">
                    <div class="top-row"><span class="hour-tag">அஜெண்டா 5</span><span class="dur-tag">35m</span></div>
                    <div class="topic-name">நிஷித்தம் &amp; பரிகாரம்</div>
                    <div class="activity-peek">வள்ளலார் 44 பாவக் கண்ணாடி</div>
                </a>
                <a href="#session-6" class="agenda-card-btn" id="agenda-link-6">
                    <div class="top-row"><span class="hour-tag">அஜெண்டா 6</span><span class="dur-tag">25m</span></div>
                    <div class="topic-name">நிஷ்காம்யம்</div>
                    <div class="activity-peek">16-சோற்று வலை + பலூன்</div>
                </a>
                <a href="#session-7" class="agenda-card-btn" id="agenda-link-7">
                    <div class="top-row"><span class="hour-tag">அஜெண்டா 7</span><span class="dur-tag">30m</span></div>
                    <div class="topic-name">நிறைவு &amp; சங்கல்பம்</div>
                    <div class="activity-peek">12-சூழல் போட்டி + கையேடு</div>
                </a>
            </div>
        </div>
    </div>

    <main class="main-layout">
        <div class="container">

            <!-- ========================================================================= -->
            <!-- AGENDA 1: WHAT IS KARMA (BODY VS MIND INTENTION) + SHAD KARMA FLOW       -->
            <!-- ========================================================================= -->
            <section class="section-block" id="session-1">
                <div class="section-title-wrap">
                    <span class="section-badge"><i data-lucide="compass"></i> அஜெண்டா 1 • 00:00 - 00:45 (45 நிமிடங்கள்)</span>
                    <h2 class="section-heading">1. கர்மா என்றால் என்ன? — உடல் (இந்திரியம்) vs மனம் (நோக்கம்) &amp; ஷட் கருமப் பாய்வு</h2>
                    <p class="section-lead">
                        கர்மா என்பது வெறும் புறச் செயல் மட்டும்தானா, அல்லது மனத்தின் எண்ணமும் நோக்கமுமா? இரண்டு நேரடிச் செயல்பாடுகள் வழியாக இதைத் தெளிவுபடுத்தி, நம் முன்னோர்கள் வகுத்த <strong>ஷட் கருமங்களின் (6 Karmas)</strong> முழு வரைபடத்திற்குள் நுழைவோம்.
                    </p>
                </div>

                <!-- ACTIVITY 1.1: KRISHNA / RAMA / HARI -->
                <div class="activity-card-large act-theme-amber" id="activity-1-1">
                    <div class="activity-header">
                        <div class="activity-title" style="color:#f59e0b;">
                            <i data-lucide="users"></i>
                            செயல்பாடு 1.1: “கிருஷ்ணா • ராமா • ஹரி” — உடல் &amp; இந்திரிய கர்ம விளையாட்டு
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(245,158,11,0.16); color:#f59e0b;"><i data-lucide="clock"></i> 12 நிமிடங்கள்</span>
                            <a href="#annexure-1" class="annex-ref-pill"><i data-lucide="paperclip" style="width:12px;"></i> அனுபந்தம் 1</a>
                        </div>
                    </div>

                    <p style="margin-bottom:10px;">
                        <strong>விளையாட்டு விதிகள் (Karma as Action by Body / Indriyas):</strong> அனைத்துப் பங்கேற்பாளர்களையும் வட்டமாகவோ வரிசையாகவோ நிற்க வைக்கவும். பயிற்றுநர் கீழ்க்காணும் 3 நாமங்களை மாற்றி மாற்றி விரைவாகக் கூறுவார்:
                    </p>
                    <ul class="step-list">
                        <li data-step="1"><strong>“கிருஷ்ணா” (Krishna)</strong> என்றால் — அனைவரும் உடனடியாக <strong>உட்கார வேண்டும் (Sit)</strong>.</li>
                        <li data-step="2"><strong>“ராமா” (Rama)</strong> என்றால் — அனைவரும் உடனடியாக <strong>எழுந்து நிற்க வேண்டும் (Stand)</strong>.</li>
                        <li data-step="3"><strong>“ஹரி” (Hari)</strong> என்றால் — முதல் நபரிலிருந்து தொடங்கி ஒவ்வொரு <strong>இருவரும் (Pairs)</strong> எதிரெதிராகத் திரும்பி ஒருவருக்கு ஒருவர் <strong>கைகூப்பி “நமஸ்தே” (Namaste)</strong> கூற வேண்டும்!</li>
                        <li data-step="4"><strong>நீக்கல் முறை (Elimination):</strong> தவறு செய்பவர்களும், தாமதமாகச் செய்பவர்களும் விளையாட்டிலிருந்து வெளியேறுவார்கள் (Out). இறுதியில் <strong>2 நபர்கள் மட்டுமே</strong> எஞ்சும் வரை விளையாட்டைத் தொடரவும்!</li>
                    </ul>

                    {svg_act_1_1_krishna_rama_hari()}

                    <div class="debrief-box" style="border-color:#f59e0b; background:rgba(245,158,11,0.08);">
                        <strong style="color:#f59e0b;">🎯 விளக்கவுரை (Debrief):</strong><br>
                        இந்த விளையாட்டில் நாம் <strong>காதுகளால்</strong> (கேட்டு), <strong>கண்களால்</strong> (பார்த்து), <strong>கால்களால்</strong> (எழுந்து/அமர்ந்து), <strong>கைகளால்</strong> (நமஸ்தே செய்து) இயங்கினோம். நம் உடலின் 5 ஞானேந்திரியங்களும் 5 கர்மேந்திரியங்களும் இணைந்து செய்த இந்தச் செயலும் ஒரு <strong>கர்மா (உடல் செயல்)</strong> ஆகும்!
                    </div>

                    <div class="activity-takeaway-box" style="border-color:#f59e0b;">
                        <span class="takeaway-label" style="background:#f59e0b; color:#000;">📌 செயல்பாடு 1.1 சுருக்கம் (Takeaway)</span><br>
                        நாம் அன்றாடம் காது, கண், வாய், கை, கால் ஆகிய <strong>இந்திரியங்களால் (Body)</strong> செய்யும் ஒவ்வொரு அசைவும் <em>கர்மா</em>வே! ஆனால் கர்மா என்பது உடலோடு நின்றுவிடுகிறதா? அடுத்த படியில் சோதிப்போம்!
                    </div>
                </div>

                <!-- ACTIVITY 1.2: 1-MIN SILENT SITTING + COURTROOM CORRELATION -->
                <div class="activity-card-large act-theme-violet" id="activity-1-2">
                    <div class="activity-header">
                        <div class="activity-title" style="color:#8b5cf6;">
                            <i data-lucide="brain"></i>
                            செயல்பாடு 1.2: 1-நிமிட நிமிர்ந்த மௌனமும் நீதிமன்றக் கதையும் (Mind Action &amp; Intention)
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(139,92,246,0.16); color:#8b5cf6;"><i data-lucide="clock"></i> 18 நிமிடங்கள்</span>
                            <a href="#annexure-1" class="annex-ref-pill"><i data-lucide="paperclip" style="width:12px;"></i> அனுபந்தம் 1</a>
                        </div>
                    </div>

                    <ul class="step-list">
                        <li data-step="1"><strong>அமைதிப் பயிற்சி:</strong> அனைவரையும் முதுகுத்தண்டு <strong>நிமிர்ந்து அமர்ந்து, இரு கைகளையும் மடியில் கோர்த்து (Folded hands), கண்களை மூடி</strong> சரியாக <strong>1 நிமிடம்</strong> முற்றிலும் மௌனமாக இருக்கச் சொல்லவும்.</li>
                        <li data-step="2"><strong>கேள்வி:</strong> 1 நிமிடம் முடிந்ததும், <em>“இந்த ஒரு நிமிடத்தில் நீங்கள் ஏதாவது செயல் (கர்மா) செய்தீர்களா?”</em> எனக் கேட்கவும். அனைவரும் <strong>“இல்லை (No)”</strong> என்பார்கள்!</li>
                        <li data-step="3"><strong>உண்மை வெளிப்பாடு:</strong> <strong>“இல்லை! உங்கள் உடல் அசையாவிட்டாலும், உங்கள் மனம் (Mind) ஓயாமல் எண்ணங்களால் செயல் செய்தது! உடலால் செய்யும் செயலை விட மனதால் செய்யும் செயலே மிக முக்கியமானது!”</strong></li>
                    </ul>

                    <div class="meditation-timer-box">
                        <div style="font-weight:800; color:#8b5cf6; font-size:0.95rem;">🧘 1-நிமிட நிமிர்ந்த மௌனப் பரிசோதனை (Erect Sitting • Folded Hands • Eyes Closed)</div>
                        <div class="meditation-countdown" id="meditation-timer-display">01:00</div>
                        <div style="display:flex; justify-content:center; gap:10px;" class="no-print">
                            <button class="btn-timer btn-timer-primary" id="btn-med-timer" onclick="startMeditationTimer()" style="background:#8b5cf6; border-color:#8b5cf6; color:#fff;">
                                <i data-lucide="play"></i> 1 நிமிட மௌனம் தொடங்கு
                            </button>
                            <button class="btn-timer" onclick="resetMeditationTimer()"><i data-lucide="rotate-ccw"></i> மீட்டமை</button>
                        </div>
                    </div>

                    <div class="quote-callout" style="border-left-color:#8b5cf6; background:rgba(139,92,246,0.08);">
                        <h4 style="color:#8b5cf6; font-size:1.08rem; margin-bottom:8px;">
                            ⚖️ மன நோக்கத்தின் வலிமை — தீவிரவாதி, சதித்திட்டமிட்டவர், நீதிபதி &amp; காவலர் கதை:
                        </h4>
                        <p style="font-size:0.93rem; line-height:1.75;">
                            • ஒரு தீவிரவாதி ஒரு மனிதனைக் கொலை செய்கிறான்; அவனுக்குக் கொலைக்கான திட்டத்தை மற்றொரு நபர் (Mastermind Planner) வகுத்துக் கொடுத்தார்.<br>
                            • காவல்துறை இருவரையும் பிடித்து நீதிமன்றத்தில் நிறுத்தியது. <strong>நீதிபதி</strong> நேரில் கொன்ற கொலையாளிக்கு <strong>5 ஆண்டுகள் சிறை</strong> கொடுத்தார்; ஆனால் <strong>திட்டமிட்ட நபருக்குத் தூக்குத் தண்டனை (Death Sentence)</strong> விதித்தார்! காரணம்: கொலையைத் தன் <strong>மனதால் (Mind)</strong> திட்டமிட்டுச் செய்தவன் அவனே!<br>
                            • அத்தீர்ப்பின்படி ஒரு <strong>காவலர்</strong> தூக்கிலிட்டு அந்த உயிரைப் பறித்தார்.<br>
                            • இறுதி விளைவு பாருங்கள்: <strong>நீதிபதிக்குப் பதவி உயர்வு (Promotion)</strong> கிடைத்தது; <strong>தூக்கிலிட்ட காவலருக்கு ஊதிய உயர்வு (Increment)</strong> கிடைத்தது; திட்டமிட்டவருக்குத் தூக்கு; கொலையாளிக்கு 5 ஆண்டு சிறை!<br>
                            👉 <strong>ஒப்பீடு:</strong> <strong>நீதிபதியும் திட்டமிட்டவரும்</strong> மனதால் மரணத்தைத் திட்டமிட்டார்கள்! <strong>கொலையாளியும் காவலரும்</strong> உடலால் கொலை எனும் ஒரே புறச் செயலைச் செய்தார்கள்! ஆனால் <strong>மனதில் இருந்த நோக்கம் (Intention)</strong> முற்றிலும் வேறாக இருந்ததால் ஒருவருக்குப் பதவி உயர்வும், மற்றொருவருக்குத் தண்டனையும் கிடைத்தது!
                        </p>
                    </div>

                    {svg_act_1_2_mind_courtroom()}

                    <div class="activity-takeaway-box" style="border-color:#8b5cf6;">
                        <span class="takeaway-label" style="background:#8b5cf6;">📌 செயல்பாடு 1.2 சுருக்கம் (Takeaway)</span><br>
                        புறச் செயல் ஒன்றாக இருந்தாலும், அதன் பலனைத் தீர்மானிப்பது <strong>மனதில் உள்ள தூய நோக்கமே (Clear &amp; Pure Intention)</strong>! எனவே உடலை விட <strong>மனதைத் தூய்மையாக வைப்பதே</strong> உண்மையான கர்ம யோகம்!
                    </div>
                </div>

                <!-- CLOSING QUESTION & SHAD KARMA GROUPING FLOW DIAGRAM -->
                <div class="activity-card-large act-theme-emerald" id="shad-karma-intro">
                    <div class="activity-header">
                        <div class="activity-title" style="color:#10b981;">
                            <i data-lucide="git-branch"></i>
                            அமர்வு 1 நிறைவுக் கேள்வி &amp; ஷட் கருமப் பாய்வுப் படம் (Shad Karma Grouping &amp; Flow)
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(16,185,129,0.15); color:#10b981;"><i data-lucide="clock"></i> 15 நிமிடங்கள்</span>
                            <a href="#annexure-2" class="annex-ref-pill"><i data-lucide="paperclip" style="width:12px;"></i> அனுபந்தம் 2</a>
                        </div>
                    </div>

                    <div class="quote-callout" style="border-left-color:#10b981; background:rgba(16,185,129,0.08);">
                        <h4 style="color:#10b981; font-size:1.1rem; margin-bottom:6px;">
                            ❓ முக்கியக் கேள்வி: “நாம் அனைத்து கர்மாக்களையும் சரிவரச் செய்கிறோமா? (Do we do all karma properly?)”
                        </h4>
                        <p style="font-size:0.94rem; line-height:1.7;">
                            இக்கேள்விக்கு விடையாக, இனி நாம் <strong>கர்மாவைச் சரிவரச் செய்வது எப்படி (How to do Karma properly)</strong> என்பதைக் கற்கப் போகிறோம்! நம் முன்னோர்கள் வாழ்க்கையின் அனைத்துச் செயல்களையும் <strong>ஷட் கருமங்கள் (6 Karmas)</strong> என 2 அடிப்படைத் தொகுப்புகளாகவும், 1 இறுதி இலக்காகவும் வகுத்துள்ளனர்:
                        </p>
                    </div>

                    <div class="card-grid-3">
                        <div class="base-card" style="border-top:4px solid #10b981;">
                            <span class="karma-badge b-nitya" style="margin-bottom:6px;">தொகுப்பு 1</span>
                            <h4 style="color:#10b981;">வாழ்வியல் ஒழுங்கு &amp; வளர்ச்சி கர்மாக்கள்</h4>
                            <p style="font-size:0.84rem; color:var(--text-muted); margin-top:6px;">
                                <strong>(Dharmic Life-Journey Karmas):</strong><br>
                                1. <strong>நித்யம்</strong> (தினசரிப் பஞ்ச யக்ஞம்)<br>
                                2. <strong>நைமித்திகம்</strong> (16 சம்ஸ்காரங்கள், விரதம்)<br>
                                3. <strong>காம்யம்</strong> (தர்ம வழியில் ஆசைகள்)
                            </p>
                        </div>
                        <div class="base-card" style="border-top:4px solid #ef4444;">
                            <span class="karma-badge b-nishiddha" style="margin-bottom:6px;">தொகுப்பு 2</span>
                            <h4 style="color:#ef4444;">எச்சரிக்கை &amp; மனத்தூய்மைக் கர்மாக்கள்</h4>
                            <p style="font-size:0.84rem; color:var(--text-muted); margin-top:6px;">
                                <strong>(Guardrail &amp; Course-Correction Karmas):</strong><br>
                                4. <strong>நிஷித்தம்</strong> (விலக்க வேண்டிய 44 பாவங்கள்)<br>
                                5. <strong>பிராயச்சித்தம்</strong> (தவறுகளுக்கான ஆக்கபூர்வப் பரிகாரம்)
                            </p>
                        </div>
                        <div class="base-card" style="border-top:4px solid #8b5cf6;">
                            <span class="karma-badge b-nishkamya" style="margin-bottom:6px;">இறுதி இலக்கு 🏆</span>
                            <h4 style="color:#8b5cf6;">நிஷ்காம்ய கர்ம யோகம்</h4>
                            <p style="font-size:0.84rem; color:var(--text-muted); margin-top:6px;">
                                <strong>(Final Destination — Selfless Service):</strong><br>
                                தொகுப்பு 1-ஆல் வளர்ந்து, தொகுப்பு 2-ஆல் தூய்மையடைந்த மனம், பலனை ஈஸ்வரனிடம் அர்ப்பணிக்கும் உச்ச நிலை!
                            </p>
                        </div>
                    </div>

                    {svg_shad_karma_flow()}

                    <div class="activity-takeaway-box" style="border-color:#10b981;">
                        <span class="takeaway-label">📌 அஜெண்டா 1 நிறைவுச் சுருக்கம் (Takeaway)</span><br>
                        ஒழுங்கும் தர்ம ஆசையும் (<strong>நித்யம், நைமித்திகம், காம்யம்</strong>) + தற்காப்பு வேலியும் திருத்தமும் (<strong>நிஷித்தம், பிராயச்சித்தம்</strong>) ஆகிய இரண்டும் இணைந்து நம்மை இறுதி இலக்கான <strong>நிஷ்காம்ய கர்ம யோகத்திற்கு</strong> அழைத்துச் செல்கின்றன!
                    </div>
                </div>
            </section>

            <!-- ========================================================================= -->
            <!-- AGENDA 2: NITHYA KARMA + COMPLETE PANCHA MAHA YAGNAM                      -->
            <!-- ========================================================================= -->
            <section class="section-block" id="session-2">
                <div class="section-title-wrap">
                    <span class="section-badge" style="border-color:#10b981; color:#10b981; background:rgba(16,185,129,0.12);"><i data-lucide="flame"></i> அஜெண்டா 2 • 00:45 - 02:35 (110 நிமிடங்கள்)</span>
                    <h2 class="section-heading">2. நித்ய கர்மா &amp; பஞ்ச மகா யக்ஞங்கள் (Nithya Karma &amp; All 5 Pancha Maha Yagnas)</h2>
                    <p class="section-lead">
                        தொகுப்பு 1-இன் முதல் படியான <strong>நித்ய கர்மா (Nithya Karma)</strong> எனும் தினசரி கட்டாயக் கடமையோடு தொடங்கி, அதன் ஆன்மத் தூண்களாக விளங்கும் <strong>பஞ்ச மகா யக்ஞங்கள் (5 பிரபஞ்சக் கடன்கள்)</strong> அனைத்தையும் முழுமையாகப் பயிற்சி செய்வோம்.
                    </p>
                </div>

                <!-- Nithya Karma Intro Box -->
                <div class="activity-card-large act-theme-emerald" style="margin-top:0;">
                    <div class="activity-header">
                        <div class="activity-title" style="color:#10b981;">
                            <i data-lucide="sunrise"></i>
                            நித்ய கர்மா விளக்கம் (Nithya Karma — Daily Obligatory Duties)
                        </div>
                        <span class="karma-badge b-nitya">கர்மம் 1 • தினசரி கட்டாயக் கடமை</span>
                    </div>
                    <p style="font-size:0.95rem; line-height:1.75; margin-bottom:10px;">
                        <strong>நித்ய கர்மா</strong> என்பது உடல் மற்றும் மனத்தூய்மையைக் காக்க ஒவ்வொரு நாளும் தவறாமல் செய்ய வேண்டிய கடமைகளாகும். இவற்றைச் செய்வதால் தனிப்பட்ட லாபம் இல்லையெனினும், <strong>செய்யத் தவறினால் பிரத்யவாய தோஷம் (மனமாசு &amp; ஒழுங்குச் சிதைவு)</strong> ஏற்படும். காலை விழிப்பு முதல் இரவு சரணாகதி வரை (கர தரிசனம், பூமி வந்தனம், நீராடல், சூரிய நமஸ்காரம், <strong>பஞ்ச மகா யக்ஞம்</strong>) நித்ய கர்மாவின் உயிர்நாடியாகும்!
                    </p>
                    <div class="quote-callout" style="border-left-color:#10b981; background:rgba(16,185,129,0.08); margin-bottom:0;">
                        <h4 style="color:#10b981; font-size:1.08rem; margin-bottom:6px;">🔥 ஏன் பஞ்ச மகா யக்ஞம்? (நித்ய கர்மாவின் 5 பிரபஞ்சக் கடன்கள்)</h4>
                        <p style="font-size:0.92rem; line-height:1.68;">
                            மனிதன் பிறக்கும்போதே 5 பெருங்கடன்களோடு பிறக்கிறான்: <strong>(1) பித்ரு யக்ஞம்</strong> (பெற்றோர் &amp; முன்னோர் கடன்), <strong>(2) பூத யக்ஞம்</strong> (இயற்கை &amp; சக உயிரினக் கடன்), <strong>(3) நர / மனுஷ்ய யக்ஞம்</strong> (சமுதாய மனிதர்களின் கடன்), <strong>(4) ரிஷி யக்ஞம்</strong> (ஞானம் தந்த ரிஷிகளின் கடன்), <strong>(5) தெய்வ யக்ஞம்</strong> (பிரபஞ்சப் பரம்பொருள் கடன்). கீழே இவை ஐந்தும் முழுமையாக இடம்பெற்றுள்ளன!
                        </p>
                    </div>
                    {svg_yagnam_visual("🎨 பட விளக்கம்: நித்ய கர்மாவின் 5 தினசரி பிரபஞ்சக் கடன்கள் (Pancha Maha Yagnas)", "#10b981", [("👨‍👩‍👦", "1. பித்ரு யக்ஞம்", "பெற்றோர் & முன்னோர்"), ("🌳", "2. பூத யக்ஞம்", "இயற்கை & உயிரினம்"), ("🤝", "3. நர யக்ஞம்", "சமுதாய மனிதர்கள்"), ("📜", "4. ரிஷி யக்ஞம்", "ஞானம் தந்த ரிஷிகள்"), ("🕉️", "5. தெய்வ யக்ஞம்", "பிரபஞ்சப் பரம்பொருள்")])}
                    <div class="activity-takeaway-box" style="border-color:#10b981;">
                        <span class="takeaway-label">📌 நித்ய கர்மா சுருக்கம் (Takeaway)</span><br>
                        தினசரி ஒழுக்கமும் பஞ்ச மகா யக்ஞங்களுமே நம் ஆன்மீக வாழ்வின் அசைக்க முடியாத அடித்தளம்!
                    </div>
                </div>

                <!-- 2.1 PITRU YAGNAM -->
                <div class="activity-card-large act-theme-blue" id="activity-2-1">
                    <div class="activity-header">
                        <div class="activity-title" style="color:#3b82f6;">
                            <i data-lucide="users"></i>
                            2.1 பித்ரு யக்ஞம் &amp; நட்சத்திர நினைவுக் கட்ட செயல்முறை (Pitru Yagnam &amp; 5-Stage Star Matrix)
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(59,130,246,0.15); color:#3b82f6;"><i data-lucide="clock"></i> 20 நிமிடங்கள்</span>
                            <a href="#annexure-3" class="annex-ref-pill"><i data-lucide="paperclip" style="width:12px;"></i> அனுபந்தம் 3</a>
                        </div>
                    </div>

                    <p style="margin-bottom:10px;">
                        <strong>செயல்முறை விளக்கம்:</strong> போர்டில் 5 வயதுப் பிரிவுகள் வரையப்பட்டுள்ளன (0-5 | 5-10 | 10-18 | 18-60 | &gt;60 வயது). ஒவ்வொருவருக்கும் தலா 10 நட்சத்திரங்கள் (⭐) வழங்கப்படுகின்றன. உங்கள் வாழ்க்கையில் நடந்த நிகழ்வுகள் எந்த வயதில் தெளிவாக நினைவிருக்கிறதோ அங்கு உங்கள் 10 நட்சத்திரங்களைப் பகிர்ந்து வைக்க வேண்டும்.
                    </p>

                    {svg_yagnam_visual("🎨 பட விளக்கம்: 0-5 வயதில் பெற்றோர் நமக்கு Software ஏற்றினர்; >60 வயதில் அவர்களைக் காப்பதே பித்ரு யக்ஞம்!", "#3b82f6", [("👶", "0-5 வயது", "வெறும் Hardware (0 நட்சத்திரம்)"), ("🎓", "5-60 வயது", "சுய நினைவு & வளர்ச்சி"), ("🐾", "விலங்குகள் vs மனிதன்", "பூனை/நாய் வாரங்கள்; மனிதன் 25+ Yrs"), ("👴👵", ">60 இரண்டாம் குழந்தை", "பெற்றோரைக் காக்கும் கடன்!")])}

                    <div class="star-board-wrap">
                        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
                            <h4 style="color:#3b82f6; font-family:var(--font-heading);">⭐ ஊடாடும் நட்சத்திர நினைவுக் கட்டப் பலகை</h4>
                            <span style="font-weight:700; font-size:0.85rem; color:var(--text-muted);">மீதமுள்ள நட்சத்திரங்கள்: <span id="stars-remaining" style="color:var(--saffron-primary); font-size:1.1rem; font-weight:800;">0</span></span>
                        </div>
                        <div class="star-columns-grid">
                            <div class="star-col"><div class="star-col-title">0 - 5 வயது</div><div class="star-count-display" id="star-count-0">⭐ 0</div><div class="star-action-btns"><button class="btn-star-pm" onclick="changeStar(0, 1)">+</button><button class="btn-star-pm" onclick="changeStar(0, -1)">-</button></div><small style="color:var(--text-dim);">குழந்தைப் பருவம்</small></div>
                            <div class="star-col"><div class="star-col-title">5 - 10 வயது</div><div class="star-count-display" id="star-count-1">⭐ 1</div><div class="star-action-btns"><button class="btn-star-pm" onclick="changeStar(1, 1)">+</button><button class="btn-star-pm" onclick="changeStar(1, -1)">-</button></div><small style="color:var(--text-dim);">பள்ளித் தொடக்கம்</small></div>
                            <div class="star-col"><div class="star-col-title">10 - 18 வயது</div><div class="star-count-display" id="star-count-2">⭐ 3</div><div class="star-action-btns"><button class="btn-star-pm" onclick="changeStar(2, 1)">+</button><button class="btn-star-pm" onclick="changeStar(2, -1)">-</button></div><small style="color:var(--text-dim);">இளமைப் பருவம்</small></div>
                            <div class="star-col"><div class="star-col-title">18 - 60 வயது</div><div class="star-count-display" id="star-count-3">⭐ 6</div><div class="star-action-btns"><button class="btn-star-pm" onclick="changeStar(3, 1)">+</button><button class="btn-star-pm" onclick="changeStar(3, -1)">-</button></div><small style="color:var(--text-dim);">செயல் வாழ்வு</small></div>
                            <div class="star-col"><div class="star-col-title">&gt; 60 வயது</div><div class="star-count-display" id="star-count-4">⭐ 0</div><div class="star-action-btns"><button class="btn-star-pm" onclick="changeStar(4, 1)">+</button><button class="btn-star-pm" onclick="changeStar(4, -1)">-</button></div><small style="color:var(--text-dim);">முதுமைப் பருவம்</small></div>
                        </div>
                    </div>

                    <div class="debrief-box" style="border-color:#3b82f6; background:rgba(59,130,246,0.08);">
                        <strong style="color:#3b82f6;">🎯 வியப்பூட்டும் முடிவு &amp; மனிதப் பிறவியின் உண்மை:</strong><br>
                        போர்டில் <strong>0-5 வயது &amp; &gt;60 வயது கட்டங்கள் காலியாக இருக்கும்!</strong><br>
                        • <strong>மனிதன் பிறக்கும் போது வெறும் வன்பொருள் (Born as Hardware without Software):</strong> எச்சில் துப்பவோ மலம் கழிக்கவோ நடக்கவோ தெரியாது. பெற்றோர் இரவு பகல் பாராமல் மடியில் சுமந்து மென்பொருளை (Software) ஏற்றுகிறார்கள்.<br>
                        • <strong>விலங்கு உலகத்தோடு ஒப்பிடுங்கள்:</strong> பூனை: 6-8 வாரம் | நாய்: 7-8 வாரம் | கழுகு: 10-12 வாரம் | குதிரை: 1-2 மணி நேரத்தில் ஓடும் | யானை: 3-5 ஆண்டுகள். <strong>மனிதன் மட்டுமே 25 ஆண்டுகள், ஏன் வாழ்நாள் இறுதி வரை காக்கிறான்!</strong><br>
                        • <strong>இரண்டாம் குழந்தைப் பருவம் (&gt;60 வயது):</strong> முதுமையில் குழந்தையாக மாறும் பெற்றோரைப் பாதுகாப்பதே நமது முதன்மையான <strong>பித்ரு யக்ஞம்!</strong>
                    </div>

                    <div class="activity-takeaway-box" style="border-color:#3b82f6;">
                        <span class="takeaway-label" style="background:#3b82f6;">📌 பித்ரு யக்ஞச் சுருக்கம் (Takeaway)</span><br>
                        நம்மை 0–5 வயதில் தாங்கிய பெற்றோரை, அவர்கள் &gt;60 வயதில் மீண்டும் குழந்தையாகும்போது அன்போடும் பொறுமையோடும் தாங்குவதும், முன்னோரை நன்றியுடன் நினைப்பதும் தினசரி பித்ரு கடன்!
                    </div>
                </div>

                <!-- 2.2 BHUTA YAGNAM -->
                <div class="activity-card-large act-theme-emerald" id="activity-2-2">
                    <div class="activity-header">
                        <div class="activity-title" style="color:#10b981;">
                            <i data-lucide="trees"></i>
                            2.2 பூத யக்ஞம் &amp; இயற்கையின் 10 கண்ணுக்குத் தெரியாத கொடைகள் (Bhuta Yagnam)
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(16,185,129,0.15); color:#10b981;"><i data-lucide="clock"></i> 20 நிமிடங்கள்</span>
                            <span class="badge-pill" style="background:rgba(16,185,129,0.15); color:#10b981;">10 மில்லியன் உயிரினங்கள்</span>
                        </div>
                    </div>

                    <p style="margin-bottom:10px;">
                        நாம் சுவாசிக்கும் ஒவ்வொரு மூச்சிலும் பருகும் ஒவ்வொரு சொட்டு நீரிலும் இயற்கையின் பல்லாயிரம் உயிரினங்கள் நமக்கு ஓயாது சேவை செய்கின்றன:
                    </p>

                    {svg_yagnam_visual("🎨 பட விளக்கம்: 10 மில்லியன் உயிரினங்களின் கூட்டுக் கொடையால் நாம் வாழ்கிறோம் — பூத மரியாதை!", "#10b981", [("🌳", "மரங்கள் & மண்புழு", "ஆக்ஸிஜன் & இயற்கை உரம்"), ("🐝", "தேனீ & பறவை", "மகரந்தம் & விதைப் பரப்பல்"), ("🌧️", "சூரியன் & ஆறு", "மழைச் சுழற்சி & வண்டல்"), ("🐄", "பசு & நுண்ணுயிர்", "பால், ஆவுரஞ்சிக் கல் & தூய்மை")])}

                    <div class="card-grid-2">
                        <div class="base-card"><h4 style="color:#10b981;">1. மரங்கள் (Trees): CO2 உட்கொண்டு O2 தருதல்</h4><p style="font-size:0.84rem; color:var(--text-muted);">மனிதன் வெளியேற்றும் கரியமில வாயுவை உறிஞ்சி பிராண வாயுவை (Oxygen) இலவசமாகத் தருகின்றன.</p></div>
                        <div class="base-card"><h4 style="color:#10b981;">2. தேனீக்கள் (Bees): அயல் மகரந்தச் சேர்க்கை</h4><p style="font-size:0.84rem; color:var(--text-muted);">பூக்களிடையே மகரந்தத்தைச் சுமந்து பயிர்களைப் பெருக்குகின்றன. தேனீக்கள் அழிந்தால் மனித குலம் 4 ஆண்டுகளில் பட்டினியால் அழியும்!</p></div>
                        <div class="base-card"><h4 style="color:#10b981;">3. பறவைகள் (Birds): விதைகளைப் பரப்புதல்</h4><p style="font-size:0.84rem; color:var(--text-muted);">காட்டுப் பழங்களைத் தின்று மலைகளிலும் காடுகளிலும் எச்சமிட்டு அடர்ந்த காடுகளை உருவாக்குகின்றன.</p></div>
                        <div class="base-card"><h4 style="color:#10b981;">4. சூரியன் &amp; பெருங்கடல்: மழைச் சுழற்சி</h4><p style="font-size:0.84rem; color:var(--text-muted);">உப்புநீரை ஆவியாக்கி, மேகங்களாக்கி, தித்திக்கும் நன்னீராக மழையாகப் பொழிகின்றன.</p></div>
                        <div class="base-card"><h4 style="color:#10b981;">5. மண்புழுக்கள்: நிலத்தின் உழவர்கள்</h4><p style="font-size:0.84rem; color:var(--text-muted);">மண்ணைத் தின்று செரித்து காற்றோட்டம் தந்து, உலகிலேயே சிறந்த இயற்கை உரத்தை உருவாக்குகின்றன.</p></div>
                        <div class="base-card"><h4 style="color:#10b981;">6. அலையாத்திக் காடுகள்: சுனாமி அரண்</h4><p style="font-size:0.84rem; color:var(--text-muted);">ஆழ்கடலின் ராட்சத அலைகளையும் சுனாமியையும் தடுத்து கடற்கரை ஊர்களைக் காக்கும் இயற்கை மதில்சுவர்.</p></div>
                        <div class="base-card"><h4 style="color:#10b981;">7. பசு &amp; காளை: அமுதப் பால் &amp; உரம்</h4><p style="font-size:0.84rem; color:var(--text-muted);">புல்லைத் தின்று அமிர்தமாகப் பால் தருகிறது; சாணமும் கோமியமும் பூமியைக் காக்கும் பஞ்சகவ்யம்.</p></div>
                        <div class="base-card"><h4 style="color:#10b981;">8. ஆறுகள்: வண்டல் மண் &amp; நாகரிகம்</h4><p style="font-size:0.84rem; color:var(--text-muted);">மலைகளில் தோன்றி தாதுக்கள் நிறைந்த வண்டல் மண்ணைச் சுமந்து வந்து சோறூட்டுகின்றன.</p></div>
                        <div class="base-card"><h4 style="color:#10b981;">9. நுண்ணுயிரிகள்: கழிவுச் சிதைவு</h4><p style="font-size:0.84rem; color:var(--text-muted);">இறந்த இலைகள், குப்பைகளை மக்கச்செய்து மீண்டும் உரமாக மாற்றி பூமியைத் தூய்மைப்படுத்துகின்றன.</p></div>
                        <div class="base-card"><h4 style="color:#10b981;">10. ஓசோன் படலம்: கதிர்வீச்சுப் பாதுகாப்பு</h4><p style="font-size:0.84rem; color:var(--text-muted);">விண்ணிலிருந்து வரும் கொடிய புற ஊதாக் கதிர்களிடமிருந்து (UV rays) அனைத்து ஜீவராசிகளையும் காக்கும் குடை.</p></div>
                    </div>

                    <div class="quote-callout" style="border-left-color:#10b981; background:rgba(16,185,129,0.08); margin-top:16px;">
                        <h4 style="color:#10b981; font-size:1.06rem; margin-bottom:6px;">🏛️ பண்டைய பாரதத்தின் பூத மரியாதை vs நவீனச் சுரண்டல்:</h4>
                        <p style="font-size:0.92rem; line-height:1.7;">
                            • <strong>மரம் வெட்டும் சடங்கு:</strong> ஒரு மரத்தை வெட்ட வேண்டியிருந்தால், அதனிடம் மன்னிப்பு வேண்டி 5-10 மரக்கன்றுகளை நட்டு அவை மனித உயரம் வளர்ந்த பின்னரே வெட்டுவார்கள்!<br>
                            • <strong>ஆவுரஞ்சிக் கல் (Cow Rubbing Stone):</strong> மாடுகள் அரிப்பைப் போக்கிக் கொள்ள வழியெங்கும் <em>‘ப’ வடிவக் கற்களை</em> நட்டு வைத்த தமிழர் கருணை!<br>
                            • <strong>திருக்கோயில் குளங்கள்:</strong> நிலத்தடி நீரைச் சேமித்து சகல உயிர்களுக்கும் தாகம் தீர்த்தன.
                        </p>
                    </div>

                    <div class="activity-takeaway-box" style="border-color:#10b981;">
                        <span class="takeaway-label">📌 பூத யக்ஞச் சுருக்கம் (Takeaway)</span><br>
                        பூமி மனிதனுக்கு மட்டும் சொந்தமல்ல; 84 லட்சம் ஜீவராசிகளுக்கும் உரியது! நீரைச் சேமிப்போம், பிளாஸ்டிக் தவிர்ப்போம், பறவை-எறும்புகளுக்கு உணவிடுவோம், மரங்களை நடுவோம்!
                    </div>
                </div>

                <!-- 2.3 NARA / MANUSHYA YAGNAM -->
                <div class="activity-card-large act-theme-amber" id="activity-2-3">
                    <div class="activity-header">
                        <div class="activity-title" style="color:#f59e0b;">
                            <i data-lucide="handshake"></i>
                            2.3 நர / மனுஷ்ய யக்ஞம்: மனித ஆதரவுச் சங்கிலி விவாதம் (Human Support Chain Challenge)
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(245,158,11,0.15); color:#f59e0b;"><i data-lucide="clock"></i> 20 நிமிடங்கள்</span>
                            <a href="#annexure-4" class="annex-ref-pill"><i data-lucide="paperclip" style="width:12px;"></i> அனுபந்தம் 4</a>
                        </div>
                    </div>

                    <p style="margin-bottom:10px;">
                        <strong>விளையாட்டு முறை:</strong> அரங்கம் அணி 'அ' &amp; அணி 'ஆ' என இரு அணிகளாகப் பிரிக்கப்படுகிறது. அணி 'அ' ஒரு சமுதாயத் தொழிலாளரின் பெயரைக் கூறும் (எ.கா: <em>ஆசிரியர்</em>); அணி 'ஆ' அவர் செய்யும் நன்மையைக் கூறும். பின் அணி 'ஆ' அடுத்த மனிதரைக் கூறும் (<em>துப்புரவுப் பணியாளர்</em>); அணி 'அ' நன்மையைக் கூறும். ஒரு அணி திணறும் வரை சங்கிலி தொடரும்!
                    </p>

                    {svg_yagnam_visual("🎨 பட விளக்கம்: நாம் தனித்தீவுகள் அல்ல — சமுதாயத்தின் ஒவ்வொரு மனிதரின் உழைப்பாலும் வாழ்கிறோம்!", "#f59e0b", [("👩‍🏫", "ஆசிரியர்", "அறிவு & ஒழுக்கம்"), ("🧹", "துப்புரவுப் பணியாளர்", "நோயிலிருந்து பாதுகாப்பு"), ("🌾", "விவசாயி & ஓட்டுநர்", "உணவு & போக்குவரத்து"), ("🪖", "ராணுவ வீரர் & மருத்துவர்", "எல்லை & உயிர் காப்பு")])}

                    <div class="interactive-widget">
                        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:10px;">
                            <h4 style="color:var(--saffron-primary); font-family:var(--font-heading);">📋 நர யக்ஞ நேரடி விவாதப் பலகை (Live Match Logger)</h4>
                            <div style="display:flex; gap:8px;" class="no-print">
                                <button class="btn-timer" onclick="addNaraChainItem()"><i data-lucide="plus"></i> புதிய தொழில் சேர்</button>
                                <button class="btn-timer" onclick="resetNaraChain()"><i data-lucide="rotate-ccw"></i> மீட்டமை</button>
                            </div>
                        </div>
                        <div id="nara-chain-list" style="display:grid; grid-template-columns:repeat(2, 1fr); gap:10px;"></div>
                    </div>

                    <div class="activity-takeaway-box" style="border-color:#f59e0b;">
                        <span class="takeaway-label" style="background:#f59e0b; color:#000;">📌 நர யக்ஞச் சுருக்கம் (Takeaway)</span><br>
                        நாம் யாருமே தனித்தீவுகள் அல்ல! சமுதாயமே நம்மைத் தாங்குகிறது. எனவே சக மனிதர்களிடம் <strong>கருணை, புன்னகை, இன்சொல், நியாயமான ஊதியம் &amp; அதிதி உபசரிப்பு</strong> காட்டுவதே மனுஷ்ய யக்ஞம்!
                    </div>
                </div>

                <!-- 2.4 RISHI YAGNAM -->
                <div class="activity-card-large act-theme-violet" id="activity-2-4">
                    <div class="activity-header">
                        <div class="activity-title" style="color:#8b5cf6;">
                            <i data-lucide="scroll"></i>
                            2.4 ரிஷி யக்ஞம்: பாரதத்தின் 50 முக்கிய ரிஷிகள் &amp; நைமிசாரண்ய மகா சபை
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(139,92,246,0.15); color:#8b5cf6;"><i data-lucide="clock"></i> 20 நிமிடங்கள்</span>
                            <a href="#annexure-5" class="annex-ref-pill"><i data-lucide="paperclip" style="width:12px;"></i> 2-பக்க அச்சு: அனுபந்தம் 5</a>
                        </div>
                    </div>

                    {svg_yagnam_visual("🎨 பட விளக்கம்: நைமிசாரண்ய ரிஷிகள் 100 ஆண்டுகளுக்கு ஒருமுறை கூடி நமக்குப் பண்பாட்டையும் 16 சம்ஸ்காரங்களையும் வழங்கினர்!", "#8b5cf6", [("🌲", "நைமிசாரண்ய மாநாடு", "சௌனகர், சூதர், வியாசர்"), ("📜", "50 முக்கிய ரிஷிகள்", "வேதம், அறிவியல், சித்தர்கள்"), ("🎉", "பண்பாட்டுக் கொடை", "விழாக்கள் & 16 சம்ஸ்காரம்"), ("🌟", "உங்கள் 2 ரிஷிகள்", "தேர்ந்தெடுத்துப் பின்பற்றுக!")])}

                    <div class="quote-callout" style="border-left-color:#8b5cf6; background:rgba(139,92,246,0.08);">
                        <h4 style="color:#8b5cf6; font-size:1.08rem; margin-bottom:6px;">🌲 நைமிசாரண்யத்தில் 100 ஆண்டுகளுக்கு ஒருமுறை கூடிய முனிவர்கள் மாநாடு:</h4>
                        <p style="font-size:0.92rem; line-height:1.7;">
                            பண்டைய பாரதத்தில் 100 ஆண்டுகளுக்கு ஒருமுறை சௌனக மகரிஷி, சூத பௌராணிகர், வியாசர் தலைமையில் ரிஷிகள் <strong>நைமிசாரண்யத்தில்</strong> கூடி சமுதாய ஒழுங்கை வகுப்பார்கள்.
                            நாம் கொண்டாடும் <strong>தீபாவளி, பொங்கல், சிவராத்திரி, நவராத்திரி</strong> மற்றும் பிறப்பு முதல் இறப்பு வரையிலான <strong>16 சம்ஸ்காரங்கள்</strong> அனைத்தும் அவர்கள் கொடுத்த கொடையே!
                            <strong>ரிஷி யக்ஞம் என்பது:</strong> 1 அல்லது 2 ரிஷிகளின் போதனைகளைத் தேர்ந்தெடுத்துப் படித்து வாழ்க்கையில் நடைமுறைப்படுத்துவதாகும்!
                        </p>
                    </div>

                    <div class="interactive-widget">
                        <div class="rishi-toolbar">
                            <div class="search-input-box">
                                <i data-lucide="search"></i>
                                <input type="text" id="rishi-search-box" placeholder="ரிஷியின் பெயர் அல்லது பங்களிப்பைத் தேடுக..." oninput="filterRishis()">
                            </div>
                            <span style="font-size:0.85rem; font-weight:700; color:var(--saffron-primary);" id="rishi-counter-text">காண்கிறது: 50 / 50 ரிஷிகள்</span>
                        </div>
                        <div class="category-pill-group" id="rishi-cat-pills">
                            <button class="btn-cat-pill active" onclick="setRishiCategory('all', this)">அனைத்தும் (Top 50)</button>
                            <button class="btn-cat-pill" onclick="setRishiCategory('saptarishi', this)">சப்தரிஷிகள் &amp; பிரஜாபதிகள்</button>
                            <button class="btn-cat-pill" onclick="setRishiCategory('vedic', this)">வேத ரிஷிகள்</button>
                            <button class="btn-cat-pill" onclick="setRishiCategory('rishika', this)">வேத ரிஷிகைகள்</button>
                            <button class="btn-cat-pill" onclick="setRishiCategory('upanishad', this)">உபநிடத ரிஷிகள்</button>
                            <button class="btn-cat-pill" onclick="setRishiCategory('siddha', this)">சித்தர்கள் &amp; அருளாளர்கள்</button>
                            <button class="btn-cat-pill" onclick="setRishiCategory('shastra', this)">சாஸ்திர &amp; விஞ்ஞானிகள்</button>
                        </div>
                        <div class="rishi-list-scroll" id="rishi-list-container"></div>
                        <div style="background:var(--bg-card); border:1px solid var(--border-color); border-radius:var(--radius-sm); padding:14px; margin-top:14px; display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:10px;" class="no-print">
                            <div>
                                <h4 style="color:var(--saffron-primary); font-size:0.98rem;">🌟 என் வாழ்விற்கான 2 வழிகாட்டி ரிஷிகள் (My 2 Guiding Rishis)</h4>
                                <p style="font-size:0.8rem; color:var(--text-muted);">இரு ரிஷிகளைத் தேர்ந்தெடுத்து அவர்களின் ஞானத்தைக் கடைப்பிடிக்க உறுதி எடுங்கள் (50 ரிஷிகள் 2-பக்க அச்சுக்கு அனுபந்தம் 5 காண்க).</p>
                            </div>
                            <button class="btn-timer btn-timer-primary" onclick="randomPickTwoRishis()"><i data-lucide="sparkles"></i> 2 ரிஷிகளைப் பரிந்துரை செய்</button>
                        </div>
                        <div id="picked-rishis-display" style="display:none; margin-top:12px; padding:14px; border-radius:var(--radius-sm); background:rgba(139,92,246,0.12); border:1px solid #8b5cf6;"></div>
                    </div>

                    <div class="activity-takeaway-box" style="border-color:#8b5cf6;">
                        <span class="takeaway-label" style="background:#8b5cf6;">📌 ரிஷி யக்ஞச் சுருக்கம் (Takeaway)</span><br>
                        நம் பண்பாடும் சாஸ்திரங்களும் ரிஷிகளின் தவத்தால் கிடைத்தவை! 50 முக்கிய ரிஷிகளில் <strong>குறைந்தது 2 ரிஷிகளை</strong> வழிகாட்டியாகத் தேர்ந்தெடுத்து, அடுத்த தலைமுறைக்கும் கடத்துவதே ரிஷி யக்ஞம்!
                    </div>
                </div>

                <!-- 2.5 DEIVA YAGNAM -->
                <div class="activity-card-large act-theme-cyan" id="activity-2-5">
                    <div class="activity-header">
                        <div class="activity-title" style="color:#06b6d4;">
                            <i data-lucide="sun-medium"></i>
                            2.5 தெய்வ யக்ஞம்: சிவபுராண பாராயணம், உடலின் அற்புதம் &amp; பிரபஞ்ச ஜூம்
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(6,182,212,0.15); color:#06b6d4;"><i data-lucide="clock"></i> 20 நிமிடங்கள்</span>
                            <a href="#annexure-6" class="annex-ref-pill"><i data-lucide="paperclip" style="width:12px;"></i> அனுபந்தம் 6</a>
                        </div>
                    </div>

                    {svg_yagnam_visual("🎨 பட விளக்கம்: 84 லட்சம் பிறவிக்குப் பின் கிடைத்த உடல் + 2 லட்சம் கோடி விண்மீன் மண்டலங்கள் — எதற்கு அகந்தை?", "#06b6d4", [("🕉️", "சிவபுராணம்", "84 லட்சம் பிறவிக் கருணை"), ("🫀", "உடலின் 4 இயந்திரம்", "1 லட்சம் இதயத் துடிப்பு/நாள்"), ("🌌", "பிரபஞ்ச ஜூம்", "2 Trillion விண்மீன் மண்டலம்"), ("✨", "தத்துவமசி", "நானும் அந்தப் பேரொளியின் துளி")])}

                    <div class="quote-callout" style="border-left-color:#06b6d4; background:rgba(6,182,212,0.08);">
                        <h4 style="color:#06b6d4; font-size:1.08rem; margin-bottom:6px;">🕉️ மாணிக்கவாசகரின் சிவபுராண கூட்டுப் பாராயணம்:</h4>
                        <p style="font-size:1.02rem; line-height:1.85; font-family:var(--font-heading);">
                            “புல்லாகிப் பூடாய்ப் புழுவாய் மரமாகிப் பல்விருக மாகிப் பறவையாய்ப் பாம்பாகிக்<br>
                            கல்லாய் மனிதராய்ப் பேயாய்க் கணங்களாய் வல்லசுர ராகி முனிவராய்த் தேவராய்ச்<br>
                            செல்லாஅ நின்றஇத் தாவர சங்கமத்துள் எல்லாப் பிறப்பும் பிறந்திளைத்தேன் எம்பெருமான்<br>
                            மெய்யேஉன் பொன்னடிகள் கண்டின்று வீடுற்றேன்!”
                        </p>
                    </div>

                    <div class="interactive-widget">
                        <h4 style="color:var(--saffron-primary); font-family:var(--font-heading); margin-bottom:6px;">🫀 உடலின் உள்ளே நடக்கும் 4 தானியங்கி அற்புதங்கள் (Involuntary Miracles)</h4>
                        <div class="card-grid-4">
                            <div class="base-card"><h5 style="color:#ef4444;">❤️ இரத்த ஓட்டம்</h5><p style="font-size:0.78rem; color:var(--text-muted);">இதயம் தினமும் 1,00,000 முறை தானாகத் துடிக்கிறது.</p></div>
                            <div class="base-card"><h5 style="color:#f59e0b;">🍽️ செரிமானம்</h5><p style="font-size:0.78rem; color:var(--text-muted);">சோற்றை இரத்தமாக மாற்றும் ரசவாதம் தானாக நடக்கிறது.</p></div>
                            <div class="base-card"><h5 style="color:#8b5cf6;">⚡ நரம்பு மண்டலம்</h5><p style="font-size:0.78rem; color:var(--text-muted);">வினாடிக்குக் கோடிக்கணக்கான மின் சமிக்ஞைகள்.</p></div>
                            <div class="base-card"><h5 style="color:#06b6d4;">💧 கழிவுநீக்கம்</h5><p style="font-size:0.78rem; color:var(--text-muted);">சிறுநீரகம் தினம் 180 லிட்டர் இரத்தத்தைச் சுத்திகரிக்கிறது.</p></div>
                        </div>
                    </div>

                    <div class="interactive-widget">
                        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:10px;">
                            <h4 style="color:#06b6d4; font-family:var(--font-heading);">🌌 பிரபஞ்ச அளவுகோல் ஜூம்: “நாம் தூசு கூட அல்ல!”</h4>
                            <span style="font-size:0.82rem; color:var(--text-dim);">நிலையை நகர்த்திக் காண்க</span>
                        </div>
                        <input type="range" min="1" max="8" value="1" id="cosmic-slider" oninput="updateCosmicScale(this.value)" style="width:100%; accent-color:#06b6d4; margin-bottom:12px;">
                        <div class="base-card" style="text-align:center; padding:18px; border:2px solid #06b6d4; background:rgba(6,182,212,0.06);">
                            <div style="font-size:2.2rem; margin-bottom:6px;" id="cosmic-icon">🏛️</div>
                            <h3 style="font-family:var(--font-heading); color:#06b6d4; margin-bottom:4px;" id="cosmic-title">நிலை 1: இந்தப் பயிற்சி அரங்கம் (This Workshop Hall)</h3>
                            <p style="font-size:0.9rem; color:var(--text-muted); max-width:680px; margin:0 auto;" id="cosmic-desc">நாம் தற்போது அமர்ந்திருக்கும் சில நூறு சதுர அடி அறை. இங்கு அமர்ந்து கொண்டு நாம் நம்மைப் பேரறிவாளியாக நினைக்கிறோம்.</p>
                        </div>
                    </div>

                    <div class="activity-takeaway-box" style="border-color:#06b6d4;">
                        <span class="takeaway-label" style="background:#06b6d4; color:#000;">📌 தெய்வ யக்ஞச் சுருக்கம் (Takeaway)</span><br>
                        நம் உடலையும் இந்தப் பிரபஞ்சத்தையும் இயக்குவது ஒரே பரம்பொருள் (<strong>தத்துவமசி</strong>)! தினம் 1 நிமிடம் அமைதியாக அமர்ந்து பிரபஞ்ச சக்திக்கு நன்றி செலுத்துவதே தெய்வ யக்ஞம்!
                    </div>
                </div>
            </section>

            <!-- ========================================================================= -->
            <!-- AGENDA 3: NAIMITTIKA KARMA & 16 SHODASHA SAMSKARAS + ACTIVITY             -->
            <!-- ========================================================================= -->
            <section class="section-block" id="session-3">
                <div class="section-title-wrap">
                    <span class="section-badge" style="border-color:#3b82f6; color:#3b82f6; background:rgba(59,130,246,0.12);"><i data-lucide="calendar-heart"></i> அஜெண்டா 3 • 02:35 - 03:05 (30 நிமிடங்கள்)</span>
                    <h2 class="section-heading">3. நைமித்திக கர்மா &amp; 16 ஷோடச சம்ஸ்காரங்கள் (Naimittika Karma &amp; 16 Shodasha Samskaras)</h2>
                    <p class="section-lead">
                        “தேவைப்படும் நேரத்தில், தேவைப்படும் இடத்தில், முறைப்படி செய்யும் சிறப்பு வழிபாடுகள்” — திதி விரதங்கள், பண்டிகைகள், பித்ரு தர்ப்பணம் மற்றும் மனித வாழ்வை அர்த்தமுள்ளதாக்கும் <strong>16 ஷோடச சம்ஸ்காரங்கள்</strong>.
                    </p>
                </div>

                <div class="card-grid-3" style="margin-bottom:20px;">
                    <div class="base-card" style="border-top:4px solid #3b82f6;">
                        <h4 style="color:#3b82f6; margin-bottom:6px;">🌙 விரதங்கள் &amp; திதிகள்</h4>
                        <p style="font-size:0.86rem; color:var(--text-muted);">சஷ்டி, கிருத்திகை, ஏகாதசி, அமாவாசை, பௌர்ணமி போன்ற திதி விரதங்களை ஆன்ம பலத்திற்காகக் கடைப்பிடித்தல்.</p>
                    </div>
                    <div class="base-card" style="border-top:4px solid #3b82f6;">
                        <h4 style="color:#3b82f6; margin-bottom:6px;">🪔 விசேஷ பூஜைகள் &amp; விழாக்கள்</h4>
                        <p style="font-size:0.86rem; color:var(--text-muted);">ஆயுத பூஜை, சரஸ்வதி பூஜை, மகா சிவராத்திரி, தீபாவளி, பொங்கல், கிரகண ஸ்நானம் போன்ற கால ஆராதனைகள்.</p>
                    </div>
                    <div class="base-card" style="border-top:4px solid #3b82f6;">
                        <h4 style="color:#3b82f6; margin-bottom:6px;">🙏 பித்ரு சிராத்தம் &amp; தர்ப்பணம்</h4>
                        <p style="font-size:0.86rem; color:var(--text-muted);">மூதாதையர்களுக்கு நன்றி செலுத்தும் அமாவாசை தர்ப்பணம், திதி போன்றவற்றைத் தள்ளி ஒதுக்காமல் தவறாமல் செய்தல்.</p>
                    </div>
                </div>

                <div class="activity-card-large act-theme-blue" id="activity-3-1">
                    <div class="activity-header">
                        <div class="activity-title" style="color:#3b82f6;">
                            <i data-lucide="sparkles"></i>
                            செயல்பாடு 3: 16 ஷோடச சம்ஸ்கார வாழ்க்கைப் படிக்கட்டு &amp; குடும்ப நன்றிப் பயிற்சி
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(59,130,246,0.15); color:#3b82f6;"><i data-lucide="clock"></i> 15 நிமிடங்கள்</span>
                            <a href="#annexure-7" class="annex-ref-pill"><i data-lucide="paperclip" style="width:12px;"></i> அனுபந்தம் 7</a>
                        </div>
                    </div>

                    <p style="margin-bottom:10px;">
                        <strong>செயல்பாட்டு முறை:</strong> க்ருஹ்ய சூத்திரங்களில் நமது ரிஷிகள் வகுத்த 16 ஷோடச சம்ஸ்கார அட்டைகளைப் படித்து, <strong>நீங்கள் கடந்து வந்த சம்ஸ்காரங்களைத் தொட்டுக் குறியிடுங்கள் (Click to Check)</strong>. உங்கள் பெற்றோரும் குடும்பமும் உங்களுக்காகச் செய்த அச்சடங்குகளின் உள்நோக்கத்தையும், அடுத்த தலைமுறைக்கு நீங்கள் பாதுகாக்க வேண்டிய <strong>ஒரு சம்ஸ்காரத்தையும்</strong> குழுவில் பகிரவும்!
                    </p>

                    {svg_samskaras_lifecycle()}

                    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin:12px 0 6px 0;">
                        <strong style="color:#3b82f6; font-size:0.95rem;">✦ 16 ஷோடச சம்ஸ்காரங்கள் (கிளிக் செய்து குறிக்கவும்):</strong>
                        <span class="badge-pill" style="background:rgba(16,185,129,0.14); color:#10b981;">குறிக்கப்பட்டவை: <span id="samskara-checked-count">0</span> / 16</span>
                    </div>

                    <div class="samskaras-grid">
                        {samskaras_html}
                    </div>

                    <div class="activity-takeaway-box" style="border-color:#3b82f6;">
                        <span class="takeaway-label" style="background:#3b82f6;">📌 அஜெண்டா 3 சுருக்கம் (Takeaway)</span><br>
                        16 சம்ஸ்காரங்கள் வெறும் சடங்குகள் அல்ல — அவை பிறப்பு முதல் இறப்பு வரை மனித வாழ்வின் ஒவ்வொரு கட்டத்தையும் <strong>தூய நோக்கோடும் தெய்வீகப் பொறுப்போடும்</strong> இணைக்கும் பண்பாட்டுப் படிக்கட்டுகள்!
                    </div>
                </div>
            </section>

            <!-- ========================================================================= -->
            <!-- AGENDA 4: KAMYA KARMA + SHORT ACTIVITY                                    -->
            <!-- ========================================================================= -->
            <section class="section-block" id="session-4">
                <div class="section-title-wrap">
                    <span class="section-badge" style="border-color:#f59e0b; color:#f59e0b; background:rgba(245,158,11,0.12);"><i data-lucide="target"></i> அஜெண்டா 4 • 03:05 - 03:30 (25 நிமிடங்கள்)</span>
                    <h2 class="section-heading">4. காம்ய கர்மா — தர்மநெறியில் விருப்பங்களும் முயற்சிகளும் (Kamya Karma)</h2>
                    <p class="section-lead">
                        “பலனை எதிர்பார்த்து தர்மநெறியில் ஆசையுடன் செய்யும் வழிபாடுகளும் முயற்சிகளும்” — நேர்மையான வழியில் நமது ஆசைகளை நிறைவேற்றிக் கொள்வதும், அதைத் தன்னம்பிக்கையோடு கூடிய நன்றியாக மாற்றுவதும் காம்ய கர்மாவாகும்.
                    </p>
                </div>

                <div class="card-grid-2" style="margin-bottom:20px;">
                    <div class="base-card" style="border-top:4px solid #f59e0b;">
                        <h4 style="color:#f59e0b; margin-bottom:8px;">🎯 இயல்பான தர்ம விருப்பங்கள்</h4>
                        <p style="font-size:0.88rem; color:var(--text-muted); line-height:1.68;">
                            நல்ல கல்வி, உத்தியோகம், வீடு, வசதிகள், புண்ணிய யாத்திரைகள், அசையும்-அசையா சொத்துக்களைச் சேர்க்க விரும்புவது மனித இயல்பு. <strong>நேர்மையான வழியில் விருப்பங்களை நிறைவேற்றிக் கொள்வது ஒவ்வொருவரின் உரிமையாகும்.</strong>
                        </p>
                    </div>
                    <div class="base-card" style="border-top:4px solid #f59e0b;">
                        <h4 style="color:#f59e0b; margin-bottom:8px;">🙏 சுய முயற்சி + தெய்வ அனுக்ரஹம்</h4>
                        <p style="font-size:0.88rem; color:var(--text-muted); line-height:1.68;">
                            • தன் சொந்த முயற்சியோடு இறைவனிடம் பிரார்த்தித்தல்.<br>
                            • வேண்டுதலுக்காக அன்னதானம் செய்தல், தண்ணீர் பந்தல் அமைத்தல், யாகங்கள், காவடி, அங்கப்பிரதக்ஷிணம் செய்தல்.<br>
                            • இவை தன்னம்பிக்கையை வளர்த்து வாழ்வை மகிழ்ச்சியுடனும் வளமையுடனும் வைக்க உதவுகின்றன.
                        </p>
                    </div>
                </div>

                <div class="activity-card-large act-theme-amber" id="activity-4-1">
                    <div class="activity-header">
                        <div class="activity-title" style="color:#f59e0b;">
                            <i data-lucide="filter"></i>
                            செயல்பாடு 4: தர்ம காம்ய வடிப்பான் — ஆசையை அறவழியில் பரிசோதிக்கும் பயிற்சி
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(245,158,11,0.15); color:#f59e0b;"><i data-lucide="clock"></i> 12 நிமிடங்கள்</span>
                            <a href="#annexure-7" class="annex-ref-pill"><i data-lucide="paperclip" style="width:12px;"></i> அனுபந்தம் 7</a>
                        </div>
                    </div>

                    <p style="margin-bottom:10px;">
                        <strong>சுருக்கமான செயல்பாடு:</strong> உங்கள் தற்போதைய ஒரு தனிப்பட்ட விருப்பத்தை (Wish/Goal) எழுதி, கீழே உள்ள 3 தர்ம வடிப்பான்களில் சோதித்துப் பாருங்கள்:
                    </p>

                    {svg_kamya_filter()}

                    <div class="interactive-widget no-print">
                        <div style="display:flex; gap:10px; flex-wrap:wrap; margin-bottom:12px;">
                            <input type="text" id="kamya-wish-input" placeholder="உங்கள் விருப்பத்தை உள்ளிடுக (எ.கா: புதிய வீடு கட்டுதல் / தேர்வில் வெற்றி)..." style="flex:1; min-width:240px; padding:10px 14px; border-radius:var(--radius-sm); border:1px solid var(--border-color); background:var(--bg-card); color:var(--text-main);">
                            <button class="btn-timer btn-timer-primary" onclick="evaluateKamyaWish()"><i data-lucide="check-circle"></i> தர்ம வடிப்பானில் சோதி</button>
                        </div>
                        <div style="display:flex; gap:16px; flex-wrap:wrap; font-size:0.86rem;">
                            <label><input type="checkbox" id="kf-honest" checked> 1. நேர்மையான உழைப்பு (Honest Effort)</label>
                            <label><input type="checkbox" id="kf-noharm" checked> 2. பிறருக்குத் தீங்கின்மை (No Harm to Others)</label>
                            <label><input type="checkbox" id="kf-share" checked> 3. பலனில் ஒரு பகுதி அன்னதானம்/சேவை (Gratitude &amp; Sharing)</label>
                        </div>
                        <div id="kamya-filter-result" style="display:none; margin-top:12px; padding:10px 14px; border-radius:var(--radius-sm); font-size:0.88rem;"></div>
                    </div>

                    <div class="activity-takeaway-box" style="border-color:#f59e0b;">
                        <span class="takeaway-label" style="background:#f59e0b; color:#000;">📌 அஜெண்டா 4 சுருக்கம் (Takeaway)</span><br>
                        காம்ய கர்மா தவறல்ல — ஆனால் அது <strong>நேர்மை, பிறருக்குத் தீங்கின்மை, மற்றும் பகிர்வு</strong> எனும் 3 தர்ம எல்லைகளுக்குள் இருக்க வேண்டும்! ஆசை அதிகரிக்கும்போது மனதைப் பண்படுத்தி நிஷ்காம்யத்தை நோக்கி நகர வேண்டும்.
                    </div>
                </div>
            </section>

            <!-- ========================================================================= -->
            <!-- AGENDA 5: NISHIDDHA & PRAYASCHITTA (VALLALAR 44 SINS) + SHORT ACTIVITY    -->
            <!-- ========================================================================= -->
            <section class="section-block" id="session-5">
                <div class="section-title-wrap">
                    <span class="section-badge" style="border-color:#ef4444; color:#ef4444; background:rgba(239,68,68,0.12);"><i data-lucide="shield-alert"></i> அஜெண்டா 5 • 03:30 - 04:05 (35 நிமிடங்கள்)</span>
                    <h2 class="section-heading">5. நிஷித்த கர்மா, வள்ளலார் மனுமுறை 44 பாவங்கள் &amp; பிராயச்சித்த கர்மா</h2>
                    <p class="section-lead">
                        தொகுப்பு 2 (எச்சரிக்கை &amp; மனத்தூய்மைக் கர்மாக்கள்): எவை பாவங்கள் என்று தெரிந்தால்தான் அவற்றைத் தீவிர வைராக்கியத்துடன் தவிர்க்க முடியும் (<strong>நிஷித்தம்</strong>). அறிந்தோ அறியாமலோ தவறு நேர்ந்தால், ஆக்கபூர்வ நற்செயல்களால் ஈடுசெய்வதே உண்மையான <strong>பிராயச்சித்தம்</strong>!
                    </p>
                </div>

                <div class="card-grid-2" style="margin-bottom:20px;">
                    <div class="base-card" style="border-top:4px solid #ef4444;">
                        <span class="karma-badge b-nishiddha" style="margin-bottom:6px;">நிஷித்த கர்மா (விலக்க வேண்டியவை)</span>
                        <h4 style="color:#ef4444; margin-bottom:6px;">🚫 தீவிர மன உறுதியுடன் தவிர்த்தல்</h4>
                        <p style="font-size:0.86rem; color:var(--text-muted); line-height:1.68;">
                            • உயிர்களை வதைக்காமை &amp; ஊன்சுவைக்குக் கொல்லாமை.<br>
                            • பிறர் பொருள் விரும்பாமை, திருட்டு, வஞ்சகம், லஞ்சம் தவிர்த்தல்.<br>
                            • கோள் சொல்லி குடும்பம் குலைத்தல் &amp; நம்பிக்கைத் துரோகம் விலக்குதல்.<br>
                            • <strong>வள்ளலாரின் ‘மனுமுறை கண்ட வாசகம்’ 44 பாவங்களை</strong> அறிந்து விலக்குதல்.
                        </p>
                    </div>
                    <div class="base-card" style="border-top:4px solid #06b6d4;">
                        <span class="karma-badge b-prayaschitta" style="margin-bottom:6px;">பிராயச்சித்த கர்மா (ஆக்கபூர்வப் பரிகாரம்)</span>
                        <h4 style="color:#06b6d4; margin-bottom:6px;">🌱 தண்டனையே ஆக்கபூர்வப் பரிகாரம்!</h4>
                        <p style="font-size:0.86rem; color:var(--text-muted); line-height:1.68;">
                            • <strong>முன்னோர்களின் சமூகப் பரிகாரம்:</strong> தவறுக்கு ஈடாக மரம் நடுதல், பொதுக் குளம் வெட்டுதல், கோவில் திருப்பணி, அசையாச் சொத்து தானம்.<br>
                            • <strong>சமய சாந்தி ஹோமம்:</strong> ஆயுஷ் ஹோமம், 60-சஷ்டியப்தபூர்த்தி, 80-சதாபிஷேகம், மிருத்யுஞ்சய ஹோமம்.<br>
                            • <strong>தனிப்பட்ட பரிகாரம்:</strong> உள்ளூர வருந்தி மன்னிப்புக் கேட்டல், விரதம், வறியோர்க்கு உணவு-உடை-கல்வி.
                        </p>
                    </div>
                </div>

                <!-- VALLALAR 44 SINS EXPLORER -->
                <div class="interactive-widget" id="vallalar-hub" style="border:2px solid rgba(239,68,68,0.4);">
                    <h3 style="font-family:var(--font-heading); color:#ef4444; font-size:1.25rem; margin-bottom:6px;">
                        🛡️ இராமலிங்க வள்ளலாரின் ‘மனுமுறை கண்ட வாசகம்’: 44 பாவங்களின் முழுப் பட்டியல்
                    </h3>
                    <p style="font-size:0.86rem; color:var(--text-muted); margin-bottom:12px;">
                        மனிதர்கள் அறியாமலேயே என்னென்ன பாவங்கள் செய்யக் கூடும் என்பதை வள்ளலார் நெஞ்சை உலுக்கும் வகையில் பட்டியலிட்டுள்ளார்:
                    </p>
                    <div class="vallalar-filter-bar no-print">
                        <button class="btn-v-filter active" onclick="filterVallalar('all', this)">அனைத்தும் (44)</button>
                        <button class="btn-v-filter" onclick="filterVallalar('society', this)">1. சமூகம் &amp; நீதி</button>
                        <button class="btn-v-filter" onclick="filterVallalar('poor', this)">2. ஏழை &amp; பசியுள்ளோர்</button>
                        <button class="btn-v-filter" onclick="filterVallalar('nature', this)">3. இயற்கை &amp; உயிரினம்</button>
                        <button class="btn-v-filter" onclick="filterVallalar('family', this)">4. பெண்மை &amp; குடும்பம்</button>
                        <button class="btn-v-filter" onclick="filterVallalar('spiritual', this)">5. குரு &amp; தெய்வம்</button>
                    </div>
                    <div class="search-input-box no-print" style="margin-bottom:12px;">
                        <i data-lucide="search"></i>
                        <input type="text" id="vallalar-search" placeholder="வள்ளலாரின் 44 பாவங்களில் தேடுக (எ.கா: பசி, மரம், குளம், குரு, நட்பு)..." onkeyup="searchVallalar()">
                    </div>
                    <div class="vallalar-table-wrap">
                        <table class="vallalar-table" id="vallalar-table">
                            <thead>
                                <tr>
                                    <th style="width:55px; text-align:center;">எண்</th>
                                    <th style="width:310px;">வள்ளலாரின் மூல வாசகம்</th>
                                    <th>பொருள் &amp; நவீன வடிவம்</th>
                                    <th style="width:110px; text-align:center;">நிலை</th>
                                </tr>
                            </thead>
                            <tbody>{vallalar_rows_html}</tbody>
                        </table>
                    </div>
                </div>

                <!-- SHORT ACTIVITY 5: VALLALAR MIRROR & PRAYASCHITTA -->
                <div class="activity-card-large act-theme-crimson" id="activity-5-1">
                    <div class="activity-header">
                        <div class="activity-title" style="color:#ef4444;">
                            <i data-lucide="heart-pulse"></i>
                            செயல்பாடு 5: வள்ளலார் ஆன்மக் கண்ணாடி &amp; ஆக்கபூர்வப் பிராயச்சித்தப் பரிமாற்றம்
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(239,68,68,0.15); color:#ef4444;"><i data-lucide="clock"></i> 15 நிமிடங்கள்</span>
                            <a href="#annexure-7" class="annex-ref-pill"><i data-lucide="paperclip" style="width:12px;"></i> அனுபந்தம் 7</a>
                        </div>
                    </div>

                    <p style="margin-bottom:10px;">
                        <strong>சுருக்கமான செயல்பாடு:</strong> வள்ளலாரின் 44 வாசகங்களில் நம் மனதைத் தொட்ட <strong>1 நுண்ணிய தவறை</strong> அமைதியாக மனக் கண்ணாடியில் அடையாளம் கண்டு, அதற்கு இணையான <strong>ஆக்கபூர்வப் பிராயச்சித்தச் செயலை (மரம் நடுதல், அன்னதானம், மன்னிப்பு, கூலி உயர்வு)</strong> இங்கே தேர்ந்தெடுத்து உறுதி எடுங்கள்!
                    </p>

                    {svg_vallalar_prayaschitta()}

                    <div class="interactive-widget no-print">
                        <div style="display:flex; gap:10px; flex-wrap:wrap; align-items:center;">
                            <select id="prayaschitta-mistake-select" style="flex:1; min-width:250px; padding:10px; border-radius:var(--radius-sm); border:1px solid var(--border-color); background:var(--bg-card); color:var(--text-main);">
                                <option value="speech">நல்லோர்/அன்பர் மனதைக் கடுஞ்சொல்லால் நோகடித்தது (#1, #14, #37)</option>
                                <option value="nature">மரம் வெட்டல், குளம்/நீர் பாழாக்கல், உயிர் வதை (#21, #24, #25)</option>
                                <option value="hungry">பசித்தோர் முகம் பாராமை / உழைப்பாளர் கூலி குறைத்தல் (#16–#19)</option>
                                <option value="trust">நட்பு/குடும்ப நம்பிக்கைக்கு வஞ்சகம் அல்லது கோள் சொல்லல் (#4, #5, #28)</option>
                            </select>
                            <button class="btn-timer btn-timer-primary" onclick="pairPrayaschitta()" style="background:#06b6d4; border-color:#06b6d4; color:#000;">
                                <i data-lucide="refresh-cw"></i> ஆக்கபூர்வப் பரிகாரம் காட்டு
                            </button>
                        </div>
                        <div id="prayaschitta-remedy-output" style="display:none; margin-top:12px; padding:12px; border-radius:var(--radius-sm); background:rgba(6,182,212,0.12); color:#06b6d4; border:1px solid #06b6d4;"></div>
                    </div>

                    <div class="activity-takeaway-box" style="border-color:#ef4444;">
                        <span class="takeaway-label" style="background:#ef4444;">📌 அஜெண்டா 5 சுருக்கம் (Takeaway)</span><br>
                        தீய செயலை அறிந்தே தவிர்ப்பது <strong>வைராக்கியம் (நிஷித்தம்)</strong>; அறியாமல் தவறு நேர்ந்தால் சமுதாயத்திற்கும் இயற்கைக்கும் <strong>பன்மடங்கு நன்மை செய்து ஈடுசெய்வது</strong> உண்மையான <strong>பிராயச்சித்தம்</strong>!
                    </div>
                </div>
            </section>

            <!-- ========================================================================= -->
            <!-- AGENDA 6: NISHKAMYA KARMA + ACTIVITY 1.2 (WHY ME ALONE IS NOT CORRECT)    -->
            <!-- ========================================================================= -->
            <section class="section-block" id="session-6">
                <div class="section-title-wrap">
                    <span class="section-badge" style="border-color:#8b5cf6; color:#8b5cf6; background:rgba(139,92,246,0.12);"><i data-lucide="feather"></i> அஜெண்டா 6 • 04:05 - 04:30 (25 நிமிடங்கள்)</span>
                    <h2 class="section-heading">6. நிஷ்காம்ய கர்மா (இறுதி இலக்கு) &amp; “நான் தனியாக முடியாது!” செயல்பாடு</h2>
                    <p class="section-lead">
                        தொகுப்பு 1 மற்றும் தொகுப்பு 2 வழியாகப் பண்பட்ட மனம் வந்தடையும் <strong>இறுதி இலக்கு: நிஷ்காம்ய கர்மா (Nishkamya Karma Yoga)</strong>! எந்தத் தனிப்பட்ட பலனையும் எதிர்பாராமல் ஈஸ்வரார்ப்பணமாக உலகுக்குச் சேவை செய்ய, <strong>“நான் மட்டுமே செய்தேன்”</strong> என்ற எண்ணம் ஏன் தவறு என்பதைச் செயல்பாடு 1.2 வழி நிரூபிப்போம்.
                    </p>
                </div>

                <!-- 4 Ashrama Stages & Expanding Love -->
                <div class="card-grid-4">
                    <div class="base-card" style="border-top:4px solid #10b981;"><span class="badge-pill b-nitya">படி 1</span><h4 style="color:#10b981; margin-top:6px;">பிரம்மச்சர்யம்</h4><p style="font-size:0.82rem; color:var(--text-muted);">கல்வி, ஒழுக்கம், புலனடக்கம் மற்றும் குருபக்தி.</p></div>
                    <div class="base-card" style="border-top:4px solid var(--saffron-primary);"><span class="badge-pill b-kamya">படி 2</span><h4 style="color:var(--saffron-primary); margin-top:6px;">கிரஹஸ்தம்</h4><p style="font-size:0.82rem; color:var(--text-muted);">இல்லறம் — சுயநலத்தை உருக்கி ‘நான்’ என்பதை விரிக்கும் உலைக்களம்!</p></div>
                    <div class="base-card" style="border-top:4px solid #3b82f6;"><span class="badge-pill b-naimittika">படி 3</span><h4 style="color:#3b82f6; margin-top:6px;">வானபிரஸ்தம்</h4><p style="font-size:0.82rem; color:var(--text-muted);">பற்றுகளைத் தளர்த்திச் சமுதாயப் பொதுப்பணியில் ஈடுபடுதல்.</p></div>
                    <div class="base-card" style="border-top:4px solid #8b5cf6;"><span class="badge-pill b-nishkamya">படி 4</span><h4 style="color:#8b5cf6; margin-top:6px;">சன்யாசம்</h4><p style="font-size:0.82rem; color:var(--text-muted);">அகில உலக அன்பு, சாலை-குளம்-மரம் காத்தல், பற்றற்ற முக்தி!</p></div>
                </div>

                <div class="quote-callout" style="border-left-color:#8b5cf6; background:rgba(139,92,246,0.08); margin:18px 0;">
                    <h4 style="color:#8b5cf6; font-size:1.06rem; margin-bottom:6px;">🏡 இல்லறத்திலிருந்து பிரபஞ்சம் வரை (Expanding Love &amp; Loka Sangraham):</h4>
                    <p style="font-size:0.93rem; line-height:1.7;">
                        <strong>நான் ➔ குடும்பம் ➔ சமுதாயம் ➔ தேசம் ➔ அகில பிரபஞ்சம்</strong> என அன்பின் எல்லை விரிய வேண்டும்.
                        பொதுக் குளம் வெட்டல், மரம் வளர்த்தல், பேரிடர் உதவி, <em>“எனக்குப் பாராட்டு வேண்டும்”</em> என்ற பிடிப்பை ஈஸ்வரனிடம் விட்டுவிடும்போது மட்டுமே நமது <strong>இரு கைகளும் சேவைக்குத் திறக்கும்!</strong>
                    </p>
                </div>

                <!-- ACTIVITY 6A (MOVED FROM OLD ACTIVITY 1.2): WHY WE ALONE IS NOT CORRECT -->
                <div class="activity-card-large act-theme-amber" id="activity-6-1">
                    <div class="activity-header">
                        <div class="activity-title" style="color:#f59e0b;">
                            <i data-lucide="network"></i>
                            செயல்பாடு 6A (பழைய 1.2): “நான் தனியாக முடியாது!” — ஒரு பிடி சோற்றின் 16 இணைப்புகள்
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(245,158,11,0.15); color:#f59e0b;"><i data-lucide="clock"></i> 12 நிமிடங்கள்</span>
                            <a href="#annexure-8" class="annex-ref-pill"><i data-lucide="paperclip" style="width:12px;"></i> அனுபந்தம் 8</a>
                        </div>
                    </div>

                    <p style="margin-bottom:10px;">
                        <strong>ஏன் “நான் மட்டும் செய்தேன்” என்பது தவறு?</strong> தட்டில் உள்ள ஒரு பிடி சோறு நம்மை அடைய எத்தனை பேர்/சக்திகள் தேவை என்பதைச் சோதிக்க, கீழே உள்ள 16 இணைப்புகளில் ஒன்றிரண்டை கிளிக் செய்து துண்டித்துப் பாருங்கள்:
                    </p>

                    {svg_rice_chain_and_balloon()}

                    <div class="interactive-widget">
                        <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:10px;">
                            <h4 style="color:var(--saffron-primary);">🌾 16 கூட்டு ஆதரவுச் சங்கிலிகள் (கிளிக் செய்து சங்கிலியை உடைத்துப் பாருங்கள்)</h4>
                            <button class="btn-timer no-print" onclick="resetRiceChain()"><i data-lucide="refresh-cw"></i> மீட்டமை</button>
                        </div>
                        <div class="rice-chain-grid" id="rice-chain-container"></div>
                        <div id="rice-chain-status" style="margin-top:12px; padding:10px; border-radius:var(--radius-sm); background:rgba(16,185,129,0.12); color:#10b981; font-weight:700; font-size:0.88rem;">
                            ✅ அனைத்து 16 சங்கிலிகளும் இணைந்து இயங்குகின்றன — ஒரு பிடி சோறு உங்கள் தட்டிற்கு வந்து சேர்கிறது!
                        </div>
                    </div>

                    <div class="activity-takeaway-box" style="border-color:#f59e0b;">
                        <span class="takeaway-label" style="background:#f59e0b; color:#000;">📌 செயல்பாடு 6A சுருக்கம் (Takeaway)</span><br>
                        ஒரு பிடி சோற்றிற்குக் கூட 16 இணைப்புகள் தேவைப்படும்போது, <em>“நான் தனியாகச் சாதித்தேன்; இது எனது பலன்”</em> என்பது மாயை! நாம் வெறும் கருவி மட்டுமே — எனவே <strong>நிஷ்காம்ய சேவையே</strong> உண்மை!
                    </div>
                </div>

                <!-- ACTIVITY 6B: BALLOON / PAPER ARPANAM -->
                <div class="activity-card-large act-theme-crimson" id="activity-6-2">
                    <div class="activity-header">
                        <div class="activity-title" style="color:#ef4444;">
                            <i data-lucide="cloud-rain"></i>
                            செயல்பாடு 6B: ஈஸ்வர சமர்ப்பண பலூன் / காகிதப் பற்று நீக்கும் செயல்முறை
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(239,68,68,0.15); color:#ef4444;"><i data-lucide="clock"></i> 8 நிமிடங்கள்</span>
                            <a href="#annexure-8" class="annex-ref-pill"><i data-lucide="paperclip" style="width:12px;"></i> அனுபந்தம் 8</a>
                        </div>
                    </div>

                    <p style="margin-bottom:10px;">
                        <strong>சுருக்கமான செயல்பாடு:</strong> பலூன் அல்லது சமர்ப்பணச் சீட்டில் (அனுபந்தம் 8) உங்கள் மனதை வாட்டும் <em>அகந்தை, கோபம், பாராட்டு ஆசை</em> ஆகியவற்றை எழுதி, இறைவனிடம் சமர்ப்பித்து இரு கைகளையும் சேவைக்கு விடுவியுங்கள்!
                    </p>

                    {svg_ego_balloon()}

                    <div class="balloon-stage">
                        <div class="divine-light-glow"></div>
                        <div class="floating-balloon" id="interactive-balloon"><span id="balloon-text">நான் &amp; எனது</span></div>
                        <div style="margin-top:14px; z-index:10; display:flex; gap:10px; width:100%; max-width:460px;" class="no-print">
                            <input type="text" id="ego-input" placeholder="உங்கள் பற்று/எதிர்பார்ப்பை உள்ளிடுக..." style="flex:1; padding:8px 12px; border-radius:var(--radius-sm); border:1px solid var(--border-color); background:var(--bg-card); color:var(--text-main);">
                            <button class="btn-timer btn-timer-primary" onclick="releaseBalloon()"><i data-lucide="send"></i> சமர்ப்பணம் செய்</button>
                        </div>
                    </div>

                    <div class="activity-takeaway-box" style="border-color:#ef4444;">
                        <span class="takeaway-label" style="background:#ef4444;">📌 செயல்பாடு 6B சுருக்கம் (Takeaway)</span><br>
                        கடமையை 100% நேர்த்தியாகச் செய்து, <em>“எனக்குப் பலன் வேண்டும்”</em> என்ற பிடிப்பைக் குலதெய்வம் / இஷ்டதெய்வத்திடம் விட்டுவிடும்போது இரு கைகளும் சேவைக்குத் திறக்கின்றன!
                    </div>
                </div>
            </section>

            <!-- ========================================================================= -->
            <!-- AGENDA 7: FINAL SUMMARIZATION (ACTIVITY 2.1, 1-PAGER TAKEAWAY & PLEDGE)   -->
            <!-- ========================================================================= -->
            <section class="section-block" id="session-7">
                <div class="section-title-wrap">
                    <span class="section-badge" style="border-color:#06b6d4; color:#06b6d4; background:rgba(6,182,212,0.12);"><i data-lucide="award"></i> அஜெண்டா 7 • 04:30 - 05:00 (30 நிமிடங்கள்)</span>
                    <h2 class="section-heading">7. நிறைவுத் தொகுப்பு, செயல்பாடு 2.1 வினாடி வினா, 1-பக்க கையேடு &amp; கூட்டு சங்கல்பம்</h2>
                    <p class="section-lead">
                        5 மணி நேரப் பயிற்சியில் கற்ற 6 கர்மாக்களையும் <strong>செயல்பாடு 2.1 (12-சூழல் போட்டி)</strong> மூலம் உறுதிப்படுத்தி, மறுசீரமைக்கப்பட்ட <strong>1-பக்க வாழ்வியல் கையேடு</strong> மற்றும் <strong>நிறைவு சங்கல்பத்தோடு</strong> பட்டறையை நிறைவு செய்கிறோம்.
                    </p>
                </div>

                <!-- ACTIVITY 7.1 (OLD ACTIVITY 2.1): 12 SCENARIO MATRIX TO SUMMARIZE -->
                <div class="activity-card-large act-theme-cyan" id="activity-7-1">
                    <div class="activity-header">
                        <div class="activity-title" style="color:#06b6d4;">
                            <i data-lucide="check-square"></i>
                            செயல்பாடு 7.1 (தொகுப்புப் போட்டி — பழைய 2.1): 12 வாழ்க்கைச் சூழல் கர்ம வகைப்பாட்டுப் போட்டி
                        </div>
                        <div class="activity-meta">
                            <span class="badge-pill" style="background:rgba(6,182,212,0.15); color:#06b6d4;"><i data-lucide="clock"></i> 12 நிமிடங்கள்</span>
                            <a href="#annexure-9" class="annex-ref-pill"><i data-lucide="paperclip" style="width:12px;"></i> அனுபந்தம் 9</a>
                        </div>
                    </div>

                    <p style="margin-bottom:10px;">
                        <strong>தொகுப்புச் செயல்பாடு:</strong> கீழே உள்ள 12 நிஜ வாழ்க்கைச் சூழல்களைப் படித்து, அவை எந்தக் கர்மா வகையைச் (நித்யம், நைமித்திகம், காம்யம், நிஷ்காம்யம், பிராயச்சித்தம், நிஷித்தம்) சேர்ந்தவை என விரைவாகத் தேர்வு செய்து கற்றதை உறுதிப்படுத்துங்கள்!
                    </p>

                    {svg_activity_7_1_summary_wheel()}

                    <div class="interactive-widget" id="karma-matrix-box">
                        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:14px;">
                            <span style="font-weight:800; color:var(--saffron-primary);">மதிப்பெண்: <span id="matrix-score">0</span> / 12 புள்ளிகள்</span>
                            <button class="btn-timer no-print" onclick="resetKarmaMatrix()"><i data-lucide="rotate-ccw"></i> வினாடி வினா மீட்டமை</button>
                        </div>
                        <div id="karma-scenario-list" style="display:grid; grid-template-columns:repeat(2, 1fr); gap:12px;"></div>
                    </div>

                    <div class="activity-takeaway-box" style="border-color:#06b6d4;">
                        <span class="takeaway-label" style="background:#06b6d4; color:#000;">📌 செயல்பாடு 7.1 சுருக்கம் (Takeaway)</span><br>
                        அன்றாடம் நாம் எதிர்கொள்ளும் ஒவ்வொரு செயலையும் <strong>6 கர்மாக்களில் எது</strong> எனப் பிரித்தறியும் விவேகம் பிறந்தாலே கர்ம யோகம் நம் வாழ்வில் தொடங்கிவிட்டது!
                    </div>
                </div>

                <!-- UPDATED ONE-PAGER TAKEAWAY BASED ON RESTRUCTURED AGENDA -->
                <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin:24px 0 8px 0;" class="no-print">
                    <div>
                        <h3 style="font-family:var(--font-heading); color:#10b981; font-size:1.25rem;">📄 மறுசீரமைக்கப்பட்ட 1-பக்க அச்சுக் கையேடு (Restructured One-Pager Takeaway)</h3>
                        <p style="font-size:0.84rem; color:var(--text-muted);">புதிய 7-பகுதி பாடத்திட்டத்திற்கு ஏற்ப மேம்படுத்தப்பட்ட 1 A4 பக்கத் திசைகாட்டி.</p>
                    </div>
                    <button class="btn-nav btn-nav-primary" onclick="printOnlySection('takeaway')" style="background:linear-gradient(135deg,#10b981,#059669); border-color:#10b981; color:#fff;">
                        <i data-lucide="printer" style="width:16px;"></i> இந்த 1-பக்க கையேட்டை மட்டும் அச்சிடுக
                    </button>
                </div>

                <div class="one-pager-sheet" id="one-pager-takeaway">
                    <div class="one-pager-header">
                        <div style="font-size:0.75rem; font-weight:800; letter-spacing:1px; color:var(--saffron-primary);">
                            Aram Karma Yogam — 5 மணி நேரப் பயிற்சிப் பட்டறை • அன்றாட வாழ்வியல் கையேடு (V1 ONE-PAGER TAKEAWAY)
                        </div>
                        <h3 style="font-family:var(--font-heading); font-size:1.34rem; font-weight:900; margin:4px 0;">
                            “செயல் உடலால்; நோக்கம் மனதால்; கர்ம பந்த விடுதலை நிஷ்காம்யத்தால்!”
                        </h3>
                        <div style="font-size:0.78rem; color:var(--text-muted);">
                            உடல் + மன நோக்கம் ➔ வாழ்வியல் &amp; தூய்மைக் கர்மாக்கள் ➔ நிஷ்காம்ய சரணாகதி (தினமும் 2 நிமிடம் பார்க்க வேண்டிய திசைகாட்டி)
                        </div>
                    </div>

                    <div class="one-pager-grid-2">
                        <div class="one-pager-box" style="border-left:4px solid #f59e0b;">
                            <h4>1. உடல் vs மன நோக்கம் (கிருஷ்ணா-ராமா-ஹரி &amp; நீதிமன்றம்)</h4>
                            <p>
                                • <strong>உடல் கர்மா:</strong> காது, கண், கை, கால் அசைவுகள் யாவும் இந்திரிய கர்மா.<br>
                                • <strong>மன கர்மாவே முதன்மை:</strong> 1-நிமிட மௌனத்திலும் மனம் ஓடியது! நீதிபதி (பதவி) vs திட்டமிட்டவர் (தூக்கு); காவலர் (ஊதியம்) vs கொலையாளி (சிறை) — <strong>செயலல்ல, மன நோக்கமே (Intention) தீர்ப்பு!</strong>
                            </p>
                        </div>
                        <div class="one-pager-box" style="border-left:4px solid #8b5cf6;">
                            <h4>2. நிஷ்காம்யம் &amp; “நான் தனியாக முடியாது” (16-இணைப்பு உண்மை)</h4>
                            <p>
                                • <strong>ஒரு பிடி சோற்றிற்குக் கூட</strong> மண், மழை, உழவர், உப்பு என 16 இணைப்புகள் தேவை — <strong>“நான் மட்டுமே” என்பது மாயை!</strong><br>
                                • <strong>தீர்வு:</strong> கடமையை 100% தூய நோக்கோடு செய்; <em>“நான் &amp; எனது”</em> பலனை ஈஸ்வரனிடம் அர்ப்பணி!
                            </p>
                        </div>
                    </div>

                    <div style="margin-bottom:6px; font-weight:800; font-size:0.84rem; color:var(--saffron-primary);">
                        3. ஷட் கருமப் பயணம் (2 தொகுப்புகள் ➔ இறுதி இலக்கு: நிஷ்காம்யம்):
                    </div>
                    <div class="one-pager-karma-strip">
                        <div class="one-pager-karma-pill"><strong>1. நித்யம் (தொகுப்பு 1):</strong> தினசரி பஞ்ச மகா யக்ஞம் (பித்ரு, பூத, நர, ரிஷி, தெய்வ).</div>
                        <div class="one-pager-karma-pill"><strong>2. நைமித்திகம் (தொகுப்பு 1):</strong> திதி, விரதம், விழா &amp; 16 ஷோடச சம்ஸ்காரங்கள்.</div>
                        <div class="one-pager-karma-pill"><strong>3. காம்யம் (தொகுப்பு 1):</strong> நேர்மை-தீங்கின்மை-பகிர்வு எனும் தர்ம ஆசைகள்.</div>
                        <div class="one-pager-karma-pill"><strong>4. நிஷித்தம் (தொகுப்பு 2):</strong> வள்ளலாரின் 44 பாவங்களை அறிந்து விலக்குதல்.</div>
                        <div class="one-pager-karma-pill"><strong>5. பிராயச்சித்தம் (தொகுப்பு 2):</strong> தவறுக்கு வருந்தி மரம் நடுதல், தானம், மன்னிப்பு.</div>
                        <div class="one-pager-karma-pill" style="border-color:#8b5cf6;"><strong>6. நிஷ்காம்யம் (இறுதி இலக்கு 🏆):</strong> பலன் பாராது இறைப் பணியாகச் சேவை செய்தல்!</div>
                    </div>

                    <div class="one-pager-grid-2">
                        <div class="one-pager-box" style="border-left:4px solid #3b82f6;">
                            <h4>4. அன்றாட பஞ்ச மகா யக்ஞச் சரிபார்ப்பு (Daily 5 Debts)</h4>
                            <p>
                                ☐ <strong>பித்ரு:</strong> &gt;60 வயதுப் பெற்றோரைக் குழந்தையாய்க் காப்பேன்.<br>
                                ☐ <strong>பூத:</strong> நீர் சேமிப்பு, பிளாஸ்டிக் தவிர்ப்பு, பறவை-எறும்பிற்கு உணவு.<br>
                                ☐ <strong>நர:</strong> சக தொழிலாளர்களிடம் புன்னகை, மரியாதை, கருணை.<br>
                                ☐ <strong>ரிஷி:</strong> என் 2 வழிகாட்டி ரிஷிகளின் போதனையைத் தினம் 5 நிமிடம் சிந்திப்பேன்.<br>
                                ☐ <strong>தெய்வ:</strong> தினம் 1 நிமிடம் மௌனமாக அமர்ந்து <em>“தத்துவமசி”</em> நன்றி கூறுவேன்.
                            </p>
                        </div>
                        <div class="one-pager-box" style="border-left:4px solid #10b981;">
                            <h4>5. கூட்டு சங்கல்பம் (“என்னால் என்ன செய்ய முடியும்?”)</h4>
                            <p>
                                🌅 <strong>காலை:</strong> <em>“என் மன நோக்கம் தூயதாக இருக்கட்டும்”</em> என 1 நிமிடம் அமைதி.<br>
                                🌙 <strong>இரவு:</strong> <em>“நாராயணாயேதி ஸமர்ப்பயாமி”</em> — பலனை ஈஸ்வரனிடம் ஒப்படைத்தல்.<br>
                                🕊️ <strong>உறுதி:</strong> முன்னோர்கள் கூடிச் சிந்தித்தது போல நாமும் இன்று கூடித் தர்மத்தைச் சிந்தித்தோம்! என்னால் இயன்றதைச் சிறந்த முறையில் செய்து, <strong>செயலை விட மன நோக்கமே முதன்மை</strong> என்ற உணர்வோடு பலனை இறைவனிடம் சரணாகதி செய்கிறேன்!
                            </p>
                        </div>
                    </div>

                    <div style="text-align:center; font-size:0.76rem; color:var(--text-dim); border-top:1px solid var(--border-color); padding-top:6px;">
                        பெயர்: _______________________ | நாள்: ____________ | <em>“நாம் அனைவரும் சரிவரக் கர்மா செய்து, பலனை ஈஸ்வரனிடம் ஒப்படைப்போம்!”</em>
                    </div>
                </div>

                <!-- FINAL COLLECTIVE PLEDGE ("WHAT CAN I DO?" -> ANCESTORS' SPIRIT & GOD SURRENDER) -->
                <div class="pledge-sacred-card" id="final-pledge-block">
                    <div style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:10px; margin-bottom:12px;">
                        <h3 style="font-family:var(--font-heading); color:#f59e0b; font-size:1.4rem;">
                            🕊️ நிறைவுக் கூட்டுச் சங்கல்பம்: “என்னால் என்ன செய்ய முடியும்?” (Final Collective Pledge)
                        </h3>
                        <span class="badge-pill" style="background:rgba(245,158,11,0.18); color:#f59e0b;">அனைவரும் இணைந்து கூறும் உறுதிமொழி</span>
                    </div>

                    {svg_final_pledge_ancestors()}

                    <div style="font-size:0.98rem; line-height:1.85; margin-top:12px;">
                        <p style="margin-bottom:10px;">
                            <strong>“எப்போதும் மக்களிடம் எழும் கேள்வி: <em>‘நான் தனி ஒருவன், என்னால் என்ன செய்ய முடியும்?’</em>”</strong><br>
                            இன்று நாம் அனைவரும் இங்கு ஒன்றிணைந்து தர்மத்தைக் கற்று விவாதிப்பதே, பண்டைய நைமிசாரண்யத்தில் நம் ரிஷிகளும் முன்னோர்களும் செய்த அதே புனிதக் கூட்டுச் சிந்தனையாகும்!
                        </p>
                        <div class="tear-off-border" style="background:rgba(245,158,11,0.08);">
                            <p style="font-weight:700; font-size:1.02rem; line-height:1.85;">
                                “நாம் அனைவரும் இன்று கூடி தர்மத்தைச் சிந்தித்ததே நம் முன்னோர்களின் வழியில் எடுத்த முதல் அறப்பணி!
                                இனி என் வாழ்க்கையில் என்னால் இயன்றவரை <strong>சிறந்ததை, நேர்மையாகப் பங்களிப்பேன்</strong>;
                                இந்தப் பயிற்சியில் நாம் கற்றது போல, <strong>புறச் செயலை விட மன நோக்கமே (Intention) மிக உயர்ந்தது</strong> என்பதை ஒவ்வொரு நொடியும் நினைவில் கொண்டு,
                                <strong>என் மனதைத் தூய்மையாக வைத்து, அனைத்துப் பலன்களையும் இறைவனிடம் சரணாகதி (Surrender to God) செய்யும் மனநிலையோடு</strong> வாழ உறுதியேற்கிறேன்!”
                            </p>
                            <p style="font-size:0.86rem; color:var(--text-muted); margin-top:8px;">
                                <em>(People always ask “What can I do?” — Gathering together here for this Dharmic discussion is itself what our ancestors did: to discuss, contribute whatever best is possible within our reach, and surrender the outcomes to God with a pure mindset — remembering that intention matters more than the action itself!)</em>
                            </p>
                        </div>
                    </div>
                </div>
            </section>

        </div>
    </main>

    <!-- ========================================================================= -->
    <!-- ANNEXURES SECTION (1 TO 10, WITH 2-PAGE FRONT & BACK 50 RISHIS)           -->
    <!-- ========================================================================= -->
    <section class="annexures-hub" id="annexures-section">
        <div class="container">
            <div class="section-title-wrap" style="text-align:center;">
                <span class="section-badge" style="border-color:#8b5cf6; color:#8b5cf6; background:rgba(139,92,246,0.12);">
                    <i data-lucide="paperclip"></i> V1 பயிற்சிப் பட்டறை அச்சுப் பிரதிகள் (Annexures 1 - 10)
                </span>
                <h2 class="section-heading">தேவையான அனுபந்தங்கள் (Printable Annexures)</h2>
                <p class="section-lead" style="margin:0 auto;">
                    அனைத்துச் செயல்பாடுகளுக்கும் உரிய அச்சுப் பிரதிகள் — <strong>அனுபந்தம் 5 (50 ரிஷிகள்) துல்லியமாக 2 பக்கங்களில் (Front &amp; Back)</strong> அச்சிட வடிவமைக்கப்பட்டுள்ளது.
                </p>
                <div style="margin-top:14px; display:flex; justify-content:center; gap:10px; flex-wrap:wrap;" class="no-print">
                    <button class="btn-timer btn-timer-primary" onclick="printOnlySection('annexures')"><i data-lucide="printer"></i> அனுபந்தங்கள் மட்டும் அச்சிடுக</button>
                    <button class="btn-timer" onclick="printOnlySection('rishi-2page')" style="border-color:#ec4899; color:#ec4899;"><i data-lucide="scroll"></i> 50 ரிஷிகள் மட்டும் (2 பக்கம் Front &amp; Back)</button>
                    <button class="btn-timer" onclick="printOnlySection('takeaway')" style="border-color:#10b981; color:#10b981;"><i data-lucide="file-check"></i> 1-பக்க கையேடு மட்டும்</button>
                </div>
            </div>

            <!-- ANNEXURE 1: AGENDA 1 ACTIVITIES 1.1 & 1.2 -->
            <div class="annexure-box" id="annexure-1">
                <div class="annexure-header">
                    <div><span class="annexure-tag">அனுபந்தம் 1</span><h3 class="annexure-title" style="margin-top:6px;">செயல்பாடு 1.1 &amp; 1.2: உடல் (இந்திரியம்) vs மன நோக்கம் &amp; நீதிமன்றப் பணித்தாள்</h3></div>
                    <a href="#activity-1-1" class="annex-ref-pill">🔗 அஜெண்டா 1 காண்க ↗</a>
                </div>
                <table class="agenda-master-table">
                    <thead><tr><th style="width:28%;">படிநிலை</th><th style="width:42%;">அவதானிப்புக் கேள்வி</th><th style="width:30%;">பங்கேற்பாளர் பதிவு</th></tr></thead>
                    <tbody>
                        <tr><td><strong>1.1 கிருஷ்ணா-ராமா-ஹரி</strong></td><td>கடைசி 2 பேர் வரை விளையாடியபோது எந்த இந்திரியங்கள் இயங்கின?</td><td>காது, கண், கை, கால் (உடல் கர்மா)</td></tr>
                        <tr><td><strong>1.2 1-நிமிட நிமிர்ந்த மௌனம்</strong></td><td>உடல் அசையாதபோதும் மனம் சிந்தனை செய்ததா? (ஆம் / இல்லை)</td><td>[ ] ஆம் &nbsp;&nbsp; [ ] இல்லை</td></tr>
                        <tr><td><strong>நீதிமன்ற ஒப்பீடு</strong></td><td>நீதிபதி/திட்டமிட்டவர் &amp; காவலர்/கொலையாளி — பலனை மாற்றியது எது?</td><td>மனதில் இருந்த நோக்கம் (Intention)</td></tr>
                    </tbody>
                </table>
            </div>

            <!-- ANNEXURE 2: SHAD KARMA GROUPING & FLOW -->
            <div class="annexure-box" id="annexure-2">
                <div class="annexure-header">
                    <div><span class="annexure-tag">அனுபந்தம் 2</span><h3 class="annexure-title" style="margin-top:6px;">ஷட் கரும 2-தொகுப்பு &amp; நிஷ்காம்ய பாய்வுக் குறிப்பு</h3></div>
                    <a href="#shad-karma-intro" class="annex-ref-pill">🔗 அஜெண்டா 1 பாய்வு காண்க ↗</a>
                </div>
                <p style="font-size:0.88rem; line-height:1.7;">
                    • <strong>தொகுப்பு 1 (வாழ்வியல் &amp; வளர்ச்சி):</strong> 1. நித்யம் (பஞ்ச யக்ஞம்) + 2. நைமித்திகம் (16 சம்ஸ்காரம்) + 3. காம்யம் (தர்ம ஆசை).<br>
                    • <strong>தொகுப்பு 2 (தற்காப்பு &amp; தூய்மை):</strong> 4. நிஷித்தம் (வள்ளலார் 44 பாவம் விலக்கல்) + 5. பிராயச்சித்தம் (மரம் நடுதல், தானம்).<br>
                    • <strong>இறுதி இலக்கு 🏆:</strong> 6. <strong>நிஷ்காம்யம்</strong> (பலன் பாராத ஈஸ்வரார்ப்பணச் சேவை).
                </p>
            </div>

            <!-- ANNEXURE 3: PITRU YAGNAM -->
            <div class="annexure-box" id="annexure-3">
                <div class="annexure-header">
                    <div><span class="annexure-tag">அனுபந்தம் 3</span><h3 class="annexure-title" style="margin-top:6px;">பித்ரு யக்ஞ 5-வயது நட்சத்திர நினைவுக் கட்டப் பலகை</h3></div>
                    <a href="#activity-2-1" class="annex-ref-pill">🔗 அஜெண்டா 2.1 காண்க ↗</a>
                </div>
                <div style="display:grid; grid-template-columns:repeat(5, 1fr); gap:8px; text-align:center; margin-bottom:10px;">
                    <div style="border:2px solid var(--border-color); padding:12px 6px; border-radius:6px; min-height:85px;"><strong>0 - 5 வயது</strong><br><small>(Hardware)</small></div>
                    <div style="border:2px solid var(--border-color); padding:12px 6px; border-radius:6px; min-height:85px;"><strong>5 - 10 வயது</strong><br><small>(பள்ளி)</small></div>
                    <div style="border:2px solid var(--border-color); padding:12px 6px; border-radius:6px; min-height:85px;"><strong>10 - 18 வயது</strong><br><small>(இளமை)</small></div>
                    <div style="border:2px solid var(--border-color); padding:12px 6px; border-radius:6px; min-height:85px;"><strong>18 - 60 வயது</strong><br><small>(செயல்)</small></div>
                    <div style="border:2px solid var(--border-color); padding:12px 6px; border-radius:6px; min-height:85px;"><strong>&gt; 60 வயது</strong><br><small>(2ம் குழந்தை)</small></div>
                </div>
                <div class="tear-off-border"><strong>🐾 ஒப்பீடு:</strong> பூனை 6-8 வாரம் | நாய் 7-8 வாரம் | கழுகு 10-12 வாரம் | குதிரை 1-2 மணி | யானை 3-5 ஆண்டு. <strong>மனிதன் மட்டுமே 25+ ஆண்டுகள் &amp; வாழ்நாள் முழுவதும் காக்கிறான்!</strong></div>
            </div>

            <!-- ANNEXURE 4: NARA YAGNAM -->
            <div class="annexure-box" id="annexure-4">
                <div class="annexure-header">
                    <div><span class="annexure-tag">அனுபந்தம் 4</span><h3 class="annexure-title" style="margin-top:6px;">நர / மனுஷ்ய யக்ஞ சமுதாய ஆதரவுப் பதிவேடு</h3></div>
                    <a href="#activity-2-3" class="annex-ref-pill">🔗 அஜெண்டா 2.3 காண்க ↗</a>
                </div>
                <table class="agenda-master-table">
                    <thead><tr><th style="width:8%;">எண்</th><th style="width:28%;">தொழில் / மனிதர்</th><th style="width:48%;">சமுதாயத்திற்குச் செய்யும் சேவை</th><th style="width:16%; text-align:center;">அணி</th></tr></thead>
                    <tbody>
                        <tr><td>1</td><td>ஆசிரியர்</td><td>அறிவையும் ஒழுக்கத்தையும் போதிக்கிறார்</td><td style="text-align:center;">அணி அ</td></tr>
                        <tr><td>2</td><td>துப்புரவுப் பணியாளர்</td><td>குப்பைகளை அகற்றி நோய்களிலிருந்து காக்கிறார்</td><td style="text-align:center;">அணி ஆ</td></tr>
                        <tr><td>3</td><td>விவசாயி</td><td>சேற்றில் உழுது உலகுக்கு சோறூட்டுகிறார்</td><td style="text-align:center;">அணி அ</td></tr>
                        <tr><td>4</td><td>பேருந்து ஓட்டுநர்</td><td>மழை வெயிலில் மக்களைச் சேர்க்கிறார்</td><td style="text-align:center;">அணி ஆ</td></tr>
                        <tr><td>5</td><td>____________________</td><td>________________________________________</td><td style="text-align:center;">[ &nbsp; ]</td></tr>
                        <tr><td>6</td><td>____________________</td><td>________________________________________</td><td style="text-align:center;">[ &nbsp; ]</td></tr>
                    </tbody>
                </table>
            </div>

            <!-- ANNEXURE 5: TOP 50 RISHIS — EXACT 2-PAGE FRONT & BACK PRINTABLE (25 + 25) -->
            <div class="annexure-box" id="annexure-5">
                <div class="annexure-header">
                    <div>
                        <span class="annexure-tag" style="background:#ec4899; color:#fff;">அனுபந்தம் 5 (2-Page Front &amp; Back)</span>
                        <h3 class="annexure-title" style="margin-top:6px;">பாரதத்தின் 50 முக்கிய ரிஷிகள் (Front: #1–25 | Back: #26–50)</h3>
                    </div>
                    <div style="display:flex; gap:8px; flex-wrap:wrap;" class="no-print">
                        <button class="btn-timer" onclick="printOnlySection('rishi-2page')" style="border-color:#ec4899; color:#ec4899;"><i data-lucide="printer"></i> 2-பக்க அச்சு (Front &amp; Back)</button>
                        <a href="#activity-2-4" class="annex-ref-pill">🔗 அஜெண்டா 2.4 காண்க ↗</a>
                    </div>
                </div>

                <!-- PAGE 1 (FRONT): RISHIS 1 - 25 -->
                <div class="rishi-page-sheet rishi-page-1">
                    <div class="rishi-page-label">📄 பக்கம் 1 / 2 (FRONT SIDE) — ரிஷிகள் #1 முதல் #25 வரை</div>
                    <table class="rishi-annex-table">
                        <thead>
                            <tr>
                                <th style="width:4%; text-align:center;">#</th>
                                <th style="width:24%;">ரிஷியின் பெயர் (Name)</th>
                                <th style="width:18%;">மரபு (Category)</th>
                                <th style="width:40%;">மகத்தான பங்களிப்பு (Key Legacy)</th>
                                <th style="width:7%; text-align:center;">தெரியும்</th>
                                <th style="width:7%; text-align:center;">தேர்வு [★]</th>
                            </tr>
                        </thead>
                        <tbody>{rishi_page1_rows}</tbody>
                    </table>
                </div>

                <!-- PAGE 2 (BACK): RISHIS 26 - 50 -->
                <div class="rishi-page-sheet rishi-page-2">
                    <div class="rishi-page-label">📄 பக்கம் 2 / 2 (BACK SIDE) — ரிஷிகள் #26 முதல் #50 வரை</div>
                    <table class="rishi-annex-table">
                        <thead>
                            <tr>
                                <th style="width:4%; text-align:center;">#</th>
                                <th style="width:24%;">ரிஷியின் பெயர் (Name)</th>
                                <th style="width:18%;">மரபு (Category)</th>
                                <th style="width:40%;">மகத்தான பங்களிப்பு (Key Legacy)</th>
                                <th style="width:7%; text-align:center;">தெரியும்</th>
                                <th style="width:7%; text-align:center;">தேர்வு [★]</th>
                            </tr>
                        </thead>
                        <tbody>{rishi_page2_rows}</tbody>
                    </table>
                </div>
            </div>

            <!-- ANNEXURE 6: SHIVA PURANAM & COSMIC SCALE -->
            <div class="annexure-box" id="annexure-6">
                <div class="annexure-header">
                    <div><span class="annexure-tag">அனுபந்தம் 6</span><h3 class="annexure-title" style="margin-top:6px;">மாணிக்கவாசகரின் சிவபுராணம் &amp; 8-நிலை பிரபஞ்ச அளவுகோல்</h3></div>
                    <a href="#activity-2-5" class="annex-ref-pill">🔗 அஜெண்டா 2.5 காண்க ↗</a>
                </div>
                <div class="tear-off-border" style="text-align:center;">
                    <p style="font-size:1rem; line-height:1.85; font-family:var(--font-heading);">
                        “புல்லாகிப் பூடாய்ப் புழுவாய் மரமாகிப் பல்விருக மாகிப் பறவையாய்ப் பாம்பாகிக்<br>
                        கல்லாய் மனிதராய்ப் பேயாய்க் கணங்களாய் வல்லசுர ராகி முனிவராய்த் தேவராய்ச்<br>
                        செல்லாஅ நின்றஇத் தாவர சங்கமத்துள் எல்லாப் பிறப்பும் பிறந்திளைத்தேன் எம்பெருமான்<br>
                        மெய்யேஉன் பொன்னடிகள் கண்டின்று வீடுற்றேன்!”
                    </p>
                </div>
                <div style="font-size:0.84rem; background:rgba(6,182,212,0.06); padding:10px; border-radius:6px;">
                    1. அரங்கம் ➔ 2. ஊர் ➔ 3. தமிழ்நாடு ➔ 4. பாரதம் ➔ 5. பூமி ➔ 6. சூரியக் குடும்பம் ➔ 7. பால்வெளி அண்டம் ➔ 8. 2 லட்சம் கோடி விண்மீன் மண்டலங்கள்! <strong>(தத்துவமசி!)</strong>
                </div>
            </div>

            <!-- ANNEXURE 7: 16 SAMSKARAS + KAMYA + VALLALAR PRAYASCHITTA WORKSHEET -->
            <div class="annexure-box" id="annexure-7">
                <div class="annexure-header">
                    <div><span class="annexure-tag">அனுபந்தம் 7</span><h3 class="annexure-title" style="margin-top:6px;">16 சம்ஸ்காரங்கள், காம்ய தர்ம வடிப்பான் &amp; வள்ளலார் பிராயச்சித்தப் பணித்தாள்</h3></div>
                    <a href="#session-3" class="annex-ref-pill">🔗 அஜெண்டா 3–5 காண்க ↗</a>
                </div>
                <p style="font-size:0.86rem; line-height:1.7;">
                    <strong>1. 16 சம்ஸ்காரம்:</strong> என் குடும்பத்தில் நாம் மறக்காமல் பாதுகாக்க வேண்டிய 1 சம்ஸ்காரம்: ____________________________________<br>
                    <strong>2. காம்ய வடிப்பான்:</strong> என் விருப்பம்: ___________________________ | [ ] நேர்மை [ ] தீங்கின்மை [ ] பகிர்வு<br>
                    <strong>3. வள்ளலார் கண்ணாடி &amp; பிராயச்சித்தம்:</strong> நான் திருத்த வேண்டிய 1 பழக்கம்: _____________________ ➔ ஆக்கபூர்வப் பரிகாரம்: _____________________
                </p>
            </div>

            <!-- ANNEXURE 8: 16-LINK RICE CHAIN & EGO RELEASE SLIP -->
            <div class="annexure-box" id="annexure-8">
                <div class="annexure-header">
                    <div><span class="annexure-tag">அனுபந்தம் 8</span><h3 class="annexure-title" style="margin-top:6px;">16-இணைப்பு சோற்று வலை (“நான் தனியாக முடியாது”) &amp; ஈஸ்வர சமர்ப்பண சீட்டு</h3></div>
                    <a href="#activity-6-1" class="annex-ref-pill">🔗 அஜெண்டா 6 காண்க ↗</a>
                </div>
                <div style="display:grid; grid-template-columns:repeat(4, 1fr); gap:6px; margin-bottom:12px; font-size:0.8rem;">
                    <div style="border:1px solid var(--border-color); padding:6px; border-radius:4px;">1. பூமி &amp; மண்</div>
                    <div style="border:1px solid var(--border-color); padding:6px; border-radius:4px;">2. சூரிய வெப்பம்</div>
                    <div style="border:1px solid var(--border-color); padding:6px; border-radius:4px;">3. மழை / நீர்</div>
                    <div style="border:1px solid var(--border-color); padding:6px; border-radius:4px;">4. மண்புழு</div>
                    <div style="border:1px solid var(--border-color); padding:6px; border-radius:4px;">5. உழவு பசு/காளை</div>
                    <div style="border:1px solid var(--border-color); padding:6px; border-radius:4px;">6. விவசாயி</div>
                    <div style="border:1px solid var(--border-color); padding:6px; border-radius:4px;">7. பாசனப் பொறியாளர்</div>
                    <div style="border:1px solid var(--border-color); padding:6px; border-radius:4px;">8. அறுவடையாளர்</div>
                    <div style="border:1px solid var(--border-color); padding:6px; border-radius:4px;">9. சாக்கு நெய்தவர்</div>
                    <div style="border:1px solid var(--border-color); padding:6px; border-radius:4px;">10. லாரி ஓட்டுநர்</div>
                    <div style="border:1px solid var(--border-color); padding:6px; border-radius:4px;">11. மொத்த மண்டி</div>
                    <div style="border:1px solid var(--border-color); padding:6px; border-radius:4px;">12. மளிகைக் கடை</div>
                    <div style="border:1px solid var(--border-color); padding:6px; border-radius:4px;">13. பாத்திரக் கொல்லர்</div>
                    <div style="border:1px solid var(--border-color); padding:6px; border-radius:4px;">14. தூத்துக்குடி உப்பு</div>
                    <div style="border:1px solid var(--border-color); padding:6px; border-radius:4px;">15. எரிவாயு</div>
                    <div style="border:1px solid var(--border-color); padding:6px; border-radius:4px;">16. சமைத்தவர்</div>
                </div>
                <div class="tear-off-border">
                    <span style="font-size:0.74rem; font-weight:800; color:#ef4444;">✂️ ஈஸ்வர சமர்ப்பண சீட்டு (Ego Release Slip)</span>
                    <div style="margin-top:8px; font-size:0.9rem; line-height:2;">
                        என் மனதை வாட்டும் அகந்தை / பாராட்டு எதிர்பார்ப்பு / கோபம்: _____________________________________________<br>
                        <strong>“நான்</strong> _______________________, <strong>இதை எனது குலதெய்வம் / இஷ்டதெய்வம்</strong> _______________________ <strong>திருவடிகளில் சமர்ப்பித்து, என் இரு கைகளையும் சேவைக்கு விடுவிக்கிறேன்!”</strong>
                    </div>
                </div>
            </div>

            <!-- ANNEXURE 9: 12-SCENARIO SUMMARY WORKSHEET -->
            <div class="annexure-box" id="annexure-9">
                <div class="annexure-header">
                    <div><span class="annexure-tag">அனுபந்தம் 9</span><h3 class="annexure-title" style="margin-top:6px;">செயல்பாடு 7.1 (பழைய 2.1): 12 வாழ்க்கைச் சூழல் தொகுப்புப் பணித்தாள்</h3></div>
                    <a href="#activity-7-1" class="annex-ref-pill">🔗 அஜெண்டா 7 காண்க ↗</a>
                </div>
                <table class="agenda-master-table">
                    <thead><tr><th style="width:5%;">#</th><th style="width:40%;">அன்றாட வாழ்க்கை நிகழ்வு</th><th style="width:10%; text-align:center;">நித்யம்</th><th style="width:10%; text-align:center;">நைமித்திகம்</th><th style="width:10%; text-align:center;">காம்யம்</th><th style="width:10%; text-align:center;">நிஷ்காம்யம்</th><th style="width:15%; text-align:center;">பிராயச்சித்தம் / நிஷித்தம்</th></tr></thead>
                    <tbody>
                        <tr><td>1</td><td>காலை விழிப்பு, நீராடல், சூரிய நமஸ்காரம்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                        <tr><td>2</td><td>அமாவாசை தோறும் முன்னோர்களுக்கு தர்ப்பணம்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                        <tr><td>3</td><td>வியாபாரத்தில் பெருலாபம் அடைய சிறப்பு யாகம்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                        <tr><td>4</td><td>விபத்தில் காயம்பட்டவருக்கு பெயர் சொல்லாமல் உதவி</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                        <tr><td>5</td><td>கோபத்தில் திட்டியதற்காக வருந்தி விரதம் இருத்தல்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                        <tr><td>6</td><td>அரசு வேலைக்காக லஞ்சம் கொடுத்தல்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                        <tr><td>7</td><td>தினமும் சமைத்த பின் காக்கை, எறும்புக்கு உணவிடல்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                        <tr><td>8</td><td>குழந்தைக்கு 5-ஆம் வயதில் வித்யாரம்பம் செய்தல்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                        <tr><td>9</td><td>பரீட்சை வெற்றிக்கு 108 தேங்காய் உடைத்து வேண்டுதல்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                        <tr><td>10</td><td>தெருவோர ஏழை முதியோருக்கு அமைதியாக உணவளித்தல்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                        <tr><td>11</td><td>முறிந்த மரத்திற்குப் பதிலாக 5 மரக்கன்றுகள் நடுதல்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                        <tr><td>12</td><td>பொய் சாட்சி கூறி ஒருவரை சிறைக்கு அனுப்புதல்</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td><td style="text-align:center;">[ ]</td></tr>
                    </tbody>
                </table>
            </div>

            <!-- ANNEXURE 10: 1-PAGER TAKEAWAY & COLLECTIVE PLEDGE REFERENCE -->
            <div class="annexure-box" id="annexure-10">
                <div class="annexure-header">
                    <div><span class="annexure-tag">அனுபந்தம் 10</span><h3 class="annexure-title" style="margin-top:6px;">நிறைவு 1-பக்க கையேடு &amp; கூட்டு சங்கல்ப அச்சுப் பிரதி</h3></div>
                    <a href="#one-pager-takeaway" class="annex-ref-pill">🔗 அஜெண்டா 7 காண்க ↗</a>
                </div>
                <p style="font-size:0.88rem; color:var(--text-muted); margin-bottom:10px;">
                    பங்கேற்பாளர்களுக்கு வழங்க வேண்டிய A4 1-பக்க கையேடு அஜெண்டா 7-இல் வடிவமைக்கப்பட்டுள்ளது. கீழே உள்ள பொத்தானால் அந்த 1 பக்கம் மட்டும் அச்சிடலாம்.
                </p>
                <button class="btn-timer btn-timer-primary no-print" onclick="printOnlySection('takeaway')" style="background:#10b981; border-color:#10b981; color:#fff;">
                    <i data-lucide="printer"></i> 1-பக்க கையேடு மட்டும் அச்சிடுக
                </button>
            </div>
        </div>
    </section>

    <footer class="page-footer">
        <div class="container">
            <p style="font-family:var(--font-heading); font-size:1.05rem; color:var(--text-main); margin-bottom:6px;">
                Aram Karma Yogam — V1 மறுசீரமைக்கப்பட்ட 5 மணி நேரப் பயிற்சிப் பட்டறை வழிகாட்டி
            </p>
            <div style="display:flex; justify-content:center; gap:16px; flex-wrap:wrap; margin-top:8px;">
                <a href="{base_prefix}index.html">← முதன்மை முகப்பு</a>
                <a href="{base_prefix}AgendaAndTeachingShort.html">முந்தைய சுருக்கப் பதிப்பு</a>
                <a href="{base_prefix}AgendaAndTeachingShort-V1-Printable.html">🖨️ V1 அச்சுப் பதிப்பு</a>
                <a href="#one-pager-takeaway">📄 1-பக்க கையேடு</a>
                <a href="#annexures-section">📋 அனுபந்தங்கள் (1-10)</a>
            </div>
        </div>
    </footer>

    <script>{js_text}</script>
</body>
</html>"""
    return html


def build():
    with open('scripts/rishis_data.json', 'r', encoding='utf-8') as f:
        all_rishis_by_id = {r['id']: r for r in json.load(f)}

    rishis = []
    for idx, orig_id in enumerate(TOP50_RISHI_IDS, start=1):
        entry = dict(all_rishis_by_id[orig_id])
        entry['orig_id'] = orig_id
        entry['id'] = idx
        rishis.append(entry)

    v1_html = build_html(rishis, printable_mode=False, base_prefix="")
    v1_printable = build_html(rishis, printable_mode=True, base_prefix="")

    with open('AgendaAndTeachingShort-V1.html', 'w', encoding='utf-8') as f:
        f.write(v1_html)

    with open('AgendaAndTeachingShort-V1-Printable.html', 'w', encoding='utf-8') as f:
        f.write(v1_printable)

    print(f"Generated AgendaAndTeachingShort-V1.html ({len(v1_html)} bytes)")
    print(f"Generated AgendaAndTeachingShort-V1-Printable.html ({len(v1_printable)} bytes)")


if __name__ == '__main__':
    build()
