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
