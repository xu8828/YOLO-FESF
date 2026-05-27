import xml.dom.minidom as xmldom
import json
import os


def get_label_fromxml(annotation_path):
    # voc数据集获取所有标签的所有类别数"
    # annotation_path="datasets/ruod/Annotations/"

    annotation_names = [os.path.join(annotation_path, i) for i in os.listdir(annotation_path)]

    labels = list()
    for names in annotation_names:
        xmlfilepath = names
        domobj = xmldom.parse(xmlfilepath)
        # 得到元素对象
        elementobj = domobj.documentElement
        # 获得子标签
        subElementObj = elementobj.getElementsByTagName("object")
        for s in subElementObj:
            label = s.getElementsByTagName("name")[0].firstChild.data
            # print(label)
            if label not in labels:
                labels.append(label)
    print(labels)


def get_labels_fromjson(json_path):
    with open(json_path, 'r') as f:
        dict = json.load(f)

    labels_value = dict.get("categories")

    list_label = []
    for i in labels_value:
        # open(txt_path + str(i.get("file_name")[:-4]) + '.txt', 'w')
        list_label.append(i.get("name"))
    print(list_label)
    # return list_label


get_labels_fromjson('urpc/Annotations_json/instances_train.json')
# get_label_fromxml(address)