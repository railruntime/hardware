# Prototype 1 · Two USB boards

**Proposal for the first physical bench.** Test a handheld and a decoder with no server or hub running. The decoder changes a number in memory. Leave every GPIO header empty. No train, track supply, driver, battery, accessory supply or external antenna is part of this build.

## Parts to source

| Qty | Role | Exact candidate | Why this one |
| ---: | --- | --- | --- |
| 1 | Decoder · D1 | [Espressif ESP32-C3-DevKitM-1-N4X](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c3/esp32-c3-devkitm-1/user_guide.html) | C3 target, 4 MB flash, PCB antenna and a documented USB-to-UART path. The board stays on the bench. |
| 1 | Handheld · T1 | [Espressif ESP32-S3-DevKitC-1-N16R8 v1.1](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide_v1.1.html) | S3 target, PCB antenna, 16 MB flash and 8 MB PSRAM. Leaves room to evaluate a display later. |
| 2 | Console and power | USB data cables with Micro-B device ends for these exact boards | Match the host end to the computer. Check actual board photos and connector revisions before ordering. |
| 1 | Existing bench computer | Two usable USB data ports, two serial consoles and ESP-IDF 6.1.1 | Label each cable and board. Keep each port associated with its logical role rather than a transient port name. |

The manufacturer ordering tables mark the unsuffixed C3 DevKitM-1 and S3 N8 variants end-of-life. Existing boards can be evaluated separately. Two S3 boards would simplify spares but leave the C3 target untested. Defer a C3 SuperMini or custom module until the exact board schematic, console wiring, antenna environment and locomotive measurements are available. The development kit is not a locomotive fit recommendation.

## Connections

```text
Host port 1    ── data + power ── D1 C3 Micro-USB ── decoder console
                                        ⋮
                             ESP-NOW radio, channel 1
                                        ⋮
Host port 2    ── data + power ── T1 S3 USB-to-UART ── handheld console
```

Use the S3 port marked for UART. Leave the S3 native USB port unused. Use one cable per board and no power through header pins. Both boards may share a computer ground. Isolation here means physically disconnected from the railway. The computer only observes and supplies console commands. It has no role in maintaining decoder supervision.

## Build before connecting anything

Use clean sibling Git checkouts named decoder, throttle and protocol in a separate build directory. The application revisions in the [build record](BUILD.md) are the tested source pair. Use the same protocol pin for both. In an activated ESP-IDF 6.1.1 shell, run from the parent of those checkouts. The protocol switch below applies only to the dedicated build copy.

```sh
set -e
pin=$(cat decoder/protocol.rev)
test "$pin" = "$(cat throttle/protocol.rev)"
git -C protocol switch --detach "$pin"
export RAILRUNTIME_PROTOCOL="$PWD/protocol"
for profile in pairing wireless; do
  decoder/test/build.sh esp32c3 "$profile"
  throttle/test/build.sh esp32s3 "$profile"
done
python3 hardware/prototype/check_images.py .
```

The [image checker](check_images.py) reads files only. It checks the target, application name, UART0 console at 115200 baud, embedded revision strings and matching flash settings and partition tables between profiles for each endpoint. It cannot identify a connected board, verify authenticity or guarantee that enrollment survives an update. Keep the generated files local.

## First run

1. Copy the [trial record](TRIAL.md). Compare labels with the manufacturer guides and note the module, PCB revision and connector. Stop if the hardware differs. Identify each serial port with one board at a time.
2. Start with the pairing profile on both boards. Follow the [firmware checks](https://github.com/railruntime/protocol/blob/9a32abb10a69b5286e2c36b5acc5b15136a8f65e/FIRMWARE.md) and [pairing workflow](https://github.com/railruntime/protocol/blob/9a32abb10a69b5286e2c36b5acc5b15136a8f65e/PAIRING.md). Match the running role, target, profile and both revisions on each console before enrollment. Check identity and fresh verification after independent resets.
3. Preserve the paired storage when switching to wireless. Follow the [wireless exercise](https://github.com/railruntime/protocol/blob/9a32abb10a69b5286e2c36b5acc5b15136a8f65e/WIRELESS.md). Check the decoder console directly for zero demand, loss of supervision and restart inhibition. The diagnostic timeout is not a proposed motor stopping time.
4. Test revocation last. Keep peer keys and raw provisioning traffic private. Record failures and retain the original observations before repeating any case.

A pass supports the next **unpowered** experiment, a handheld input panel using the [existing control interface](https://github.com/railruntime/throttle/blob/main/main/board.hpp). Reserve separate inputs for local stop, direction and encoder, and evaluate a display on a separate bus. Leave GPIO numbers open until the PCB revision and module are confirmed. The S3 guide reserves GPIO35–37 on octal-memory modules. A handheld stop request cannot replace an independent track cutoff.
