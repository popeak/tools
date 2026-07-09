# csv-to-ansible

该项目是一个用于将 CSV 文件转换为 Ansible 的 `host_vars/*.yml` 或带变量的 inventory 格式的工具。通过这个工具，用户可以轻松地将 CSV 数据导入到 Ansible 的配置管理中。

## 文件结构

- `src/csv_to_ansible.py`: 主逻辑文件，负责读取 CSV 文件并进行转换。
- `src/cli.py`: 命令行接口，允许用户通过命令行参数指定输入的 CSV 文件和输出的格式。
- `src/utils.py`: 辅助函数，处理 CSV 文件的读取和 YAML 文件的写入。
- `examples/inventory/host_vars`: 存放示例生成的 host_vars 文件，展示如何组织和使用生成的 YAML 文件。
- `tests/test_csv_to_ansible.py`: 单元测试文件，确保转换逻辑的正确性。
- `requirements.txt`: 列出项目所需的 Python 包依赖。
- `pyproject.toml`: 项目的配置文件，包含项目的元数据和构建系统的配置。

##### 使用方法

1. 确保已安装项目依赖：
   ```
   pip install -r requirements.txt
   ```

2. 使用命令行接口运行转换：
   ```
   python src/cli.py --input <input_csv_file> --output <output_format>
   ```

   其中 `<input_csv_file>` 是要转换的 CSV 文件路径，`<output_format>` 可以是 `host_vars` 或 `inventory`。

## 示例

在 `examples/inventory/host_vars` 目录中，可以找到示例生成的 YAML 文件，展示了如何使用生成的文件进行 Ansible 配置。

## 贡献

欢迎任何形式的贡献！请提交问题或拉取请求以帮助改进该项目。