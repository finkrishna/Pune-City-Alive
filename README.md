# Pune — The City Comes Alive

This is a handoff package for the v2.7 Pune miniature-city film. The public repository contains the 720p social encode, audio inputs, and build scripts. The 1080p master, separate score, editable Blender project, and original source archive are attached to the [v2.7.0 release](https://github.com/finkrishna/Pune-City-Alive/releases/tag/v2.7.0).

## Video files

| File | Details |
| --- | --- |
| `v2.7_Pune_social_720p.mp4` | 1280×720 H.264 social copy, about 22 MB |
| [v2.7.0 Release assets](https://github.com/finkrishna/Pune-City-Alive/releases/tag/v2.7.0) | 1080p master, score WAV, Blender file and source ZIP |

The v2.7 soundtrack keeps the full supplied tutari recording at the opening. The supplied 15.31-second dhol-tasha recording enters at 10 seconds and loops with short crossfades through the ending. The separate score WAV is attached to the release; the supplied tutari and dhol-tasha files are in `assets/audio/`.

## Rebuild the audio and mux

The scripts are in `src/`. They require Python 3, NumPy, FFmpeg, and the Apple GarageBand loop library used by the original mix script. The Apple loops are not redistributed here. On macOS, install GarageBand and ensure its Apple Loops are present, then run:

```sh
python3 -m pip install -r requirements.txt
python3 src/mix_score.py
python3 src/mux_picture.py
```

Generated files go to `output/`. `mix_score.py` needs the Apple GarageBand loops described in the script and local copies of the two recordings in `assets/audio/`. `mux_picture.py` also needs `assets/video/v2.0_Pune_picture_master.mp4`; that picture-only input is included in this local handoff directory but could not be added to the public release. It verifies that the copied picture stream is unchanged.

The Blender project and original source archive are attached to the release and copied under `assets/source/` in this local handoff directory. The project is an earlier visual starting point; v2.7 itself uses the existing picture master with a replacement soundtrack.

## Rights and reuse

See [RIGHTS.md](RIGHTS.md) before reusing or redistributing media. The source scripts are MIT licensed. That license does not grant rights to recordings, rendered film, Blender content, or Apple Loops.

## Reproducibility

See `MANIFEST.sha256` for checksums of the packaged media. The large deliverables are attached to the release to keep ordinary repository clones small. Rights for supplied recordings and production media are not established by the code license; see `RIGHTS.md`.
