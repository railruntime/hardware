# Decoder input power review

Status — proposed evidence checklist. No input range or component rating is approved. Keep separate records for the reference DC supply and each candidate AC source.

| Question | Evidence needed before choosing a circuit |
|---|---|
| What reaches the decoder? | Source model, waveform, loaded and unloaded readings, AC RMS and peak, DC polarity, transient captures and measurement uncertainty |
| What reaches each rail? | Candidate rectifier losses, regulator input envelope, motor and logic current budgets, ripple and thermal estimates |
| What happens during interruption? | Logic reset threshold, hold-up behavior, isolation from the motor supply and output state through reset |
| What limits fault energy? | District protection, independent cutoff, inrush and overcurrent response, component limits and unresolved failure modes |
| What supports the motor load? | [Specimen evidence](MOTOR_RECORD.md), startup demand, heating and load assumptions |

Record source references, design revision, unresolved margins and reviewer disposition for each row. Separate calculated bounds from measured peaks. Do not infer a supported rating from a nominal transformer label. Resolve missing protection limits before planning powered trials.
