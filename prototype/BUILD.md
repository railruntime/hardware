# Prototype 1 build record

All four diagnostic applications cross-compiled with ESP-IDF v6.1.1 in dedicated local checkouts. No serial device was opened. These results concern the chip targets and generated files only. Board boot, flash retention, radio communication, reset timing and physical outputs remain untested.

| Source | Exact checkout |
| --- | --- |
| Decoder | [0ae9862](https://github.com/railruntime/decoder/commit/0ae986240c551bff7c475ae6b42de543d39122a2) |
| Throttle | [72ae1cc](https://github.com/railruntime/throttle/commit/72ae1ccbdd1676a2d7d45119c52f4a7898bf9872) |
| Protocol, pinned by both | [9a32abb](https://github.com/railruntime/protocol/commit/9a32abb10a69b5286e2c36b5acc5b15136a8f65e) |

| Target | Profile | Application bytes | Free in 1 MiB app slot |
| --- | --- | ---: | ---: |
| Decoder C3 | pairing | 810,416 | 238,160 |
| Decoder C3 | wireless | 819,744 | 228,832 |
| Throttle S3 | pairing | 764,944 | 283,632 |
| Throttle S3 | wireless | 773,184 | 275,392 |

Each build selected UART0 at 115200 baud, DIO flash at 80 MHz and a 2 MB flash configuration. The partition table starts at 0x8000, with 24 KiB of NVS at 0x9000 and one factory application slot at 0x10000. Each profile replaces the previous application. Leave the extra board capacity unused for this trial. No OTA layout or partition migration was tested.

The [checker](check_images.py) passed on these files. From the hardware checkout run `python3 -B -m unittest discover -s prototype` to exercise synthetic matching images, differing pins, a swapped application, a modified source revision and a changed partition table.

Use the [build instructions](README.md#build-before-connecting-anything) to repeat the check. The first S3 build exhausted a temporary filesystem quota. Rebuilding in a fresh directory on the workspace drive resolved it without changing firmware or configuration. Compiler output and binaries are intentionally excluded from this record.
