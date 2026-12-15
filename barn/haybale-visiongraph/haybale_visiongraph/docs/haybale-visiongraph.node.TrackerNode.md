# Tracker

Assign stable tracking ids to detections across frames

Frame-to-frame tracker.

Inputs:
    execute: Control flow in (pulse per frame).
    result: The result list to track (typed by ``result_type``).
    backend: Which tracker implementation to use.
    result_type: Which result subtype the inlet/outlet carry.

Outputs:
    tracked_ready: Control flow out.
    tracked: The same results, stamped with tracking ids (typed by ``result_type``).

## Inlets

- **Run** · `EXEC` — Signal for controlling execution flow between nodes
- **Result** · `DETECTION_RESULT` — Object detections: bounding box, class, score (and tracking id)

## Config

- **Status** · `STRING` — Text data
- **Backend** · `CHOICES` — Which tracker implementation to use. Changing this rebuilds the tracker.
- **Result Type** · `CHOICES` — Which result subtype the inlet and outlet carry. Changing this retypes both ports.

## Outlets

- **Tracked Ready** · `EXEC` — Signal for controlling execution flow between nodes
- **Tracked** · `DETECTION_RESULT` — Object detections: bounding box, class, score (and tracking id)

## Settings

- **Backend** (choice) · default `'Flate'` — Which tracker implementation to use. Changing this rebuilds the tracker.
- **Result Type** (choice) · default `'Detection'` — Which result subtype the inlet and outlet carry. Changing this retypes both ports.
- **Max Cost** (flate) · default `0.5` — Largest distance still accepted as a match.
- **Min Alive** (flate) · default `0` — Frames a track must survive before it is reported.
- **Max Lost** (flate) · default `5` — Frames a track may go unseen before it is dropped.
- **Include Stale** (flate) · default `False` — Also report tracks that were not matched this frame.
- **Class Aware** (flate) · default `False` — Only match detections of the same class.
- **Delta Time** (motpy) · default `0.1` — Kalman filter time step. Applied when the tracker is built.
- **Min IoU** (motpy) · default `0.1` — Smallest overlap accepted as a match. Applied when the tracker is built.
- **Multi-match Min IoU** (motpy) · default `1.0` — Above 1.0 disables multi-matching. Applied when the tracker is built.
- **Min Steps Alive** (motpy) · default `-1` — Steps before a track is reported. None leaves it to motpy.
- **Staleness Ratio** (motpy) · default `3.0` — Applied when the tracker is built.
- **Max Staleness** (motpy) · default `12.0` — Applied when the tracker is built.
- **Use Predicted Box** (motpy) · default `False` — Report the Kalman prediction rather than the detection.
- **Enabled** (centroid) · default `True` — When off, detections pass through untracked.
- **Max Lost** (centroid) · default `0` — Frames a track may go unseen. Applied when the tracker is built.

## Reference

- Ports: `execute` (`haywire-core:type:EXEC`), `status` (`haywire-core:type:STRING`), `tracked_ready` (`haywire-core:type:EXEC`), `result` (`haybale-visiongraph:type:DETECTION_RESULT`), `tracked` (`haybale-visiongraph:type:DETECTION_RESULT`), `choice.backend` (`haywire-core:type:CHOICES`), `choice.result_type` (`haywire-core:type:CHOICES`)
- Settings: `choice.backend`, `choice.result_type`, `flate.max_cost`, `flate.min_alive`, `flate.max_lost`, `flate.include_stale`, `flate.class_aware`, `motpy.delta_time`, `motpy.min_iou`, `motpy.multi_match_min_iou`, `motpy.min_steps_alive`, `motpy.max_staleness_to_positive_ratio`, `motpy.max_staleness`, `motpy.use_predicted_bounding_box`, `centroid.enabled`, `centroid.max_lost`
