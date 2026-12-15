# haybale-visiongraph — component index (v0.0.47)

## node
- `haybale-visiongraph:node:AnnotateResultsNode` — Annotate Results — Draw estimator results (boxes / masks / poses) onto a frame  _tags: annotate, draw, overlay, render, result, visualize_
- `haybale-visiongraph:node:FrameEventNode` — Frame Event — Triggered when a camera frame is ready; exposes colour/depth/infrared streams  _tags: 3d, depth, camera, oak, kinect, realsense, frame, event, rgb, ir, image_
- `haybale-visiongraph:node:OakDCameraNode` — OAK-D Camera — Opens an OAK-D depth camera and emits colour/depth/infrared frame callbacks  _tags: oak, oak-d, depthai, luxonis, depth, camera, 3d, stream_
- `haybale-visiongraph:node:ObjectDetectorNode` — Object Detector — Detect objects in a frame (bounding box + class + score)  _tags: object, detection, detector, yolo, deim, ssd, bbox, coco_
- `haybale-visiongraph:node:PoseEstimatorNode` — Pose Estimator — Estimate human body pose (named joints + skeleton) per person  _tags: pose, human, body, skeleton, joints, landmark, mediapipe, movenet_
- `haybale-visiongraph:node:SegmenterNode` — Segmenter — Instance segmentation: detect objects and their pixel masks  _tags: segmentation, instance, mask, yolo, maskrcnn, yolact_
- `haybale-visiongraph:node:TrackerNode` — Tracker — Assign stable tracking ids to detections across frames  _tags: tracker, tracking, track, centroid, flate, motpy, id_
- `haybale-visiongraph:node:ViewFrameNode` — View Frame — Displays information about frames with live preview  _tags: rgb, ir, frame, camera, display, preview, video, stream_
- `haybale-visiongraph:node:WebCameraNode` — Web Camera — Starts a webcam stream and emits frame callbacks  _tags: webcam, camera, video, capture, stream_

## catalog
- `haybale-visiongraph:catalog:deimv2_hgnetv2_n_coco` — DEIMv2-N (COCO) — DEIMv2-N (COCO), as packaged in the visiongraph model repository.
- `haybale-visiongraph:catalog:deimv2_hgnetv2_pico_coco` — DEIMv2-Pico (COCO) — DEIMv2-Pico (COCO), as packaged in the visiongraph model repository.
- `haybale-visiongraph:catalog:instance-segmentation-security-0002-fp32` — Mask R-CNN ResNet50 (FP32) — Mask R-CNN ResNet50 (FP32), as packaged in the visiongraph model repository.
- `haybale-visiongraph:catalog:movenet-multipose-256x320-fp32` — MoveNet MultiPose — MoveNet MultiPose, as packaged in the visiongraph model repository.
- `haybale-visiongraph:catalog:pose_landmarker_full` — MediaPipe Pose (Full) — MediaPipe Pose (Full), as packaged in the visiongraph model repository.
- `haybale-visiongraph:catalog:pose_landmarker_heavy` — MediaPipe Pose (Heavy) — MediaPipe Pose (Heavy), as packaged in the visiongraph model repository.
- `haybale-visiongraph:catalog:pose_landmarker_lite` — MediaPipe Pose (Lite) — MediaPipe Pose (Lite), as packaged in the visiongraph model repository.
- `haybale-visiongraph:catalog:ssdlite_mobilenet_v2_fp32` — SSDLite MobileNetV2 — SSDLite MobileNetV2, as packaged in the visiongraph model repository.
- `haybale-visiongraph:catalog:yolov8m` — YOLOv8-M (COCO) — YOLOv8-M (COCO), as packaged in the visiongraph model repository.
- `haybale-visiongraph:catalog:yolov8n` — YOLOv8-N (COCO) — YOLOv8-N (COCO), as packaged in the visiongraph model repository.
- `haybale-visiongraph:catalog:yolov8n-seg` — YOLOv8-Seg-N (COCO) — YOLOv8-Seg-N (COCO), as packaged in the visiongraph model repository.
- `haybale-visiongraph:catalog:yolov8s` — YOLOv8-S (COCO) — YOLOv8-S (COCO), as packaged in the visiongraph model repository.
- `haybale-visiongraph:catalog:yolov8s-seg` — YOLOv8-Seg-S (COCO) — YOLOv8-Seg-S (COCO), as packaged in the visiongraph model repository.

## type
- `haybale-visiongraph:type:DETECTION_RESULT` — Detection Result — Object detections: bounding box, class, score (and tracking id)
- `haybale-visiongraph:type:LANDMARK_RESULT` — Landmark Result — Landmark detections: a detection plus a set of landmark points
- `haybale-visiongraph:type:MULTIFRAME_CALLBACK` — Multiframe Callback — Subscription for multi-frame streams
- `haybale-visiongraph:type:POSE_RESULT` — Pose Result — Human pose: landmarks with named joints and skeleton connections
- `haybale-visiongraph:type:SEGMENTATION_RESULT` — Segmentation Result — Instance segmentation: detection plus a per-instance mask
- `haybale-visiongraph:type:VISION_RESULT` — Vision Result — A list of estimator results (base type for all result kinds)
