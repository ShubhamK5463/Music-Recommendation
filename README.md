# RhythmSense 🎵

A content-based music recommender built with Flask and scikit-learn. Type a mood, artist or genre, pick an energy level, and get up to 4 song picks.

## How it works

1. Your keywords are lowercased and stripped of digits and punctuation.
2. They are vectorized with a pre-fitted TF-IDF model and compared to every song using cosine similarity.
3. Songs with no keyword match are dropped.
4. The rest are ranked by a weighted score:

```
score = 0.7 × text similarity + 0.3 × energy closeness
energy closeness = 1 − |song energy − your energy|
```

The dataset has about 114,000 tracks across 114 genres.

## Tech stack

Python, Flask, pandas, scikit-learn, HTML/CSS

## Project structure

```
├── app.py                    # Flask app and recommendation logic
├── requirements.txt
├── tfidf_model.pkl           # Fitted TF-IDF vectorizer
├── songs_metadata.pkl        # Song metadata
└── templates/
    ├── index.html            # Current UI
    └── indexprevious.html    # Earlier UI (not used)
```

## Run locally

```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000.

## Usage

| Field | Example |
|---|---|
| Keywords | `acoustic love` |
| Energy (0 = calm, 1 = loud) | `0.4` |

## Notes

- Matching is on exact words, so misspellings return no results.
- The same song can appear in the dataset more than once, so results may repeat.
- `app.py` runs with `debug=True`. Turn it off before deploying publicly.
- Only load `.pkl` files you trust: unpickling can run arbitrary code.
- Card images are stock photos from Unsplash, not album art.
