# Sunside Product Mode

Focused Fooocus workflow for photorealistic, casual home-style smartphone images.

## Defaults
- Product mode **ON** (disable with `--disable-sunside-product` or `SUNSIDE_PRODUCT=0`)
- Default Colab model preset: **CyberRealistic XL**
- Default style: **Sunside Home Natural**
- NSFW blackout/censor remains disabled in product mode, as configured by the existing project.
- Prompt is the source of truth: describe the adult subject, scene, pose, clothing, expression and composition in plain text.
- Character presets and character anchors are not part of the simplified UI.
- Styles change the photographic capture look, not the scene itself.

## Recommended workflow
1. Write the scene in **Prompt** using clear natural language.
2. Choose one style in **Styles**:
   - **Home Natural** — neutral everyday phone photo (recommended default).
   - **Bedroom Candid** — relaxed bedroom snapshot.
   - **Bathroom Mirror** — ordinary mirror selfie.
   - **Expressive Selfie / Mirror Selfie** — front-camera or mirror selfie framing.
   - **Window Light / Cozy Evening / Phone Flash** — choose the lighting.
   - **Casual Full Body / Close-up Skin** — choose the framing.
3. Select **Size** (Story, Square, Landscape, Landing or Custom).
4. Use **Performance: Quality** for the best detail when GPU memory allows.
5. Keep **Advanced** off for a simple workflow; open it when you need to tune sampler, CFG, steps, LoRA weights or other technical controls.

## Realism guidance
For an everyday home-photo appearance, describe a specific phone-camera viewpoint, ordinary room details, available light, natural skin texture, relaxed posture and imperfect framing. Avoid adding studio, fashion-editorial or cinematic terms unless intentionally desired. SDXL/Fooocus is a separate image-generation stack and will not reproduce every capability of OpenAI's image model; model choice, prompt, resolution and LoRA compatibility all affect results.

## Styles
Sunside styles are stored in `sdxl_styles/sdxl_styles_sunside.json`. The simplified product mode shows Sunside styles plus Fooocus Semi Realistic. The default is a neutral natural home-photo style. Choose one main capture style rather than stacking several conflicting styles.

## Full Fooocus UI
```bash
python launch.py --preset realistic_cyberrealistic_xl --disable-sunside-product
```
