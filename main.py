import os
import json
import pandas as pd
from dotenv import load_dotenv
from google import genai

# =========================
# LOAD ENV VARIABLES
# =========================
load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in .env file")

# =========================
# INITIALIZE GEMINI CLIENT
# =========================
client = genai.Client(api_key=API_KEY)

# =========================
# LOAD CSV FILE
# =========================
try:
    df = pd.read_csv("Game Thumbnail.csv")
    print("CSV loaded successfully.")

except Exception as e:
    raise Exception(f"Failed to load CSV: {e}")

# =========================
# GET GAME TITLES
# =========================
titles = df["game_title"].astype(str).tolist()

titles_text = "\n".join(
    [f"{i+1}. {title}" for i, title in enumerate(titles)]
)

# =========================
# SINGLE API REQUEST
# =========================
prompt = f"""
Analyze the following video game titles.

For EACH game provide:
- genre (ONE WORD only)
- short_description (maximum 30 words)
- player_mode (ONLY: Singleplayer, Multiplayer, or Both)

Return ONLY valid JSON array.

Example format:

[
  {{
    "game_title": "Minecraft",
    "genre": "Sandbox",
    "short_description": "A sandbox game focused on creativity and survival.",
    "player_mode": "Both"
  }}
]

Game titles:
{titles_text}
"""

try:

    print("Sending single batch request to Gemini API...")

    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=prompt
    )

    text = response.text.strip()

    # Remove markdown wrapper if exists
    text = text.replace("```json", "")
    text = text.replace("```", "")

    # DEBUG (optional)
    # print(text)

    generated_data = json.loads(text)

except Exception as e:

    print(f"API Error: {e}")
    generated_data = []

# =========================
# CREATE GENERATED DATAFRAME
# =========================
generated_df = pd.DataFrame(generated_data)

# =========================
# MERGE WITH ORIGINAL DATA
# =========================
# Keep original columns including image_url
enhanced_df = df.merge(
    generated_df,
    on="game_title",
    how="left"
)

# =========================
# SAVE CSV
# =========================
output_file = "enhanced_games.csv"

try:

    enhanced_df.to_csv(output_file, index=False)

    print(f"\nEnhanced CSV saved successfully as: {output_file}")

except Exception as e:

    print(f"Failed to save CSV: {e}")