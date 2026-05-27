import pandas as pd
import matplotlib.pyplot as plt

# 读取CSV文件，不仅仅包括'epoch'和'metrics/recall(B)'列
data1 = pd.read_csv('runs/detect/v8s/results.csv')

# 去除列名前后的空格，并提取'epoch'和'metrics/recall(B)'列的数据
data1.columns = data1.columns.str.strip()
epoch1 = data1['epoch']
recall1 = data1['metrics/mAP50(B)']

plt.plot(epoch1, recall1, lw=1.5, label='YOLOv8s', color='blue')


# # 类似地处理第二个数据集
data5 = pd.read_csv('runs/detect/ALL/results.csv')
data5.columns = data5.columns.str.strip()
epoch5 = data5['epoch']
recall5 = data5['metrics/mAP50(B)']

plt.plot(epoch5, recall5, lw=1.5, label='EDFF-YOLO', color='red')  # 使用曲线插值


# # # 类似地处理第二个数据集
# data2 = pd.read_csv('runs/detect/V8S+contextFPN+C2Feiem/results.csv')
# data2.columns = data2.columns.str.strip()
# epoch2 = data2['epoch']
# recall2 = data2['metrics/mAP50(B)']
#
# plt.plot(epoch2, recall2, lw=1, label='context+c2f', color='red')  # 使用曲线插值
#
# # # 类似地处理第二个数据集
# data3 = pd.read_csv('runs/detect/v8s+context/results.csv')
# data3.columns = data3.columns.str.strip()
# epoch3 = data3['epoch']
# recall3 = data3['metrics/mAP50(B)']
#
# plt.plot(epoch3, recall3, lw=1, label='context', color='black')  # 使用曲线插值
#
# # # 类似地处理第二个数据集
# data4 = pd.read_csv('runs/detect/v8s+context+c2f+detect/results.csv')
# data4.columns = data4.columns.str.strip()
# epoch4 = data4['epoch']
# recall4 = data4['metrics/mAP50(B)']
#
# plt.plot(epoch3, recall3, lw=1, label='context+c2f+detect', color='yellow')  # 使用曲线插值

plt.xlabel('Epoch')
plt.ylabel('metrics/mAP50(B)')

plt.legend(loc=0)
plt.show()
