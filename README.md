# Concise Video Game Data

## Overview
This project analyzes video game titles using Google Gemini API to generate concise metadata including genre, description, and player mode information.

## ⚠️ Important Note
**This request was processed once due to Google Gemini API rate limiting and quota constraints.** Subsequent requests for additional data analysis may require waiting for API quota reset or optimization of API calls.

## Features
- Loads game titles from CSV file
- Uses Google Gemini AI to analyze game metadata
- Generates structured data with:
  - **Genre**: Single-word category classification
  - **Short Description**: Maximum 30-word summary
  - **Player Mode**: Singleplayer, Multiplayer, or Both

## Project Structure
```
.
├── main.py                    # Main script for API calls and data processing
├── enhanced_games.csv         # Output file with enriched game data
├── Game Thumbnail.csv         # Input file with game titles
├── requirements.txt           # Python dependencies
├── .env                       # Environment variables (not included in repo)
└── README.md                  # This file
```

## Requirements
- Python 3.8+
- Google Gemini API key
- Dependencies listed in `requirements.txt`

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd "Concise Video Game Data"
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
   - Create a `.env` file in the project root
   - Add your Google API key:
     ```
     GOOGLE_API_KEY=your_api_key_here
     ```

## Usage

Run the main script:
```bash
python main.py
```

The script will:
1. Load game titles from `Game Thumbnail.csv`
2. Send titles to Google Gemini API for analysis
3. Process and save enriched data to `enhanced_games.csv`

## Dependencies
- **pandas**: Data manipulation and CSV handling
- **google-genai**: Google Gemini API client
- **python-dotenv**: Environment variable management
- **tqdm**: Progress bar display

## API Limitations
- Gemini API has rate limits and quota restrictions
- Batch processing is optimized into a single request to minimize API calls
- Consider API costs and monthly quota when running multiple analyses

## Output Format
The generated `enhanced_games.csv` contains:
- Original game title
- Genre classification
- Concise game description
- Player mode information

## Notes
- Keep your `.env` file secure and never commit it to version control
- The API key should be stored safely in the `.env` file
- Monitor your Gemini API usage and quota limits
