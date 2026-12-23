from flask import Flask, render_template, request
import pandas as pd
import pickle
import re
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

tfidf = pickle.load(open("tfidf_model.pkl","rb"))
df = pd.read_pickle("songs_metadata.pkl")

tfidf_matrix = tfidf.transform(df['important'])

def clean(text):
  text = text.lower()
  text = re.sub(r'\d+', ' ', text)
  text = re.sub(r'[^a-z\s]', ' ', text)
  text = re.sub(r'[^\w\s]', ' ', text)
  text = re.sub(r'\s+', ' ', text).strip()
  return text

@app.route("/", methods=["GET","POST"])
def index():
  recommendations = []
  if request.method == "POST":
    text = request.form["keywords"]
    energy = float(request.form["energy"])
    senergy = 1 - abs(df['energy'] - energy)

    text = clean(text)
    user_vector = tfidf.transform([text])

    similarity_scores = cosine_similarity(user_vector, tfidf_matrix)[0]
    match = similarity_scores > 0
    final_score = 0.3*senergy + similarity_scores*0.7

    result = df.loc[match, ['track_name', 'artists', 'album_name', 'track_genre']]

    result["scores"] = final_score[match]

    recommendations = result.sort_values(
      by="scores", ascending=False,
    ).head(4).to_dict(orient="records")

  return render_template("index.html", recommendations = recommendations)
  
if __name__ == "__main__":
    app.run(debug=True)
