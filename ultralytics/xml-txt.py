import hashlib
from pathlib import Path
import shutil

def file_hash(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda: f.read(8192), b''):
            h.update(chunk)
    return h.hexdigest()

def main():
    images_blur_dir = Path("/home/xie/wns/paper/data_RUOD/images/light")
    labels_root = Path("/home/xie/wns/paper/data_RUOD/labels")
    dest_blur_dir = labels_root / "light"

    if not images_blur_dir.is_dir():
        print(f"图片目录不存在: {images_blur_dir}")
        return
    if not labels_root.is_dir():
        print(f"标注根目录不存在: {labels_root}")
        return
    dest_blur_dir.mkdir(parents=True, exist_ok=True)

    image_stems = {p.stem for p in images_blur_dir.iterdir() if p.is_file()}

    label_subdirs = [d for d in labels_root.iterdir() if d.is_dir() and d.name != "blur"]
    if not label_subdirs:
        print("未在 labels 下发现子文件夹")
        return

    copied = 0
    skipped_same = 0
    renamed_to_avoid_conflict = 0

    for sub in label_subdirs:
        for src in sub.rglob("*"):
            if not src.is_file():
                continue
            stem = src.stem
            if stem not in image_stems:
                continue
            target = dest_blur_dir / src.name
            if target.exists():
                if file_hash(target) == file_hash(src):
                    skipped_same += 1
                    continue
                alt_name = f"{src.stem}__{sub.name}{src.suffix}"
                alt_target = dest_blur_dir / alt_name
                if alt_target.exists() and file_hash(alt_target) == file_hash(src):
                    skipped_same += 1
                    continue
                shutil.copy2(src, alt_target)
                renamed_to_avoid_conflict += 1
            else:
                shutil.copy2(src, target)
                copied += 1

    print(f"复制完成: 新增 {copied} 个文件, 因内容相同跳过 {skipped_same} 个, 为避免冲突改名复制 {renamed_to_avoid_conflict} 个")
    print(f"输出目录: {dest_blur_dir}")

if __name__ == "__main__":
    main()