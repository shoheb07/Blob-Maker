# Blob-Maker
A Blob Maker in Python typically means generating animated “blob-like” shapes (organic, fluid curves). Below is a step-by-step guide using Python with pygame and noise (Perlin noise) to create a moving blob.

Blob Maker (Python) 🎨

Overview

Blob Maker is a Python project that generates smooth, animated blob-like shapes using Perlin noise. It uses the "pygame" library for rendering and creates organic, fluid motion suitable for creative coding, UI effects, and simulations.


Features

- Animated organic blob shape
- Smooth deformation using Perlin noise
- Real-time rendering with "pygame"
- Easy to customize (color, size, smoothness)
- Lightweight and beginner-friendly


Tech Stack

- Python 3.x
- pygame
- noise (Perlin noise library)


Installation

1. Clone the repository or copy the code:

git clone <your-repo-link>
cd blob-maker

2. Install dependencies:

pip install pygame noise


Usage

Run the script:

python blob.py

A window will open displaying an animated blob.


How It Works

- A circle is divided into multiple points.
- Each point's radius is modified using Perlin noise.
- Noise values change over time to create animation.
- Points are connected using a polygon to form the blob.


Project Structure

blob-maker/
│
├── blob.py          # Main Python script
├── README.md        # Documentation


Customization

You can tweak the blob behavior in the code:

- Blob Size

base_radius = 100

- Smoothness

points = 100

- Animation Speed

time_offset += 0.01

- Distortion Level

radius = base_radius + noise_val * 30

- Color

(100, 200, 255)


Future Enhancements

- Mouse interaction
- Color gradients / glowing effects
- Multiple blobs
- Export animation as GIF
- 3D blob using OpenGL


Applications

- Generative art
- Game development
- UI/UX animations
- Educational simulations


License

This project is open-source and free to use under the MIT License.


Author

Developed using Python for creative coding and visualization.
