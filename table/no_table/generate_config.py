import pandas as pd
from jinja2 import Environment, FileSystemLoader

base_path = "/Users/wangkun/Desktop/work/tools/table/no_table/"
df = pd.read_excel('interfaces_normal.xlsx')
env = Environment(loader=FileSystemLoader(base_path))
template = env.get_template('net_template_normal.j2')

for _, row in df.iterrows():
    # 根据 excel 列名调整：iface1, iface2, iface3 / ip1, ip2, ip3 / netmask1...
    interfaces = []
    for i in (1, 2, 3):
        name_key = f'iface{i}'
        ip_key = f'ip{i}'
        nm_key = f'netmask{i}'
        gw_key = f'gateway{i}'
        if pd.notna(row.get(name_key)):  # 只有存在且非空才加入
            interfaces.append({
                'name': row.get(name_key),
                'ip': row.get(ip_key),
                'netmask': row.get(nm_key),
                'gateway': row.get(gw_key)
            })

    config = template.render(
    hostname=row['hostname'],
    interfaces=interfaces,
    interfaces_1=row['interface_1'],
    interfaces_2=row['interfaces_2']
)
    print(f"{config}\n")