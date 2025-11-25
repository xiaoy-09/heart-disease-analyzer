import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use('TkAgg')
mpl.rcParams['font.family'] = ['SimHei']
import matplotlib.pyplot as plt
import seaborn as sns
import os

def load_data():
    """加载数据"""
    print("正在加载数据...")
    data = pd.read_csv('../data/heart.csv')
    print(f'数据集形状：{data.shape}')
    print(f'前五行数据：\n{data.head()}')
    return data

def basic_analysis(data):
    """基础数据分析"""
    print(f'良性病例：{(data["target"]==1).sum()}, 恶性病例：{(data["target"]==0).sum()}')

def create_visualizations(data):
    """创建可视化图表"""
    print("正在生成图表...")
    
    plt.figure(figsize=(12, 10))

    # 年龄与心脏病的关系
    plt.subplot(2, 2, 1)
    sns.histplot(data, x='age', hue='target', bins=20)
    plt.title('年龄与心脏病的关系直方图')

    # 心脏病患病分布
    plt.subplot(2, 2, 2)
    data['target'].value_counts().plot.pie(autopct='%1.1f%%', labels=['无心脏病', '有心脏病'])
    plt.title('心脏病患病分布')

    # 胸痛类型与心脏病的关系
    plt.subplot(2, 2, 3)
    sns.barplot(data=data, x='cp', y='target', errorbar=None)
    plt.title('胸痛类型与心脏病的关系')
    plt.xlabel('胸痛类型 (0:典型心绞痛, 1:非典型, 2:非心绞痛, 3:无症状)')

    # 最大心率分析
    plt.subplot(2, 2, 4)
    sns.boxplot(data=data, x='target', y='thalach')
    plt.title('最大心率分析')
    plt.xlabel('0:无病，1：有病')

    plt.tight_layout()
    plt.savefig('../results/heart_analysis_charts.png', dpi=300, bbox_inches='tight')
    plt.show()

def generate_report(data):
    """生成分析报告"""
    print("正在生成分析报告...")
    
    # 计算统计信息
    total_records = data.shape[0]
    total_features = data.shape[1]
    healthy_cases = (data['target']==1).sum()
    disease_cases = (data['target']==0).sum()
    min_age = data['age'].min()
    max_age = data['age'].max()
    
    # 生成报告内容
    report = f"""# 心脏病数据探索分析报告

## 数据集概览
总记录数：{total_records} 条
特征数量：{total_features} 个
良性病例（无心脏病）：{healthy_cases} 例
恶性病例（有心脏病）：{disease_cases} 例
患者年龄范围：{min_age} - {max_age} 岁

## 主要发现

1. 年龄分布
数据集中患者年龄主要集中在50-70岁之间
60岁左右是心脏病高发年龄段

2. 胸痛类型分析
胸痛类型为2（非心绞痛）和3（无症状）的患者风险更高
无症状胸痛患者需要特别关注

3. 生理指标
有心脏病群体的最大心率中位数较低
心率可作为重要筛查指标

建议
1. 加强50岁以上人群的心脏病筛查
2. 关注无症状胸痛患者
3. 将最大心率纳入常规体检

报告生成时间：{pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
    
    print("报告内容生成完成！")
    return report

def save_report(report):
    """保存报告到文件"""
    print("正在保存报告...")
    
    # 确保results文件夹存在
    os.makedirs('../results', exist_ok=True)
    
    # 保存报告
    file_path = '../results/analysis_report.md'
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"报告已保存到：{file_path}")
    
    # 验证保存成功
    if os.path.exists(file_path):
        file_size = os.path.getsize(file_path)
        print(f"保存成功！文件大小：{file_size} 字节")
    else:
        print("保存失败！")

def main():
    """主函数"""
    print("=== 心脏病数据分析器 ===")
    
    try:
        # 1. 加载数据
        data = load_data()
        
        # 2. 基础分析
        basic_analysis(data)
        
        # 3. 生成可视化图表
        create_visualizations(data)
        
        # 4. 生成报告
        report = generate_report(data)
        
        # 5. 保存报告
        save_report(report)
        
        print("\n=== 分析完成！ ===")
        print("请查看 results 文件夹中的：")
        print("- analysis_report.md（分析报告）")
        print("- heart_analysis_charts.png（分析图表）")
        
    except Exception as e:
        print(f"程序出错：{e}")

# 运行程序
if __name__ == "__main__":
    main()