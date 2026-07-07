import csv
import os
import yaml
import argparse

def read_csv(file_path):
    with open(file_path, mode='r', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        return [row for row in reader]

def write_yaml(data, output_path):
    with open(output_path, mode='w', encoding='utf-8') as yamlfile:
        yaml.dump(data, yamlfile, default_flow_style=False, allow_unicode=True)

def convert_csv_to_ansible(csv_file, output_dir, is_host_vars=True):
    data = read_csv(csv_file)
    
    if is_host_vars:
        for row in data:
            host_name = row.pop('host')
            output_path = os.path.join(output_dir, f"{host_name}.yml")
            write_yaml(row, output_path)
    else:
        inventory = {row['host']: row for row in data}
        output_path = os.path.join(output_dir, 'inventory.yml')
        write_yaml(inventory, output_path)

def main():
    parser = argparse.ArgumentParser(description='Convert CSV to Ansible host_vars or inventory format.')
    parser.add_argument('csv_file', help='Path to the input CSV file')
    parser.add_argument('output_dir', help='Directory to save the output YAML files')
    parser.add_argument('--inventory', action='store_true', help='Generate inventory format instead of host_vars')
    
    args = parser.parse_args()
    
    convert_csv_to_ansible(args.csv_file, args.output_dir, not args.inventory)

if __name__ == '__main__':
    main()