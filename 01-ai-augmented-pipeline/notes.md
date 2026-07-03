# 01 — The AI-Augmented Pipeline

## The traditional pipeline, as a baseline

Discovery → preclinical → Phase I → Phase II → Phase III → approval. Each
arrow is where most candidates die, and each stage historically takes
months to years of manual, wet-lab-heavy work. AI's pitch is not "replace
this pipeline" — it's "compress and de-risk each stage."

## Stage by stage: where AI plugs in and why it matters

- **Target identification/validation** — ML mines omics data, electronic
  health records, and scientific literature to find disease-gene/protein
  links and druggable targets faster than manual curation. This is the
  earliest, cheapest place to be right or wrong — get the target wrong and
  everything downstream is wasted.
- **Protein structure prediction** — predicts 3D structure and
  protein-ligand/protein-protein complexes from sequence alone, replacing
  months of X-ray crystallography with minutes of computation. This is the
  single biggest unlock: you can't design a molecule to bind a target you
  can't see the shape of.
- **Virtual screening / molecular docking** — AI scores millions to billions
  of compounds for binding likelihood against a target computationally,
  cutting wet-lab hit-finding from months to days. Instead of physically
  testing every candidate, you rank them first and only synthesize/test the
  promising ones.
- **De novo / generative molecule design** — rather than screening an
  existing library, generative models (diffusion, transformer-based) design
  entirely novel small molecules or biologics (antibodies, proteins) with
  desired binding and drug-like properties from scratch. This is where
  "AI-designed" drugs like rentosertib come from.
- **ADMET prediction** — predicts absorption, distribution, metabolism,
  excretion, and toxicity early, before expensive clinical testing. A
  molecule that binds perfectly but gets destroyed by the liver in minutes,
  or is toxic, is useless — catching that early instead of in a failed
  Phase II trial is the whole point.
- **Biomarker discovery** — identifies patient-stratification signals from
  imaging, genomics, and phenotypic (cellular imaging) data, enabling
  precision-medicine trial design — i.e., finding which patients are
  actually likely to respond, rather than trialing everyone.
- **Clinical trial optimization** — AI/NLP mines EHRs for patient matching
  and recruitment, and simulates trials in silico to optimize eligibility
  criteria, dosing, and adaptive design (covered in depth in episode 03).

## The throughline

Every one of these stages is fundamentally the same move: replace a slow,
expensive, physical experiment with a fast, cheap, computational prediction
— and only spend the slow expensive resource (wet lab, human trial) on the
candidates the model is most confident about. The value isn't that AI is
"smarter" than a chemist — it's throughput and triage.

## Video hook idea

A single animated diagram of the pipeline (discovery → preclinical →
Phase I/II/III → approval) with each AI application stamped onto its stage
as we walk through it — this slide alone functionally *is* the episode's
table of contents and worth revisiting in later episodes as a "you are
here" map.

## Sources

- Drug Target Review — "AI in drug discovery: progress, limits, what comes next": https://www.drugtargetreview.com/reports/ai-in-drug-discovery-progress-limits-and-what-comes-next/2135549.article
- ADMET-AI platform (Oxford Bioinformatics): https://academic.oup.com/bioinformatics/article/40/7/btae416/7698030
- AI Clinical Trial Optimization 2026 Guide: https://lifebit.ai/blog/ai-clinical-trial-optimization-guide-2026/
