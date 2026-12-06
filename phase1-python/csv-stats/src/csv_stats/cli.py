import argparse

def main():
    parser = argparse.ArgumentParser(description="CSV Stats CLI")
    parser.add_argument("csv_file", help="Path to the CSV file")
    parser.add_argument("--delimiter", default=",", help="Delimiter used in the CSV file (default: ',')")
    parser.add_argument("--stats", nargs="+", choices=["mean", "median", "mode"], help="Statistics to compute (mean, median, mode)")
    
    args = parser.parse_args()
    
    # Here you would add the logic to read the CSV file and compute the requested statistics
    print(f"CSV File: {args.csv_file}")
    print(f"Delimiter: {args.delimiter}")
    print(f"Statistics to compute: {args.stats}")