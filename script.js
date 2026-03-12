// ===================================================================
//  GUESS THE FAMOUS PERSON — Game Show Engine
//  All data, hints, slide generation, navigation, scoring, and effects
// ===================================================================

// ===== FAMOUS PERSONS DATA =====
const famousPersons = [
    {
        name: "Elon Musk",
        title: "Entrepreneur — Tesla, SpaceX, X",
        initials: "EM",
        color: "#1E293B",
        gradient: "linear-gradient(135deg, #1E293B, #3B82F6)",
        photo: "images/elon_musk.jpg",
        funFact: "He once sold a video game he coded at age 12 for $500!",
        hints: [
            "This person's office desk probably has a <em>rocket ship</em> paperweight… oh wait, they actually OWN rocket ships. 🚀",
            "They bought a social media app and renamed it like they were renaming their WiFi router. Now nobody knows what to call it. 🤷",
            "If they were your coworker, HR would be very concerned about the number of companies they run simultaneously. Overachiever much?",
            "They named their kid something that sounds like a <em>WiFi password</em>. Literally. X Æ A-12. Try saying that in a meeting.",
            "They want to send people to <em>Mars</em> — probably because they've already disrupted every industry on Earth. 🌍→🔴"
        ]
    },
    {
        name: "Lionel Messi",
        title: "Footballer — World Cup 2022 Champion",
        initials: "LM",
        color: "#60A5FA",
        gradient: "linear-gradient(135deg, #60A5FA, #3B82F6)",
        photo: "images/lionel_messi.jpg",
        funFact: "He was so small as a kid, his growth hormone treatment was funded by FC Barcelona!",
        hints: [
            "This person could dribble past your entire team AND the HR department without breaking a sweat. ⚽",
            "They finally won the ONE trophy that everyone kept bugging them about. The internet literally <em>cried tears of joy</em>. 😭🏆",
            "They're so short that defenders still can't find them, and they've been playing for over 20 years. Hide and seek champion!",
            "They changed teams and went from Europe to <em>Miami</em>. Because apparently winning everything wasn't enough — they wanted a tan too. 🌴",
            "GOAT debates on the internet have been going on since this Argentinian touched a football. Half the planet worships them. 🐐"
        ]
    },
    {
        name: "Cristiano Ronaldo",
        title: "Footballer — Global Social Media Leader",
        initials: "CR",
        color: "#EF4444",
        gradient: "linear-gradient(135deg, #EF4444, #F97316)",
        photo: "images/cristiano_ronaldo.jpg",
        funFact: "He has more Instagram followers than any other human on Earth!",
        hints: [
            "This person's <em>abs</em> have their own fan following. They probably do crunches in their sleep. 💪",
            "Their celebration pose is so famous, even your <em>grandma</em> has tried doing it. SIUUUUUU! 🗣️",
            "They moved to Saudi Arabia for a salary that has more zeros than a <em>computer science assignment</em>. 💰",
            "They have more Instagram followers than most <em>countries</em> have people. Like, literally more than Canada. 📱",
            "The eternal rival of a certain Argentine. They're from <em>Portugal</em>, and they'll never let you forget they scored 900+ goals. ⚽🇵🇹"
        ]
    },
    {
        name: "Taylor Swift",
        title: "Singer/Songwriter — Eras Tour Era",
        initials: "TS",
        color: "#EC4899",
        gradient: "linear-gradient(135deg, #EC4899, #8B5CF6)",
        photo: "images/taylor_swift.jpg",
        funFact: "The Eras Tour became the highest-grossing concert tour in history!",
        hints: [
            "If you break up with this person, they WILL write a <em>Grammy-winning song</em> about it. And the whole office will sing along. 🎤",
            "They went on a tour so big, it literally <em>boosted the GDP</em> of cities they visited. That's not a joke, economists confirmed it. 📈",
            "They have more albums than most people have <em>hobbies</em>. And each one has a color-coded era. Very organized!",
            "They re-recorded their entire music catalog because they were petty about ownership. <em>Corporate-level petty</em>. Respect. 👏",
            "She's America's favorite <em>blonde</em> who made a friendship bracelet a multi-billion dollar aesthetic. 🎶💎"
        ]
    },
    {
        name: "MrBeast",
        title: "Content Creator — YouTube King",
        initials: "MB",
        color: "#10B981",
        gradient: "linear-gradient(135deg, #10B981, #06B6D4)",
        photo: "images/mrbeast.jpg",
        funFact: "He's given away over $100 million in his videos!",
        hints: [
            "This person gives away <em>more money</em> in one video than most of us make in a year. And they film it. For fun. 💸",
            "They once buried themselves alive, stayed in a coffin for a week, and people WATCHED. <em>100 million of them</em>. 📺",
            "They opened a <em>burger chain</em> and a <em>chocolate bar company</em>. Because being the king of YouTube wasn't enough. 🍔🍫",
            "Their videos follow ONE formula: 'I did something <em>absolutely insane</em> and spent a ridiculous amount of money.' And it works EVERY time.",
            "He's the most subscribed individual on YouTube, his first name is <em>Jimmy</em>, and he's barely in his mid-20s. The future is unfair. 🎬"
        ]
    },
    {
        name: "Zendaya",
        title: "Actress — Euphoria, Dune, Spider-Man",
        initials: "Z",
        color: "#8B5CF6",
        gradient: "linear-gradient(135deg, #8B5CF6, #EC4899)",
        photo: "images/zendaya.jpg",
        funFact: "She was the youngest person to win Outstanding Lead Actress in a Drama at the Emmys!",
        hints: [
            "This person went from a <em>Disney Channel kid</em> to an Emmy winner faster than you got your last promotion. 🏆",
            "They can act, sing, dance, AND they're a fashion icon. If they worked in your office, everyone else would just <em>give up trying</em>. 💅",
            "They're dating <em>Spider-Man</em>. Not the fictional one. The actual actor. Yes, life is unfair. 🕷️",
            "They played a character in a show about high school that made every actual high schooler feel <em>boring</em>. It's on HBO.",
            "Her name has only ONE name — like a <em>pop star Beyoncé move</em>. She was in <em>Dune</em> and she absolutely slayed. 🌟"
        ]
    },
    {
        name: "Virat Kohli",
        title: "Cricketer — Indian Cricket Legend",
        initials: "VK",
        color: "#2563EB",
        gradient: "linear-gradient(135deg, #2563EB, #1D4ED8)",
        photo: "images/virat_kohli.jpg",
        funFact: "He's the fastest batsman to reach 8,000 ODI runs!",
        hints: [
            "This person's <em>aggression</em> on the field is so legendary, even the office printer is scared of them. 🏏🔥",
            "They married a <em>Bollywood actress</em> and India basically declared it a national holiday. Wedding goals! 💒",
            "Their diet is so strict, they turned <em>vegan</em> and still hit centuries. Your weekend biryani is crying. 🥦",
            "When they score a century, they do a celebration where they <em>kiss their ring</em>. It's like a Bollywood movie scene every match.",
            "India's most followed cricketer, he wears <em>jersey number 18</em>, and his initials are literally a brand empire. 🇮🇳👑"
        ]
    },
    {
        name: "Pedro Pascal",
        title: "Actor — The Last of Us, Mandalorian",
        initials: "PP",
        color: "#F97316",
        gradient: "linear-gradient(135deg, #F97316, #EF4444)",
        photo: "images/pedro_pascal.jpg",
        funFact: "He spent most of The Mandalorian Season 1 with his face hidden inside a helmet!",
        hints: [
            "This person is everyone's <em>internet daddy</em> and they didn't even have to apply for the position. The internet just decided. 😎",
            "They wore a <em>helmet for an entire season</em> of a TV show and STILL became the most popular person in the cast. That's talent.",
            "They survived a zombie apocalypse on HBO and made everyone <em>ugly cry</em> at a video game adaptation. 🧟",
            "They're from Chile, they speak fluent Spanish, and every interview they do goes <em>viral</em> because they're just that charming. 🌶️",
            "He is the <em>Mandalorian</em> AND Joel from The Last of Us. This is the way. 🪖"
        ]
    },
    {
        name: "Billie Eilish",
        title: "Musician — Multiple Grammy Winner",
        initials: "BE",
        color: "#22C55E",
        gradient: "linear-gradient(135deg, #22C55E, #15803D)",
        photo: "images/billie_eilish.jpg",
        funFact: "She recorded her debut album entirely in her brother's tiny bedroom!",
        hints: [
            "This person whispers into a microphone and somehow makes <em>billions of streams</em>. ASMR meets Grammy Awards. 🎧",
            "They wore <em>oversized clothes</em> for years and it became a whole fashion movement. Your baggy Friday outfit is INSPIRED by them.",
            "They won FIVE Grammys at age <em>18</em>. At 18, most of us were still figuring out how to do laundry. 🏆",
            "They made a song that literally goes '<em>duh</em>' and it became the biggest hit of the year. Bad guy energy.",
            "She's known for her <em>green hair phase</em> (now changed), her last name rhymes with 'eye-lish,' and her brother produces all her music. 🎵💚"
        ]
    },
    {
        name: "Narendra Modi",
        title: "Prime Minister of India",
        initials: "NM",
        color: "#F59E0B",
        gradient: "linear-gradient(135deg, #F59E0B, #D97706)",
        photo: "images/narendra_modi.jpg",
        funFact: "He's one of the most followed world leaders on social media!",
        hints: [
            "This person has a <em>beard</em> so well-maintained that it probably has its own grooming team and a LinkedIn profile. 🧔",
            "They give speeches so long and energetic that people wonder if they run on <em>solar panels</em>. Renewable energy vibes! ☀️",
            "Their <em>wardrobe game</em> is so strong, fashion magazines have actually done features on their outfits. World leader drip! 👔",
            "They started a <em>yoga movement</em> so big that the entire United Nations declared an International Day for it. Namaste! 🧘",
            "He's the PM of the world's <em>largest democracy</em>, has his own app, and hugs every world leader like they're a long-lost cousin. 🇮🇳🤗"
        ]
    },
    {
        name: "Kim Kardashian",
        title: "Media Personality / Businesswoman",
        initials: "KK",
        color: "#EC4899",
        gradient: "linear-gradient(135deg, #EC4899, #F43F5E)",
        photo: "images/kim_kardashian.jpg",
        funFact: "She's studying to become a lawyer and has helped free wrongly convicted prisoners!",
        hints: [
            "This person turned being <em>famous for being famous</em> into a multi-billion dollar business. HR's nightmare, CEO's dream. 💰",
            "Their family has a reality show that's been running longer than some people's <em>careers</em>. 'Keeping Up' is an understatement.",
            "They launched a shapewear brand worth <em>$4 billion</em>. Yes, BILLION. With a B. Your startup idea just fainted. 👗",
            "They're studying to become a <em>LAWYER</em>. Plot twist nobody expected, but honestly, they'd probably win every case with that media training.",
            "Her last name starts with K, her whole family's names start with K, and she <em>broke the internet</em> with a magazine cover. 📸💅"
        ]
    },
    {
        name: "Robert Downey Jr.",
        title: "Actor — Iron Man / Marvel Legend",
        initials: "RDJ",
        color: "#DC2626",
        gradient: "linear-gradient(135deg, #DC2626, #F59E0B)",
        photo: "images/robert_downey_jr.jpg",
        funFact: "He ad-libbed the iconic 'I am Iron Man' line — it wasn't in the original script!",
        hints: [
            "This person played a billionaire genius in a <em>metal suit</em> and honestly… the role wasn't a stretch. They basically played themselves. 🤖",
            "They had one of the greatest <em>comeback stories</em> in Hollywood. Like, their life is basically a movie about making movies.",
            "They snapped their fingers and <em>saved the entire universe</em>. Your biggest accomplishment today was finding parking. 💥",
            "During filming, they hid <em>snacks all over the set</em> and the directors couldn't find them. Method acting or just hungry? 🍕",
            "He said '<em>I am Iron Man</em>' and ended a 22-movie saga. His initials are RDJ and he recently won an Oscar for Oppenheimer. 🏆🦸"
        ]
    },
    {
        name: "Ariana Grande",
        title: "Musician — Pop Powerhouse",
        initials: "AG",
        color: "#A855F7",
        gradient: "linear-gradient(135deg, #A855F7, #EC4899)",
        photo: "images/ariana_grande.jpg",
        funFact: "She can sing in a whistle register that most humans physically cannot reach!",
        hints: [
            "This person's <em>ponytail</em> is so iconic, it deserves its own Instagram account. It's basically a separate celebrity. 💇‍♀️",
            "They can hit notes so high that only <em>dogs and dolphins</em> can fully appreciate their music. 🐬🎵",
            "They said 'thank u, next' to their ex and it became a <em>worldwide anthem</em> for moving on. HR should play it at exit interviews.",
            "They went from a <em>Nickelodeon</em> show to being one of the biggest pop stars on the planet. That's a glow-up.",
            "She's tiny, has a massive vocal range, loves <em>oversized sweaters</em>, and she just starring in 'Wicked' as Glinda! 🌸✨"
        ]
    },
    {
        name: "Donald Trump",
        title: "Politician — 45th & 47th US President",
        initials: "DT",
        color: "#EF4444",
        gradient: "linear-gradient(135deg, #EF4444, #1E40AF)",
        photo: "images/donald_trump.jpg",
        funFact: "He has a star on the Hollywood Walk of Fame!",
        hints: [
            "This person's <em>hair</em> has been a topic of global debate for decades. Scientists are still studying it. 💇",
            "They use social media like a <em>weapon of mass communication</em>. Every post is basically breaking news. 📱💥",
            "They went from reality TV star to the <em>most powerful office</em> on Earth. That's one heck of a career pivot.",
            "Their catchphrase is '<em>You're fired!</em>' — imagine having that guy as YOUR boss. Monday meetings would be terrifying. 😰",
            "He's an American <em>billionaire</em> who became President, lost, and then won AGAIN. Loves gold, towers, and making headlines. 🇺🇸🏢"
        ]
    },
    {
        name: "Beyoncé",
        title: "Musician — Queen Bey",
        initials: "B",
        color: "#F59E0B",
        gradient: "linear-gradient(135deg, #F59E0B, #EF4444)",
        photo: "images/beyonce.jpg",
        funFact: "She has won more Grammys than any other artist in history — 32!",
        hints: [
            "This person doesn't release albums, they drop <em>cultural events</em>. The internet shuts down every time. 🌐💥",
            "They have a fanbase called the <em>Beyhive</em> that is more organized than most corporations. Do NOT mess with them. 🐝",
            "They performed at the <em>Super Bowl</em> and people forgot there was a football game happening. Priorities! 🏈🎤",
            "They told everyone to get in <em>formation</em> and the entire planet obeyed. That's leadership. 💃",
            "She's married to a rapper named <em>Jay-Z</em>, has won 32 Grammys, and her first name is all you need. She IS music royalty. 👑🎶"
        ]
    },
    {
        name: "Neeraj Chopra",
        title: "Athlete — Olympic Gold Medalist",
        initials: "NC",
        color: "#3B82F6",
        gradient: "linear-gradient(135deg, #3B82F6, #F59E0B)",
        photo: "images/neeraj_chopra.jpg",
        funFact: "He won India's first Olympic gold in athletics in over 100 years!",
        hints: [
            "This person <em>throws things</em> for a living and gets <em>gold medals</em> for it. If you did that in the office, you'd get fired. 🎯",
            "They made an entire country of <em>1.4 billion people</em> scream at their TV at 2 AM. Cricket? No. Athletics! 📺🇮🇳",
            "They throw a <em>javelin</em> further than most people can see. Like, you'd need binoculars to watch it land.",
            "After winning, they got more <em>marriage proposals</em> than job applications at a startup. India's most eligible bachelor! 💍",
            "He's from <em>Haryana, India</em>, won gold at <em>Tokyo 2020 Olympics</em>, and he made javelin the coolest sport in the country. 🥇"
        ]
    },
    {
        name: "Allu Arjun",
        title: "Actor — Pushpa Raj",
        initials: "AA",
        color: "#DC2626",
        gradient: "linear-gradient(135deg, #DC2626, #7C3AED)",
        photo: "images/allu_arjun.jpg",
        funFact: "Pushpa: The Rise became a pan-India blockbuster and its dialogue went globally viral!",
        hints: [
            "This person said '<em>Jhukega nahi</em>' and it became the motto of every stubborn person in every Indian office. 🙅‍♂️",
            "Their <em>walk</em> is so stylish that people have been imitating it in wedding receptions. The 'Pushpa walk' is a thing! 🚶‍♂️💨",
            "They proved that you don't need to be from <em>Bollywood</em> to rule all of India. South cinema represent! 🎬",
            "Their character name is associated with <em>red sandalwood smuggling</em>. The most glamorous criminal in Telugu cinema. 🌲",
            "He's the 'Stylish Star' of <em>Tollywood</em>, his biggest movie character says 'flower nahi, <em>fire</em> hai.' 🔥🌸"
        ]
    },
    {
        name: "Drake",
        title: "Musician — Certified Lover Boy",
        initials: "D",
        color: "#7C3AED",
        gradient: "linear-gradient(135deg, #7C3AED, #2563EB)",
        photo: "images/drake.jpg",
        funFact: "He started his career as an actor on the Canadian TV show Degrassi!",
        hints: [
            "This person makes music about their <em>feelings</em> and somehow it slaps harder than your gym playlist. Emotional gains! 🏋️‍♂️💔",
            "They started as an <em>actor on a teenage drama show</em> and pivoted to becoming one of the biggest rappers alive. Career change goals!",
            "Their <em>memes</em> are as famous as their music. The 'hotline bling' dance? That's basically a universal emoji now. 📞💃",
            "They're from <em>Canada</em>, which means they're probably the nicest tough guy in hip-hop. Sorry, not sorry! 🇨🇦",
            "He's a rapper, singer, and former <em>Degrassi</em> actor. 'Started from the bottom, now we're here!' 🎤🦉"
        ]
    },
    {
        name: "Lady Gaga",
        title: "Musician / Actress — Born This Way",
        initials: "LG",
        color: "#EC4899",
        gradient: "linear-gradient(135deg, #EC4899, #7C3AED)",
        photo: "images/lady_gaga.jpg",
        funFact: "She wore a dress made entirely of raw meat to the MTV VMAs!",
        hints: [
            "This person wore a <em>meat dress</em> to an awards show. Yes, actual MEAT. Imagine that at your annual office party. 🥩👗",
            "They can sing, act, AND play piano like a <em>classical prodigy</em> — but chose to wear telephone hats instead. Fashion choices. 📞🎩",
            "They played a role in a <em>movie about being a star</em> and made everyone cry. Bradley Cooper was there too, but she stole the show.",
            "Their fan army is called <em>'Little Monsters'</em>. Try using that as a team name in your next office meeting. 👹",
            "She said she was '<em>Born This Way</em>', wore a dress made of meat, and her real name is Stefani. The most extra icon ever! 🎭👠"
        ]
    },
    {
        name: "Michael Jackson",
        title: "Musician — The King of Pop",
        initials: "MJ",
        color: "#1E293B",
        gradient: "linear-gradient(135deg, #1E293B, #F59E0B)",
        photo: "images/michael_jackson.jpg",
        funFact: "Thriller is the best-selling album of all time with 70 million copies sold!",
        hints: [
            "This person invented a <em>dance move</em> that literally defies gravity. Engineers have studied it. The Smooth Criminal lean is PHYSICS. 🕺",
            "They grabbed their <em>crotch on stage</em> and it became an iconic signature move. Imagine doing that during your office presentation. 😂",
            "Their album is the <em>best-selling album OF ALL TIME</em>. Not of the year. Not of the decade. ALL. TIME. 📀👑",
            "They could <em>moonwalk</em> smoother than you walk to the coffee machine on a Monday morning. ☕🌙",
            "He's the <em>King of Pop</em>, wore one glove, said 'HEE-HEE!', and his Thriller zombie video is the greatest music video ever. 🧟‍♂️👑"
        ]
    },
    {
        name: "Amitabh Bachchan",
        title: "Indian Actor — The Big B",
        initials: "AB",
        color: "#1E3A5F",
        gradient: "linear-gradient(135deg, #1E3A5F, #6D28D9)",
        photo: "images/amitabh_bachchan.jpg",
        funFact: "He's been hosting Kaun Banega Crorepati (India's Who Wants to Be a Millionaire) for over 20 years!",
        hints: [
            "This person's <em>voice</em> is so deep and dramatic that it could narrate your grocery list and make it sound like an epic saga. 🎙️",
            "They've been acting since your <em>parents were kids</em>. Actually, probably since your GRANDPARENTS were kids. Legend status. 👴🎬",
            "They host a quiz show where they give away <em>crores of rupees</em>. Your office quiz night with ₹500 gift cards feels inadequate now.",
            "They're so tall and imposing that in <em>Bollywood</em>, they're literally known by a single letter of the alphabet. The BIG one. 🅱️",
            "He's India's most iconic actor, his surname starts with B, and he asks '<em>Lock kiya jaaye?</em>' on national television every week. 🇮🇳🎭"
        ]
    },
    {
        name: "Tom Cruise",
        title: "Actor — Mission: Impossible Legend",
        initials: "TC",
        color: "#0EA5E9",
        gradient: "linear-gradient(135deg, #0EA5E9, #3B82F6)",
        photo: "images/tom_cruise.jpg",
        funFact: "He does almost ALL of his own stunts, including hanging off real airplanes!",
        hints: [
            "This person does their own <em>stunts</em> because apparently, life insurance companies need a challenge. 🏍️💥",
            "They've been saving the world in <em>impossible missions</em> for like 7 movies and they STILL look like they haven't aged. Vampire? 🧛",
            "They once hung off the side of a <em>real flying airplane</em>. Most of us get scared on a ladder. This person chose an airplane. ✈️",
            "Their <em>running form</em> is so iconic that there are entire YouTube compilations dedicated to it. Arms pumping, full sprint. Always.",
            "He's been a <em>Top Gun</em> pilot, a spy, and an action hero for 40 years. Short king energy with maximum adrenaline. 🛩️😎"
        ]
    },
    {
        name: "Shah Rukh Khan",
        title: "Indian Actor — King of Bollywood",
        initials: "SRK",
        color: "#D97706",
        gradient: "linear-gradient(135deg, #D97706, #DC2626)",
        photo: "images/shah_rukh_khan.jpg",
        funFact: "He's one of the richest actors in the world and his mansion Mannat is a Mumbai landmark!",
        hints: [
            "This person does the <em>signature arms-spread pose</em> so often, they should probably trademark it. Copyright infringement is real! 🤗",
            "They are the <em>'King'</em> and they didn't need a crown, a throne, or an election. Bollywood just decided unanimously.",
            "Their house in Mumbai is a <em>tourist attraction</em>. People literally stand outside just to LOOK at it. 'Mannat' = wish. Goals! 🏠✨",
            "They have <em>dimples</em> so lethal that scientists should classify them as a public hazard. Every smile = 1000 fans gained. 😊",
            "He's the '<em>Baadshah</em>' of Bollywood, his initials are SRK, and he made a comeback with '<em>Pathaan</em>' that broke every record. 🇮🇳👑"
        ]
    }
];

// ===== STATE =====
let currentSlide = 0;
let totalSlides = 0;
let allSlides = [];
let players = [];
let scoreboardOpen = false;

// ===== INITIALIZE =====
document.addEventListener("DOMContentLoaded", () => {
    generateRoundSlides();
    generateFinalSlide();
    allSlides = document.querySelectorAll(".slide");
    totalSlides = allSlides.length;
    updateCounter();

    // Keyboard navigation
    document.addEventListener("keydown", (e) => {
        if (e.key === "ArrowRight" || e.key === " " || e.key === "Enter") {
            e.preventDefault();
            nextSlide();
        }
        if (e.key === "ArrowLeft" || e.key === "Backspace") {
            e.preventDefault();
            prevSlide();
        }
        // 'c' for countdown
        if (e.key === "c" || e.key === "C") {
            playCountdown();
        }
        // 's' for scoreboard
        if (e.key === "s" || e.key === "S") {
            toggleScoreboard();
        }
    });
});

// ===== GENERATE ROUND SLIDES =====
function generateRoundSlides() {
    const wrapper = document.getElementById("slidesWrapper");
    let slideIndex = 5; // After intro slides (0-4)

    famousPersons.forEach((person, pIdx) => {
        const roundNum = pIdx + 1;

        // Round Intro Slide
        const introSlide = createSlide("slide-round-intro", slideIndex++, `
            <div class="slide-content">
                <div class="round-label">Round</div>
                <div class="round-number-big">${roundNum}</div>
                <div class="round-get-ready">Get Ready... 🎬</div>
            </div>
        `);
        wrapper.appendChild(introSlide);

        // Photo Slide (for audience)
        const photoHTML = person.photo
            ? `<img src="${person.photo}" alt="${person.name}">`
            : `<div class="photo-placeholder" style="background:${person.gradient}">
                 <span class="initials">${person.initials}</span>
                 <span class="photo-name">${person.name}</span>
               </div>`;

        const photoSlide = createSlide("slide-photo", slideIndex++, `
            <div class="slide-content">
                <div class="photo-layout">
                    <div class="photo-audience-badge">👁️ AUDIENCE ONLY — Don't let the participant see!</div>
                    <div class="photo-frame">${photoHTML}</div>
                    <p class="participant-warning">🙈 Make sure the participant is blindfolded!</p>
                </div>
            </div>
        `);
        wrapper.appendChild(photoSlide);

        // 5 Hint Slides
        for (let h = 0; h < 5; h++) {
            const dots = Array.from({ length: 5 }, (_, i) => {
                if (i < h) return `<div class="hint-dot past"></div>`;
                if (i === h) return `<div class="hint-dot active"></div>`;
                return `<div class="hint-dot"></div>`;
            }).join("");

            const pointsText = h < 2 ? "🥇 20 pts if guessed now!" : (h < 4 ? "🥈 10 pts if guessed now!" : "🥉 5 pts — last chance!");

            const hintSlide = createSlide("slide-hint", slideIndex++, `
                <div class="slide-content hint-layout">
                    <div class="hint-top-bar">
                        <span class="hint-round-info">Round ${roundNum}</span>
                        <span class="hint-counter-badge">💡 Hint ${h + 1} of 5</span>
                    </div>
                    <div class="hint-card">
                        <div class="hint-number">${h + 1}</div>
                        <div class="hint-text">${person.hints[h]}</div>
                    </div>
                    <div class="hint-dots">${dots}</div>
                    <p class="hint-attempts">${pointsText}</p>
                </div>
            `);
            wrapper.appendChild(hintSlide);
        }

        // Reveal Slide
        const revealPhotoHTML = person.photo
            ? `<img src="${person.photo}" alt="${person.name}">`
            : `<div class="photo-placeholder" style="background:${person.gradient}; border-radius:50%;">
                 <span class="initials">${person.initials}</span>
               </div>`;

        const revealSlide = createSlide("slide-reveal", slideIndex++, `
            <div class="slide-content">
                <div class="reveal-layout">
                    <div class="reveal-label">The Answer Is...</div>
                    <div class="reveal-photo">${revealPhotoHTML}</div>
                    <div class="reveal-name">${person.name}</div>
                    <div class="reveal-title">${person.title}</div>
                    <div class="reveal-fun-fact">💡 Fun Fact: ${person.funFact}</div>
                </div>
            </div>
        `);
        wrapper.appendChild(revealSlide);
    });
}

// ===== GENERATE FINAL SLIDE =====
function generateFinalSlide() {
    const wrapper = document.getElementById("slidesWrapper");
    const idx = document.querySelectorAll(".slide").length;
    const finalSlide = createSlide("slide-final", idx, `
        <div class="slide-content">
            <div class="final-emoji">🎉🏆🎊</div>
            <h2 class="final-title">That's a Wrap!</h2>
            <p class="final-sub">Great game everyone!<br>Time to announce the winner! 🥇</p>
            <div class="title-divider" style="margin-top:32px"></div>
            <p class="footer-info" style="margin-top:16px">12th March '26 &nbsp;|&nbsp; Tousif Raza &nbsp;|&nbsp; Head of Technical Operations</p>
        </div>
    `);
    wrapper.appendChild(finalSlide);
}

// ===== HELPER: Create Slide Element =====
function createSlide(className, index, innerHTML) {
    const section = document.createElement("section");
    section.className = `slide ${className}`;
    section.setAttribute("data-slide", index);
    section.innerHTML = innerHTML;
    return section;
}

// ===== NAVIGATION =====
function nextSlide() {
    if (currentSlide < totalSlides - 1) {
        goToSlide(currentSlide + 1);
    }
}

function prevSlide() {
    if (currentSlide > 0) {
        goToSlide(currentSlide - 1);
    }
}

function goToSlide(index) {
    allSlides[currentSlide].classList.remove("active");
    currentSlide = index;
    allSlides[currentSlide].classList.add("active");
    updateCounter();

    // Trigger confetti on reveal slides
    if (allSlides[currentSlide].classList.contains("slide-reveal")) {
        fireConfetti();
    }
    // Trigger confetti on final slide
    if (allSlides[currentSlide].classList.contains("slide-final")) {
        fireConfetti();
    }
}

function updateCounter() {
    document.getElementById("slideCounter").textContent = `${currentSlide + 1} / ${totalSlides}`;
}

// ===== COUNTDOWN =====
function playCountdown() {
    const overlay = document.getElementById("countdownOverlay");
    const numEl = document.getElementById("countdownNumber");
    overlay.classList.add("active");

    let count = 3;
    numEl.textContent = count;
    numEl.style.animation = "none";
    void numEl.offsetWidth;
    numEl.style.animation = "countPop 1s ease";

    const interval = setInterval(() => {
        count--;
        if (count > 0) {
            numEl.textContent = count;
            numEl.style.animation = "none";
            void numEl.offsetWidth;
            numEl.style.animation = "countPop 1s ease";
        } else if (count === 0) {
            numEl.textContent = "GO!";
            numEl.style.animation = "none";
            void numEl.offsetWidth;
            numEl.style.animation = "countPop 1s ease";
        } else {
            clearInterval(interval);
            overlay.classList.remove("active");
        }
    }, 1000);
}

// ===== CONFETTI =====
function fireConfetti() {
    const canvas = document.getElementById("confetti-canvas");
    const ctx = canvas.getContext("2d");
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;

    const pieces = [];
    const colors = ["#3B82F6", "#8B5CF6", "#EC4899", "#F59E0B", "#10B981", "#EF4444", "#06B6D4", "#F97316"];

    for (let i = 0; i < 150; i++) {
        pieces.push({
            x: Math.random() * canvas.width,
            y: Math.random() * canvas.height - canvas.height,
            w: Math.random() * 10 + 5,
            h: Math.random() * 6 + 3,
            color: colors[Math.floor(Math.random() * colors.length)],
            vx: (Math.random() - 0.5) * 4,
            vy: Math.random() * 4 + 2,
            rotation: Math.random() * 360,
            rotationSpeed: (Math.random() - 0.5) * 10,
            opacity: 1
        });
    }

    let frame = 0;
    const maxFrames = 180;

    function animate() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        frame++;

        pieces.forEach(p => {
            p.x += p.vx;
            p.y += p.vy;
            p.vy += 0.05; // gravity
            p.rotation += p.rotationSpeed;
            if (frame > maxFrames - 60) {
                p.opacity = Math.max(0, p.opacity - 0.02);
            }

            ctx.save();
            ctx.translate(p.x, p.y);
            ctx.rotate((p.rotation * Math.PI) / 180);
            ctx.globalAlpha = p.opacity;
            ctx.fillStyle = p.color;
            ctx.fillRect(-p.w / 2, -p.h / 2, p.w, p.h);
            ctx.restore();
        });

        if (frame < maxFrames) {
            requestAnimationFrame(animate);
        } else {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
        }
    }

    animate();
}

// ===== SCOREBOARD =====
function toggleScoreboard() {
    scoreboardOpen = !scoreboardOpen;
    const panel = document.getElementById("scoreboardPanel");
    panel.classList.toggle("open", scoreboardOpen);
}

function addPlayer() {
    const name = prompt("Enter player name:");
    if (name && name.trim()) {
        players.push({ name: name.trim(), score: 0 });
        renderScoreboard();
    }
}

function resetScores() {
    if (confirm("Reset all scores?")) {
        players.forEach(p => p.score = 0);
        renderScoreboard();
    }
}

function changeScore(index, delta) {
    players[index].score += delta;
    renderScoreboard();
}

function renderScoreboard() {
    const container = document.getElementById("scoreboardContent");
    if (players.length === 0) {
        container.innerHTML = '<p class="scoreboard-empty">No scores yet! Start playing.</p>';
        return;
    }

    // Sort by score descending
    const sorted = [...players].map((p, i) => ({ ...p, origIndex: i })).sort((a, b) => b.score - a.score);

    container.innerHTML = sorted.map((p) => `
        <div class="scoreboard-player">
            <span class="scoreboard-player-name">${p.name}</span>
            <div style="display:flex;align-items:center;gap:4px">
                <button class="score-btn" onclick="changeScore(${p.origIndex}, -5)">−</button>
                <span class="scoreboard-player-score">${p.score}</span>
                <button class="score-btn" onclick="changeScore(${p.origIndex}, 5)">+5</button>
                <button class="score-btn" onclick="changeScore(${p.origIndex}, 10)">+10</button>
                <button class="score-btn" onclick="changeScore(${p.origIndex}, 20)">+20</button>
            </div>
        </div>
    `).join("");
}

// ===== WINDOW RESIZE for confetti =====
window.addEventListener("resize", () => {
    const canvas = document.getElementById("confetti-canvas");
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
});
