import pandas as pd
from statsmodels.tsa.stattools import adfuller
import numpy as np

# 读取 Excel 文件
file_path = '集体最终数据.xlsx'  # 请将此替换为你的 Excel 文件路径
df = pd.read_excel(file_path)

# 遍历每一列，对数值列进行 ADF 检验，输出各阶结果
for column in df.columns:
    if pd.api.types.is_numeric_dtype(df[column]):
        series = df[column].dropna()  # 去除缺失值
        diff_count = 0
        while True:
            # 进行 ADF 检验
            result = adfuller(series)

            # 提取所需信息
            adf_statistic = result[0]  # t 值
            p_value = result[1]  # p 值
            critical_values = result[4]  # 临界值

            # 手动计算 AIC（由于 adfuller 函数未直接返回 AIC，这里简单示例一种计算方式）
            n = len(series)
            residuals = series - np.mean(series)
            ssr = np.sum(residuals ** 2)
            k = 1  # 假设模型中只有一个参数（这里简单假设）
            aic = n * np.log(ssr / n) + 2 * k

            # 输出结果
            print(f'列名: {column}')
            print(f'差分阶数: {diff_count}')
            print(f'ADF 检验统计量 (t 值): {adf_statistic}')
            print(f'p 值: {p_value}')
            print(f'AIC 值: {aic}')
            print('临界值:')
            for key, value in critical_values.items():
                print(f'  {key}: {value}')
            print('-' * 50)

            if p_value < 0.05:
                break
            else:
                series = series.diff().dropna()
                diff_count += 1