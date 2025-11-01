# rm-py

Remove image backgrounds without losing quality

This Python project removes backgrounds from images while preserving original resolution and metadata. It uses the `rembg` library with Pillow to handle image I/O and compositing.

## Features

- Removes backgrounds and outputs PNG with alpha channel
- Optionally composites a background color and preserves original format
- Simple CLI interface
- Preserves image resolution and EXIF metadata

## Requirements

- Python 3.8+
- See `requirements.txt` for dependencies

## Installation

### Option 1: Docker (Recomendado)

La forma más fácil de ejecutar la aplicación es usando Docker:

```bash
# Build and run with docker-compose
docker-compose up -d

# Or build manually
docker build -t rm-py .
docker run -p 5001:5001 rm-py
```

Luego abre tu navegador en: **http://localhost:5001**

Para detener el contenedor:

```bash
docker-compose down
```

### Option 2: Local Installation

Create a virtual environment and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

### Web Interface (Recomendado)

La forma más fácil de usar esta herramienta es a través de la interfaz web:

```bash
# Activate virtual environment
source .venv/bin/activate

# Start the web server
python app.py
```

Luego abre tu navegador en: **http://localhost:5001**

La interfaz web te permite:

- Arrastrar y soltar imágenes o hacer clic para seleccionar
- Ver el original y el resultado lado a lado
- Descargar la imagen procesada con un solo clic

### CLI

Remove background from an image:

```bash
python -m rm_bg.cli input.jpg -o output.png
```

Keep original format with a white background:

```bash
python -m rm_bg.cli input.jpg -o output.jpg --keep-format --bg-color 255,255,255
```

Or use hex color:

```bash
python -m rm_bg.cli photo.jpg -o result.jpg --keep-format --bg-color #FFFFFF
```

### Python API

```python
from rm_bg.core import remove_background

# Remove background to PNG with transparency
remove_background('input.jpg', 'output.png')

# Keep original format with white background
remove_background('input.jpg', 'output.jpg', keep_format=True, bg_color=(255, 255, 255))
```

## Example

Run the example script to see it in action:

```bash
python example.py
```

This will create a sample image, remove its background, and save the result.
