# Nazeeh Abdul-Hadi

First-year engineering student at Virginia Tech. I build research results and products.

## Selected results

- [Superlinear State Avoidance in Binary Synchronizing Automata](https://github.com/nazeeh111/open-mathematics/blob/a74b35411980e7a84a0ff5a30eed9ea5ec312ae7/problems/05-state-avoidance/paper.pdf). A 20,481-state binary synchronizing automaton refutes Conjecture 5 of Kisielewicz, Kowalski and Szykuła (arXiv:1607.04025): every state of a synchronizing automaton on n states has an avoiding word of length at most 2n−2. The refutation and the lower bound of 43,531 letters for the shortest avoiding word of the target state are Lean-verified. The preprint also gives a written proof, not machine-checked, of an Ω(n log n) family. Unrefereed preprint.
- [A Formal Proof of Strict Horizon Monotonicity for Two i.i.d. Prophet Selections](https://github.com/nazeeh111/open-mathematics/blob/81a59f8e7696eb99922a8192f31dbc5bd712c091/problems/22-multi-unit-prophet-inequality/two-choice-kernel/two.pdf). For two selections in the i.i.d. prophet inequality with a known nonnegative law, the worst-case ratio of the optimal online reward to the expected sum of the two largest of n draws strictly decreases in n, by more than 1/(500n(n−1)) for every n ≥ 2. This answers the k = 2 case of Will Ma's horizon-monotonicity question. The full statement is Lean-verified in Lean 4 with only the standard axioms. Unrefereed preprint on an unmerged branch.
- [Flat Foldability of Three-Row Maps Is NP-complete](https://github.com/nazeeh111/open-mathematics/blob/a74b35411980e7a84a0ff5a30eed9ea5ec312ae7/problems/09-map-folding/grid-hardness.pdf). Deciding static flat foldability of a fully mountain–valley-labelled 3×n square-grid map is NP-complete, in the static layer-order model of Morgan's thesis on map folding. Two rows are polynomial by Morgan's algorithm, and Bern and Hayes proved NP-completeness for general flat-foldable crease patterns. The statement is Lean-verified in Lean's one-tape machine model of NP. Unrefereed preprint.
- [Square-Root Battery Locality in Quantum Charging Bounds](https://github.com/nazeeh111/open-physics/blob/7b1196e005ca0e0e2be8f9eecfc1a80f99d78b27/problems/battery-locality/paper/locality.pdf). For the extremal function F(k) of Open Quantum Problems PO4 over qubit batteries, this unrefereed preprint proves F(1) = 2 and max{2, √(k+1)} ≤ F(k) ≤ min{2(k−1+1/k), 30720√k} for every integer k ≥ 2, hence F(k) = Θ(√k), which settles PO4's growth question (order √k, not k). The result is asymptotic and the constant is loose. The theorem is Lean-verified for qubit batteries.
- [Latin Squares of Small Imbalance](https://github.com/nazeeh111/open-mathematics/blob/9e370f9007efd167b4b3524d967d9963dfd6dd23/problems/30-latin-square-imbalance/imbalance.pdf). Xia, Gomes, Selman and Szeider showed that Latin squares of order n ≡ 1 (mod 3) have imbalance at least 4n(n−1)/9 and asked whether the bound is always attained. Using permutations collected by Trlstanc and retiredrats, with a new certificate at order 82, this unrefereed preprint shows it is attained at every eligible order up to 85, and at order 97. These certificate results are Lean-verified in Lean 4. The first open order is 88.
- [Five Letters Suffice and Are Necessary for Five-Cut Tangram Avoidance](https://github.com/nazeeh111/open-mathematics/blob/a74b35411980e7a84a0ff5a30eed9ea5ec312ae7/problems/03-five-cut-tangrams/paper.pdf). Every four-letter word of length 32 contains a tangram of cut number at most five, and there is an infinite five-letter word avoiding all such tangrams; consequently t(5) = 5. Ochem and Pierron (arXiv:2502.20774) had shown 4 ≤ t(5) ≤ 6. The result is computer-checked by separate Python and C++ re-enumerations (both by the author). Unrefereed preprint. Partial. A Lean 4 formalization is included, but it has not been confirmed by a complete rebuild, so the result is not claimed as Lean-verified; it rests on separate Python and C++ re-enumerations (both by the author).

## Flagship projects

- [Open Mathematics](https://github.com/nazeeh111/open-mathematics) — Follow a problem statement to its construction, proof or certificate.
- [Open Physics](https://github.com/nazeeh111/open-physics) — Inspect the assumptions, calculations and limitations of a physics result.
- [Silicon Verdict](https://github.com/nazeeh111/Silicon-Verdict) — Compare circuit rankings across FPGA and ASIC flows before fabrication.
- [X Factor](https://github.com/nazeeh111/X-Factor) — Start a reproducible investigation with a research question and a checkable outcome.
- [LiveIndex](https://github.com/nazeeh111/LiveIndex) — Search a changing local collection and open the exact source revision.

## Links

[nazeeh111.github.io](https://nazeeh111.github.io) · [ORCID 0009-0002-8713-2577](https://orcid.org/0009-0002-8713-2577)

[Project directory](PROJECTS.md) · [Engineering tour](START_HERE.md)

## Upstream contributions

- [PyVista](https://github.com/pyvista/pyvista/pull/9457): closed periodic seams in `ParametricKlein`.
- [Pattern Projector](https://github.com/Pattern-Projector/pattern-projector/pull/431): corrected viewport outlines under panning and projective transforms. Projection hardware was not tested.
- [GitHub advisory database](https://github.com/github/advisory-database/pull/9912): corrected Django package and affected-version mapping. [Advisory and credit](https://github.com/advisories/GHSA-wvqv-fj8w-qmhm).

<details>
<summary>Figures</summary>

<a href="https://nazeeh111.github.io/"><picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/profile-v4/cover-mobile-dark.png">
  <source media="(max-width: 600px)" srcset="assets/profile-v4/cover-mobile-light.png">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile-v4/cover-wide-dark.png">
  <img src="assets/profile-v4/cover-wide-light.png" width="1000" alt="Nazeeh Abdul-Hadi, electrical engineering and physics at Virginia Tech. SiliconPilot classifier: 4 inputs, 8 hidden units and 2 scores, illustrated using the compiled model weights.">
</picture></a>

SiliconPilot compiled classifier weights. [Figure source and terms](assets/profile-v4/PROVENANCE.md).

<picture>
  <source media="(max-width: 600px)" srcset="assets/profile-v3/photonsmith-mobile.png">
  <img src="assets/profile-v3/photonsmith.png" width="1000" alt="PhotonSmith's retained 1550-nanometre numerical design: real electric field across one periodic cell and target-order efficiency across stored wavelengths. Axes, units and field color scale are retained.">
</picture>

Stored Maxwell simulation, not a fabricated-device measurement. [Figure source and terms](assets/profile-v3/PROVENANCE.md).

<a href="https://nazeeh111.github.io/Solidrift/"><picture>
  <source media="(max-width: 600px)" srcset="assets/solidrift-comparison-mobile.svg">
  <img src="assets/solidrift-comparison.svg" alt="Solidrift's original recorded case: two overlapping mesh solids are input; one body is absent from Blender's returned union. The later reduction reaches a 12-triangle witness." width="1000">
</picture></a>

The figure shows the original 132-triangle case. [Figure source and fixture credits](assets/solidrift-comparison-provenance.md).

</details>
