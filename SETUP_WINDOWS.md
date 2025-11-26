# 🔧 SETUP GUIDE FOR WINDOWS (Your Machine)

## ⚠️ IMPORTANT: The repo was cloned from a Linux machine!

The hardcoded paths like `/home/iscjmz/.cache/kagglehub/` **won't work on Windows**. I've fixed the scripts to auto-detect the correct paths.

---

## 🚀 STEP-BY-STEP SETUP

### **Step 1: Install Dependencies**
```bash
pip install pandas numpy matplotlib seaborn scikit-learn scipy kagglehub
```

### **Step 2: Set Up Kaggle Credentials (One-time)**

1. Go to: https://www.kaggle.com/settings/account
2. Click **"Create New API Token"**
3. A file `kaggle.json` will download
4. Move it to: `C:\Users\isjim\.kaggle\kaggle.json`

**On Windows PowerShell:**
```powershell
# Create the .kaggle folder if it doesn't exist
mkdir $env:USERPROFILE\.kaggle -Force

# Move the kaggle.json file there
Move-Item -Path "C:\Users\isjim\Downloads\kaggle.json" -Destination "$env:USERPROFILE\.kaggle\kaggle.json"
```

### **Step 3: Download Datasets (First Time Only)**
```bash
cd ProjectIntroData
python download_datasets.py
```

✅ This will:
- Download both Kaggle datasets (~27.5 MB)
- Save them to Windows cache: `C:\Users\isjim\AppData\Local\kagglehub\`
- Create `dataset_paths.txt` with the correct paths
- Print success message

⏱️ Takes 2-3 minutes

### **Step 4: Run the Project**
```bash
python RUN_ALL.py
```

✅ This will:
- Run all 7 scripts in order
- Create 15 visualizations
- Generate all results
- Takes ~15 minutes

---

## ✅ VERIFICATION

After running, you should have:
```
ProjectIntroData/
├── data/
│   ├── cleaned_data.csv
│   ├── engineered_features.csv
│   ├── pca_features.csv
│   ├── predictions.csv
│   ├── undervalued_players.csv
│   ├── model_comparison.csv
│   └── FINAL_SUMMARY_REPORT.txt
├── visualizations/
│   ├── 01_correlation_heatmap.png
│   ├── 02_age_vs_value.png
│   ├── ... (13 more PNGs)
│   └── 15_undervalued_vs_overvalued.png
└── dataset_paths.txt
```

---

## 🆘 TROUBLESHOOTING

**Problem:** `ModuleNotFoundError: No module named 'kagglehub'`
```bash
pip install kagglehub
```

**Problem:** `FileNotFoundError: dataset_paths.txt not found`
```bash
python download_datasets.py
```

**Problem:** `PermissionError` when creating `.kaggle` folder
- Run PowerShell as Administrator
- Then run the mkdir command again

**Problem:** Kaggle authentication fails
- Check that `kaggle.json` is in `C:\Users\isjim\.kaggle\`
- Make sure it's NOT in `Downloads` folder

---

## 📝 WHAT I FIXED

✅ Changed hardcoded Linux paths to auto-detect Windows paths
✅ Scripts now read from `dataset_paths.txt` (created by `download_datasets.py`)
✅ Works on Windows, Mac, and Linux now!

---

## 🎯 NEXT STEPS

1. Run `python download_datasets.py`
2. Run `python RUN_ALL.py`
3. Review results in `data/FINAL_SUMMARY_REPORT.txt`
4. Look at all 15 visualizations
5. Write your final report!

**You're ready to go!** 🔥

