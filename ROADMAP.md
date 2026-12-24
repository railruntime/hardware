# Hardware roadmap

## Now — USB radio bench

- [x] Propose a [C3 decoder and S3 handheld pair](prototype/README.md) with separate serial consoles.
- [x] Cross-compile the four diagnostic profiles and [compare the generated image pairs](prototype/BUILD.md).
- [x] Separate the [power domains](POWER_ARCHITECTURE.md) and record open design decisions.
- [x] Draft a [foldable handheld fit model](handheld/README.md) with two Stop positions and display overlays.
- [ ] Compare grip, screen visibility and cable pull with both hands. Record misses and unintended touches before choosing panel hardware.
- [ ] Record the actual board and module markings. Run the [isolated-board trial](prototype/TRIAL.md) and retain redacted observations. Keep motor and rail circuits disconnected.

## Next — Gather physical evidence

- Capture unpowered dimensions, antenna clearance and original wiring for one locomotive. Use a separate [motor record](MOTOR_RECORD.md) for each specimen.
- After the radio trial, review a USB handheld panel with encoder, direction, stop input and display. Verify reset and input fault behavior with simulated demand.
- Complete a [power review](POWER_REVIEW.md) for the proposed regulated DC source. Treat each legacy AC source as a separate investigation. Review a protected dummy-load fixture and independent cutoff before any powered experiment.

## Later — Decide from measurements

Select an input stage, drive method, protection limits and mechanical format only for a characterized combination of source and locomotive. Defer district expansion, a hub PCB and general compatibility claims until the relevant trials are documented.

[Current ecosystem priorities](https://github.com/railruntime/architecture/blob/main/ROADMAP.md)
