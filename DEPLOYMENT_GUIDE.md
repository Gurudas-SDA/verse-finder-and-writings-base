# 📦 DEPLOYMENT GUIDE

## Failu struktūra GitHub repository:

```
your-repo/
├── app.py                              ← Galvenā lapa
├── pages/
│   ├── 1_🔍_Verse_Finder.py           ← Meklēšanas app
│   └── 2_📚_Writings_Database.py      ← Pārlūkošanas app
├── 250928Versebase_app.xlsx           ← Datubāze (augšupielādē arī!)
└── requirements.txt                    ← Python bibliotēkas
```

## Kā augšupielādēt uz GitHub:

### Variants 1: Caur GitHub web interface
1. Ej uz savu GitHub repository
2. Augšupielādē `app.py` (galvenajā direktorijā)
3. Izveido mapi `pages`
4. Augšupielādē abus failus uz `pages/` mapi:
   - `1_🔍_Verse_Finder.py`
   - `2_📚_Writings_Database.py`
5. Augšupielādē `requirements.txt`
6. Augšupielādē `250928Versebase_app.xlsx`

### Variants 2: Caur Git komandrindu
```bash
git clone https://github.com/tavs-username/tavs-repo.git
cd tavs-repo

# Iekopē visus failus no outputs direktorijas
cp -r /path/to/outputs/* .

git add .
git commit -m "Add multi-page app"
git push
```

## Streamlit Cloud iestatījumi:

1. **Repository**: tavs-username/tavs-repo
2. **Branch**: main (vai master)
3. **Main file path**: `app.py`
4. **Deploy!**

## Kā strādā:

1. Lietotājs atver aplikāciju → redz galveno lapu
2. Kreisajā sānjoslā ir navigācija:
   - 🔍 Verse Finder
   - 📚 Writings Database
3. Lietotājs izvēlas vienu no rīkiem
4. Katrs rīks strādā neatkarīgi

## Problēmu risināšana:

**Ja Streamlit nerāda pages:**
- Pārbaudi, vai `pages/` direktorija ir tieši blakus `app.py`
- Pārbaudi, vai failu nosaukumi sākas ar ciparu un emote: `1_🔍_...`

**Ja Excel fails nav atrasts:**
- Pārbaudi, vai `250928Versebase_app.xlsx` ir galvenajā direktorijā
- Pārbaudi ceļu abos page failos

**Ja cache nepārlādējas:**
- Nospied "🔄 Reload Database" pogu
- Vai restartē aplikāciju no Streamlit Cloud
