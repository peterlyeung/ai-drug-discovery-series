# 02 — Protein Structure & Molecule Design

## Why this is the technical core of the series

If episode 01 was the map, this is the two stages that generated almost
all of the field's actual scientific breakthroughs: seeing a target's shape,
and designing something new to fit it.

## Protein structure prediction

- **AlphaFold 3** (open-sourced Nov 2024) is the standard baseline —
  predicts not just single protein structures but complexes: protein-ligand,
  protein-protein, protein-nucleic acid.
- **Isomorphic Labs' IsoDDE** (Drug Design Engine, released Feb 2026) more
  than doubles AF3's accuracy on protein-ligand *generalization* benchmarks
  — the harder, more realistic test of predicting binding to targets/ligands
  unlike anything in the training data. It also predicts binding affinity
  and can find novel *cryptic* binding pockets (binding sites not visible in
  a protein's resting-state structure) from sequence alone.
- Known limitation: documented "hallucinations" in AlphaFold3 specifically
  for intrinsically disordered protein regions (IDRs) — a reminder that
  structure prediction isn't a solved problem everywhere, just dramatically
  better than before in the well-studied cases.

## Protein/sequence design

- **ESM3** (EvolutionaryScale) — a generative, "all-to-all" model that
  works across sequence, structure, and function simultaneously (not just
  predicting structure from sequence, but generating new sequences for a
  desired structure/function). It produced **esmGFP**, a novel fluorescent
  protein not found in nature — a concrete demonstration that these models
  can generate genuinely new, functional biology, not just predict existing
  biology.

## Small-molecule generative design

- Generative models (diffusion-based, transformer-based) design novel small
  molecules from scratch with target binding + drug-like properties as
  design constraints, rather than screening a fixed library of
  already-known compounds. This is the mechanism behind rentosertib
  (episode 04) — an AI-designed molecule for an AI-discovered target.

## Biologics / antibody design — a parallel track

Distinct from small molecules: designing antibodies and other protein-based
therapeutics computationally.

- **Chai-2 / Chai-3** (Chai Discovery) — partnered with Eli Lilly (Jan 2026)
  and licensed to Pfizer for next-gen antibody design.
- **Generate Biomedicines**, **Absci** — Absci's AI-designed antibody
  ABS-101 is now dosing patients in Phase 1.

## Software people actually use day to day

Schrödinger's platform (Glide for docking, QikProp, AutoQSAR, plus a new
2026 Predictive Toxicology Solution) is reportedly used by all top-20 pharma
companies — worth naming because it's the unglamorous, already-deployed-
at-scale counterpart to the flashier generative-model headlines.

## Video hook idea

Side-by-side: a wall of chemical structures from a traditional screening
library (searching for a needle in an existing haystack) vs. a single
generated molecule appearing from nothing (designing the needle itself) —
that's the visual difference between screening and de novo design in one
frame.

## Sources

- Isomorphic Labs Drug Design Engine: https://www.isomorphiclabs.com/articles/the-isomorphic-labs-drug-design-engine-unlocks-a-new-frontier
- IsoDDE vs AlphaFold 3 comparison: https://philippdubach.com/posts/ai-can-now-design-drugs-in-seconds-we-still-cant-tell-you-if-they-work./
- AlphaFold 3 specs/benchmarks (2026): https://ucstrategies.com/news/alphafold-3-structure-prediction-specs-benchmarks-access-2026/
- Hallucinations in AlphaFold3 for IDRs: https://arxiv.org/pdf/2510.15939
- EvolutionaryScale ESM3 release: https://www.evolutionaryscale.ai/blog/esm3-release
- Chai Discovery & Eli Lilly partnership: https://intuitionlabs.ai/articles/ai-biologics-design-chai-discovery-eli-lilly
- Pfizer licenses Chai Discovery platform: https://allsci.com/news/licensing-deals/pfizer-signs-up-to-access-chai-discoverys-generative-ai-platform-for-next-gen-antibody-design/
- ADMET prediction software compared: https://intuitionlabs.ai/articles/admet-prediction-software-compared
