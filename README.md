# Pune — The City Comes Alive

This is a handoff package for the v2.7 Pune miniature-city film. It includes a 1080p master, a smaller 720p social upload, the separate score, audio inputs, the editable Blender project, and the source archive for the original v2.0 scene.

## Video files

| File | Details |
| --- | --- |
| `v2.7_Pune_social_720p.mp4` | 1280×720 H.264 social copy, about 22 MB |
| [v2.7.0 Release assets](https://github.com/finkrishna/Pune-City-Alive/releases/tag/v2.7.0) | 1080p master, original picture source, score WAV, source audio, Blender file and source ZIP |

The v2.7 soundtrack keeps the full supplied tutari recording at the opening. The supplied 15.31-second dhol-tasha recording enters at 10 seconds and loops with short crossfades through the ending. The separate score WAV and source recordings are attached to the release.

## Rebuild the audio and mux

The scripts are in `src/`. They require Python 3, NumPy, FFmpeg, and the Apple GarageBand loop library used by the original mix script. The Apple loops are not redistributed here. On macOS, install GarageBand and ensure its Apple Loops are present, then run:

```sh
python3 -m pip install -r requirements.txt
python3 src/mix_score.py
python3 src/mux_picture.py
```

Generated files go to `output/`. The mux script copies the picture stream from the supplied v2.0 master and checks that it is unchanged.

The Blender project and original source archive are included under `assets/source/`. The project is an earlier visual starting point; v2.7 itself is the original picture master with a replacement soundtrack.

## Rights and reuse

See [RIGHTS.md](RIGHTS.md) before reusing or redistributing media. The source scripts are MIT licensed. That license does not grant rights to recordings, rendered film, Blender content, or Apple Loops.

## Reproducibility

See `MANIFEST.sha256` for checksums of the packaged media. Large binary media is attached to the release to keep ordinary repository clones small.
