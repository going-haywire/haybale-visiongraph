# Frame Event

Triggered when a camera frame is ready; exposes colour/depth/infrared streams

Event node that receives 3D-camera frame callbacks.

Settings:
    streams: enable_rgb / enable_depth / enable_ir — which streams this node
        requests and exposes. Seeded to config ports: the node's face.
    dispatch: queue_mode / max_queue_size — how incoming callbacks queue
        (ADR 0010). Applies on next start.

Outputs:
    subscription: MULTIFRAME_CALLBACK carrying the event name + requirements.
    frame_ready: Control flow when a frame arrives.
    rgb / depth / ir: The requested frame streams (dynamic outlets).
    frame_number / timestamp: Frame metadata.

## Config

- **Color** · `BOOL` — Request and expose the colour stream.
- **Depth** · `BOOL` — Request and expose the depth stream.
- **Infrared** · `BOOL` — Request and expose the infrared stream.

## Outlets

- **Subscribe** · `MULTIFRAME_CALLBACK` — Subscribe for camera frames
- **Frame Ready** · `EXEC` — Signal for controlling execution flow between nodes
- **Timestamp (s)** · `FLOAT` — Decimal number
- **Frame Number** · `INT` — Whole number
- **Color** · `RGB_IMAGE` — A three-channel picture.

## Settings

- **Color** (streams) · default `True` — Request and expose the colour stream.
- **Depth** (streams) · default `False` — Request and expose the depth stream.
- **Infrared** (streams) · default `False` — Request and expose the infrared stream.
- **Queue Mode** (dispatch) · default `'Drop (realtime)'` — Drop keeps only the newest frame (live preview). Block queues every frame and back-pressures the camera (frame-accurate). Applies on next start.
- **Max Queue Size** (dispatch) · default `1` — How many pending frames to hold. Drop mode needs 1 to actually guarantee newest-wins. Applies on next start.

## Reference

- Ports: `subscription` (`haybale-visiongraph:type:MULTIFRAME_CALLBACK`), `frame_ready` (`haywire-core:type:EXEC`), `timestamp` (`haywire-core:type:FLOAT`), `frame_number` (`haywire-core:type:INT`), `rgb` (`haybale-image:type:RGB_IMAGE`), `streams.enable_rgb` (`haywire-core:type:BOOL`), `streams.enable_depth` (`haywire-core:type:BOOL`), `streams.enable_ir` (`haywire-core:type:BOOL`)
- Settings: `streams.enable_rgb`, `streams.enable_depth`, `streams.enable_ir`, `dispatch.queue_mode`, `dispatch.max_queue_size`
