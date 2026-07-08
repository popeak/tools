import csv
import os
import yaml
import argparse
from openpyxl import load_workbook

def read_csv(file_path):
    # 中文 CSV 常由 Excel/Windows 导出为 GBK，先试 utf-8，失败回退 gbk
    for enc in ('utf-8', 'gbk'):
        try:
            with open(file_path, mode='r', encoding=enc, newline='') as csvfile:
                return [row for row in csv.DictReader(csvfile)]
        except UnicodeDecodeError:
            continue
    # 两种编码都失败，以 utf-8 再抛一次，给出明确错误信息
    with open(file_path, mode='r', encoding='utf-8', newline='') as csvfile:
        return [row for row in csv.DictReader(csvfile)]

def read_excel(file_path):
    # 读首个工作表，首行作表头；read_only+data_only 省内存且保留单元格计算值
    wb = load_workbook(file_path, read_only=True, data_only=True)
    ws = wb.active
    if ws is None:
        wb.close()
        return []
    rows = list(ws.iter_rows(values_only=True))
    wb.close()
    if not rows:
        return []
    header = [str(h).strip() if h is not None else '' for h in rows[0]]
    return [dict(zip(header, r)) for r in rows[1:] if any(v is not None for v in r)]

def read_source(file_path):
    # 按扩展名派发：.xlsx/.xlsm 走 Excel，其余按 CSV 处理
    ext = os.path.splitext(file_path)[1].lower()
    if ext in ('.xlsx', '.xlsm'):
        return read_excel(file_path)
    return read_csv(file_path)

def write_yaml(data, output_path):
    with open(output_path, mode='w', encoding='utf-8') as yamlfile:
        yaml.dump(data, yamlfile, default_flow_style=False, allow_unicode=True)

def convert_csv_to_ansible(csv_file, output_dir, is_host_vars=True):
    data = read_source(csv_file)
    os.makedirs(output_dir, exist_ok=True)

    if not data:
        print('警告：源文件没有任何数据行，未生成任何文件。')
        return

    # 自动识别主机标识列：优先 host，其次 hostname/name，再退化为首列
    host_key = None
    for key in data[0]:
        if key and key.lower() in ('host', 'hostname', 'name'):
            host_key = key
            break
    if host_key is None:
        host_key = next(iter(data[0]))
        print(f"警告：未找到 host/hostname 列，改用首列 '{host_key}' 作为主机标识。")

    if is_host_vars:
        for row in data:
            host_name = row.pop(host_key)
            output_path = os.path.join(output_dir, f"{host_name}.yml")
            write_yaml(row, output_path)
    else:
        inventory = {row[host_key]: row for row in data}
        output_path = os.path.join(output_dir, 'inventory.yml')
        write_yaml(inventory, output_path)

def main():
    parser = argparse.ArgumentParser(description='Convert CSV/Excel to Ansible host_vars or inventory format.')
    parser.add_argument('csv_file', help='Path to the input CSV or Excel (.xlsx) file')
    parser.add_argument('output_dir', help='Directory to save the output YAML files')
    parser.add_argument('--inventory', action='store_true', help='Generate inventory format instead of host_vars')
    
    args = parser.parse_args()
    
    convert_csv_to_ansible(args.csv_file, args.output_dir, not args.inventory)

if __name__ == '__main__':
    main()