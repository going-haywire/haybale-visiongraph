# Detection Result

Object detections: bounding box, class, score (and tracking id)

``ResultList[ObjectDetectionResult]`` — each result carries a bounding box,
class id/name, confidence score, and a (post-tracking) tracking id.

## Reference

- wire_type: `haywire-core:wire:DataWire`
- default: `{'results': []}`
- color: `#f57c00`
- parents: `['haybale-visiongraph:type:VISION_RESULT']`
