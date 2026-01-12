import pandas as pd
import numpy as np


def log_transform_excel(file_path, output_path):
    # 读取 Excel 文件
    df = pd.read_excel(file_path)

    # 遍历每一列
    for column in df.columns:
        # 检查列的数据类型是否为数值类型
        if pd.api.types.is_numeric_dtype(df[column]):
            # 对数值列进行对数转换，使用 np.log1p 避免出现负数问题
            df[column] = np.log1p(df[column])

    # 将转换后的数据保存到新的 Excel 文件
    df.to_excel(output_path, index=False)
    print(f"转换后的数据已保存到 {output_path}")


# 请替换为你的 Excel 文件路径
input_file = '集体最终数据.xlsx'
# 请替换为你想要保存的输出文件路径
output_file = 'transformed_excel_file.xlsx'

# 调用函数进行转换
log_transform_excel(input_file, output_file)