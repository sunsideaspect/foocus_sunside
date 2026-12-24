# Sunside Visual Factory

Fork [Fooocus](https://github.com/lllyasviel/Fooocus) with a simplified photorealistic home-photo workflow, text prompts and selectable capture styles.

**Repository:** https://github.com/sunsideaspect/foocus_sunside

## Google Colab

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/sunsideaspect/foocus_sunside/blob/fix/colab-stable/fooocus_colab.ipynb)

Use the **main Fooocus Colab** for the standard Sunside workflow. Select a GPU runtime, restart the session, then run all cells in order. On first launch, dependencies and model files are installed/downloaded automatically.

- [Stable Colab notebook](fooocus_colab.ipynb)
- [FLUX.2 Klein 4B (separate architecture and notebook)](flux2_klein_colab.ipynb)
- [Sola Face LoRA training notebook](sola_face_lora_colab.ipynb)
- [Sola LoRA inference notebook](sola_sunside_colab.ipynb)

Do not combine cells from different notebooks in one Colab runtime. In particular, the FLUX notebook has a separate Diffusers stack, and the LoRA training notebook installs a separate Kohya environment.

## Sunside Product mode

- CyberRealistic XL preset with configured SDXL LoRAs.
- Prompt describes the scene, pose, clothing, expression and composition in plain text; character presets are removed from the simplified UI.
- Styles focus on natural home snapshots, bedroom/bathroom scenes, mirror selfies, phone flash and window light.
- Story, square, landscape and landing aspect ratios.
- Gallery Vary uses Fooocus UOV to create whole-frame variations.

The simplified UI hides character presets and face-lock. Existing NSFW blackout/censor behavior remains disabled in product mode.

## Full Fooocus UI

The full UI can be enabled with `--disable-sunside-product` or `SUNSIDE_PRODUCT=0`.

See [docs/SUNSIDE_PRODUCT.md](docs/SUNSIDE_PRODUCT.md) for product-mode details.
