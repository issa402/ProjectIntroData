"""
CS 439 Data Science Project - Dataset Download Script
This script downloads the two required datasets from Kaggle using kagglehub
"""

import kagglehub
import os

print("=" * 60)
print("DOWNLOADING DATASETS FOR SOCCER PROJECT")
print("=" * 60)

# ============================================================================
# DATASET 1: Football Players Stats (2024-2025)
# ============================================================================
print("\n[1/2] Downloading Dataset 1: Football Players Stats (2024-2025)")
print("      Source: mexwell/football-players-stats-2024-2025")
print("      Content: 2,854 players, 165+ columns")
print("-" * 60)

try:
    path1 = kagglehub.dataset_download("")
    for file in os.listdir(path1):
        

try:
    path1 = kagglehub.dataset_download("mexwell/football-players-stats-2024-2025")
    print(f"✅ SUCCESS! Dataset 1 downloaded to: {path1}")
    print("\n📁 Files in Dataset 1:")
    for file in os.listdir(path1):
        file_path = os.path.join(path1, file)
        file_size = os.path.getsize(file_path) / (1024 * 1024)
        print(f"   - {file} ({file_size:.2f} MB)")
except Exception as e:
    print(f"❌ ERROR downloading Dataset 1: {e}")
    path1 = None

# ============================================================================
# DATASET 2: Football Data from Transfermarkt (Market Values)
# ============================================================================
print("\n[2/2] Downloading Dataset 2: Transfermarkt Market Values")
print("      Source: davidcariboo/player-scores")
print("      Content: 496,600 historical market valuations")
print("-" * 60)

try:
    path2 = kagglehub.dataset_download("davidcariboo/player-scores")
    print(f"✅ SUCCESS! Dataset 2 downloaded to: {path2}")
    print("\n📁 Files in Dataset 2:")
    for file in os.listdir(path2):
        file_path = os.path.join(path2, file)
        file_size = os.path.getsize(file_path) / (1024 * 1024)
        print(f"   - {file} ({file_size:.2f} MB)")
except Exception as e:
    print(f"❌ ERROR downloading Dataset 2: {e}")
    path2 = None

# ============================================================================
# SAVE PATHS
# ============================================================================
print("\n" + "=" * 60)
print("DOWNLOAD SUMMARY")
print("=" * 60)

if path1 and path2:
    print("✅ Both datasets downloaded successfully!")
    print(f"\n📂 Dataset 1 Location: {path1}")
    print(f"📂 Dataset 2 Location: {path2}")

    with open("dataset_paths.txt", "w") as f:
        f.write(f"DATASET1_PATH={path1}\n")
        f.write(f"DATASET2_PATH={path2}\n")
    print("📝 Paths saved to 'dataset_paths.txt'")
    print("\n🎯 Next Step: Run 'python RUN_ALL.py'")
else:
    print("❌ Download failed")
    if not path1:
        print("   - Dataset 1 failed")
    if not path2:
        print("   - Dataset 2 failed")

print("=" * 60)

