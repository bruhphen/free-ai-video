#!/usr/bin/env python3
"""free-ai-video: free text-to-video with Wan2.1. No credits, no API key.

Examples:
    python generate.py --prompt "a cat walking on a beach at sunset"
    python generate.py --prompt "drone shot over mountains" --frames 49 --seed 42
"""

import argparse
import sys


def parse_args():
    p = argparse.ArgumentParser(description="Generate a video from a text prompt (free, local).")
    p.add_argument("--prompt", required=True, help="What the video should show")
    p.add_argument("--negative-prompt", default="blurry, low quality, distorted, watermark, text",
                   help="What to avoid in the video")
    p.add_argument("--output", default="output.mp4", help="Output file (default: output.mp4)")
    p.add_argument("--frames", type=int, default=81, help="Number of frames (81 = ~5s at 16fps)")
    p.add_argument("--width", type=int, default=832, help="Video width (default: 832)")
    p.add_argument("--height", type=int, default=480, help="Video height (default: 480)")
    p.add_argument("--steps", type=int, default=30, help="Inference steps (more = better, slower)")
    p.add_argument("--guidance", type=float, default=5.0, help="Guidance scale (default: 5.0)")
    p.add_argument("--seed", type=int, default=None, help="Random seed for reproducible results")
    p.add_argument("--model", default="Wan-AI/Wan2.1-T2V-1.3B-Diffusers",
                   help="Hugging Face model id")
    return p.parse_args()


def main():
    args = parse_args()

    try:
        import torch
        from diffusers import AutoencoderKLWan, WanPipeline
        from diffusers.utils import export_to_video
    except ImportError:
        sys.exit("Missing dependencies. Run: pip install -r requirements.txt")

    if not torch.cuda.is_available():
        print("WARNING: No CUDA GPU found. This will be extremely slow on CPU.")
        print("Tip: use the free Colab notebook instead (see README).")

    print(f"Loading model {args.model} (first run downloads ~8 GB)...")
    vae = AutoencoderKLWan.from_pretrained(args.model, subfolder="vae", torch_dtype=torch.float32)
    pipe = WanPipeline.from_pretrained(args.model, vae=vae, torch_dtype=torch.bfloat16)
    pipe.enable_model_cpu_offload()  # lets it fit in 8-16 GB VRAM

    generator = None
    if args.seed is not None:
        generator = torch.Generator(device="cuda" if torch.cuda.is_available() else "cpu")
        generator.manual_seed(args.seed)

    print(f"Generating {args.frames} frames at {args.width}x{args.height}...")
    print(f"Prompt: {args.prompt}")
    result = pipe(
        prompt=args.prompt,
        negative_prompt=args.negative_prompt,
        height=args.height,
        width=args.width,
        num_frames=args.frames,
        guidance_scale=args.guidance,
        num_inference_steps=args.steps,
        generator=generator,
    )

    export_to_video(result.frames[0], args.output, fps=16)
    print(f"Done! Saved to {args.output}")


if __name__ == "__main__":
    main()
