import base64
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

VIDEO_PATH = Path(__file__).with_name("eye.mp4")
CELL_WIDTH = 8
CELL_HEIGHT = 14

st.set_page_config(page_title="Colorful ASCII Video", page_icon="🎨", layout="wide")
st.title("Colorful ASCII Video")
st.caption("Watch each frame transform into colorful ASCII characters.")

if not VIDEO_PATH.is_file():
    st.error(f"Video file not found: {VIDEO_PATH.name}")
    st.stop()

column_control, color_control = st.columns([2, 1])
with column_control:
    columns = st.slider("ASCII columns", min_value=40, max_value=140, value=90, step=10)
with color_control:
    preserve_color = st.checkbox("Preserve original colors", value=True)

video_data = base64.b64encode(VIDEO_PATH.read_bytes()).decode("ascii")
html = """
<!doctype html>
<html>
  <head>
    <style>
      body { margin: 0; background: #0e1117; color: #fafafa; font-family: sans-serif; }
      video { display: block; width: 100%; max-height: 240px; margin-bottom: 12px; }
      canvas { display: block; max-width: 100%; height: auto; }
    </style>
  </head>
  <body>
    <video id="video" controls autoplay muted loop playsinline preload="auto">
      <source src="data:video/mp4;base64,__VIDEO_DATA__" type="video/mp4">
    </video>
    <canvas id="ascii" role="img" aria-label="Colorful ASCII video"></canvas>
    <script>
      const video = document.getElementById("video");
      const canvas = document.getElementById("ascii");
      const context = canvas.getContext("2d");
      const sample = document.createElement("canvas");
      const sampleContext = sample.getContext("2d", { willReadFrequently: true });
      const columns = __COLUMNS__;
      const preserveColor = __PRESERVE_COLOR__;
      const cellWidth = __CELL_WIDTH__;
      const cellHeight = __CELL_HEIGHT__;
      const characters = " .:-=+*#%@";
      let lastTime = -1;

      function drawFrame() {
        if (video.readyState >= 2 && video.currentTime !== lastTime) {
          lastTime = video.currentTime;
          const rows = Math.max(
            1,
            Math.round(columns * video.videoHeight / video.videoWidth * cellWidth / cellHeight)
          );
          sample.width = columns;
          sample.height = rows;
          context.canvas.width = columns * cellWidth;
          context.canvas.height = rows * cellHeight;
          sampleContext.drawImage(video, 0, 0, columns, rows);
          const pixels = sampleContext.getImageData(0, 0, columns, rows).data;

          context.fillStyle = "#0e1117";
          context.fillRect(0, 0, canvas.width, canvas.height);
          context.font = "bold 10px 'Courier New', monospace";
          context.textBaseline = "middle";

          for (let y = 0; y < rows; y++) {
            for (let x = 0; x < columns; x++) {
              const offset = (y * columns + x) * 4;
              const red = pixels[offset];
              const green = pixels[offset + 1];
              const blue = pixels[offset + 2];
              const brightness = 0.299 * red + 0.587 * green + 0.114 * blue;
              const index = Math.floor(brightness / 255 * (characters.length - 1));
              const character = characters[index];

              if (character !== " ") {
                context.fillStyle = preserveColor
                  ? `rgb(${red}, ${green}, ${blue})`
                  : "#ffffff";
                context.fillText(
                  character,
                  x * cellWidth,
                  y * cellHeight + cellHeight / 2
                );
              }
            }
          }
        }
        requestAnimationFrame(drawFrame);
      }

      video.addEventListener("error", () => {
        document.body.insertAdjacentText("beforeend", "Unable to play the bundled video.");
      });
      requestAnimationFrame(drawFrame);
    </script>
  </body>
</html>
"""
html = (
    html.replace("__VIDEO_DATA__", video_data)
    .replace("__COLUMNS__", str(columns))
    .replace("__PRESERVE_COLOR__", str(preserve_color).lower())
    .replace("__CELL_WIDTH__", str(CELL_WIDTH))
    .replace("__CELL_HEIGHT__", str(CELL_HEIGHT))
)

components.html(html, height=820, scrolling=True)
