# Ascii-Pixel

Turn video frames into colorful ASCII art in a browser or with the Python desktop player.

## Browser demo

Open `index.html` locally, or deploy the repository to GitHub Pages. The included workflow deploys the site when changes are pushed to `main`. In the repository settings, set **Pages → Build and deployment → Source** to **GitHub Actions**.

## Python desktop player

Install the dependencies and run the color player from the repository root:

```bash
python -m pip install -r requirements.txt
python Ascii-Pixel-main/colour_eye.py
```

The supplied video is at `Ascii-Pixel-main/eye.mp4`.
