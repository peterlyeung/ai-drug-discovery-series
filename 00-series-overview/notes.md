# 00 — Series Overview: Why AI in Drug Discovery, Why Now

## The problem this series explains

Traditional drug discovery: ~10-15 years from target to approved drug,
commonly cited cost $1-2B+ per approved drug, and a high attrition rate —
most candidates that enter the pipeline never reach approval, with failure
concentrated in the expensive late (clinical) stages. AI is being applied
across nearly every stage of that pipeline with the explicit goal of
compressing timelines and, more importantly, failing faster/cheaper on bad
candidates instead of discovering they don't work in an expensive Phase III
trial.

## What's genuinely new as of 2026 (not just hype)

- **AlphaFold 3** (open-sourced Nov 2024) is now the standard baseline for
  protein structure prediction, and **Isomorphic Labs' IsoDDE** (Feb 2026)
  more than doubles AF3's accuracy on protein-ligand generalization —
  predicting binding affinity and novel binding pockets from sequence alone.
- **Insilico Medicine's rentosertib** posted positive Phase IIa results
  (Nature Medicine, June 2025) — the first clinical proof-of-concept for a
  drug where *both* the target and the molecule were AI-discovered/designed.
  This is the single most concrete "does this actually work" data point in
  the field right now.
- Money has followed: Isomorphic Labs raised a $2.1B Series B in 2026;
  Insilico IPO'd on the Hong Kong Stock Exchange (Dec 2025, ~$292M, the
  largest HK biotech IPO of 2025); Xaira launched with $1B in 2024.
- Regulators are moving too: the FDA and EMA jointly published "Good AI
  Practice" guiding principles on 2026-01-14 — the first coordinated US/EU
  regulatory stance on AI in drug development.

## Glossary (terms used throughout the series)

- **Target identification** — finding the specific gene/protein/pathway a
  drug should act on.
- **Virtual screening** — computationally scoring large compound libraries
  for likely binding to a target, before any wet-lab testing.
- **De novo design** — generating novel molecules from scratch (not
  screening an existing library) with desired properties.
- **ADMET** — Absorption, Distribution, Metabolism, Excretion, Toxicity —
  the pharmacokinetic/safety properties that determine whether a
  good-binding molecule is actually usable as a drug.
- **Biomarker** — a measurable indicator (genomic, imaging, phenotypic) used
  to select or stratify patients likely to respond to a treatment.
- **Phase I/II/III trials** — human trial stages: safety (I), efficacy
  signal (II), large-scale confirmatory (III) — Phase III is the expensive,
  high-stakes stage most drugs fail at.

## Series roadmap

1. **The AI-augmented pipeline** — a map of where AI plugs in, stage by stage
2. **Protein structure & molecule design** — the technical core (AlphaFold 3,
   IsoDDE, ESM3, generative chemistry)
3. **Clinical trials & regulation** — AI trial optimization + the new
   FDA/EMA joint guidance
4. **Who's building this** — the company landscape and what's actually
   produced clinical results
5. **Limits & what to watch** — the wet-lab bottleneck, generalization gap,
   and why 2026's Phase III readouts are the real test

## Source index (used across this series)

- Isomorphic Labs Drug Design Engine: https://www.isomorphiclabs.com/articles/the-isomorphic-labs-drug-design-engine-unlocks-a-new-frontier
- Isomorphic Labs $2.1B raise (Forbes): https://www.forbes.com/sites/amyfeldman/2026/05/13/isomorphic-labs-21-billion-fundraise-is-the-biggest-bet-yet-on-ai-drug-discovery/
- Insilico Medicine 2025 annual results: https://insilico.com/news/ohz9ozx0t1-insilico-medicine-announces-2025-annual
- Insilico Medicine HKEX IPO: https://www.ddw-online.com/insilico-medicine-becomes-2025s-largest-hong-kong-biotech-ipo-39723-202601/
- FDA: Artificial Intelligence for Drug Development: https://www.fda.gov/about-fda/center-drug-evaluation-and-research-cder/artificial-intelligence-drug-development
- Drug Target Review — "2026: the year AI stops being optional": https://www.drugtargetreview.com/2026-the-year-ai-stops-being-optional-in-drug-discovery/682243.article

## Video hook idea

Open with the traditional pipeline's brutal numbers (10-15 years, $1-2B+,
high attrition) next to rentosertib's timeline — the first concrete example
of AI compressing that. That contrast is the whole pitch for the series in
one shot.
