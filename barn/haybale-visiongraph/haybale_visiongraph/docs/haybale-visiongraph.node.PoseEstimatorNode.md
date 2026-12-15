# Pose Estimator

Estimate human body pose (named joints + skeleton) per person

Human-pose family node — outlets ``POSE_RESULT``.

## Inlets

- **Run** · `EXEC` — Signal for controlling execution flow between nodes
- **Frame** · `RGB_IMAGE` — A three-channel picture.
- **Model** · `MODEL_REF` — Which backend + weights to run. Changing this reloads the model.

## Config

- **Status** · `STRING` — Text data
- **Min Score** · `FLOAT` — Minimum confidence. Applied natively by the estimator, so it can go BELOW the backend's own default. MediaPipe consumes this when the model is built, so changing it there reloads the model.

## Outlets

- **Result Ready** · `EXEC` — Signal for controlling execution flow between nodes
- **Result** · `POSE_RESULT` — Human pose: landmarks with named joints and skeleton connections
- **Count** · `INT` — Whole number

## Settings

- **Min Score** (inference) · default `0.3` — Minimum confidence. Applied natively by the estimator, so it can go BELOW the backend's own default. MediaPipe consumes this when the model is built, so changing it there reloads the model.
- **Overlay Colour** (overlay) · default `''` — Colour the Annotate node draws these results in. Empty keeps visiongraph's automatic per-tracking-id palette. Segmentation masks ignore this.
- **Max Poses** (mediapipe) · default `1` — How many people to track. Applied when the model is built.
- **Min Presence Confidence** (mediapipe) · default `0.5` — Applied when the model is built.
- **Min Tracking Confidence** (mediapipe) · default `0.5` — Applied when the model is built.
- **Static Image Mode** (mediapipe) · default `False` — Treat every frame as unrelated (no temporal tracking). Applied when the model is built.
- **Output Segmentation Masks** (mediapipe) · default `True` — Applied when the model is built.
- **Multi Pose** (movenet) · default `False` — Detect several people rather than one.
- **Apply NMS** (nms) · default `True` — Suppress overlapping detections.
- **NMS Score Threshold** (nms) · default `0.3` — Confidence floor used INSIDE non-maximum suppression. Distinct from Min Score.
- **IoU Threshold** (nms) · default `0.3` — Overlap above which the lower-scoring box is dropped.
- **Eta** (nms) · default `None` — Adaptive NMS threshold coefficient. None disables it.
- **Top K** (nms) · default `None` — Keep at most this many detections. None disables it.
- **Batch Mode** (nms) · default `'Auto'` — How NMS is applied across classes.
- **Inference Device** (openvino) · default `'AUTO'` — OpenVINO device. Applied when the model is built — changing it reloads.

## Reference

- Ports: `execute` (`haywire-core:type:EXEC`), `frame` (`haybale-image:type:RGB_IMAGE`), `model` (`haybale-models:type:MODEL_REF`), `status` (`haywire-core:type:STRING`), `result_ready` (`haywire-core:type:EXEC`), `result` (`haybale-visiongraph:type:POSE_RESULT`), `count` (`haywire-core:type:INT`), `inference.min_score` (`haywire-core:type:FLOAT`)
- Settings: `inference.min_score`, `overlay.color`, `mediapipe.max_num_poses`, `mediapipe.min_pose_presence_confidence`, `mediapipe.min_tracking_confidence`, `mediapipe.static_image_mode`, `mediapipe.output_segmentation_masks`, `movenet.multi_pose`, `nms.enabled`, `nms.score_threshold`, `nms.nms_threshold`, `nms.eta`, `nms.top_k`, `nms.batch_mode`, `openvino.device`
