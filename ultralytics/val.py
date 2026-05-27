import warnings
warnings.filterwarnings('ignore')
from ultralytics import YOLO

if __name__ == '__main__':
    model = YOLO('/home/xie/xcl/paper/code/yolov8/ultralytics/runs/detect/train9(n+nrpc)/weights/best.pt.pt')
    # model.val(data='/home/xie/wns/paper/code/ultralytics-yolo11-20241112/ultralytics-yolo11-main/ultralytics/cfg/datasets/URPC.yaml',
    model.val(data='/home/xie/xcl/paper/code/yolov8/ultralytics/ultralytics/cfg/datasets/urpc.yaml',
                save_json=True, # if you need to cal coco metrice
                project='runs/val/',
                name='exp',
                batch=1,
                device='0',
                )