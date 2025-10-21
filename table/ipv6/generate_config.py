import pandas as pd
from jinja2 import Environment, FileSystemLoader
base_path = "/Users/wangkun/Desktop/work/tools/table/"
df = pd.read_excel('ipv6/interfaces.xlsx')
env = Environment(loader=FileSystemLoader(base_path))
template = env.get_template('ipv6/net_template.j2')
for _, row in df.iterrows():
    config = template.render(
        iface=row['iface'],
        ip=row['ip'],
        netmask=row['netmask'],
        gateway=row['gateway'],
        table=row['table']
    )
    print(f"{config}\n")