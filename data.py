def to_youtube_playlist_embed(url: str) -> str:
    """Converts a YouTube playlist URL into an embeddable player URL."""
    if "list=" in url:
        list_id = url.split("list=", 1)[1].split("&", 1)[0]
        return f"https://www.youtube.com/embed/videoseries?list={list_id}"
    return url


RAW_SOCIAL_PLAYLISTS = [
    ("Campaign Set 01", "https://youtube.com/playlist?list=PLRY2VPq2syCI&si=4uhK4u5IpqzS13TC"),
    ("Campaign Set 02", "https://youtube.com/playlist?list=PLRtwqCCu3Pms&si=FMUQ7E-syWsVh-w7"),
    ("Campaign Set 03", "https://youtube.com/playlist?list=PLKLNuUeARA-I&si=r75H9MinyfurZHZ2"),
    ("Campaign Set 04", "https://youtube.com/playlist?list=PLeKvSwcwjdn4&si=UVhevot43kt6eURg"),
    ("Campaign Set 05", "https://youtube.com/playlist?list=PLAR5g0Qaw5c0&si=SFu_3Nu8d1knunMS"),
    ("Campaign Set 06", "https://youtube.com/playlist?list=PLRe85UJj5TvI&si=_qNHahROUkqwLPHp"),
    ("Campaign Set 07", "https://youtube.com/playlist?list=PLQwNWukN-iY8&si=m3UCooD1P-BJrPhb"),
    ("Campaign Set 08", "https://youtube.com/playlist?list=PLXomvJZXkK2g&si=sxYuFeXv5n95Xkah"),
    ("Campaign Set 09", "https://youtube.com/playlist?list=PLYuA4DBSt6YQ&si=cNU07GG0Qwu7-ABW"),
    ("Campaign Set 10", "https://youtube.com/playlist?list=PLEfIrZvU2OMg&si=2qYoI6F9V-1sZewK"),
    ("Campaign Set 11", "https://youtube.com/playlist?list=PLKGJSmjfkymY&si=-gAmIlJr3BL812fi"),
    ("Campaign Set 12", "https://youtube.com/playlist?list=PLQtIK5_azw6c&si=LqQj-7th-lc0dVQ-"),
    ("Campaign Set 13", "https://youtube.com/playlist?list=PLWzsd3_H14r8&si=7B4A4sEpfEmJnPaa"),
    ("Campaign Set 14", "https://youtube.com/playlist?list=PLRws_HMxngUA&si=ieU8I86TB0SrClK_"),
    ("Campaign Set 15", "https://youtube.com/playlist?list=PLGc1KNuFK3oE&si=8gfDnIUhFYnRZgm7"),
    ("Campaign Set 16", "https://youtube.com/playlist?list=PLZ6Ke1yiY_-s&si=SJS-i8oaKY0ECuTB"),
    ("Campaign Set 17", "https://youtube.com/playlist?list=PLXEd7S0raOVY&si=d5KsiH2yjkPp_Qif"),
    ("Campaign Set 18", "https://youtube.com/playlist?list=PLCSeqIx8Wgmw&si=mDTXa4wRxoOgpzJ5"),
    ("Campaign Set 19", "https://youtube.com/playlist?list=PLKaZnBsAyiNQ&si=UY4uA4EbvtyTh1Gp"),
]

PROJECTS = [

    {
        "id": "1",
        "title": "Responsive Web Development",
        "category": "web-dev",
        "category_label": "💻 Web Development",
        "media_type": "live_site",
        "thumbnail": "/static/thumbs/Memoirs.jpeg",
        "live_url": "https://memoirs-confession-website.vercel.app/",
        "description": "Modern, responsive web application designed and deployed live with clean UI/UX and cross-device compatibility.",
        "tags": ["Web Design", "React", "Vite", "Tailwind CSS","Framer Motion", "Supabase", "Vercel Live"],
    },

    {
        "id": "2",
        "title": "Cinematic AI Product Reveal",
        "category": "ai-video",
        "category_label": "🤖 AI Video",
        "media_type": "drive_folder",
        "thumbnail": "/static/thumbs/ai_product.jpg",
        "src": "",
        "drive_url":"https://drive.google.com/drive/folders/1ozZjUu_mt4E8AyO4fdcYPeojG_RDM86H?",
        "description": "Created using advanced text-to-video AI models with custom sound design, pacing, and color grading for high-impact social ads.",
        "tags": ["AI Video", "Prompt Engineering", "Color Grading"]
    },
    {
        "id": "3",
        "title": "Social Media & Ad Campaign Edits",
        "category": "social-ads",
        "category_label": "🎬 Commercial & Social Ads",
        "media_type": "playlist_group",
        "playlists": [
            {
                "label": name,
                "embed_url": to_youtube_playlist_embed(url),
                "watch_url": url,
            }
            for name, url in RAW_SOCIAL_PLAYLISTS
        ],
        "description": "A complete collection of high-converting short-form promotional videos, product showcases, and social media reels across multiple campaign playlists.",
        "tags": ["Video Editing", "Reels", "Commercial Ads", "CapCut / Premiere"]
    },
    {
        "id": "4",
        "title": "Brand Identity & Social Posters",
        "category": "graphic-design",
        "category_label": "🎨 Graphic Design",
        "media_type": "drive_folder",
        "thumbnail": "/static/thumbs/graphic_design.png",
        "src": "",
        "drive_url": "https://drive.google.com/drive/folders/1A03T0T9D3U46WDLOahHBvZOLUjNzZFQs?usp=sharing",
        "description": "High-contrast promotional banners and social media graphics designed for maximum visual engagement.",
        "tags": ["Graphic Design", "Typography", "Branding"]
    },
    {
        "id": "5",
        "title": "Personal Creative Visuals",
        "category": "my-content",
        "category_label": "📹 Personal Content",
        "media_type": "drive_folder",
        "thumbnail": "/static/thumbs/personal_content.jpg",
        "src": "",
        "drive_url": "https://drive.google.com/drive/folders/1F6SnrIdyAzpg9gM8YSZgbYuI_JWe37gf?usp=sharing",
        "description": "Original short-form storytelling, creative scripts, and visual edits.",
        "tags": ["Storytelling", "Directing", "Editing"]
    },

    {
        "id": "6",
        "title": "Coffee Campaign Ad Design",
        "category": "coffee-ads",
        "category_label": "☕ Others",
        "media_type": "playlist_group",
        "playlists": [
            {
                "label": "Coffee Ads",
                "embed_url": to_youtube_playlist_embed("https://www.youtube.com/playlist?list=PLE2-qKOREEuE"),
                "watch_url": "https://www.youtube.com/playlist?list=PLE2-qKOREEuE",
            }
        ],
        "description": "Featured promotional visual direction crafted for a coffee brand ad campaign.",
        "tags": ["Coffee Ads", "Ad Creative", "Visual Direction"],
    },
]