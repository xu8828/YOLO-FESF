from ultralytics import YOLO

if __name__ == '__main__':
    # choose your yaml file
    model = YOLO('/home/xie/xcl/paper/code/yolov8/ultralytics/ultralytics/cfg/models/v8/yolov5-repghost.yaml')
    model.info(detailed=True)
    model.profile(imgsz=[640, 640])
    model.fuse()