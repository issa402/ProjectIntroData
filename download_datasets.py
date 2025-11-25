"""
CS 439 Data Science Project - Dataset Download Script
This script downloads the two required datasets from Kaggle using kagglehub
"""

# Import required library for downloading Kaggle datasets
import kagglehub
import os

print("=" * 60)
print("DOWNLOADING DATASETS FOR SOCCER PROJECT")
print("=" * 60)

# ============================================================================
# DATASET 1: Football Players Stats (2024-2025)
# ============================================================================
print("\n[1/2] Downloading Dataset 1: Football Players Stats (2024-2025)")
print("      Source: FBref via Kaggle")
print("      Size: ~1.2 MB")
print("      Content: 2,500+ players, 250+ statistical columns")
print("-" * 60)

try:
    # Download the first dataset using kagglehub
    # This will download to a cache directory and return the path
    path1 = kagglehub.dataset_download("hubertsidorowicz/football-players-stats-2024-2025")
    print(f"✅ SUCCESS! Dataset 1 downloaded to: {path1}")
    
    # List all files in the downloaded directory
    print("\n📁 Files in Dataset 1:")
    for file in os.listdir(path1):
        file_path = os.path.join(path1, file)
        file_size = os.path.getsize(file_path) / (1024 * 1024)  # Convert to MB
        print(f"   - {file} ({file_size:.2f} MB)")
    
except Exception as e:
    print(f"❌ ERROR downloading Dataset 1: {e}")
    print("   You may need to authenticate with Kaggle first.")
    print("   Run: kaggle config set -n username -v YOUR_USERNAME")
    path1 = None

# ============================================================================
# DATASET 2: Football Data from Transfermarkt (Market Values)
# ============================================================================
print("\n[2/2] Downloading Dataset 2: Transfermarkt Market Values")
print("      Source: Transfermarkt via Kaggle")
print("      Size: ~172 MB (will filter to ~25 MB later)")
print("      Content: 30,000+ players with market valuations")
print("-" * 60)

try:
    # Download the second dataset using kagglehub
    # This contains player market values and historical data
    path2 = kagglehub.dataset_download("davidcariboo/player-scores")
    print(f"✅ SUCCESS! Dataset 2 downloaded to: {path2}")
    
    # List all files in the downloaded directory
    print("\n📁 Files in Dataset 2:")
    for file in os.listdir(path2):
        file_path = os.path.join(path2, file)
        file_size = os.path.getsize(file_path) / (1024 * 1024)  # Convert to MB
        print(f"   - {file} ({file_size:.2f} MB)")
    
except Exception as e:
    print(f"❌ ERROR downloading Dataset 2: {e}")
    print("   You may need to authenticate with Kaggle first.")
    path2 = None

# ============================================================================
# SUMMARY
# ============================================================================
print("\n" + "=" * 60)
print("DOWNLOAD SUMMARY")
print("=" * 60)

if path1 and path2:
    print("✅ Both datasets downloaded successfully!")
    print(f"\n📂 Dataset 1 Location: {path1}")
    print(f"📂 Dataset 2 Location: {path2}")
    print("\n🎯 Next Step: Run 'data_exploration.py' to explore the data")
    
    # Save paths to a file for easy access in other scripts
    with open("dataset_paths.txt", "w") as f:
        f.write(f"DATASET1_PATH={path1}\n")
        f.write(f"DATASET2_PATH={path2}\n")
    print("📝 Paths saved to 'dataset_paths.txt'")
    
elif path1 and not path2:
    print("⚠️  Dataset 1 downloaded, but Dataset 2 failed")
    print("   We can still proceed with Dataset 1 only (limited analysis)")
    
elif path2 and not path1:
    print("⚠️  Dataset 2 downloaded, but Dataset 1 failed")
    print("   We need Dataset 1 for performance statistics")
    
else:
    print("❌ Both downloads failed")
    print("\n🔧 TROUBLESHOOTING:")
    print("   1. Make sure you have a Kaggle account")
    print("   2. Install kagglehub: pip install kagglehub")
    print("   3. Authenticate: Follow prompts when running this script")
    print("   4. Alternative: Download manually from Kaggle website")

print("=" * 60)

