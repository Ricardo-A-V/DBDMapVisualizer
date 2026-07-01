# DBD Competitive Map Visualizer

A lightweight, standalone desktop application built in Python for the competitive _Dead by Daylight_ community. This tool allows teams and players to quickly load and view top-down map layouts, organized by Realm, without the need for a web browser or heavy external software.

## ⚠️ Credits & Acknowledgements

**Map Assets:** All top-down map images used or intended to be used with this visualizer are the intellectual property and hard work of **Hens** and the competitive community contributors.

- **Source:** [Hens Callouts Tool](https://hens333.com/callouts)
- The community relies on these meticulously crafted assets for accurate tile and structure generation readings. This software is merely a viewing client; the true value lies in the map blueprints created by Hens.

## Features

- **Instant Rendering:** Built with Tkinter and Pillow (Lanczos resampling) for zero-lag, high-quality image scaling.
- **Offline & Standalone:** Compiled into a single `.exe` file. No Python installation required for end-users.
- **Dynamic Loading:** Automatically scans the `maps/` directory on startup and populates the UI dropdowns.
- **Clean UI:** Dark mode by default, strictly designed to prevent eye strain during long scrim/tournament sessions.
- **Debounced Resizing:** Optimized window resizing to prevent CPU throttling.

## Project Structure (Mandatory)

For the program to read the files correctly, your root directory must contain a `maps/` folder structured strictly by Realms:

```text
DBDMapVisualizer/
├── DBDMapVisualizer.exe
└── maps/
    ├── Autohaven Wreckers/
    │   ├── azarovs_resting_place.webp
    │   └── blood_lodge.webp
    ├── MacMillan Estate/
    │   ├── coal_tower.webp
    │   └── ...
```

## How to Use (End Users)

1. Download the latest Release `.zip`.
2. Extract the folder anywhere on your PC.
3. Ensure the `maps/` folder is populated with the images.
4. Run `DBDMapVisualizer.exe`.
5. Select a Realm, then select a Map. The viewer will instantly render the layout.

## License

This is an open-source tool. Map assets belong to their respective creators. _Dead by Daylight_ is a registered trademark of Behaviour Interactive.
