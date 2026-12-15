# Object Detector

Detect objects in a frame (bounding box + class + score)

Object detection family node — outlets ``DETECTION_RESULT``.

## Inlets

- **Run** · `EXEC` — Signal for controlling execution flow between nodes
- **Frame** · `RGB_IMAGE` — A three-channel picture.
- **Model** · `MODEL_REF` — Which backend + weights to run. Changing this reloads the model.

## Config

- **Status** · `STRING` — Text data
- **Min Score** · `FLOAT` — Minimum confidence. Applied natively by the estimator, so it can go BELOW the backend's own default. MediaPipe consumes this when the model is built, so changing it there reloads the model.

## Outlets

- **Result Ready** · `EXEC` — Signal for controlling execution flow between nodes
- **Result** · `DETECTION_RESULT` — Object detections: bounding box, class, score (and tracking id)
- **Count** · `INT` — Whole number

## Settings

- **Min Score** (inference) · default `0.3` — Minimum confidence. Applied natively by the estimator, so it can go BELOW the backend's own default. MediaPipe consumes this when the model is built, so changing it there reloads the model.
- **Overlay Colour** (overlay) · default `''` — Colour the Annotate node draws these results in. Empty keeps visiongraph's automatic per-tracking-id palette. Segmentation masks ignore this.
- **Apply NMS** (nms) · default `True` — Suppress overlapping detections.
- **NMS Score Threshold** (nms) · default `0.3` — Confidence floor used INSIDE non-maximum suppression. Distinct from Min Score.
- **IoU Threshold** (nms) · default `0.3` — Overlap above which the lower-scoring box is dropped.
- **Eta** (nms) · default `None` — Adaptive NMS threshold coefficient. None disables it.
- **Top K** (nms) · default `None` — Keep at most this many detections. None disables it.
- **Batch Mode** (nms) · default `'Auto'` — How NMS is applied across classes.
- **Inference Device** (openvino) · default `'AUTO'` — OpenVINO device. Applied when the model is built — changing it reloads.

## Reference

- Ports: `execute` (`haywire-core:type:EXEC`), `frame` (`haybale-image:type:RGB_IMAGE`), `model` (`haybale-models:type:MODEL_REF`), `status` (`haywire-core:type:STRING`), `result_ready` (`haywire-core:type:EXEC`), `result` (`haybale-visiongraph:type:DETECTION_RESULT`), `count` (`haywire-core:type:INT`), `inference.min_score` (`haywire-core:type:FLOAT`)
- Settings: `inference.min_score`, `overlay.color`, `nms.enabled`, `nms.score_threshold`, `nms.nms_threshold`, `nms.eta`, `nms.top_k`, `nms.batch_mode`, `openvino.device`
