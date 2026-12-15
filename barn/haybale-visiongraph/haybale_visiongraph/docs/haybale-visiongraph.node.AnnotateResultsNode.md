# Annotate Results

Draw estimator results (boxes / masks / poses) onto a frame

Overlay pooled vision results onto a frame.

Inputs:
    execute: Control flow in.
    result: Pooled result lists (any mix of VISION_RESULT subtypes).
    frame: The image to draw on.

Settings (``style``):
    min_score / show_info: seeded to config ports — the node's default face.
    show_bounding_box / marker_size / stroke_width / use_class_color:
        panel-only; promote from the Setting-row menu if you reach for one.

Outputs:
    frame_ready: Control flow out.
    frame: The annotated frame (a copy; inputs are not mutated).

## Inlets

- **Run** · `EXEC` — Signal for controlling execution flow between nodes
- **Results** · `POOLED` — Connect one or more estimator result outlets
- **Frame** · `RGB_IMAGE` — A three-channel picture.

## Config

- **Min Score** · `FLOAT` — Hide results and landmarks below this confidence.
- **Show Info** · `BOOL` — Draw the label / info text next to each result.

## Outlets

- **Frame Ready** · `EXEC` — Signal for controlling execution flow between nodes
- **Annotated** · `RGB_IMAGE` — A three-channel picture.

## Settings

- **Min Score** (style) · default `0.0` — Hide results and landmarks below this confidence.
- **Show Info** (style) · default `True` — Draw the label / info text next to each result.
- **Show Bounding Box** (style) · default `None` — Draw bounding boxes. None keeps each result type's own default (off for landmark/pose, on for segmentation).
- **Marker Size** (style) · default `3` — Landmark marker radius in pixels
- **Stroke Width** (style) · default `2` — Line width for boxes and skeleton connections
- **Colour Masks by Class** (style) · default `True` — Segmentation only: colour each mask by its class instead of by tracking id. Ignored by every other result type.

## Reference

- Ports: `execute` (`haywire-core:type:EXEC`), `result` (`haybale-core:type:POOLED`), `frame` (`haybale-image:type:RGB_IMAGE`), `frame_ready` (`haywire-core:type:EXEC`), `annotated` (`haybale-image:type:RGB_IMAGE`), `style.min_score` (`haywire-core:type:FLOAT`), `style.show_info` (`haywire-core:type:BOOL`)
- Settings: `style.min_score`, `style.show_info`, `style.show_bounding_box`, `style.marker_size`, `style.stroke_width`, `style.use_class_color`
