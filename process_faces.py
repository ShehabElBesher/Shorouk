import cv2
import os
import numpy as np
from PIL import Image, ImageFilter
import base64

os.makedirs('f:/Shorouk/game/assets', exist_ok=True)

# Sources
sources = {
    'neutral': {
        'path': 'f:/Shorouk/upscale/9.jpeg_e0188965_2K.jpg',
        # In 2K image (2752 x 1536):
        # face center around (760, 1230), size ~620
        'center': (760, 1230),
        'size': (640, 780),
        'scale_y': 1.05
    },
    'smile': {
        'path': 'f:/Shorouk/upscale/8.jpeg_84c55ef3_2K.jpg',
        # In 2K image: face center around (960, 1330), size ~720
        'center': (960, 1330),
        'size': (700, 840),
        'scale_y': 1.05
    },
    'laugh': {
        'path': 'f:/Shorouk/upscale/7.jpeg_55d95ce4_2K.jpg',
        # In 2K image: face center around (1030, 980), size ~680
        'center': (1030, 980),
        'size': (660, 800),
        'scale_y': 1.05
    },
    'angry': {
        'path': r'C:/Users/sh_be/.gemini/antigravity/brain/d1e72488-09cd-4265-a6ff-df97a3077e52/.user_uploaded/media_1795867884752_45addb88.jpg',
        # In 1024x485 image: face center around (242, 500)
        'center': (242, 510),
        'size': (320, 390),
        'scale_y': 1.05
    },
    'playful': {
        'path': 'f:/Shorouk/upscale/12.jpeg_e1f234c0_2K.jpg',
        # In 2K image: face center around (820, 980)
        'center': (820, 980),
        'size': (660, 800),
        'scale_y': 1.05
    },
    'shy': {
        'path': r'C:/Users/sh_be/.gemini/antigravity/brain/d1e72488-09cd-4265-a6ff-df97a3077e52/.user_uploaded/media_1795867884736_bea45309.jpg',
        # In 1024x485 image: face center around (215, 640)
        'center': (215, 640),
        'size': (320, 390),
        'scale_y': 1.05
    }
}

target_w, target_h = 512, 512

# Create feathered oval mask
mask = Image.new('L', (target_w, target_h), 0)
mask_draw = np.zeros((target_h, target_w), dtype=np.uint8)
cv2.ellipse(mask_draw, (target_w//2, target_h//2), (195, 235), 0, 0, 360, 255, -1)
# Feather the mask with Gaussian blur
mask_blurred = cv2.GaussianBlur(mask_draw, (45, 45), 18)
mask_pil = Image.fromarray(mask_blurred)

for name, cfg in sources.items():
    p = cfg['path']
    if not os.path.exists(p):
        print(f'File not found: {p}')
        continue
    img = Image.open(p).convert('RGBA')
    cx, cy = cfg['center']
    sw, sh = cfg['size']
    
    # Crop bounding box around center
    x1 = max(0, int(cx - sw / 2))
    y1 = max(0, int(cy - sh / 2))
    x2 = min(img.width, int(cx + sw / 2))
    y2 = min(img.height, int(cy + sh / 2))
    
    crop = img.crop((x1, y1, x2, y2))
    resized = crop.resize((target_w, target_h), Image.Resampling.LANCZOS)
    
    # Apply feathered mask
    r, g, b, a = resized.split()
    # Combine original alpha with feathered mask
    final_alpha = Image.fromarray(np.minimum(np.array(a), np.array(mask_pil)))
    final_img = Image.merge('RGBA', (r, g, b, final_alpha))
    
    out_path = f'f:/Shorouk/game/assets/{name}.png'
    final_img.save(out_path, format='PNG')
    print(f'Saved {name} -> {out_path} ({final_img.size})')

print('All faces processed successfully!')
