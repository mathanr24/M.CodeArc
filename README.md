 Here is a README.md tailored to the exact structure, routes, and features in mathanr24/M.CodeArc
  https://github.com/mathanr24/M.CodeArc:

    # M.CodeArc

    A personal developer portfolio and interactive **Anime Character Showcase** web application built with
    **Python**, **Flask**, **HTML/CSS**, and **JavaScript**.

    ---

    ## ✨ Features

    - **Developer Portfolio Pages**
      - **Home (`/`)**: Hero introduction and a preview grid of the Anime Character Showcase.
      - **About (`/about`)**: Personal background, focus areas (Web Development, Python/Flask, AI & ML), and current
      goals.
      - **Projects (`/projects`)**: Showcases built applications, including *SmartDoc – Intelligent Document
      Understanding Platform* and *Anime Character Showcase*.
      - **Skills (`/skills`)**: Categorized technical and soft skills (Programming Languages, Web Development, Tools
      & Technologies, Core Concepts, AI & Machine Learning, Soft Skills).
      - **Contact (`/contact`)**: Direct links for Email, LinkedIn, and GitHub.
    - **Dynamic Anime Character Showcase (`/anime/<character>`)**
      - Dedicated character pages for **8 anime characters**:
        - Monkey D. Luffy (*One Piece*)
        - Ichigo Kurosaki (*Bleach: Thousand-Year Blood War*)
        - Eren Yeager (*Attack on Titan*)
        - Satoru Gojo (*Jujutsu Kaisen*)
        - Son Goku (*Dragon Ball Super*)
        - Naruto Uzumaki (*Naruto Shippuden*)
        - Thorfinn Karlsefni (*Vinland Saga*)
        - Subaru Natsuki (*Re:Zero − Starting Life in Another World*)
      - Embedded local MP4 highlight video player with character poster thumbnails.
      - Circular **Previous / Next** character navigation and `404` handling for invalid character routes.
    - **Interactive UI**
      - Responsive mobile navigation toggle (`#navToggle`).
      - Interactive 3D perspective tilt effect on character profile images.
      - Smooth page exit transitions between internal routes.

    ---

    ## 🛠️ Tech Stack

    - **Backend**: Python, Flask, Gunicorn
    - **Templating**: Jinja2
    - **Frontend**: HTML5, CSS3, Vanilla JavaScript
    - **Typography**: Google Fonts (`Outfit`, `Plus Jakarta Sans`)
    - **Deployment**: Vercel (`@vercel/python`)

    ---

    ## 📁 Project Structure

    ```text
    M.CodeArc/
    ├── app.py                  # Flask application, portfolio routes, and ANIME_DATA
    ├── requirements.txt        # Python dependencies (Flask, gunicorn)
    ├── vercel.json             # Vercel serverless Python deployment config
    ├── .gitignore
    ├── static/
    │   ├── style.css           # Application styling and animations
    │   ├── script.js           # Mobile nav toggle, 3D card tilt, page transitions
    │   ├── images/             # Character thumbnails/posters (.jpg)
    │   └── videos/             # Character highlight clips (.mp4)
    └── templates/
        ├── base.html           # Shared layout, navbar, and footer
        ├── index.html          # Home page & anime showcase grid
        ├── about.html          # About page
        ├── projects.html       # Projects page
        ├── skills.html         # Skills page
        ├── contact.html        # Contact page
        ├── 404.html            # Custom 404 template
        └── anime/              # Individual character templates
            ├── eren.html
            ├── gojo.html
            ├── goku.html
            ├── ichigo.html
            ├── luffy.html
            ├── naruto.html
            ├── subaru.html
            └── thorfinn.html
  ──────
  🚀 Getting Started

  Prerequisites

  • Python 3.x
  • pip

  Local Setup

  1. Clone the repository
    git clone https://github.com/mathanr24/M.CodeArc.git
    cd M.CodeArc

  2. Create and activate a virtual environment
    python -m venv .venv
    # Windows
    .venv\Scripts\activate
    # macOS / Linux
    source .venv/bin/activate

  3. Install dependencies
    pip install -r requirements.txt

  4. Run the development server
    python app.py
  Open http://127.0.0.1:5000 in your browser.
  ──────
  ☁️ Deployment

  This repository includes a vercel.json configuration using @vercel/python that routes all requests (/(.*)) to
  app.py, and lists gunicorn in requirements.txt for WSGI hosting platforms.
