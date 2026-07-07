def read_csv(file_path):
    import csv
    data = []
    with open(file_path, mode='r', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            data.append(row)
    return data

def write_yaml(data, output_path):
    import yaml
    with open(output_path, 'w', encoding='utf-8') as yamlfile:
        yaml.dump(data, yamlfile, default_flow_style=False, allow_unicode=True)