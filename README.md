# free-ai-video

**Free AI video generation — no credits, no subscription, no API key. Runs on your own GPU or free Google Colab.**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/saifahamad-apps/free-ai-video/blob/main/notebooks/free_ai_video_colab.ipynb)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Type a prompt, get a video. That's it. This project wraps the open-source
[Wan2.1](https://github.com/Wan-Video/Wan2.1) text-to-video model in the
simplest possible way: one Colab notebook if you have no GPU, one Python
command if you do.

## Try it now (no install)

Click the **Open in Colab** badge above, then `Runtime → Run all`.
The notebook installs everything, downloads the model, and generates your
first video from a prompt you type. Works on the **free Colab T4 GPU** —
even from your phone browser.

> Honest note: free Colab gives you a shared T4 with session time limits,
> and the first run downloads ~8 GB of model weights. Generation itself is
> unlimited and free — there is no credit system anywhere in this project.

## Quick start (your own GPU)

```bash
git clone https://github.com/saifahamad-apps/free-ai-video
cd free-ai-video
pip install -r requirements.txt
python generate.py --prompt "a cat walking on a beach at sunset, cinematic"
```

Your video is saved as `output.mp4`.

## Features

| Feature | Status |
|---|---|
| Text-to-video | ✅ Yes (Wan2.1-T2V-1.3B) |
| Video length | ~5 seconds (81 frames @ 16 fps), adjustable |
| Resolution | 480p (832×480) default, 720p on bigger GPUs |
| Image-to-video | 🚧 Planned (needs a bigger GPU than free Colab) |
| Lip-sync / audio | ❌ No — silent video only |
| API key / credits | ❌ None. Ever. |
| Watermark | ❌ None |

## Requirements

| Setup | VRAM | Works? |
|---|---|---|
| Free Google Colab (T4) | 16 GB | ✅ Yes, 480p |
| RTX 3060 / 4060 | 8–12 GB | ✅ Yes, 480p (CPU offload on) |
| RTX 4070 and above | 12 GB+ | ✅ Yes, 480p fast, 720p possible |
| CPU only | — | ❌ Practically no (hours per video) |

## Example prompts

Copy-paste these into the notebook or CLI:

1. `a cat walking on a beach at sunset, waves in background, cinematic lighting`
2. `aerial drone shot flying over green mountains and a river, morning fog`
3. `a robot drinking chai at a roadside dhaba in India, funny, realistic`
4. `rain falling on a busy city street at night, neon lights reflecting on wet road`

More in [examples/prompts.md](examples/prompts.md). Made something good?
Open an issue or PR and we'll feature it here.

## Options

```bash
python generate.py --help
```

Useful flags: `--frames`, `--width`, `--height`, `--steps`, `--seed`,
`--negative-prompt`, `--output`.

## FAQ

**Is it really free?**
Yes. The model is open-source, the code is MIT, and it runs on hardware you
already have access to (your GPU or free Colab). Nobody can charge you
credits for this.

**Why is my first run slow?**
The model weights (~8 GB) download once. After that, a 5-second 480p video
takes a few minutes on a T4.

**Can I use the videos commercially?**
This code is MIT. The Wan2.1 model is Apache-2.0. Check both licenses, but
generally yes.

## License

MIT — see [LICENSE](LICENSE). Model weights are © the Wan team under
Apache-2.0 and are downloaded from Hugging Face at runtime, not included here.
