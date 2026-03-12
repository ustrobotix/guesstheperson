"""
Guess the Famous Person — PowerPoint Game Show Generator
Generates a premium, bright, Apple-style PPT presentation
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

# ===== CONSTANTS =====
SLIDE_WIDTH = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)

# Colors
WHITE = RGBColor(255, 255, 255)
BLACK = RGBColor(30, 41, 59)
DARK_TEXT = RGBColor(30, 41, 59)
LIGHT_TEXT = RGBColor(100, 116, 139)
BLUE = RGBColor(59, 130, 246)
BLUE_DARK = RGBColor(37, 99, 235)
PURPLE = RGBColor(139, 92, 246)
PINK = RGBColor(236, 72, 153)
AMBER = RGBColor(245, 158, 11)
GREEN = RGBColor(16, 185, 129)
RED = RGBColor(239, 68, 68)
CYAN = RGBColor(6, 182, 212)
ORANGE = RGBColor(249, 115, 22)

# Light backgrounds
BG_WHITE = RGBColor(248, 250, 255)
BG_LIGHT_BLUE = RGBColor(239, 246, 255)
BG_LIGHT_PURPLE = RGBColor(250, 245, 255)
BG_LIGHT_AMBER = RGBColor(255, 247, 237)
BG_DARK = RGBColor(15, 23, 42)
BG_DARK2 = RGBColor(30, 27, 75)

IMAGES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")

# ===== FAMOUS PERSONS DATA =====
famous_persons = [
    {
        "name": "Elon Musk",
        "title": "Entrepreneur — Tesla, SpaceX, X",
        "image": "elon_musk.jpg",
        "fun_fact": "He once sold a video game he coded at age 12 for $500!",
        "hints": [
            "This person's office desk probably has a rocket ship paperweight… oh wait, they actually OWN rocket ships. 🚀",
            "They bought a social media app and renamed it like they were renaming their WiFi router. Now nobody knows what to call it. 🤷",
            "If they were your coworker, HR would be very concerned about the number of companies they run simultaneously. Overachiever much?",
            "They named their kid something that sounds like a WiFi password. Literally. X Æ A-12. Try saying that in a meeting.",
            "They want to send people to Mars — probably because they've already disrupted every industry on Earth. 🌍→🔴"
        ]
    },
    {
        "name": "Lionel Messi",
        "title": "Footballer — World Cup 2022 Champion",
        "image": "lionel_messi.jpg",
        "fun_fact": "He was so small as a kid, his growth hormone treatment was funded by FC Barcelona!",
        "hints": [
            "This person could dribble past your entire team AND the HR department without breaking a sweat. ⚽",
            "They finally won the ONE trophy that everyone kept bugging them about. The internet literally cried tears of joy. 😭🏆",
            "They're so short that defenders still can't find them, and they've been playing for over 20 years. Hide and seek champion!",
            "They changed teams and went from Europe to Miami. Because apparently winning everything wasn't enough — they wanted a tan too. 🌴",
            "GOAT debates on the internet have been going on since this Argentinian touched a football. Half the planet worships them. 🐐"
        ]
    },
    {
        "name": "Cristiano Ronaldo",
        "title": "Footballer — Global Social Media Leader",
        "image": "cristiano_ronaldo.jpg",
        "fun_fact": "He has more Instagram followers than any other human on Earth!",
        "hints": [
            "This person's abs have their own fan following. They probably do crunches in their sleep. 💪",
            "Their celebration pose is so famous, even your grandma has tried doing it. SIUUUUUU! 🗣️",
            "They moved to Saudi Arabia for a salary that has more zeros than a computer science assignment. 💰",
            "They have more Instagram followers than most countries have people. Like, literally more than Canada. 📱",
            "The eternal rival of a certain Argentine. They're from Portugal, and they'll never let you forget they scored 900+ goals. ⚽🇵🇹"
        ]
    },
    {
        "name": "Taylor Swift",
        "title": "Singer/Songwriter — Eras Tour Era",
        "image": "taylor_swift.jpg",
        "fun_fact": "The Eras Tour became the highest-grossing concert tour in history!",
        "hints": [
            "If you break up with this person, they WILL write a Grammy-winning song about it. And the whole office will sing along. 🎤",
            "They went on a tour so big, it literally boosted the GDP of cities they visited. That's not a joke, economists confirmed it. 📈",
            "They have more albums than most people have hobbies. And each one has a color-coded era. Very organized!",
            "They re-recorded their entire music catalog because they were petty about ownership. Corporate-level petty. Respect. 👏",
            "She's America's favorite blonde who made a friendship bracelet a multi-billion dollar aesthetic. 🎶💎"
        ]
    },
    {
        "name": "MrBeast",
        "title": "Content Creator — YouTube King",
        "image": "mrbeast.jpg",
        "fun_fact": "He's given away over $100 million in his videos!",
        "hints": [
            "This person gives away more money in one video than most of us make in a year. And they film it. For fun. 💸",
            "They once buried themselves alive, stayed in a coffin for a week, and people WATCHED. 100 million of them. 📺",
            "They opened a burger chain and a chocolate bar company. Because being the king of YouTube wasn't enough. 🍔🍫",
            "Their videos follow ONE formula: 'I did something absolutely insane and spent a ridiculous amount of money.' And it works EVERY time.",
            "He's the most subscribed individual on YouTube, his first name is Jimmy, and he's barely in his mid-20s. The future is unfair. 🎬"
        ]
    },
    {
        "name": "Zendaya",
        "title": "Actress — Euphoria, Dune, Spider-Man",
        "image": "zendaya.jpg",
        "fun_fact": "She was the youngest person to win Outstanding Lead Actress in a Drama at the Emmys!",
        "hints": [
            "This person went from a Disney Channel kid to an Emmy winner faster than you got your last promotion. 🏆",
            "They can act, sing, dance, AND they're a fashion icon. If they worked in your office, everyone else would just give up trying. 💅",
            "They're dating Spider-Man. Not the fictional one. The actual actor. Yes, life is unfair. 🕷️",
            "They played a character in a show about high school that made every actual high schooler feel boring. It's on HBO.",
            "Her name has only ONE name — like a pop star Beyoncé move. She was in Dune and she absolutely slayed. 🌟"
        ]
    },
    {
        "name": "Virat Kohli",
        "title": "Cricketer — Indian Cricket Legend",
        "image": "virat_kohli.jpg",
        "fun_fact": "He's the fastest batsman to reach 8,000 ODI runs!",
        "hints": [
            "This person's aggression on the field is so legendary, even the office printer is scared of them. 🏏🔥",
            "They married a Bollywood actress and India basically declared it a national holiday. Wedding goals! 💒",
            "Their diet is so strict, they turned vegan and still hit centuries. Your weekend biryani is crying. 🥦",
            "When they score a century, they do a celebration where they kiss their ring. It's like a Bollywood movie scene every match.",
            "India's most followed cricketer, he wears jersey number 18, and his initials are literally a brand empire. 🇮🇳👑"
        ]
    },
    {
        "name": "Pedro Pascal",
        "title": "Actor — The Last of Us, Mandalorian",
        "image": "pedro_pascal.jpg",
        "fun_fact": "He spent most of The Mandalorian Season 1 with his face hidden inside a helmet!",
        "hints": [
            "This person is everyone's internet daddy and they didn't even have to apply for the position. The internet just decided. 😎",
            "They wore a helmet for an entire season of a TV show and STILL became the most popular person in the cast. That's talent.",
            "They survived a zombie apocalypse on HBO and made everyone ugly cry at a video game adaptation. 🧟",
            "They're from Chile, they speak fluent Spanish, and every interview they do goes viral because they're just that charming. 🌶️",
            "He is the Mandalorian AND Joel from The Last of Us. This is the way. 🪖"
        ]
    },
    {
        "name": "Billie Eilish",
        "title": "Musician — Multiple Grammy Winner",
        "image": "billie_eilish.jpg",
        "fun_fact": "She recorded her debut album entirely in her brother's tiny bedroom!",
        "hints": [
            "This person whispers into a microphone and somehow makes billions of streams. ASMR meets Grammy Awards. 🎧",
            "They wore oversized clothes for years and it became a whole fashion movement. Your baggy Friday outfit is INSPIRED by them.",
            "They won FIVE Grammys at age 18. At 18, most of us were still figuring out how to do laundry. 🏆",
            "They made a song that literally goes 'duh' and it became the biggest hit of the year. Bad guy energy.",
            "She's known for her green hair phase (now changed), her last name rhymes with 'eye-lish,' and her brother produces all her music. 🎵💚"
        ]
    },
    {
        "name": "Narendra Modi",
        "title": "Prime Minister of India",
        "image": "narendra_modi.jpg",
        "fun_fact": "He's one of the most followed world leaders on social media!",
        "hints": [
            "This person has a beard so well-maintained that it probably has its own grooming team and a LinkedIn profile. 🧔",
            "They give speeches so long and energetic that people wonder if they run on solar panels. Renewable energy vibes! ☀️",
            "Their wardrobe game is so strong, fashion magazines have actually done features on their outfits. World leader drip! 👔",
            "They started a yoga movement so big that the entire United Nations declared an International Day for it. Namaste! 🧘",
            "He's the PM of the world's largest democracy, has his own app, and hugs every world leader like they're a long-lost cousin. 🇮🇳🤗"
        ]
    },
    {
        "name": "Kim Kardashian",
        "title": "Media Personality / Businesswoman",
        "image": "kim_kardashian.jpg",
        "fun_fact": "She's studying to become a lawyer and has helped free wrongly convicted prisoners!",
        "hints": [
            "This person turned being famous for being famous into a multi-billion dollar business. HR's nightmare, CEO's dream. 💰",
            "Their family has a reality show that's been running longer than some people's careers. 'Keeping Up' is an understatement.",
            "They launched a shapewear brand worth $4 billion. Yes, BILLION. With a B. Your startup idea just fainted. 👗",
            "They're studying to become a LAWYER. Plot twist nobody expected, but honestly, they'd probably win every case with that media training.",
            "Her last name starts with K, her whole family's names start with K, and she broke the internet with a magazine cover. 📸💅"
        ]
    },
    {
        "name": "Robert Downey Jr.",
        "title": "Actor — Iron Man / Marvel Legend",
        "image": "robert_downey_jr.jpg",
        "fun_fact": "He ad-libbed the iconic 'I am Iron Man' line — it wasn't in the original script!",
        "hints": [
            "This person played a billionaire genius in a metal suit and honestly… the role wasn't a stretch. They basically played themselves. 🤖",
            "They had one of the greatest comeback stories in Hollywood. Like, their life is basically a movie about making movies.",
            "They snapped their fingers and saved the entire universe. Your biggest accomplishment today was finding parking. 💥",
            "During filming, they hid snacks all over the set and the directors couldn't find them. Method acting or just hungry? 🍕",
            "He said 'I am Iron Man' and ended a 22-movie saga. His initials are RDJ and he recently won an Oscar for Oppenheimer. 🏆🦸"
        ]
    },
    {
        "name": "Ariana Grande",
        "title": "Musician — Pop Powerhouse",
        "image": "ariana_grande.jpg",
        "fun_fact": "She can sing in a whistle register that most humans physically cannot reach!",
        "hints": [
            "This person's ponytail is so iconic, it deserves its own Instagram account. It's basically a separate celebrity. 💇‍♀️",
            "They can hit notes so high that only dogs and dolphins can fully appreciate their music. 🐬🎵",
            "They said 'thank u, next' to their ex and it became a worldwide anthem for moving on. HR should play it at exit interviews.",
            "They went from a Nickelodeon show to being one of the biggest pop stars on the planet. That's a glow-up.",
            "She's tiny, has a massive vocal range, loves oversized sweaters, and she just starred in 'Wicked' as Glinda! 🌸✨"
        ]
    },
    {
        "name": "Donald Trump",
        "title": "Politician — 45th & 47th US President",
        "image": "donald_trump.jpg",
        "fun_fact": "He has a star on the Hollywood Walk of Fame!",
        "hints": [
            "This person's hair has been a topic of global debate for decades. Scientists are still studying it. 💇",
            "They use social media like a weapon of mass communication. Every post is basically breaking news. 📱💥",
            "They went from reality TV star to the most powerful office on Earth. That's one heck of a career pivot.",
            "Their catchphrase is 'You're fired!' — imagine having that guy as YOUR boss. Monday meetings would be terrifying. 😰",
            "He's an American billionaire who became President, lost, and then won AGAIN. Loves gold, towers, and making headlines. 🇺🇸🏢"
        ]
    },
    {
        "name": "Beyoncé",
        "title": "Musician — Queen Bey",
        "image": "beyonce.jpg",
        "fun_fact": "She has won more Grammys than any other artist in history — 32!",
        "hints": [
            "This person doesn't release albums, they drop cultural events. The internet shuts down every time. 🌐💥",
            "They have a fanbase called the Beyhive that is more organized than most corporations. Do NOT mess with them. 🐝",
            "They performed at the Super Bowl and people forgot there was a football game happening. Priorities! 🏈🎤",
            "They told everyone to get in formation and the entire planet obeyed. That's leadership. 💃",
            "She's married to a rapper named Jay-Z, has won 32 Grammys, and her first name is all you need. She IS music royalty. 👑🎶"
        ]
    },
    {
        "name": "Neeraj Chopra",
        "title": "Athlete — Olympic Gold Medalist",
        "image": "neeraj_chopra.jpg",
        "fun_fact": "He won India's first Olympic gold in athletics in over 100 years!",
        "hints": [
            "This person throws things for a living and gets gold medals for it. If you did that in the office, you'd get fired. 🎯",
            "They made an entire country of 1.4 billion people scream at their TV at 2 AM. Cricket? No. Athletics! 📺🇮🇳",
            "They throw a javelin further than most people can see. Like, you'd need binoculars to watch it land.",
            "After winning, they got more marriage proposals than job applications at a startup. India's most eligible bachelor! 💍",
            "He's from Haryana, India, won gold at Tokyo 2020 Olympics, and he made javelin the coolest sport in the country. 🥇"
        ]
    },
    {
        "name": "Allu Arjun",
        "title": "Actor — Pushpa Raj",
        "image": "allu_arjun.jpg",
        "fun_fact": "Pushpa: The Rise became a pan-India blockbuster and its dialogue went globally viral!",
        "hints": [
            "This person said 'Jhukega nahi' and it became the motto of every stubborn person in every Indian office. 🙅‍♂️",
            "Their walk is so stylish that people have been imitating it in wedding receptions. The 'Pushpa walk' is a thing! 🚶‍♂️💨",
            "They proved that you don't need to be from Bollywood to rule all of India. South cinema represent! 🎬",
            "Their character name is associated with red sandalwood smuggling. The most glamorous criminal in Telugu cinema. 🌲",
            "He's the 'Stylish Star' of Tollywood, his biggest movie character says 'flower nahi, fire hai.' 🔥🌸"
        ]
    },
    {
        "name": "Drake",
        "title": "Musician — Certified Lover Boy",
        "image": "drake.jpg",
        "fun_fact": "He started his career as an actor on the Canadian TV show Degrassi!",
        "hints": [
            "This person makes music about their feelings and somehow it slaps harder than your gym playlist. Emotional gains! 🏋️‍♂️💔",
            "They started as an actor on a teenage drama show and pivoted to becoming one of the biggest rappers alive. Career change goals!",
            "Their memes are as famous as their music. The 'hotline bling' dance? That's basically a universal emoji now. 📞💃",
            "They're from Canada, which means they're probably the nicest tough guy in hip-hop. Sorry, not sorry! 🇨🇦",
            "He's a rapper, singer, and former Degrassi actor. 'Started from the bottom, now we're here!' 🎤🦉"
        ]
    },
    {
        "name": "Lady Gaga",
        "title": "Musician / Actress — Born This Way",
        "image": "lady_gaga.jpg",
        "fun_fact": "She wore a dress made entirely of raw meat to the MTV VMAs!",
        "hints": [
            "This person wore a meat dress to an awards show. Yes, actual MEAT. Imagine that at your annual office party. 🥩👗",
            "They can sing, act, AND play piano like a classical prodigy — but chose to wear telephone hats instead. Fashion choices. 📞🎩",
            "They played a role in a movie about being a star and made everyone cry. Bradley Cooper was there too, but she stole the show.",
            "Their fan army is called 'Little Monsters'. Try using that as a team name in your next office meeting. 👹",
            "She said she was 'Born This Way', wore a dress made of meat, and her real name is Stefani. The most extra icon ever! 🎭👠"
        ]
    },
    {
        "name": "Michael Jackson",
        "title": "Musician — The King of Pop",
        "image": "michael_jackson.jpg",
        "fun_fact": "Thriller is the best-selling album of all time with 70 million copies sold!",
        "hints": [
            "This person invented a dance move that literally defies gravity. Engineers have studied it. The Smooth Criminal lean is PHYSICS. 🕺",
            "They grabbed their crotch on stage and it became an iconic signature move. Imagine doing that during your office presentation. 😂",
            "Their album is the best-selling album OF ALL TIME. Not of the year. Not of the decade. ALL. TIME. 📀👑",
            "They could moonwalk smoother than you walk to the coffee machine on a Monday morning. ☕🌙",
            "He's the King of Pop, wore one glove, said 'HEE-HEE!', and his Thriller zombie video is the greatest music video ever. 🧟‍♂️👑"
        ]
    },
    {
        "name": "Amitabh Bachchan",
        "title": "Indian Actor — The Big B",
        "image": "amitabh_bachchan.jpg",
        "fun_fact": "He's been hosting Kaun Banega Crorepati (Who Wants to Be a Millionaire) for over 20 years!",
        "hints": [
            "This person's voice is so deep and dramatic that it could narrate your grocery list and make it sound like an epic saga. 🎙️",
            "They've been acting since your parents were kids. Actually, probably since your GRANDPARENTS were kids. Legend status. 👴🎬",
            "They host a quiz show where they give away crores of rupees. Your office quiz night with ₹500 gift cards feels inadequate now.",
            "They're so tall and imposing that in Bollywood, they're literally known by a single letter of the alphabet. The BIG one. 🅱️",
            "He's India's most iconic actor, his surname starts with B, and he asks 'Lock kiya jaaye?' on national television every week. 🇮🇳🎭"
        ]
    },
    {
        "name": "Tom Cruise",
        "title": "Actor — Mission: Impossible Legend",
        "image": "tom_cruise.jpg",
        "fun_fact": "He does almost ALL of his own stunts, including hanging off real airplanes!",
        "hints": [
            "This person does their own stunts because apparently, life insurance companies need a challenge. 🏍️💥",
            "They've been saving the world in impossible missions for like 7 movies and they STILL look like they haven't aged. Vampire? 🧛",
            "They once hung off the side of a real flying airplane. Most of us get scared on a ladder. This person chose an airplane. ✈️",
            "Their running form is so iconic that there are entire YouTube compilations dedicated to it. Arms pumping, full sprint. Always.",
            "He's been a Top Gun pilot, a spy, and an action hero for 40 years. Short king energy with maximum adrenaline. 🛩️😎"
        ]
    },
    {
        "name": "Shah Rukh Khan",
        "title": "Indian Actor — King of Bollywood",
        "image": "shah_rukh_khan.jpg",
        "fun_fact": "He's one of the richest actors in the world and his mansion Mannat is a Mumbai landmark!",
        "hints": [
            "This person does the signature arms-spread pose so often, they should probably trademark it. Copyright infringement is real! 🤗",
            "They are the 'King' and they didn't need a crown, a throne, or an election. Bollywood just decided unanimously.",
            "Their house in Mumbai is a tourist attraction. People literally stand outside just to LOOK at it. 'Mannat' = wish. Goals! 🏠✨",
            "They have dimples so lethal that scientists should classify them as a public hazard. Every smile = 1000 fans gained. 😊",
            "He's the 'Baadshah' of Bollywood, his initials are SRK, and he made a comeback with 'Pathaan' that broke every record. 🇮🇳👑"
        ]
    }
]


# ===== HELPER FUNCTIONS =====

def set_slide_bg(slide, color):
    """Set solid background color for a slide"""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color


def set_slide_gradient_bg(slide, color1, color2):
    """Set gradient background - python-pptx gradient support is limited, use solid with lighter color"""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color1


def add_text_box(slide, left, top, width, height, text, font_size=18, font_color=DARK_TEXT,
                 bold=False, alignment=PP_ALIGN.LEFT, font_name="Calibri", line_spacing=1.2):
    """Add a text box to a slide"""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = font_color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = alignment
    p.space_after = Pt(0)
    p.space_before = Pt(0)
    if line_spacing != 1.0:
        p.line_spacing = Pt(font_size * line_spacing)
    return txBox


def add_rounded_rect(slide, left, top, width, height, fill_color, line_color=None, corner_radius=Inches(0.2)):
    """Add a rounded rectangle shape"""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if line_color:
        shape.line.color.rgb = line_color
        shape.line.width = Pt(1)
    else:
        shape.line.fill.background()
    # Adjust corner radius
    shape.adjustments[0] = 0.08
    return shape


def add_circle(slide, left, top, size, fill_color):
    """Add a circle shape"""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.OVAL, left, top, size, size
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.fill.background()
    return shape


def add_image_safe(slide, image_name, left, top, width, height=None):
    """Add an image if it exists, otherwise return None"""
    image_path = os.path.join(IMAGES_DIR, image_name)
    if os.path.exists(image_path):
        if height:
            return slide.shapes.add_picture(image_path, left, top, width, height)
        else:
            return slide.shapes.add_picture(image_path, left, top, width)
    return None


def add_text_to_shape(shape, text, font_size=14, font_color=WHITE, bold=False,
                      alignment=PP_ALIGN.CENTER, font_name="Calibri"):
    """Add text to an existing shape"""
    tf = shape.text_frame
    tf.word_wrap = True
    tf.paragraphs[0].alignment = alignment
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = font_color
    p.font.bold = bold
    p.font.name = font_name
    # Center vertically
    tf.auto_size = None
    shape.text_frame.paragraphs[0].space_before = Pt(0)
    shape.text_frame.paragraphs[0].space_after = Pt(0)


def add_multiline_text(slide, left, top, width, height, lines, font_name="Calibri"):
    """Add multiple lines with different formatting to a text box"""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    
    for i, line_info in enumerate(lines):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        
        p.text = line_info.get("text", "")
        p.font.size = Pt(line_info.get("size", 14))
        p.font.color.rgb = line_info.get("color", DARK_TEXT)
        p.font.bold = line_info.get("bold", False)
        p.font.name = font_name
        p.alignment = line_info.get("align", PP_ALIGN.CENTER)
        p.space_before = Pt(line_info.get("space_before", 0))
        p.space_after = Pt(line_info.get("space_after", 4))
        if line_info.get("line_spacing"):
            p.line_spacing = Pt(line_info.get("line_spacing"))
    
    return txBox


# ===== SLIDE BUILDERS =====

def build_title_slide(prs):
    """Slide 1: Title"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    set_slide_bg(slide, BG_LIGHT_BLUE)
    
    # Decorative circles
    add_circle(slide, Inches(-0.5), Inches(-0.5), Inches(2.5), RGBColor(219, 234, 254))
    add_circle(slide, Inches(11.5), Inches(5.5), Inches(2.5), RGBColor(237, 233, 254))
    add_circle(slide, Inches(10), Inches(-1), Inches(2), RGBColor(252, 231, 243))
    
    # Badge
    badge = add_rounded_rect(slide, Inches(4.7), Inches(0.8), Inches(3.9), Inches(0.5), BLUE)
    badge.adjustments[0] = 0.5
    add_text_to_shape(badge, "🎯 TRAINING ACTIVITY", font_size=13, font_color=WHITE, bold=True)
    
    # Main title
    add_text_box(slide, Inches(1), Inches(1.8), Inches(11.3), Inches(1.2),
                 "Guess the", font_size=60, font_color=DARK_TEXT, bold=True,
                 alignment=PP_ALIGN.CENTER, font_name="Calibri")
    
    add_text_box(slide, Inches(1), Inches(2.8), Inches(11.3), Inches(1.2),
                 "Famous Person", font_size=68, font_color=BLUE, bold=True,
                 alignment=PP_ALIGN.CENTER, font_name="Calibri")
    
    # Subtitle
    add_text_box(slide, Inches(3), Inches(4.2), Inches(7.3), Inches(0.6),
                 "Fun Non-Technical Activity", font_size=24, font_color=LIGHT_TEXT,
                 alignment=PP_ALIGN.CENTER, font_name="Calibri")
    
    # Divider line
    line_shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(5.8), Inches(5.0), Inches(1.8), Pt(4)
    )
    line_shape.fill.solid()
    line_shape.fill.fore_color.rgb = BLUE
    line_shape.line.fill.background()
    
    # Footer
    add_text_box(slide, Inches(2), Inches(5.4), Inches(9.3), Inches(0.5),
                 "12th March '26  |  Tousif Raza  |  Head of Technical Operations",
                 font_size=14, font_color=LIGHT_TEXT, alignment=PP_ALIGN.CENTER)
    
    # Emojis
    add_text_box(slide, Inches(0.8), Inches(1.0), Inches(1), Inches(0.8),
                 "🎭", font_size=36, alignment=PP_ALIGN.CENTER)
    add_text_box(slide, Inches(11.5), Inches(1.5), Inches(1), Inches(0.8),
                 "🌟", font_size=36, alignment=PP_ALIGN.CENTER)
    add_text_box(slide, Inches(1.5), Inches(5.5), Inches(1), Inches(0.8),
                 "🎬", font_size=32, alignment=PP_ALIGN.CENTER)
    add_text_box(slide, Inches(11), Inches(5.0), Inches(1), Inches(0.8),
                 "⚽", font_size=32, alignment=PP_ALIGN.CENTER)


def build_how_it_works_slide(prs):
    """Slide 2: How It Works"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BG_WHITE)
    
    # Badge
    badge = add_rounded_rect(slide, Inches(5.4), Inches(0.4), Inches(2.5), Inches(0.45), RGBColor(219, 234, 254))
    badge.adjustments[0] = 0.5
    add_text_to_shape(badge, "📋 GAME FLOW", font_size=12, font_color=BLUE, bold=True)
    
    # Title
    add_text_box(slide, Inches(1), Inches(1.0), Inches(11.3), Inches(0.8),
                 "How It Works", font_size=44, font_color=DARK_TEXT, bold=True,
                 alignment=PP_ALIGN.CENTER)
    
    # 4 flow cards
    steps = [
        ("📸", "Step 1", "Photo is shown to\nthe AUDIENCE"),
        ("🙈", "Step 2", "Participant is\nBLINDFOLDED"),
        ("💡", "Step 3", "Trainer reads\nHINTS one by one"),
        ("🎯", "Step 4", "Participant\nGUESSES the person!"),
    ]
    
    card_width = Inches(2.6)
    card_height = Inches(3.2)
    start_x = Inches(0.95)
    gap = Inches(0.35)
    y = Inches(2.4)
    
    for i, (emoji, step, desc) in enumerate(steps):
        x = start_x + i * (card_width + gap)
        
        # Card background
        card = add_rounded_rect(slide, x, y, card_width, card_height, WHITE, RGBColor(226, 232, 240))
        card.shadow.inherit = False
        
        # Emoji
        add_text_box(slide, x, y + Inches(0.3), card_width, Inches(0.7),
                     emoji, font_size=42, alignment=PP_ALIGN.CENTER)
        
        # Step label
        add_text_box(slide, x, y + Inches(1.1), card_width, Inches(0.4),
                     step, font_size=12, font_color=BLUE, bold=True,
                     alignment=PP_ALIGN.CENTER)
        
        # Description
        add_text_box(slide, x + Inches(0.2), y + Inches(1.6), card_width - Inches(0.4), Inches(1.2),
                     desc, font_size=16, font_color=LIGHT_TEXT, alignment=PP_ALIGN.CENTER,
                     line_spacing=1.4)
        
        # Arrow between cards
        if i < 3:
            arrow_x = x + card_width + Inches(0.05)
            add_text_box(slide, arrow_x, y + Inches(1.2), Inches(0.3), Inches(0.5),
                         "→", font_size=24, font_color=BLUE, bold=True,
                         alignment=PP_ALIGN.CENTER)
    
    # Bottom note
    add_text_box(slide, Inches(2), Inches(6.2), Inches(9.3), Inches(0.5),
                 "⚠️  Make sure the participant does NOT look back or use a blindfold!",
                 font_size=15, font_color=RED, bold=True, alignment=PP_ALIGN.CENTER)


def build_rules_slide(prs):
    """Slide 3: Game Rules"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BG_LIGHT_BLUE)
    
    # Badge
    badge = add_rounded_rect(slide, Inches(5.6), Inches(0.4), Inches(2.2), Inches(0.45), RGBColor(219, 234, 254))
    badge.adjustments[0] = 0.5
    add_text_to_shape(badge, "📜 RULES", font_size=12, font_color=BLUE, bold=True)
    
    # Title
    add_text_box(slide, Inches(1), Inches(1.0), Inches(11.3), Inches(0.8),
                 "Game Rules", font_size=44, font_color=DARK_TEXT, bold=True,
                 alignment=PP_ALIGN.CENTER)
    
    # 4 rule cards in 2x2 grid
    rules = [
        ("5", None, "Maximum hints\nper person", WHITE),
        ("3", None, "Attempts to guess\ncorrectly", WHITE),
        (None, "⚡", "Guess early →\nBonus Points!", RGBColor(254, 243, 199)),
        (None, "🔓", "No one guesses →\nAnswer Revealed", WHITE),
    ]
    
    card_w = Inches(4.8)
    card_h = Inches(2.0)
    gap_x = Inches(0.5)
    gap_y = Inches(0.4)
    start_x = Inches(1.55)
    start_y = Inches(2.2)
    
    for i, (number, icon, text, bg_color) in enumerate(rules):
        col = i % 2
        row = i // 2
        x = start_x + col * (card_w + gap_x)
        y = start_y + row * (card_h + gap_y)
        
        card = add_rounded_rect(slide, x, y, card_w, card_h, bg_color, RGBColor(226, 232, 240))
        
        if number:
            add_text_box(slide, x + Inches(0.3), y + Inches(0.2), Inches(1.5), Inches(1.2),
                         number, font_size=52, font_color=BLUE, bold=True, alignment=PP_ALIGN.CENTER)
            add_text_box(slide, x + Inches(1.8), y + Inches(0.4), card_w - Inches(2.2), Inches(1.2),
                         text, font_size=18, font_color=LIGHT_TEXT, alignment=PP_ALIGN.LEFT,
                         line_spacing=1.4)
        else:
            add_text_box(slide, x + Inches(0.3), y + Inches(0.2), Inches(1.5), Inches(1.2),
                         icon, font_size=42, alignment=PP_ALIGN.CENTER)
            add_text_box(slide, x + Inches(1.8), y + Inches(0.4), card_w - Inches(2.2), Inches(1.2),
                         text, font_size=18, font_color=DARK_TEXT, bold=True, alignment=PP_ALIGN.LEFT,
                         line_spacing=1.4)


def build_scoring_slide(prs):
    """Slide 4: Scoring System"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BG_WHITE)
    
    # Badge
    badge = add_rounded_rect(slide, Inches(5.4), Inches(0.4), Inches(2.5), Inches(0.45), RGBColor(219, 234, 254))
    badge.adjustments[0] = 0.5
    add_text_to_shape(badge, "🏅 POINTS", font_size=12, font_color=BLUE, bold=True)
    
    # Title
    add_text_box(slide, Inches(1), Inches(1.0), Inches(11.3), Inches(0.8),
                 "Scoring System", font_size=44, font_color=DARK_TEXT, bold=True,
                 alignment=PP_ALIGN.CENTER)
    
    # Three score rows
    scoring = [
        ("🥇", "Guess in Hint 1–2", "20 points", AMBER, 1.0),
        ("🥈", "Guess in Hint 3–4", "10 points", RGBColor(148, 163, 184), 0.6),
        ("🥉", "Guess in Hint 5", "5 points", RGBColor(217, 119, 6), 0.3),
    ]
    
    row_w = Inches(8)
    row_h = Inches(1.2)
    start_x = Inches(2.65)
    start_y = Inches(2.3)
    gap = Inches(0.35)
    
    for i, (medal, when, points, accent, bar_pct) in enumerate(scoring):
        y = start_y + i * (row_h + gap)
        
        # Row background
        row = add_rounded_rect(slide, start_x, y, row_w, row_h, WHITE, RGBColor(226, 232, 240))
        
        # Left accent bar
        accent_bar = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, start_x, y, Pt(5), row_h
        )
        accent_bar.fill.solid()
        accent_bar.fill.fore_color.rgb = accent
        accent_bar.line.fill.background()
        
        # Medal
        add_text_box(slide, start_x + Inches(0.3), y + Inches(0.15), Inches(0.8), Inches(0.9),
                     medal, font_size=36, alignment=PP_ALIGN.CENTER)
        
        # When text
        add_text_box(slide, start_x + Inches(1.2), y + Inches(0.15), Inches(3), Inches(0.5),
                     when, font_size=15, font_color=LIGHT_TEXT, bold=False)
        
        # Points
        add_text_box(slide, start_x + Inches(1.2), y + Inches(0.55), Inches(3), Inches(0.5),
                     points, font_size=24, font_color=DARK_TEXT, bold=True)
        
        # Progress bar background
        bar_bg = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE, start_x + Inches(5.5), y + Inches(0.45), Inches(2), Inches(0.3),
        )
        bar_bg.fill.solid()
        bar_bg.fill.fore_color.rgb = RGBColor(226, 232, 240)
        bar_bg.line.fill.background()
        bar_bg.adjustments[0] = 0.5
        
        # Progress bar fill
        bar_fill = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            start_x + Inches(5.5), y + Inches(0.45),
            Inches(2 * bar_pct), Inches(0.3),
        )
        bar_fill.fill.solid()
        bar_fill.fill.fore_color.rgb = BLUE
        bar_fill.line.fill.background()
        bar_fill.adjustments[0] = 0.5


def build_ready_slide(prs):
    """Slide 5: Are You Ready?"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BG_LIGHT_BLUE)
    
    # Decorative circles
    add_circle(slide, Inches(5.2), Inches(2), Inches(3), RGBColor(219, 234, 254))
    add_circle(slide, Inches(5.5), Inches(2.3), Inches(2.4), RGBColor(237, 233, 254))
    
    # Icon
    add_text_box(slide, Inches(5.5), Inches(1.2), Inches(2.3), Inches(1.2),
                 "🎬", font_size=72, alignment=PP_ALIGN.CENTER)
    
    # Title
    add_text_box(slide, Inches(2), Inches(3.0), Inches(9.3), Inches(1),
                 "Are You Ready?", font_size=52, font_color=DARK_TEXT, bold=True,
                 alignment=PP_ALIGN.CENTER)
    
    # Subtitle
    add_multiline_text(slide, Inches(2), Inches(4.2), Inches(9.3), Inches(1.5), [
        {"text": "Blindfold the participant...", "size": 22, "color": LIGHT_TEXT, "align": PP_ALIGN.CENTER, "space_after": 8},
        {"text": "The show is about to begin! 🎭", "size": 22, "color": LIGHT_TEXT, "align": PP_ALIGN.CENTER},
    ])


def build_round_intro_slide(prs, round_num):
    """Round intro slide with round number"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BG_DARK)
    
    # Round label
    add_text_box(slide, Inches(3), Inches(1.5), Inches(7.3), Inches(0.6),
                 "ROUND", font_size=20, font_color=RGBColor(100, 116, 139),
                 bold=True, alignment=PP_ALIGN.CENTER)
    
    # Big number
    add_text_box(slide, Inches(3), Inches(2.2), Inches(7.3), Inches(2),
                 str(round_num), font_size=120, font_color=AMBER,
                 bold=True, alignment=PP_ALIGN.CENTER)
    
    # Get ready text
    add_text_box(slide, Inches(3), Inches(4.8), Inches(7.3), Inches(0.8),
                 "Get Ready... 🎬", font_size=28, font_color=RGBColor(148, 163, 184),
                 alignment=PP_ALIGN.CENTER)


def build_photo_slide(prs, person, round_num):
    """Photo slide shown to audience (participant is blindfolded)"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BG_DARK)
    
    # Warning badge
    badge = add_rounded_rect(slide, Inches(2.8), Inches(0.4), Inches(7.7), Inches(0.5), RGBColor(69, 26, 26))
    badge.adjustments[0] = 0.5
    add_text_to_shape(badge, "👁️  AUDIENCE ONLY — Don't let the participant see!", font_size=14,
                      font_color=RGBColor(248, 113, 113), bold=True)
    
    # Photo frame or placeholder
    photo_size = Inches(4.5)
    photo_x = Inches(4.4)
    photo_y = Inches(1.3)
    
    img = add_image_safe(slide, person["image"], photo_x, photo_y, photo_size, photo_size)
    
    if not img:
        # Placeholder with initials
        frame = add_rounded_rect(slide, photo_x, photo_y, photo_size, photo_size, BLUE)
        add_text_box(slide, photo_x, photo_y + Inches(1.2), photo_size, Inches(1.5),
                     person["name"][:2].upper(), font_size=80, font_color=WHITE, bold=True,
                     alignment=PP_ALIGN.CENTER)
        add_text_box(slide, photo_x, photo_y + Inches(2.8), photo_size, Inches(0.6),
                     person["name"], font_size=18, font_color=RGBColor(200, 200, 200),
                     alignment=PP_ALIGN.CENTER)
    
    # Bottom warning
    add_text_box(slide, Inches(2), Inches(6.2), Inches(9.3), Inches(0.5),
                 "🙈 Make sure the participant is blindfolded!",
                 font_size=16, font_color=RGBColor(100, 116, 139),
                 alignment=PP_ALIGN.CENTER)
    
    # Round info
    add_text_box(slide, Inches(0.5), Inches(0.5), Inches(2), Inches(0.4),
                 f"Round {round_num}", font_size=14, font_color=RGBColor(100, 116, 139),
                 bold=True)


def build_hint_slide(prs, person, round_num, hint_num):
    """Individual hint slide"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BG_LIGHT_BLUE)
    
    hint_text = person["hints"][hint_num - 1]
    
    # Top bar
    add_text_box(slide, Inches(0.8), Inches(0.4), Inches(3), Inches(0.4),
                 f"ROUND {round_num}", font_size=13, font_color=LIGHT_TEXT, bold=True)
    
    # Hint counter badge
    counter_badge = add_rounded_rect(slide, Inches(9.8), Inches(0.35), Inches(2.8), Inches(0.45), BLUE)
    counter_badge.adjustments[0] = 0.5
    add_text_to_shape(counter_badge, f"💡 Hint {hint_num} of 5", font_size=13, font_color=WHITE, bold=True)
    
    # Points info
    if hint_num <= 2:
        pts_text = "🥇 20 pts if guessed now!"
        pts_color = AMBER
    elif hint_num <= 4:
        pts_text = "🥈 10 pts if guessed now!"
        pts_color = RGBColor(148, 163, 184)
    else:
        pts_text = "🥉 5 pts — Last chance!"
        pts_color = ORANGE
    
    # Main hint card
    card = add_rounded_rect(slide, Inches(1.5), Inches(1.5), Inches(10.3), Inches(3.5), WHITE, RGBColor(219, 234, 254))
    
    # Hint number circle
    num_circle = add_circle(slide, Inches(1.9), Inches(1.2), Inches(0.6), AMBER)
    add_text_to_shape(num_circle, str(hint_num), font_size=18, font_color=WHITE, bold=True)
    
    # Hint text
    add_text_box(slide, Inches(2.2), Inches(2.2), Inches(9), Inches(2.2),
                 hint_text, font_size=26, font_color=DARK_TEXT,
                 alignment=PP_ALIGN.CENTER, line_spacing=1.5)
    
    # Hint dots (progress)
    dot_start_x = Inches(5.5)
    dot_y = Inches(5.5)
    dot_gap = Inches(0.45)
    
    for i in range(5):
        x = dot_start_x + i * dot_gap
        if i < hint_num - 1:
            color = GREEN  # past
        elif i == hint_num - 1:
            color = BLUE  # current
        else:
            color = RGBColor(226, 232, 240)  # future
        add_circle(slide, x, dot_y, Inches(0.2), color)
    
    # Points text
    add_text_box(slide, Inches(2), Inches(6.0), Inches(9.3), Inches(0.5),
                 pts_text, font_size=16, font_color=pts_color, bold=True,
                 alignment=PP_ALIGN.CENTER)


def build_reveal_slide(prs, person, round_num):
    """Dramatic reveal slide"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BG_DARK)
    
    # "The Answer Is..." label
    add_text_box(slide, Inches(3), Inches(0.5), Inches(7.3), Inches(0.6),
                 "T H E   A N S W E R   I S ...", font_size=16,
                 font_color=RGBColor(100, 116, 139), bold=True,
                 alignment=PP_ALIGN.CENTER)
    
    # Photo (circular-ish via rounded rect or image)
    photo_size = Inches(3.5)
    photo_x = Inches(4.9)
    photo_y = Inches(1.3)
    
    img = add_image_safe(slide, person["image"], photo_x, photo_y, photo_size, photo_size)
    
    if not img:
        # Placeholder circle
        circle = add_circle(slide, photo_x, photo_y, photo_size, PURPLE)
        add_text_box(slide, photo_x, photo_y + Inches(0.8), photo_size, Inches(1.5),
                     person["name"][:2].upper(), font_size=64, font_color=WHITE, bold=True,
                     alignment=PP_ALIGN.CENTER)
    
    # Name
    add_text_box(slide, Inches(1), Inches(5.0), Inches(11.3), Inches(0.9),
                 person["name"], font_size=48, font_color=AMBER, bold=True,
                 alignment=PP_ALIGN.CENTER)
    
    # Title
    add_text_box(slide, Inches(2), Inches(5.8), Inches(9.3), Inches(0.5),
                 person["title"], font_size=18, font_color=RGBColor(148, 163, 184),
                 alignment=PP_ALIGN.CENTER)
    
    # Fun fact card
    fact_card = add_rounded_rect(slide, Inches(3), Inches(6.4), Inches(7.3), Inches(0.7),
                                  RGBColor(30, 41, 59), RGBColor(51, 65, 85))
    add_text_to_shape(fact_card, f"💡 Fun Fact: {person['fun_fact']}", font_size=13,
                      font_color=RGBColor(148, 163, 184))


def build_final_slide(prs):
    """Final slide - That's a Wrap!"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BG_LIGHT_BLUE)
    
    # Decorative
    add_circle(slide, Inches(5.2), Inches(0.5), Inches(3), RGBColor(219, 234, 254))
    
    # Emojis
    add_text_box(slide, Inches(4.5), Inches(0.8), Inches(4.3), Inches(1),
                 "🎉🏆🎊", font_size=60, alignment=PP_ALIGN.CENTER)
    
    # Title
    add_text_box(slide, Inches(2), Inches(2.5), Inches(9.3), Inches(1),
                 "That's a Wrap!", font_size=56, font_color=DARK_TEXT, bold=True,
                 alignment=PP_ALIGN.CENTER)
    
    # Subtitle
    add_multiline_text(slide, Inches(2), Inches(3.8), Inches(9.3), Inches(1.5), [
        {"text": "Great game everyone!", "size": 24, "color": LIGHT_TEXT, "align": PP_ALIGN.CENTER, "space_after": 8},
        {"text": "Time to announce the winner! 🥇", "size": 24, "color": LIGHT_TEXT, "align": PP_ALIGN.CENTER},
    ])
    
    # Divider
    line_shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(5.8), Inches(5.5), Inches(1.8), Pt(4)
    )
    line_shape.fill.solid()
    line_shape.fill.fore_color.rgb = BLUE
    line_shape.line.fill.background()
    
    # Footer
    add_text_box(slide, Inches(2), Inches(5.9), Inches(9.3), Inches(0.5),
                 "12th March '26  |  Tousif Raza  |  Head of Technical Operations",
                 font_size=14, font_color=LIGHT_TEXT, alignment=PP_ALIGN.CENTER)


# ===== MAIN =====
def main():
    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = SLIDE_HEIGHT
    
    print("🎬 Building 'Guess the Famous Person' PPT...")
    
    # Intro slides
    print("  📝 Slide 1: Title")
    build_title_slide(prs)
    
    print("  📝 Slide 2: How It Works")
    build_how_it_works_slide(prs)
    
    print("  📝 Slide 3: Game Rules")
    build_rules_slide(prs)
    
    print("  📝 Slide 4: Scoring System")
    build_scoring_slide(prs)
    
    print("  📝 Slide 5: Are You Ready?")
    build_ready_slide(prs)
    
    # Generate round slides for each person
    for i, person in enumerate(famous_persons):
        round_num = i + 1
        print(f"  🎯 Round {round_num}: {person['name']}")
        
        # Round intro
        build_round_intro_slide(prs, round_num)
        
        # Photo for audience
        build_photo_slide(prs, person, round_num)
        
        # 5 hints
        for h in range(1, 6):
            build_hint_slide(prs, person, round_num, h)
        
        # Reveal
        build_reveal_slide(prs, person, round_num)
    
    # Final slide
    print("  📝 Final: That's a Wrap!")
    build_final_slide(prs)
    
    # Save
    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Guess_the_Famous_Person.pptx")
    prs.save(output_path)
    
    total_slides = len(prs.slides)
    print(f"\n✅ Done! Generated {total_slides} slides")
    print(f"📁 Saved to: {output_path}")
    print(f"\n💡 To add real photos, place them in: {IMAGES_DIR}")
    print("   With filenames matching the 'image' field in the data.")


if __name__ == "__main__":
    main()
