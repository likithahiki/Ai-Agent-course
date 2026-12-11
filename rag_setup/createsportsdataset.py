
"""
Script to convert sport.csv to text format for RAG database.
Reads the CSV and creates formatted text documents for each sport.
"""

import pandas as pd
from pathlib import Path


def create_sports_text_database(csv_path: str, output_path: str):
    """
    Convert sports CSV into a text file with formatted documents.
    Each row becomes a formatted text entry.
    """

    # Read the CSV
    df = pd.read_csv(csv_path)

    # Remove extra spaces from column names
    df.columns = df.columns.str.strip()

    documents = []

    # Check whether CSV is empty
    if df.empty:
        print("The sports CSV file is empty.")
        return 0

    # Convert each row into a text document
    for index, row in df.iterrows():

        document_text = f"Sports Information - Record {index + 1}\n"

        for column in df.columns:
            value = row[column]

            # Skip missing values
            if pd.notna(value):
                document_text += f"{column}: {value}\n"

        document_text += (
            "\nThis document contains information about a sports item "
            "from the sports dataset."
        )

        documents.append(document_text)

    # Write documents to output file
    with open(output_path, "w", encoding="utf-8") as f:

        for i, doc in enumerate(documents):
            f.write(doc)

            if i < len(documents) - 1:
                f.write("\n\n---\n\n")

    print(f"Successfully created {output_path}")
    print(f"Converted {len(documents)} sports from {csv_path}")

    return len(documents)


if __name__ == "__main__":

    # Define paths
    script_dir = Path(__file__).parent

    csv_path = script_dir.parent / "data" / "sport.csv"

    output_path = script_dir.parent / "data" / "sports_database.txt"

    # Create the text database
    num_items = create_sports_text_database(
        str(csv_path),
        str(output_path)
    )

    print(f"\nOutput file location: {output_path}")
    print(f"Total sports processed: {num_items}")
