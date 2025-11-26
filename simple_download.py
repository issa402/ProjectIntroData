import kagglehub

print("Downloading Dataset 1...")
path1 = kagglehub.dataset_download("hubertsidorowicz/football-players-stats-2024-2025")
print(f"Dataset 1 downloaded to: {path1}")

print("\nDownloading Dataset 2...")
path2 = kagglehub.dataset_download("davidcariboo/player-scores")
print(f"Dataset 2 downloaded to: {path2}")

print("\nSaving paths to dataset_paths.txt...")
with open("dataset_paths.txt", "w") as f:
    f.write(f"DATASET1_PATH={path1}\n")
    f.write(f"DATASET2_PATH={path2}\n")

print("Done! Paths saved.")
print(f"\nDataset 1: {path1}")
print(f"Dataset 2: {path2}")

