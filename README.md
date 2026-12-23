
<h1 align="center">🎵 RhythmSense 🎵</h1>

<p align="center">
  A Python-based music recommendation web application that suggests songs based on user preferences, keywords, and energy levels.
</p>

---

## ✨ Features

- Search songs using keywords, artists, genres, or moods.
- Choose your preferred energy level.
- Get up to 4 personalized song recommendations.
- Find similar songs using TF-IDF and Cosine Similarity.
- Simple and user-friendly interface.

---
## 📸 Application Preview

<p align="center">
  <img src="output.png" alt="RhythmSense Output" width="800">
</p>

---

## 🛠️ Technologies Used

- Python
- Flask
- Pandas
- NumPy
- Scikit-learn
- HTML & CSS

---

## ⚙️ Installation & Setup

**1. Clone the repository**

```bash
git clone https://github.com/your-username/RhythmSense.git
cd RhythmSense
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Run the application**

```bash
python app.py
```

**4. Open in browser**

```text
http://127.0.0.1:5000/
```

---

## 📂 Project Structure

```text
RhythmSense/
│
├── app.py
├── requirements.txt
├── songs_metadata.pkl
├── tfidf_model.pkl
├── output.png
├── README.md
│
└── templates/
    ├── index.html
    └── indexprevious.html
```

---

## 🧠 How It Works

1. Users enter song-related keywords.
2. TF-IDF converts the input into numerical features.
3. Cosine Similarity identifies similar songs.
4. Energy preference helps rank the recommendations.
5. The top 4 recommended songs are displayed.

---

<p align="center">
  <i>♫ Your vibe, your playlist, your <b>RhythmSense</b> ♫</i>
</p>
