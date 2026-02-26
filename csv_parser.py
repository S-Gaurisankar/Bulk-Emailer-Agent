import csv
import sys
import os
import json


def parse_csv_to_json(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"CSV file not found: {file_path}")
    
    json_data = []
    
    try:
        with open(file_path, 'r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            
            for row in reader:
                json_data.append(row)
                
    except Exception as e:
        raise Exception(f"Error reading CSV file: {str(e)}")
    
    return json_data


def print_json_data(file_path):

    try:
        json_data = parse_csv_to_json(file_path)
        
        print(f"CSV File: {file_path}")
        print(f"Total records: {len(json_data)}")
        
        if json_data:
            print(f"Columns: {list(json_data[0].keys())}")
        
        print("\n" + "="*50)
        print("JSON DATA:")
        print("="*50)
        
        # Print each row as JSON
        for i, row in enumerate(json_data, 1):
            print(f"\nRecord {i}:")
            print(json.dumps(row, indent=2))
            
            # Limit output for large files
            if i >= 5:
                remaining = len(json_data) - i
                if remaining > 0:
                    print(f"\n... and {remaining} more records")
                break
            
    except Exception as e:
        print(f"Error: {str(e)}")


def save_as_json(csv_file_path, output_file_path=None):

    try:
        json_data = parse_csv_to_json(csv_file_path)
        
        if output_file_path is None:
            output_file_path = csv_file_path.replace('.csv', '.json')
        
        with open(output_file_path, 'w', encoding='utf-8') as jsonfile:
            json.dump(json_data, jsonfile, indent=2)
        
        print(f"JSON file saved: {output_file_path}")
        
    except Exception as e:
        print(f"Error saving JSON: {str(e)}")


def main():
    if len(sys.argv) > 1:
        csv_file_path = sys.argv[1]
    else:
        # Prompt user for CSV file instead of defaulting
        csv_file_path = input("Enter CSV file path: ").strip()
        if not csv_file_path:
            print("Error: CSV file path is required!")
            return
    
    if not os.path.exists(csv_file_path):
        print(f"Error: CSV file not found: {csv_file_path}")
        return
    
    print_json_data(csv_file_path)
    
    save_choice = input("\nSave as JSON file? (y/n): ").lower().strip()
    if save_choice == 'y':
        output_file = input("Enter output file name (or press Enter for auto-name): ").strip()
        if output_file:
            save_as_json(csv_file_path, output_file)
        else:
            save_as_json(csv_file_path)


if __name__ == "__main__":
    main() 