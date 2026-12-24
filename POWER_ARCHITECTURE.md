# Proposed reference power distribution

**Concept review only.** No wiring diagram, supported input rating, fuse size, conductor size or motor circuit has been approved. The [USB prototype](prototype/README.md) has no rail connection. Use this plan to gather evidence before choosing a traction supply or designing a powered fixture.

## Separate the loads

```text
Proposed regulated DC traction source
  └─ independent, manually reset traction cutoff
       ├─ district A protection + current observation → three-rail district A
       └─ future district B protection + observation → three-rail district B

Separate accessory source → protected branches → turnout actuators and lighting
Separate logic source     → hub, detectors and indication
Handheld                  → USB for initial tests

Within each locomotive, subject to separate design review
  track pickup → input protection and conditioning
                   ├─ logic regulation → controller and supervision
                   └─ normally inhibited drive stage → specimen-specific motor
```

Arrows show intended dependencies. Returns, grounding, galvanic isolation and connections across districts are unresolved. In particular, review shared outer rails, locomotive chassis paths, multiple pickups bridging gaps and any accessory or USB return that could bypass the cutoff. Do not connect bench USB and track-powered electronics together under this proposal.

- **Traction.** Begin the design study with one district and the founder's nominal 18 V regulated DC preference. Keep track voltage independent of speed commands. Treat 18 V as a planning assumption only. Evaluate legacy AC transformers separately, including waveform, measured peak and temperature under load. A common AC/DC input stage remains undecided.
- **Protection.** A local physical action must remove traction energy across every district without software, radio or a running hub. A separate deliberate reset must be required. Design for loss of control power and test for unintended backfeed. Per-district protection must act locally even if measurement or reporting fails. Do not assign this job to a current display.
- **Decoder.** Require the motor output to default inhibited during startup, brownout, reset, communication loss or a local fault. Restoration of supply or contact must never replay the previous demand. Investigate logic hold-up separately from motor energy. Require new authorization before motion. Confirm the output electrically in a future reviewed test.
- **Accessories and logic.** Keeping indications powered after traction cutoff may help diagnosis. Show unknown when a detector loses supervision. Do not infer clearance from loss of current, a last-known report or an RFID passage. Determine separately how to disable accessory motion.

## Evidence needed for a powered design review

| Design question | Required record | Decision held open |
| --- | --- | --- |
| What equipment shares the district? | Roster of locomotives, lamps, reversing units, pickups, accessories and original wiring diagrams | Which equipment must be removed or modified before any DC trial |
| How much current is expected? | Per-load continuous current and starting envelopes with durations, simultaneous train scenarios, route lengths and return paths | Supply capacity, branch count, feeder sizing and voltage drop |
| How does a fault clear? | Prospective fault current, source limiting behavior, branch trip curves, interrupt rating, stored energy and worst permitted conductor and connector temperatures | Protection coordination and independent cutoff design |
| What reaches the decoder? | [Power review](POWER_REVIEW.md) for each source, including interruptions, pickup transients, peak voltage and heat | Input conditioning, regulator, isolation and hold-up |
| What motor is installed? | [Motor record](MOTOR_RECORD.md) for the specific locomotive, including original field and armature connections | Reversal topology, current limits, drive stage and control method |

Keep normal load, overlapping starts and fault current as separate cases. For each district sum the simultaneous loads for each case with units and evidence references. Reconcile calculated voltage loss with the physical return path. Unknown values stay unknown. Never choose a fuse solely from the total running current.

## Review sequence

1. Gather unpowered photos, dimensions, markings and original diagrams. Identify all chassis connections. Leave vintage wiring intact.
2. Review a proposed current-limited dummy-load fixture, independent energy removal, measurement method, limits and stop criteria before any energized trial. Verify cutoff behavior with the controller absent, and verify no automatic restart after a fault. A dummy load cannot establish motor compatibility.
3. Review the motor specimen separately before considering a powered motor fixture. Preserve the original series connection as a candidate for study. Do not apply full track voltage directly to an unidentified field winding.
4. Defer rail trials and expansion to more districts until both protection and decoder behavior have independent evidence. Include loss of the server and hub, broken radio contact, brownouts and bridging between districts in the review.

[Digitrax's PM74](https://www.digitrax.com/products/power-management/pm74/) is an example of subdivision and short-circuit management in a different railway power system. It is not a selected DC component or evidence of compatibility.
