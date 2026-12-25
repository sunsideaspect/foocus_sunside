"""Single-character mode. The reference lives outside the repository."""
import os
from functools import lru_cache

LOOK = ("solo, one adult woman aged 25, shoulder-length tousled black hair, "
        "grey-green eyes, silver nose hoop, silver hoop earrings, natural skin, "
        "delicate botanical line tattoo on upper arm, crescent necklace")
NEGATIVE = "group, multiple people, duplicate person, twins, collage"


def enabled():
    return os.environ.get("SUNSIDE_LUNA") == "1"


@lru_cache(maxsize=1)
def reference(path):
    import numpy as np
    from PIL import Image, ImageOps
    with Image.open(path) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        if min(im.size) < 224:
            raise ValueError("Luna reference must be at least 224 px per side")
        im.thumbnail((1024, 1024))
        return np.array(im)


def bind_reference(task, face_key):
    path = os.environ["LUNA_REFERENCE"]
    weight = float(os.getenv("LUNA_WEIGHT", "0.85"))
    if not 0.1 <= weight <= 1.5:
        raise ValueError("LUNA_WEIGHT must be 0.1 to 1.5")
    # One reference only. The worker replaces task[0] with its embedding.
    task.cn_tasks = {k: [] for k in task.cn_tasks}
    task.cn_tasks[face_key] = [[reference(path).copy(), 0.90, weight]]
    task.input_image_checkbox = True
    task.current_tab = "ip"
    task.mixing_image_prompt_and_vary_upscale = False
    task.mixing_image_prompt_and_inpaint = False
    task.skipping_cn_preprocessor = False
    task.debugging_cn_preprocessor = False
    task.image_number = 1
    task.generate_image_grid = False
    task.export_prefix = "luna"
    for field, prefix in (("prompt", LOOK), ("negative_prompt", NEGATIVE)):
        text = (getattr(task, field) or "").strip()
        if not text.startswith(prefix):
            setattr(task, field, prefix + (", " + text if text else ""))
    print(f"[LUNA] IP-Adapter Face | weight={weight} | stop=0.90")


def using_cache():
    return enabled() and bool(os.environ.get("LUNA_FACE_CACHE"))


def prepare_and_restart():
    """Encode before SDXL. execv releases the encoder process's CPU and GPU memory."""
    import sys
    import tempfile
    import numpy as np
    from pathlib import Path
    from modules import config
    from modules.patch import patch_all
    patch_all()
    from extras import face_crop, ip_adapter
    from modules.util import HWC3, resize_image

    ref = Path(os.environ["LUNA_REFERENCE"]).resolve()
    print("[LUNA] 1/2 · Preparing reference before SDXL", flush=True)
    image = face_crop.crop_image(HWC3(reference(str(ref)).copy()))
    if not face_crop.faceRestoreHelper.all_landmarks_5:
        raise RuntimeError("[LUNA] No face detected in reference")
    image = resize_image(image, width=224, height=224, resize_mode=0)
    face_crop.faceRestoreHelper = None
    import gc
    gc.collect()
    paths = config.downloading_ip_adapters("face")
    ip_adapter.load_ip_adapter(*paths)
    pairs = ip_adapter.preprocess(image, ip_adapter_path=paths[2])
    parts = {}
    for prefix, values in zip(("c", "u"), pairs):
        if len(values) != len(ip_adapter.SD_XL_CHANNELS):
            raise RuntimeError("[LUNA] Unexpected number of SDXL attention tensors")
        for i, tensor in enumerate(values):
            parts[f"{prefix}{i}"] = tensor.detach().float().cpu().numpy()
    with tempfile.NamedTemporaryFile(dir=ref.parent, prefix=".luna-", suffix=".npz", delete=False) as f:
        np.savez(f, **parts)
        os.environ["LUNA_FACE_CACHE"] = f.name
    print(f"[LUNA] 2/2 · Face cache {os.path.getsize(f.name)//1024} KiB. Restarting for SDXL", flush=True)
    os.execv(sys.executable, [sys.executable, "-u", *sys.argv])


@lru_cache(maxsize=1)
def cached_face():
    import numpy as np
    import torch
    from extras.ip_adapter import SD_XL_CHANNELS
    path = os.environ["LUNA_FACE_CACHE"]
    with np.load(path, allow_pickle=False) as data:
        result = []
        for prefix in ("c", "u"):
            group = []
            for i, width in enumerate(SD_XL_CHANNELS):
                a = data[f"{prefix}{i}"]
                if a.ndim != 3 or a.shape[0] != 1 or a.shape[-1] != width or not np.isfinite(a).all():
                    raise ValueError(f"[LUNA] Bad cached tensor {prefix}{i}")
                group.append(torch.from_numpy(a))
            result.append(group)
    print("[LUNA] Face cache active · SDXL only", flush=True)
    return tuple(result)
