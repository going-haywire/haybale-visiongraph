# Segmentation Result

Instance segmentation: detection plus a per-instance mask

``ResultList[InstanceSegmentationResult]`` — a detection plus a binary mask
for the segmented region.

## Reference

- wire_type: `haywire-core:wire:DataWire`
- default: `{'results': []}`
- color: `#7b1fa2`
- parents: `['haybale-visiongraph:type:DETECTION_RESULT', 'haybale-visiongraph:type:VISION_RESULT']`
