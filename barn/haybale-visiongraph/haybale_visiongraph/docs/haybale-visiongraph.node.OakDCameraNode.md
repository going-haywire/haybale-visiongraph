# OAK-D Camera

Opens an OAK-D depth camera and emits colour/depth/infrared frame callbacks

Starts an OAK-D capture stream in a separate thread and emits one callback
per frame carrying every active stream.

Inputs:
    start: Open the device and begin capturing.
    stop: Stop capturing and close the device.
    callbacks: Pooled MULTIFRAME_CALLBACK subscriptions from event nodes.

Outputs:
    started: Triggered when the device opens successfully.
    stopped: Triggered when capture stops.

Settings:
    device: Device MXID / name (empty = first available). Panel-only —
        its dropdown resolves options via a live callable, which is only
        safe on a setting() field (see `device.mxid` for why).
    depth: Pipeline-construction params (read once at setup(), immutable
        while running). Panel-only — not promotable to a port.
    ir: Live IR laser/flood intensity. Promotable to an inlet — pushed
        straight to the running device.
    color: Live color-sensor controls (exposure/WB/focus/tuning).
        Promotable to an inlet. Inert while enable_color is False (no
        color control queue exists on the device in that case).
    stream_flags: Read-only display of the requirement union gathered
        from pooled subscribers (hb_gather_requirements). Not
        user-editable, never promotable — set only via the callback edge.

## Inlets

- **Start** · `EXEC` — Signal for controlling execution flow between nodes
- **Stop** · `EXEC` — Signal for controlling execution flow between nodes
- **Subscribers** · `POOLED` — Connect to a Frame Event node

## Config

- **Status** · `STRING` — Text data
- **Device MXID** · `STRING` — Leave empty to auto-select the first available OAK device.

## Outlets

- **Started** · `EXEC` — Signal for controlling execution flow between nodes
- **Stopped** · `EXEC` — Signal for controlling execution flow between nodes

## Settings

- **Device MXID** (device) · default `''` — Leave empty to auto-select the first available OAK device.
- **RGB Requested** (stream_flags) · default `False` — Set by connected subscribers. Not user-editable.
- **Depth Requested** (stream_flags) · default `False` — Set by connected subscribers. Not user-editable.
- **Infrared Requested** (stream_flags) · default `False` — Set by connected subscribers. Not user-editable.
- **Auto Exposure** (color) · default `True` — Enables or disables auto exposure. Inert if Color is off.
- **Exposure (µs)** (color) · default `20000` — Manual exposure time. Only applied while Auto Exposure is off. Inert if Color is off.
- **ISO** (color) · default `800` — Sensor ISO sensitivity. Inert if Color is off.
- **Auto Exposure Compensation** (color) · default `0` — Bias applied to auto exposure, in the range [-9, 9]. Inert if Color is off.
- **Auto White Balance** (color) · default `True` — Enables or disables auto white balance. Inert if Color is off.
- **White Balance (K)** (color) · default `4000` — Manual white balance in Kelvin. Only applied while Auto White Balance is off. Inert if Color is off.
- **Auto White Balance Mode** (color) · default `'AUTO'` — Auto white balance scene preset (e.g. Daylight, Fluorescent). Inert if Color is off.
- **Auto Focus** (color) · default `True` — Enables or disables auto focus. Inert if Color is off.
- **Focus Distance** (color) · default `0` — Manual focus position. Only applied while Auto Focus is off. Inert if Color is off.
- **Brightness** (color) · default `0` — Image brightness, in the range [-10, 10]. Inert if Color is off.
- **Contrast** (color) · default `0` — Image contrast, in the range [-10, 10]. Inert if Color is off.
- **Saturation** (color) · default `0` — Image saturation, in the range [-10, 10]. Inert if Color is off.
- **Sharpness** (color) · default `0` — Image sharpness, in the range [0, 4]. Inert if Color is off.
- **Luma Denoise** (color) · default `0` — Luminance noise reduction, in the range [0, 4]. Inert if Color is off.
- **Chroma Denoise** (color) · default `0` — Chrominance (color) noise reduction, in the range [0, 4]. Inert if Color is off.
- **Anti-Banding Mode** (color) · default `'AUTO'` — Reduces flicker banding from artificial lighting. Inert if Color is off.
- **Effect Mode** (color) · default `'OFF'` — Built-in color effect (e.g. Mono, Sepia, Negative). Inert if Color is off.
- **Projector Intensity** (ir) · default `0.0` — Sets intensity of laser dot projector
- **Flood Light Intensity** (ir) · default `0.0` — Sets intensity of the IR flood light
- **Preset Mode** (depth) · default `'HIGH_DENSITY'` — Stereo depth quality/speed preset. Requires a device restart to apply.
- **Median Filter** (depth) · default `'KERNEL_7x7'` — Disparity smoothing kernel. Requires a device restart to apply.
- **Left/Right Check** (depth) · default `True` — Better handling of occlusions. Requires a device restart to apply.
- **Subpixel** (depth) · default `False` — Fractional disparity for longer-range accuracy. Restart required.
- **Extended Disparity** (depth) · default `False` — Closer-in minimum depth, doubled disparity range. Restart required.
- **Frame Alignment** (depth) · default `'Color'` — Align the depth map to Color, Infrared, or leave Disabled. Restart required.

## Reference

- Ports: `start` (`haywire-core:type:EXEC`), `stop` (`haywire-core:type:EXEC`), `callbacks` (`haybale-core:type:POOLED`), `status` (`haywire-core:type:STRING`), `started` (`haywire-core:type:EXEC`), `stopped` (`haywire-core:type:EXEC`), `device.mxid` (`haywire-core:type:STRING`)
- Settings: `device.mxid`, `stream_flags.want_rgb`, `stream_flags.want_depth`, `stream_flags.want_ir`, `color.enable_auto_exposure`, `color.exposure`, `color.iso`, `color.auto_exposure_compensation`, `color.enable_auto_white_balance`, `color.white_balance`, `color.auto_white_balance_mode`, `color.auto_focus`, `color.focus_distance`, `color.brightness`, `color.contrast`, `color.saturation`, `color.sharpness`, `color.luma_denoise`, `color.chroma_denoise`, `color.anti_banding_mode`, `color.effect_mode`, `ir.laser_intensity`, `ir.flood_intensity`, `depth.preset_mode`, `depth.median_filter`, `depth.left_right_check`, `depth.subpixel`, `depth.extended_disparity`, `depth.frame_alignment`
