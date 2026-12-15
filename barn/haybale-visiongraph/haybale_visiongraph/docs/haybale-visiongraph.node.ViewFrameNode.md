# View Frame

Displays information about frames with live preview

Displays frame information and live preview.

Shows frame metadata and streams the video to an embedded viewer.

Inputs:
    execute: Control flow in
    frame: Frame to display

Outputs:
    frame_ready: Control flow out
    timestamp: Time since stream start
    frame_number: Sequential frame number
    width: Frame width
    height: Frame height

## Inlets

- **Analyze Frame** · `EXEC` — Signal for controlling execution flow between nodes
- **Frame** · `RGB_IMAGE` — A three-channel picture.

## Config

- **Frame Info** · `STRING` — Text data

## Outlets

- **Frame Ready** · `EXEC` — Signal for controlling execution flow between nodes
- **Frame Pass** · `RGB_IMAGE` — A three-channel picture.
- **Timestamp (s)** · `FLOAT` — Decimal number
- **Frame Number** · `INT` — Whole number
- **Width** · `INT` — Whole number
- **Height** · `INT` — Whole number

## Reference

- Ports: `execute` (`haywire-core:type:EXEC`), `frame` (`haybale-image:type:RGB_IMAGE`), `info_display` (`haywire-core:type:STRING`), `frame_ready` (`haywire-core:type:EXEC`), `frame_pass` (`haybale-image:type:RGB_IMAGE`), `timestamp` (`haywire-core:type:FLOAT`), `frame_number` (`haywire-core:type:INT`), `width` (`haywire-core:type:INT`), `height` (`haywire-core:type:INT`)
