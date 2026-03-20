from src.tools.data_loader import load_dataset, dataset_info, preview_dataset

print("Loading dataset...")

df = load_dataset()

print("\nPreview of Dataset:")
print(preview_dataset())

print("\nDataset Info:")
print(dataset_info())