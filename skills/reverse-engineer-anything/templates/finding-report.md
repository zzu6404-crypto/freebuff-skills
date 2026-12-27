# Reverse-engineering finding report

## Scope (from the authorisation gate)

- **Target(s):** <one artifact, or each version compared, with name and path>
- **Sample identity:** SHA-256 `<digest>`, size `<bytes>` (one line per sample; original and copy digests match: yes/no)
- **Authority:** basis <owned / licensed / sanctioned>, approved by <name>, reference <ticket, contract or email>, date <date>, expiry <date or none>
- **Question(s):** <what the analysis had to answer>
- **Mode:** static | live
- **Live steps (if any):** <session envelope verbatim, approver, time, environment checks passed, teardown and export confirmed>
- **Analyst / host / skill version / date:** <who, where, version, when>
- **Handling:** <how this report may be shared>

## Summary

<Two to four sentences, plain language: what was asked, what was found, how confident.>

## Findings

| # | Question | Observation (tool and version · command · location) | Inference | Evidence type | Confidence | Status | Unknowns / boundary |
|---|---|---|---|---|---|---|---|
| 1 | | | | | | | |

> Observation = what the tool showed, reproducible from the digest + command.
> Inference = what you conclude, marked as such.
> Evidence type = static / live / metadata.
> Confidence: high = two independent signals; medium = one signal; low = a file name or path alone.
> Status = answered / partial / unresolved.

## Tools used

| Tool | Version | Used for |
|---|---|---|
| | | |

## Open questions

<Anything the evidence did not settle, with the boundary of each negative claim.>

## Stop events and scope changes

<Every stop to ask, and every approved scope change, with the approval reference.>

## Secrets and personal data

<Counts only: type, length and location. No prefixes, no raw values.>

## Appendix tables

<Large per-item results (permission-to-code map, SBOM, host list). One row per item.>

## Notes

<Chain of custody for nested payloads, where the evidence is retained, anything a future pass should know. No raw credentials or personal data.>
