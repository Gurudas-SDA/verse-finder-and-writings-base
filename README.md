# Chaitanya Academy Database - Multi-Page App

## Structure

```
/
├── app.py                           # Main page (home)
├── pages/
│   ├── 1_🔍_Verse_Finder.py        # Search by text fragment
│   └── 2_📚_Writings_Database.py   # Browse by source
├── 250928Versebase_app.xlsx        # Database file
└── requirements.txt
```

## Deployment to GitHub/Streamlit

1. Upload ALL files to your GitHub repository:
   - `app.py`
   - `pages/1_🔍_Verse_Finder.py`
   - `pages/2_📚_Writings_Database.py`
   - `250928Versebase_app.xlsx`
   - `requirements.txt`

2. In Streamlit Cloud:
   - Point to your repository
   - Main file path: `app.py`
   - Deploy!

## Local Testing

```bash
streamlit run app.py
```

The sidebar will show navigation to both tools.

## Features

### 🔍 Verse Finder
- Search verses by entering text fragments
- Fuzzy matching to find similar verses
- Highlights matching text
- Shows confidence scores

### 📚 Writings Database
- Browse by source and original reference
- Sequential navigation through texts
- Shows metadata (Type, Description, Essence)
- Adjustable verse count (slider)
