from flask import Flask, render_template

app = Flask(__name__)

# ---------- Portfolio routes ----------

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/projects')
def projects():
    return render_template('projects.html')


@app.route('/skills')
def skills():
    return render_template('skills.html')


@app.route('/contact')
def contact():
    return render_template('contact.html')


# ---------- Anime Showcase Data & Route ----------

ANIME_DATA = {
    'luffy': {
        'id': 'luffy',
        'name': 'Monkey D. Luffy',
        'anime': 'One Piece',
        'image': 'images/luffy.jpg',
        'video_file': 'videos/luffy.mp4',
        'video_title': 'Luffy Awaken Gear 5 — Joy Boy Return',
        'video_desc': 'Witness the legendary transformation of Monkey D. Luffy awakening the Drums of Liberation and unlocking Gear 5.',
        'desc': 'The captain of the Straw Hat Pirates, Luffy dreams of becoming the Pirate King. With his Gum-Gum powers and unshakable optimism, he inspires everyone around him to chase their own dreams too.',
        'tags': ['Captain', 'Devil Fruit User', 'Protagonist', 'Emperor of the Sea']
    },
    'ichigo': {
        'id': 'ichigo',
        'name': 'Ichigo Kurosaki',
        'anime': 'Bleach: Thousand-Year Blood War',
        'image': 'images/ichigo.jpg',
        'video_file': 'videos/ichigo.mp4',
        'video_title': 'Ichigo Kurosaki — Thousand-Year Blood War',
        'video_desc': 'The return of the Soul Reaper. Ichigo wields his True Zangetsu to protect the Soul Society and the living world.',
        'desc': 'A substitute Soul Reaper who gained his powers to protect his family and friends. Ichigo balances the weight of multiple inherited powers while fighting to defend both the human and spirit worlds.',
        'tags': ['Soul Reaper', 'Protagonist', 'Swordsman', 'Hollow & Quincy']
    },
    'eren': {
        'id': 'eren',
        'name': 'Eren Yeager',
        'anime': 'Attack on Titan',
        'image': 'images/eren.jpg',
        'video_file': 'videos/eren.mp4',
        'video_title': 'Eren Yeager — The Rumbling Begins',
        'video_desc': 'From a vengeance-driven scout to the harbinger of the end of the world, witness Eren Yeager\'s final stand for freedom.',
        'desc': 'Eren\'s journey from a boy who swore to destroy all Titans to one of the most complex protagonists in anime history is one of the medium\'s most talked-about character arcs.',
        'tags': ['Titan Shifter', 'Protagonist', 'Anti-Hero', 'Founding Titan']
    },
    'gojo': {
        'id': 'gojo',
        'name': 'Satoru Gojo',
        'anime': 'Jujutsu Kaisen',
        'image': 'images/gojo.jpg',
        'video_file': 'videos/gojo.mp4',
        'video_title': 'Satoru Gojo — Domain Expansion: Infinite Void',
        'video_desc': 'The strongest modern jujutsu sorcerer demonstrates his boundless Cursed Energy, Six Eyes, and the Limitless technique.',
        'desc': 'Widely regarded as the strongest Jujutsu Sorcerer alive, Gojo combines overwhelming power with a laid-back, confident personality — making him one of the most iconic characters in modern anime.',
        'tags': ['Special Grade Sorcerer', 'Teacher', 'Strongest', 'Six Eyes']
    },
    'goku': {
        'id': 'goku',
        'name': 'Son Goku',
        'anime': 'Dragon Ball Super',
        'image': 'images/goku.jpg',
        'video_file': 'videos/goku.mp4',
        'video_title': 'Son Goku — Mastered Ultra Instinct Awakening',
        'video_desc': 'Breaking all mortal and divine limits, Goku ascends beyond Super Saiyan God to Mastered Ultra Instinct in high-octane battle.',
        'desc': 'A Saiyan raised on Earth, Goku\'s relentless pursuit of becoming stronger — not for power\'s sake, but for the thrill of the fight — has made him one of the most influential characters in anime history.',
        'tags': ['Saiyan Warrior', 'Protagonist', 'Martial Artist', 'Ultra Instinct']
    },
    'naruto': {
        'id': 'naruto',
        'name': 'Naruto Uzumaki',
        'anime': 'Naruto Shippuden',
        'image': 'images/naruto.jpg',
        'video_file': 'videos/naruto.mp4',
        'video_title': 'Naruto Uzumaki — Road of Naruto & Will of Fire',
        'video_desc': 'From lonely academy student to the 7th Hokage of the Hidden Leaf Village, the iconic journey of Naruto Uzumaki.',
        'desc': 'Once an outcast shunned by his village, Naruto\'s determination and "never give up" spirit eventually earn him the respect of everyone around him — and the title of Hokage.',
        'tags': ['Shinobi', 'Protagonist', '7th Hokage', 'Nine-Tails Jinchuriki']
    },
    'thorfinn': {
        'id': 'thorfinn',
        'name': 'Thorfinn Karlsefni',
        'anime': 'Vinland Saga',
        'image': 'images/thorfinn.jpg',
        'video_file': 'videos/thorfinn.mp4',
        'video_title': 'Thorfinn — "I Have No Enemies" (Vinland Saga S2)',
        'video_desc': 'Thorfinn transforms from a bloodthirsty warrior of revenge into a man committed to true peace without violence.',
        'desc': 'Thorfinn is the main protagonist of Vinland Saga. Once driven by revenge, he gradually transforms into a compassionate warrior who seeks peace instead of violence. His journey of growth, redemption, and self-discovery makes him one of the most inspiring characters in anime.',
        'tags': ['Warrior', 'Swordsman', 'Redemption', 'True Warrior']
    },
    'subaru': {
        'id': 'subaru',
        'name': 'Subaru Natsuki',
        'anime': 'Re:Zero − Starting Life in Another World',
        'image': 'images/subaru.jpg',
        'video_file': 'videos/subaru.mp4',
        'video_title': 'Subaru Natsuki — Return by Death & Unyielding Hope',
        'video_desc': 'Armed only with the ability to rewind time upon death, Subaru endures unimaginable trauma to protect the people he loves.',
        'desc': 'An ordinary young man pulled into a fantasy world, Subaru\'s power to "Return by Death" forces him to relive the same suffering again and again. His story is one of the most emotionally intense journeys in isekai anime, built on persistence and growth through pain.',
        'tags': ['Isekai Protagonist', 'Return by Death', 'Emilia Camp', 'Unyielding Will']
    }
}

ANIME_KEYS = list(ANIME_DATA.keys())

@app.route('/anime/<character>')
def anime_character(character):
    if character not in ANIME_DATA:
        return render_template('404.html'), 404
    
    char_data = ANIME_DATA[character]
    idx = ANIME_KEYS.index(character)
    prev_key = ANIME_KEYS[(idx - 1) % len(ANIME_KEYS)]
    next_key = ANIME_KEYS[(idx + 1) % len(ANIME_KEYS)]
    
    prev_char = ANIME_DATA[prev_key]
    next_char = ANIME_DATA[next_key]

    return render_template(
        f'anime/{character}.html',
        char=char_data,
        prev_char=prev_char,
        next_char=next_char
    )


if __name__ == "__main__":
    app.run()