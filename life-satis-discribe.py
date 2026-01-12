import matplotlib
matplotlib.use('TkAgg')
import os
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud


def read_excel_word_freq(excel_path):
    # 检查 Excel 文件是否存在
    if not os.path.exists(excel_path):
        print(f"错误：Excel 文件 {excel_path} 不存在。")
        return {}
    try:
        df = pd.read_excel(excel_path)
        # 检查 Excel 文件中是否存在 'words' 列
        if 'words' not in df.columns:
            print(f"错误：Excel 文件 {excel_path} 中不存在 'words' 列。")
            return {}
        # 统计 words 列中每个词的出现频率
        word_freq = df['words'].value_counts().to_dict()
        return word_freq
    except Exception as e:
        print(f"读取 Excel 文件 {excel_path} 时出错：{e}")
        return {}


def generate_wordcloud(word_freq, title, output_folder, is_total=False):
    # 检查字体文件是否存在
    # 等线字体文件名为 simhei.ttf
    font_path = r'C:\Windows\Fonts\dengl.ttf'
    if not os.path.exists(font_path):
        print(f"错误：字体文件 {font_path} 不存在。")
        return
    # 进一步增大分辨率以生成更高清的词云图
    wordcloud = WordCloud(width=4000, height=3000, background_color='white', font_path=font_path)
    if not word_freq:
        print(f"错误：没有有效的词频数据用于生成 {title} 词云图。")
        return
    wordcloud.generate_from_frequencies(word_freq)
    plt.figure(figsize=(10, 5), dpi=500)
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis("off")

    # 根据是否为总文件夹设置不同的标题
    if is_total:
        plt.title("生活满意度")
    else:
        plt.title(title)

    # 确保输出文件夹存在
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    # 保存词云图到指定文件夹，文件名仍使用原来传入的 title
    output_path = os.path.join(output_folder, f'{title}.png')
    try:
        plt.savefig(output_path)
        print(f"成功保存 {title} 词云图到 {output_path}")
    except Exception as e:
        print(f"保存 {title} 词云图时出错：{e}")
    plt.close()


if __name__ == "__main__":
    excel_file_path = '情感词典.xlsx'
    main_folder_path = '分组完成最终版'
    # 创建用于保存词云图的新文件夹
    output_folder = 'wordcloud_output'

    word_freq = read_excel_word_freq(excel_file_path)
    if not word_freq:
        print("由于词频数据获取失败，程序终止。")
    else:
        # 生成总文件夹的词云图，命名为个人主义
        generate_wordcloud(word_freq, "生活满意度", output_folder, is_total=True)

        # 遍历主文件夹下的所有子文件夹（由于仅依据 Excel 数据，此处可省略文本读取逻辑，但保留生成子文件夹词云图逻辑）
        for sub_folder_name in os.listdir(main_folder_path):
            sub_folder_path = os.path.join(main_folder_path, sub_folder_name)
            if os.path.isdir(sub_folder_path):
                # 为每个子文件夹生成词云图，并以子文件夹名作为标题保存
                generate_wordcloud(word_freq, sub_folder_name, output_folder)