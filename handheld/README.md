# T1 handheld · fit model A

[Print the three-page paper model](handheld.pdf) at actual size, single-sided on US Letter. Check each 50 mm bar with a ruler. If the measurement differs, turn off scaling before comparing grips. Use card, scissors and removable tape. This trial is unpowered and can run before any boards arrive.

The first question is whether you can find Stop without looking away from a train. The second is whether the dial hides the display. The alternative face changes only the positions of Stop and direction so the grip comparison stays meaningful.

## Trial

1. Fold the shell on page 1, tape on the back and assemble the raised dial from page 2. Attach a loose cord at the bottom to mimic cable pull. The paper dial is fixed. Trace its rim with your thumb to test reach.
2. Hold the controller as you would at the layout. Find Stop, change direction and find Keep by touch. Repeat five times per hand, alternating which hand goes first. Mark every missed target, grip shift or blocked view. The buttons are flat, so actual switch feel remains untested.
3. Try the right-side Stop overlay on page 3. Repeat without changing the dial position or cord. Reject any placement that causes accidental direction changes when reaching for Stop. If both fail, move the Stop row closer to the dial and repeat before buying panel hardware.
4. Cover the display with each status card. Ask the operator what direction was selected, which command was acknowledged and whether movement is known. If the operator mistakes a command for a measured speed or a confirmed stop, revise the display.

| Face and hand | Stop misses / 5 | Accidental direction touches | Grip shifts | Obscured text or cable issues |
| --- | --- | --- | --- | --- |
| Stop left, left hand | | | | |
| Stop left, right hand | | | | |
| Stop right, left hand | | | | |
| Stop right, right hand | | | | |

## Proposed mechanical layout

Dimensions in millimetres. Measure centres from the upper left corner of the front face, rightward and down. All dimensions are trial envelopes. No holes or PCB footprints are specified.

| Part | Centre x, y | Face envelope | Proposed control |
| --- | --- | --- | --- |
| Display | 35, 27 | 46 × 26 bezel, 32 × 16 visible | Monochrome OLED, 128 × 64 target, dedicated I²C connection |
| Demand | 35, 69 | Ø34 × 14 proud | Detented incremental quadrature encoder, no push action |
| Stop | 18, 108 | Ø20 cap, Ø24 surround | Separate raised momentary button, distinguishable by touch |
| Direction | 51, 108 | 24 × 18 | Recessed two-position maintained rocker, forward above reverse |
| Claim / Keep | 20, 139 and 50, 139 | 22 × 14 each | Two momentary keys. Try a raised rib on Keep for identification. |

The alternate overlay puts Stop at x 52 and direction at x 19. The shell is 70 × 158 × 34, or 48 deep with the knob. The printed display is a target area. Measure the actual module, bezel, connector and mounting tabs together. Keep small function keys off this trial so the operator can judge grip and stopping access first.

**Enclosure study.** Use a removable front panel carrying the controls and a rear tray for the [S3 development kit](../prototype/README.md). Try the board lengthwise with the UART connector toward the bottom. Leave room for the plug, strain relief, reset access and an unobstructed antenna. The bottom cable mark is illustrative. Confirm its actual offset before cutting. At every control, measure face thickness, rear switch or encoder depth, terminals, cable bends, opposing board height and back thickness. Compare that stack with the 34 mm shell. Move the board laterally or increase depth if the stack conflicts. Verify antenna clearance, balance and grip again with real parts. No battery compartment is planned for this version.

## Electrical and firmware boundary

Leave the first radio bench unchanged. After its [isolated checks](../prototype/TRIAL.md), review a separate USB-powered input fixture. Budget six input lines for encoder A/B, Stop, direction, Claim and Keep, plus two for display data and clock. Reserve the UART console. Confirm the actual module, boot pins, onboard peripherals, logic levels, pull-ups and current budget before choosing GPIOs. See [Espressif’s S3 board guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide_v1.1.html). No pin assignment or wiring is approved.

The [pinned Panel and Board interfaces](https://github.com/railruntime/protocol/blob/9a32abb10a69b5286e2c36b5acc5b15136a8f65e/reference/cpp/handheld.hpp) define the software contract. The default simulation uses an in-memory board. Connecting the panel to the wireless diagnostic will require a physical adapter and integration work.

- Sample Stop and reverse as levels. Debounce controls and decode quadrature outside the panel. Sample Stop independently of display updates. A failed input sample or held Stop takes priority. Discard accumulated events on release. Test a stalled display bus and broken inputs explicitly.
- One detent changes demand magnitude by 25 thousandths by default. Turning clockwise increases magnitude in either direction. Reversing under demand requests zero first. A later detent after acknowledgement is required to request the new direction.
- Claim consumes a fresh authenticated offer. Keep requests one renewal when accepted. Consume each press once. Holding either key, rendering the display or reconnecting must never renew or reacquire authority automatically.
- Show signed acknowledged demand in thousandths, the selected direction and the command state. During reversal, the previous positive acknowledgement may remain visible while reverse is selected. On stale, rejected or inhibited status, blank the demand and show the state. Give input faults and Stop priority. The screen has no measured speed or verified standstill field.
- A handheld Stop is a radio request. Decoder supervision and [independent traction cutoff](../POWER_ARCHITECTURE.md) remain separate requirements.

## Rebuild

Run `python3 template.py` in this directory with ReportLab installed. The [editable source](template.py) uses millimetres and generates [handheld.pdf](handheld.pdf). Both are experimental mechanical design sources under [CERN-OHL-W-2.0](../LICENSE). The paper trial has not been physically evaluated.
