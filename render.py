import os
import tempfile

import gradio as gr
import torch
from PIL import ImageOps
from diffusers import AutoencoderKLWan, WanImageToVideoPipeline, WanPipeline
from diffusers.utils import export_to_video

if not torch.cuda.is_available():
    raise RuntimeError("Aktifkan runtime GPU CUDA sebelum menjalankan studio.")

model = "Wan-AI/Wan2.2-TI2V-5B-Diffusers"
dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
vae = AutoencoderKLWan.from_pretrained(model, subfolder="vae", torch_dtype=torch.float32)
text_pipe = WanPipeline.from_pretrained(model, vae=vae, torch_dtype=dtype)
image_pipe = WanImageToVideoPipeline.from_pipe(text_pipe)
# Both pipelines reuse the same modules and their offload hooks.
text_pipe.enable_model_cpu_offload()
vae.enable_tiling()

def render(prompt, image=None):
    if not prompt.strip() or len(prompt) > 2000:
        raise gr.Error("Isi deskripsi sepanjang 1–2000 karakter.")
    width, height = 640, 384
    kwargs = {}
    pipe = text_pipe
    if image is not None:
        if image.height > image.width:
            width, height = height, width
        kwargs["image"] = ImageOps.fit(image.convert("RGB"), (width, height))
        pipe = image_pipe
    frames = pipe(prompt=prompt.strip(), width=width, height=height,
                  num_frames=49, num_inference_steps=30, guidance_scale=5.0,
                  **kwargs).frames[0]
    directory = tempfile.mkdtemp()
    path = os.path.join(directory, "adegan.mp4")
    export_to_video(frames, path, fps=16)
    return path

with gr.Blocks() as studio:
    gr.Markdown("# ELYRITH · Studio video")
    prompt = gr.Textbox(label="Deskripsi adegan")
    image = gr.Image(type="pil", label="Gambar awal (opsional)")
    button = gr.Button("Buat video")
    output = gr.File(label="Unduh MP4")
    button.click(render, [prompt, image], output, api_name="render")
studio.queue(max_size=3).launch(share=True)
