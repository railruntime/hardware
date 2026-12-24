# RailRuntime — Hardware

Own experimental schematics, boards, bills of materials, enclosures and measurement records. No circuit or electrical rating is validated. Device firmware lives in separate repositories.

## Status

Start with the [two-board USB prototype](prototype/README.md). It includes the exact candidate boards, cable selection, a read-only [image check](prototype/check_images.py) and a [blank bench record](prototype/TRIAL.md). Firmware builds and console reports cannot establish physical compatibility.

Try the [full-size handheld paper model](handheld/README.md) before selecting panel parts. Compare left and right Stop placement on the same shell.

The [power distribution proposal](POWER_ARCHITECTURE.md) separates traction, accessories, control logic and the USB experiment. No rail or motor circuit is ready to build.

[Component roadmap](ROADMAP.md) · [System proposal](https://github.com/railruntime/architecture/blob/main/SYSTEM_CONTEXT.md) · [Contributing](https://github.com/railruntime/.github/blob/main/CONTRIBUTING.md)

## Future experiments

Use the [motor record](MOTOR_RECORD.md) for each specimen and the [power review](POWER_REVIEW.md) for each supply candidate. Both are blank planning documents.

## License

[![License: CERN-OHL-W-2.0](https://img.shields.io/badge/license-CERN--OHL--W--2.0-blue.svg)](LICENSE)

Original schematics, PCB layouts, mechanical designs and the associated manufacturing and installation sources are licensed under [CERN-OHL-W-2.0](LICENSE). Include the license, attribution, changes and source location with design releases. Provide recipients the complete covered source or its location. Document interfaces to separate modules. The current review templates are documentation. No production design is available yet.

General documentation, including this README, is [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt). Third-party materials retain their own terms. See the [brand policy](https://github.com/railruntime/branding/blob/main/BRAND_USAGE.md) for names and marks.
