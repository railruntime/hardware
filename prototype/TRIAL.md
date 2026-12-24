# USB radio bench record

Status — unrun. Copy per board pair and firmware revision. Leave every result unrun until observed. Keep private keys, raw enrollment data and personal identifiers outside shared records.

Operator / date / run ID / host OS / ESP-IDF version / log location / time reference

| Evidence | D1 decoder | T1 handheld |
| --- | --- | --- |
| Board SKU, PCB revision, module marking and photo reference | | |
| Cable label, connector and serial port before and after reset | | |
| Pairing image and observed RR VERSION | | |
| Wireless image and observed RR VERSION | | |
| Local identity record reference | | |

Confirm both boards have only USB attached. Record server and hub absent. Stop on unexpected heat, reset loops, storage errors, identity discrepancies or unexpected simulated demand. Preserve evidence and mark dependent cases blocked.

| Case | Observation required | Result, elapsed time and log reference |
| --- | --- | --- |
| Cold boot and pairing | Correct roles, initially unpaired, then reciprocal verification | Unrun |
| Reset each endpoint separately | Identity retained, verification starts false and becomes fresh only with the peer | Unrun |
| Peer absent | Live verification expires on the remaining board | Unrun |
| Wireless startup | No inherited control, inhibited decoder and zero simulated demand | Unrun |
| Claim and change demand | Fresh offer, zero on claim, requested and observed demand recorded separately | Unrun |
| Stop and trip | Local inhibition wins, no restart from a delayed request or clearing a fault alone | Unrun |
| Stop renewing supervision | Log last renewal, decoder inhibition and zero demand with no server | Unrun |
| Reset handheld, then decoder | Record each recovery separately. No previous demand resumes | Unrun |
| Revoke on each side | Check one-sided mismatch first, then neither side paired and no wireless claim | Unrun |

Use the [profile guides](README.md#first-run) for exact console operations. If a console goes silent, mark its output unknown. Log command times and decoder observations separately. Do not infer physical motion, braking, cutoff or radio range from this record.

Reviewer / unresolved differences / repeat conditions / decision about a separate handheld panel trial
