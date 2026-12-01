# The weak limit of the size of a root-doubling recursive tree

[![Exact diagnostic](https://github.com/DannyExperiments/root-doubling-weak-limit/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/root-doubling-weak-limit/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/root-doubling-weak-limit/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/root-doubling-weak-limit/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/root-doubling-weak-limit/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/root-doubling-weak-limit/actions/workflows/pdf.yml) [![Repository verification](https://github.com/DannyExperiments/root-doubling-weak-limit/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/root-doubling-weak-limit/actions/workflows/verify.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24721924-blue)](https://doi.org/10.5281/zenodo.24721924)

For the root-only-doubling model, $B_n/n\Rightarrow 1/V$ with $V=\int_0^\infty e^{-u}I_{\rm stat}(-u)\,du$. The stationary alternating renewal process has exponential on intervals of rate 1 and off intervals of length $\log 2$.

[Full manuscript](paper/main.pdf) · [Q4490 proof](proof/Q4490.md) · [Original source](https://arxiv.org/abs/2501.18466) · [Literature for Q4490](audits/LITERATURE.md)

The model doubles only when the root is selected. The cited paper’s moment and tightness results do not specify the limit law.

## Explore the worked example

![The skipped size interval](figures/guide.gif)

The tree grows by one until a doubling. The inverse elapsed time rises up to A, stays flat across the levels jumped over, and then rises again. Taking logarithms makes the flat interval have length log 2.

[Open the offline interactive guide](figures/guide.html)

## Verification

The Lean scope is the monotone inverse first-passage event equivalence. [Replay instructions](REPRODUCIBILITY.md) · [Internal mathematical review](audits/REFEREE.md) · [AI assistance](AI_DISCLOSURE.md)
