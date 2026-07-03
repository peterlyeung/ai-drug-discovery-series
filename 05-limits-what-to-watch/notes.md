# 05 — Limits & What to Watch

## Why this episode matters

Every prior episode has been "here's what AI does and who's doing it." This
one is the honest counterweight — a course that only hypes the field isn't
useful to a life-sciences-literate audience who will immediately spot the
gaps. This episode is what makes episode 04's optimism credible instead of
naive.

## The wet-lab validation bottleneck

AI can generate thousands of candidate molecules; a lab can only physically
synthesize and test tens of them. That mismatch creates real triage risk —
you might be discarding genuinely good candidates simply because the
computational output outpaces validation capacity. Integrating robotics
with AI design (automated/self-driving labs) is one response, but remains
capital-intensive and still early.

## The generalization gap

Models perform impressively on benchmarks resembling their training data,
but struggle outside that distribution — genuinely novel chemical space, or
biologically unusual cases like intrinsically disordered protein regions
(documented "hallucinations" in AlphaFold3 specifically for IDRs, see
episode 02). The uncomfortable question: how much of the reported accuracy
reflects real predictive power on *novel* problems versus interpolating
within already-well-characterized biology?

## Clinical translation is still mostly unproven at scale

Most success stories in this field (episode 04) are preclinical or early
trial (Phase I/IIa) data. **2026 is widely described in industry coverage
as "the year AI stops being optional" and, more importantly, the year
Phase III readouts will start actually answering whether AI-discovered
drugs work at scale** — Phase III is where most drugs of any origin fail,
and it's the stage that actually proves a treatment works in a large,
diverse population. As of this recording, that verdict is still pending
for the current generation of AI-discovered candidates.

## Reproducibility and independent validation

Much of the evidence for AI drug discovery's effectiveness is
company-reported, with limited independent, standardized benchmarking
across platforms. This isn't unique to this field, but it means comparing
"whose AI is better" claims across companies is currently difficult to do
rigorously.

## AI accelerates, it doesn't (yet) independently discover

Autonomous labs and reinforcement-learning-driven experimentation loops
speed up iteration, but haven't independently discovered a validated drug
end-to-end without human-directed biology guiding target selection,
experimental design, and interpretation. The "last mile" from a promising
computational result to an approved medicine still runs through human
scientific judgment.

## What to actually watch for the rest of 2026 and beyond

- Insilico's and others' progression toward Phase III data — the real test
  named above
- Whether the FDA/EMA joint "Good AI Practice" principles (episode 03)
  translate into concrete approval-pathway changes once finalized (Q2 2026)
- Whether independent, cross-platform benchmarking efforts emerge to make
  company claims comparable
- Isomorphic Labs' promised first clinical trial (targeted end of 2026)

## Video hook idea

Close the series the same way episode 00 opened it — the traditional
pipeline's brutal numbers — but this time ask directly on camera: "has AI
actually beaten those numbers yet, at the only stage that counts?" and let
the honest "not yet, but here's what to watch" answer be the actual last
word of the series, not a marketing close.

## Sources

- Drug Target Review — "AI in drug discovery: progress, limits, and what comes next": https://www.drugtargetreview.com/reports/ai-in-drug-discovery-progress-limits-and-what-comes-next/2135549.article
- Drug Target Review — "2026: the year AI stops being optional in drug discovery": https://www.drugtargetreview.com/2026-the-year-ai-stops-being-optional-in-drug-discovery/682243.article
- Hallucinations in AlphaFold3 for intrinsically disordered proteins: https://arxiv.org/pdf/2510.15939
- IsoDDE vs AlphaFold 3 ("we still can't tell you if they work"): https://philippdubach.com/posts/ai-can-now-design-drugs-in-seconds-we-still-cant-tell-you-if-they-work./
