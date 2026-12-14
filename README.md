<a href="https://nazeeh111.github.io/"><picture>  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/profile-v4/cover-mobile-dark.png">  <source media="(max-width: 600px)" srcset="assets/profile-v4/cover-mobile-light.png">  <source media="(prefers-color-scheme: dark)" srcset="assets/profile-v4/cover-wide-dark.png">  <img src="assets/profile-v4/cover-wide-light.png" width="1000" alt="Nazeeh Abdul-Hadi, electrical engineering and physics at Virginia Tech. SiliconPilot classifier: 4 inputs, 8 hidden units and 2 scores, illustrated using the compiled model weights."> </picture></a>

<sub>SiliconPilot compiled classifier weights · [Figure source and terms](assets/profile-v4/PROVENANCE.md)</sub>

I study electrical engineering and physics at Virginia Tech. I build tools for circuits, sensing and scientific computing, and publish open research in mathematics and physics.

**[Project directory](PROJECTS.md) · [Engineering tour](START_HERE.md) · [Research papers](https://nazeeh111.github.io/)**

<a id="find-your-field"></a>
## Selected work

### [PhotonSmith](https://github.com/nazeeh111/PhotonSmith)

Design periodic photonic gratings and inspect the Maxwell field, spectrum and numerical cross-checks.

[Source and local setup](https://github.com/nazeeh111/PhotonSmith) · [Worked numerical design](https://github.com/nazeeh111/PhotonSmith/blob/a3ecad3af5f0bb957334f58f73379c886463aa42/docs/presentation/README.md)

<picture>
  <source media="(max-width: 600px)" srcset="assets/profile-v3/photonsmith-mobile.png">
  <img src="assets/profile-v3/photonsmith.png" width="1000" alt="PhotonSmith's retained 1550-nanometre numerical design: real electric field across one periodic cell and target-order efficiency across stored wavelengths. Axes, units and field color scale are retained.">
</picture>

Stored Maxwell simulation, not a fabricated-device measurement. [Figure source and terms](assets/profile-v3/PROVENANCE.md).

### [SiliconPilot](https://nazeeh111.github.io/SILICONPILOT/)

Compile a small neural classifier into fixed-point Verilog. Compare LUT counts and simulated latency across recorded FPGA designs.

[Source](https://github.com/nazeeh111/SILICONPILOT) · [Recorded circuits](https://nazeeh111.github.io/SILICONPILOT/)

### [MaterialMind](https://github.com/nazeeh111/MaterialMind)

Compare crystal-stability predictions with archived DFT. In the recorded PaMnF6 query, the reference falls outside the stated prediction interval.

[Source](https://github.com/nazeeh111/MaterialMind) · [Worked crystal example](https://github.com/nazeeh111/MaterialMind/blob/c879afa4b616649cac73ef46b010f24e12ed3544/docs/presentation/README.md)

### [MorphProof](https://github.com/nazeeh111/MorphProof)

Translate supported numerical Python to Rust. On the input `[1.0]`, a Rust loop that deliberately skips its first item returns 0.0 while Python returns 1.0.

[Compiler and Studio](https://github.com/nazeeh111/MorphProof)

### [LadderProof](https://github.com/nazeeh111/LadderProof)

Find where an ideal resistor-ladder DAC can step backward. Independently verify which resistor tolerances prevent it in the circuit model.

[Six-bit tolerance search](https://github.com/nazeeh111/LadderProof#run-the-six-bit-search) · [Circuit model](https://github.com/nazeeh111/LadderProof/blob/4aa022d16fed4df1fd245b6823ad58de5b9ae20f/docs/model.md)

<a id="research-you-can-inspect"></a>
## Research

[Two-copy quantum measurements](https://nazeeh111.github.io/research/phaseglass-quantum/): an exact result for a specified state family, plus separate finite-shot simulations.

[Search the paper index](https://nazeeh111.github.io/research/) by subject or result. Each entry links to its manuscript and supporting work.

<a id="contributions-accepted-upstream"></a>
## Upstream contributions

- [PyVista](https://github.com/pyvista/pyvista/pull/9457): closed periodic seams in `ParametricKlein`.
- [Pattern Projector](https://github.com/Pattern-Projector/pattern-projector/pull/431): corrected viewport outlines under panning and projective transforms. Projection hardware was not tested.
- [GitHub advisory database](https://github.com/github/advisory-database/pull/9912): corrected Django package and affected-version mapping. [Advisory and credit](https://github.com/advisories/GHSA-wvqv-fj8w-qmhm).

[Look closer at the engineering](START_HERE.md) for fixed-revision source links, reproduction paths and the boundaries of each result.

<details>
<summary>How a Blender failure shrank from 132 triangles to 12</summary>

## The union that lost a solid

**Solidrift reduces a recorded Blender failure from 132 triangles to 12**, preserving the missing-body defect at every accepted step.

<a href="https://nazeeh111.github.io/Solidrift/">
<picture>
  <source media="(max-width: 600px)" srcset="assets/solidrift-comparison-mobile.svg">
  <img src="assets/solidrift-comparison.svg" alt="Solidrift's original recorded case: two overlapping mesh solids are input; one body is absent from Blender's returned union. The later reduction reaches a 12-triangle witness." width="1000">
</picture>
</a>

[Follow the reduction](https://nazeeh111.github.io/Solidrift/) | [Inspect the code and evidence](https://github.com/nazeeh111/Solidrift)

The figure shows the original 132-triangle case. [Figure source and fixture credits](assets/solidrift-comparison-provenance.md).


</details>

<details>
<summary>Profile source and checks</summary>

From this checkout, run `python3 scripts/check_profile.py` offline. It checks local links, directory navigation, duplicate destinations, SVG descriptions, the image credits in `profile-assets.json` and the revision format of source links. Use the full script path from another directory. Inline Markdown links can use simple labels, balanced or angle-bracketed destinations and titles. Reference links, autolinks and code-block interpretation are outside the check.

When a project changes its README, verify the [directory](PROJECTS.md) link against the section GitHub actually renders. With [GitHub CLI](https://cli.github.com/manual/gh_api) signed in, run either command.

```sh
python3 scripts/check_profile.py --headings ProofSpeed
python3 scripts/check_profile.py --headings
```

The first checks one repository by name. The second reads each project's [preferred README](https://docs.github.com/en/rest/repos/contents#get-a-repository-readme) in turn. Exit 1 means a profile or link check failed. Exit 2 means the requested check could not finish. If a heading changed, copy its [section link](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#section-links) into the directory and try the task described there. A working link alone cannot confirm the example or its claims.

When replacing an image, update the map and credited provenance note together. Historical artwork stays in `assets/`.

</details>
