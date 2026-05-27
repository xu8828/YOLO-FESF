import os
os.environ["CUDA_VISIBLE_DEVICES"] = '0'
import warnings
warnings.filterwarnings('ignore')
from ultralytics import YOLO

# BILIBILI UP 魔傀面具
# 训练参数官方详解链接：https://docs.ultralytics.com/modes/train/#resuming-interrupted-trainings:~:text=a%20training%20run.-,Train%20Settings,-The%20training%20settings

# 指定显卡和多卡训练问题 统一都在<YOLOV11配置文件.md>下方常见错误和解决方案。
# 训练过程中loss出现nan，可以尝试关闭AMP，就是把下方amp=False的注释去掉。
# 训练时候输出的AMP Check使用的YOLO11n的权重不是代表载入了预训练权重的意思，只是用于测试AMP，正常的不需要理会。

if __name__ == '__main__':
    model = YOLO('/home/xie/xcl/paper/code/yolov8/ultralytics/ultralytics/cfg/models/v8/yolov8.yaml')

    # model.load('yolo11n.pt') # loading pretrain weights
    model.train(data='/home/xie/xxs/yolo11（小目标）/ultralytics/cfg/datasets/RUOD-blur.yaml',
                cache=False,
                imgsz=640,
                epochs=300,
                batch=32,


                close_mosaic=0, # 最后多少个epoch关闭mosaic数据增强，设置0代表全程开启mosaic训练
                workers=4, # Windows下出现莫名其妙卡主的情况可以尝试把workers设置为0
                device='1', # 指定显卡和多卡训练参考<YOLOV11配置文件.md>下方常见错误和解决方案
                optimizer='SGD', # using SGD
                # patience=0, # set 0 to close earlystop.
                # resume=True, # 断点续训,YOLO初始化时选择last.pt
                #amp=False, # close amp | loss出现nan可以关闭amp
                # fraction=0.2,
                project='runs/DU0',
                name='v8-ruod',
                )