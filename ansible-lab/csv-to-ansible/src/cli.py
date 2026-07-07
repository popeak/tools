import argparse
import os
import csv
import yaml
#check the test!
def convert_csv_to_ansible(csv_file, output_dir, output_format):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    with open(csv_file, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if output_format == 'host_vars':
                host_var_file = os.path.join(output_dir, f"{row['hostname']}.yml")
                with open(host_var_file, 'w') as yml_file:
                    yaml.dump(row, yml_file)
            elif output_format == 'inventory':
                inventory_file = os.path.join(output_dir, 'inventory.yml')
                with open(inventory_file, 'a') as inv_file:
                    inv_file.write(f"{row['hostname']} ansible_host={row['ip_address']}\n")

def main():
    parser = argparse.ArgumentParser(description='Convert CSV to Ansible host_vars or inventory format.')
    parser.add_argument('csv_file', help='Path to the input CSV file')
    parser.add_argument('output_dir', help='Directory to save the output files')
    parser.add_argument('--format', choices=['host_vars', 'inventory'], required=True, help='Output format')

    args = parser.parse_args()
    convert_csv_to_ansible(args.csv_file, args.output_dir, args.format)

if __name__ == '__main__':
    main()