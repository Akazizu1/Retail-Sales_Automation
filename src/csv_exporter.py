from pathlib import Path


class CSVExporter:

    def __init__(self, output_folder):
        self.output_folder = Path(output_folder)

        self.output_folder.mkdir(
            parents=True,
            exist_ok=True
        )

    def export_data(self, df):

        output_file = (
            self.output_folder / "superstore_cleaned.csv"
        )

        df.to_csv(
            output_file,
            index=False,
            encoding="utf-8-sig"
        )

        print(
            f"\nCleaned dataset exported successfully:"
            f"\n{output_file}"
        )

        return output_file
