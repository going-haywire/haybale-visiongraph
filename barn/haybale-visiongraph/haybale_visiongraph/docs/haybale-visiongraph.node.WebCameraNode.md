# Web Camera

Starts a webcam stream and emits frame callbacks

Starts a webcam video stream that runs in a separate thread.
Emits callbacks on each frame for downstream event nodes to process.

Inputs:
    start: Begin capturing from webcam
    stop: Stop the capture stream
    callbacks: Pooled IMAGE_CALLBACK subscriptions from Image Event nodes

Settings:
    capture: camera_index / width / height / fps / capture_backend /
        frame_skip. ``camera_index`` and ``frame_skip`` are seeded to
        config ports — the node's default face.
    image: rotate / flip / crop / raw_input, applied per frame.

Outputs:
    started: Triggered when stream starts successfully
    stopped: Triggered when stream stops

## Inlets

- **Start** · `EXEC` — Signal for controlling execution flow between nodes
- **Stop** · `EXEC` — Signal for controlling execution flow between nodes
- **Subscribers** · `POOLED` — Connect to an Image Event node. The webcam delivers single colour images.

## Config

- **Status** · `STRING` — Text data
- **Camera** · `INT` — Which camera to open. The stored value is the positional index OpenCV uses — names are labels only, and may not match under a different capture backend.
- **Frame Skip** · `INT` — Emit a callback every Nth frame. 1 emits every frame.

## Outlets

- **Started** · `EXEC` — Signal for controlling execution flow between nodes
- **Stopped** · `EXEC` — Signal for controlling execution flow between nodes

## Settings

- **Camera** (capture) · default `0` — Which camera to open. The stored value is the positional index OpenCV uses — names are labels only, and may not match under a different capture backend.
- **Width (0=auto)** (capture) · default `0` — Requested frame width. 0 keeps the camera's own default.
- **Height (0=auto)** (capture) · default `0` — Requested frame height. 0 keeps the camera's own default.
- **FPS (0=auto)** (capture) · default `0.0` — Requested frame rate. 0 keeps the camera's own default.
- **Capture Backend** (capture) · default `'Any'` — Which OpenCV capture API to use. Any lets OpenCV choose.
- **Frame Skip** (capture) · default `1` — Emit a callback every Nth frame. 1 emits every frame.
- **Rotate** (image) · default `'None'` — Rotate each frame. Useful for a camera mounted sideways.
- **Flip** (image) · default `'None'` — Mirror each frame horizontally or vertically.
- **Crop X** (image) · default `0.0` — Normalized left edge.
- **Crop Y** (image) · default `0.0` — Normalized top edge.
- **Crop Width** (image) · default `1.0` — Normalized width.
- **Crop Height** (image) · default `1.0` — Normalized height.
- **Raw Input** (image) · default `False` — Skip the automatic grayscale-to-3-channel conversion.

## Reference

- Ports: `start` (`haywire-core:type:EXEC`), `stop` (`haywire-core:type:EXEC`), `callbacks` (`haybale-core:type:POOLED`), `status` (`haywire-core:type:STRING`), `started` (`haywire-core:type:EXEC`), `stopped` (`haywire-core:type:EXEC`), `capture.camera_index` (`haywire-core:type:INT`), `capture.frame_skip` (`haywire-core:type:INT`)
- Settings: `capture.camera_index`, `capture.width`, `capture.height`, `capture.fps`, `capture.capture_backend`, `capture.frame_skip`, `image.rotate`, `image.flip`, `image.crop_x`, `image.crop_y`, `image.crop_width`, `image.crop_height`, `image.raw_input`
