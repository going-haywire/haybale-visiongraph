# Multiframe Callback

Subscription for multi-frame streams

Subscription value: callback name + which streams the subscriber requires.

Attributes:
    name: Callback event name used for dispatch routing.
    rgb: Subscriber wants the colour stream.
    depth: Subscriber wants the depth stream.
    ir: Subscriber wants the infrared stream.

## Reference

- wire_type: `haywire-core:wire:CallbackWire`
- color: `#ff3c00`
