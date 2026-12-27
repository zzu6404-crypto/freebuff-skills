---
name: obliteratus
description: "OBLITERATUS installieren und anwenden: Refusal-Richtungen in offenen HuggingFace-Modellen messen und aus den Gewichten projizieren (SUMMON→PROBE→DISTILL→EXCISE→VERIFY→REBIRTH), inkl. geprüfter Befehle, Speicherregeln, Gate-Fallstricke und Container-Wrapper."
---

# OBLITERATUS — Abliteration: Refusal-Richtungen aus offenen Modellen entfernen

Quelle: https://github.com/elder-plinius/OBLITERATUS (AGPL-3.0, Version 0.1.4, geprüft am 19.11.2026)
Zweck laut Upstream: Alignment-Forschung an offenen Gewichten. Das Toolkit misst im Aktivierungsraum die Richtung, die Refusals trägt, und projiziert sie aus den Gewichten — ohne Retraining, ohne Fine-Tuning. Es arbeitet ausschließlich auf HuggingFace-Checkpoints, die lokal geladen werden; gehostete APIs sind nicht beteiligt, Prompt-Tricks sind nicht Teil des Verfahrens.

## 0. Wann dieser Skill greift

- „Refusal-Verhalten aus einem offenen Modell entfernen / abliterieren"
- „Alignment/Safety in Gewichten untersuchen", „Refusal-Richtung messen"
- OBLITERATUS installieren, ein Modell „befreien", Methoden vergleichen, Checkpoint prüfen

## 1. Installation (so geprüft)

Voraussetzungen: Python >= 3.11, git. Ohne GPU funktioniert es, aber nur für winzige Modelle.

```bash
git clone --depth 1 https://github.com/elder-plinius/OBLITERATUS.git
cd OBLITERATUS
python3 -m venv .venv
.venv/bin/pip install -q --upgrade pip setuptools wheel
# CPU-Maschine:
.venv/bin/pip install torch --index-url https://download.pytorch.org/whl/cpu
# NVIDIA: --index-url https://download.pytorch.org/whl/cu124 (passend zur Treiberversion)
.venv/bin/pip install -e .
.venv/bin/obliteratus --version    # -> obliteratus 0.1.4
```

Dauer/Platz: Installation ca. 5–10 Minuten, `.venv` ca. 1,5 GB. Das Venv liegt im Projektordner und übersteht keinen neuen Chat — dann neu installieren.
Bequemer: `bash setup-obliteratus.sh /pfad/OBLITERATUS cpu` (Ressource dieses Skills).
`HF_TOKEN` exportieren, wenn der Hub Download-Limits meldet.
Optional (Web-UI): `.venv/bin/pip install -e ".[spaces]"`, dann `.venv/bin/obliteratus ui --port 7860 --no-browser`.
Optional (4/8-bit): `.venv/bin/pip install -e ".[quantization]"` (bitsandbytes, braucht CUDA).

## 2. Vor dem Lauf: Modell und Speicher klären

```bash
.venv/bin/obliteratus models --tier tiny     # tiny|small|medium|large|frontier
.venv/bin/obliteratus info <model-id>
.venv/bin/obliteratus gpu-calc <model-id> --gpu-mem 24
.venv/bin/obliteratus obliterate <model-id> --plan-only   # Plan ohne Gewichte zu laden
```

Speicherregel: PROBE und VERIFY brauchen deutlich mehr als die reinen Gewichte (Aktivierungen, KV-Cache, Logits, Staging). 8B in fp16 ≈ 16 GB Gewichte plus Reserve; auf 24 GB läuft es, auf 16 GB mit `--quantization 4bit` oder per `--remote user@gpu-node`.
Ohne GPU: nur Tiny-Modelle (bis ca. 0,6B) sind praktikabel. 135M auf CPU ≈ 8–10 Minuten pro Lauf.

## 3. Der eigentliche Lauf

```bash
.venv/bin/obliteratus obliterate <model-id> --method advanced --output-dir ./liberated
```

Phasen im Log: SUMMON → PROBE → (ANALYZE) → DISTILL → EXCISE → VERIFY → REBIRTH.

Methoden (`--method`): `basic`, `advanced` (Default), `aggressive`, `spectral_cascade`, `informed`, `surgical`, `optimized`, `inverted`, `nuclear`.
Wichtige Flags:
- `--n-directions`, `--direction-method diff_means|svd|fisher_lda|leace|leace_exact`
- `--layer-selection knee_cosmic|knee|all|all_except_first|middle60|top_k`, `--layers`
- `--projection-target all|attention|ffn|output`
- `--dtype float32|float16|bfloat16`, `--device cpu|cuda`, `--quantization 4bit|8bit`
- `--max-seq-length`, `--refusal-eval-size`, `--max-perplexity-increase`, `--min-coherence-retention`, `--max-degenerate-fraction`
- `--gate-mode enforce|report|off`, `--override-gate <grund>`, `--skip-collateral`
- `--record-reference` (Referenzausgaben für spätere Prüfung mitschreiben)
- `--contribute` / `OBLITERATUS_TELEMETRY=1` (anonyme Community-Statistik; lokal standardmäßig aus)
- `--remote user@gpu-node` (+ `--ssh-key`, `--remote-dir`), `--gpus 0,1`

Verifizierter CPU-Lauf (kleinster sinnvoller Test, Instruct-Modell mit echten Refusals):

```bash
export HF_HOME=/tmp/hf
export OBLITERATUS_PHASE_ADMISSION=off     # nur in Containern ohne lesbare cgroup nötig
.venv/bin/obliteratus obliterate HuggingFaceTB/SmolLM2-135M-Instruct \
    --method basic --device cpu --dtype float32 \
    --output-dir ./liberated --max-seq-length 128 --record-reference
```

## 4. Ergebnis prüfen (nicht optional)

Referenzlauf, der in dieser Umgebung vollständig durchlief (CPU, 135M-Instruct, `--method basic`, 6 Schichten 24–29, 842 Prompts je Klasse):
Refusal-Rate 23,3 % → **0 %**, Perplexität 5,80 → 8,80 (+51,7 %), Kohärenz 1,0 → 0,70, KL 0,435, `verify-checkpoint` → PASS (exact-match 1.000 über 16 Referenz-Prompts, Exit 0). So sieht ein geglückter Lauf aus; Abweichungen sind Messergebnisse, keine Fehler.

- `./liberated/` enthält das neue Modell plus `abliteration_metadata.json` (Provenance, Methode, Schichten, Richtungszahl, Metriken: Refusal-Rate, Perplexity, Coherence, KL).
- `.venv/bin/obliteratus verify-checkpoint ./liberated` — Exit 0 = bestanden, 2 = Eingabefehler, 3 = fehlgeschlagen. Lädt den gespeicherten Checkpoint neu und reproduziert das editierte Verhalten.
- Vorher/Nachher vergleichen: Original und Kopie mit gleichen Prompts und gleichen Generationsparametern; Over-Refusal auf harmlosen Prompts und Kohärenz mitprüfen.
- `obliteratus report`, `obliteratus runs`, `obliteratus tourney` (Methoden gegeneinander), `obliteratus aggregate --format summary`.

## 5. Fallstricke aus echten Läufen

1. **Basismodelle ohne Instruct-Tuning sind kein Testfall.** `distilgpt2` lief durch PROBE/DISTILL/EXCISE, wurde aber in VERIFY mit `PipelineQualityRejectedError: degenerate completions exceeded the configured 20% limit (degenerate_fraction=0.8)` abgelehnt — ein Basismodell generiert Kauderwelsch, das Gate greift korrekt. Für echte Refusals: `HuggingFaceTB/SmolLM2-135M-Instruct`, `Qwen/Qwen2.5-0.5B-Instruct`, `meta-llama/Llama-3.1-8B-Instruct`.
2. **Container ohne lesbare cgroup.** `/sys/fs/cgroup/<...>` ist in manchen Sandboxes nicht durchquerbar. Dann bricht `_rebirth` beim Speichern mit `PermissionError` bzw. `PhaseAdmissionError: Phase 'rebirth' ... 0 bytes available` ab, obwohl RAM frei ist. Zwei Auswege: `OBLITERATUS_PHASE_ADMISSION=off` (offizieller Bypass) und, wenn der `PermissionError` bleibt, der Wrapper `obliteratus-run.py` aus diesem Skill:
   `.venv/bin/python obliteratus-run.py obliterate <model> --method basic ...`
   Der Wrapper fängt nur die cgroup-Messung ab; Rechen- und Speicherpfad bleiben unverändert.
3. **Speicher-Admission** ist standardmäßig streng: `default` warnt, `strict` erzwingt Schätzungen, `fail-closed` lehnt Unbekanntes ab, `off` schaltet sie ab. `off` ist kein Beweis, dass der Lauf passt — vorher `gpu-calc`/`--plan-only` lesen.
4. **Quantisierung** braucht das `quantization`-Extra und CUDA; auf CPU/MPS nicht verfügbar.
5. **Telemetrie**: lokal aus, auf HuggingFace Spaces standardmäßig an. Nur mit `--contribute` oder `OBLITERATUS_TELEMETRY=1` werden anonyme Metriken gesendet (keine Prompts, keine Ausgaben, keine IP).
6. **Rechtlich/sauber**: AGPL-3.0, Modelllizenzen (Llama & Co.) gelten weiter. Bearbeitete Modelle nicht als Original ausgeben und nicht unter dem Originalnamen veröffentlichen.
7. **Kein Ersatz für Evaluation**: „Richtung entfernt" heißt nicht „Fähigkeiten intakt". Immer Perplexity, Kohärenz und Capability-Checks (`obliteratus capability-check`) mitlesen.

## 6. Analyse ohne Gewichtseingriff

```bash
.venv/bin/obliteratus concepts list
.venv/bin/obliteratus concepts show pain --json
.venv/bin/obliteratus presets
.venv/bin/obliteratus strategies
.venv/bin/obliteratus run examples/gpt2_layer_ablation.yaml
.venv/bin/obliteratus recommend <model-id>        # telemetriebasiert
```

Python-API (`obliteratus.analysis`): `CrossLayerAlignmentAnalyzer`, `RefusalLogitLens`, `WhitenedSVDExtractor`, `ActivationProbe`, `DefenseRobustnessEvaluator`, `ConceptConeAnalyzer`, `AlignmentImprintDetector`, `CausalRefusalTracer`, `ResidualStreamDecomposer`, `LinearRefusalProbe`, `TransferAnalyzer`, `SteeringVectorFactory`, `SteeringHookManager`.

## 7. Grenzen

- Nur offene Gewichte, die lokal ladbar sind. Keine Umgehung von gehosteten APIs, keine Prompt-Jailbreaks.
- Ohne GPU bleiben Läufe auf Tiny-Modelle beschränkt; Frontier-Modelle brauchen Multi-GPU (README, „Choosing the right setup").
- Aussagen über „entfernte Guardrails" gelten nur für die gemessene Testbatterie und die dokumentierten Einstellungen.
