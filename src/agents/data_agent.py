from src.tools.data_loader import dataset_info, preview_dataset


def run_data_understanding():
    """
    Agent responsible for understanding the dataset
    """

    print("\n--- DATA UNDERSTANDING AGENT ---\n")

    info = dataset_info()
    preview = preview_dataset()

    print("Dataset Summary:")
    print(info)

    print("\nDataset Preview:")
    print(preview)

    print("\nKey Observations:")

    print("- Dataset contains", info["rows"], "rows")
    print("- Dataset contains", info["columns"], "columns")
    print("- Important columns may include Sales, Profit, Discount, Quantity")