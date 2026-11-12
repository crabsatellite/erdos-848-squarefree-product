# The Exact Extremal Bound in Erdős Problem 848

This repository is the clean public proof package for Erdős Problem 848.  It
contains the audited manuscript and exactly the transitive Lean source closure
required by the publication entrypoints.  Research logs, probes, abandoned
proof routes, generators, caches, and unrelated Lean modules are excluded.

## Result

For every integer `N >= 1` and every `A` contained in `[1, N]`, if `ab + 1`
is nonsquarefree for all `a, b` in `A`, then
`|A| <= |{n <= N : n = 7 (mod 25)}|`.  Equality is attained by the residue
class `7 (mod 25)`.  The unconditional Lean endpoint is:

`Erdos848.PaperGeneratedCertificateProvider.all_N`

The paper and machine proof are linked through `paper/theorem-map.json`, the
paper-to-implementation and numerical-claim maps, the trust-zero theorem map,
the axiom audit, and `PUBLICATION_MANIFEST.json`.

## Independent verification and acknowledgements

[Paul J. Lee (Paulee314)](https://github.com/Paulee314/erdos848/blob/f6f65081210e2de072d7a33fe6ece9b702eca285/README.md)
published an independent source rebuild and kernel-replay record for this
proof, completed on 1 November 2026.

- **Version and build:** the review used this repository at
  `011a0d98f54fb31953a8f0896b4555a70ae56b83` with Lean `v4.30.0-rc2`.
  It added two explicit binders to resolve the build-options issue reported in
  [issue #1](https://github.com/crabsatellite/erdos-848-squarefree-product/issues/1).
  The [exact patch](https://github.com/Paulee314/erdos848/blob/f6f65081210e2de072d7a33fe6ece9b702eca285/li-replay/patch.diff)
  and its single-file manifest difference are recorded by the reviewer.
- **Statement check:** [check_all_N.lean](https://github.com/Paulee314/erdos848/blob/f6f65081210e2de072d7a33fe6ece9b702eca285/li-replay/check_all_N.lean)
  applies the final theorem to a separately written statement using Mathlib's
  `Squarefree`, including diagonal pairs `a = b`.
  The [final log](https://github.com/Paulee314/erdos848/blob/f6f65081210e2de072d7a33fe6ece9b702eca285/li-replay/final_check.log)
  reports only `propext`, `Classical.choice`, and `Quot.sound`.
- **Replay coverage:** the review reports compiling and replaying all 30,636
  project modules in the final theorem's import closure.
  [Build and replay artifacts](https://github.com/Paulee314/erdos848/tree/f6f65081210e2de072d7a33fe6ece9b702eca285/li-replay)
  include the build log, per-group replay logs, runners, and integrity report.

The review used the official Mathlib cache; Mathlib itself was not rebuilt
or replayed. The replay tool uses the same Lean kernel, and Lee discloses
AI-assisted execution. This is a version-specific source-rebuild and
same-kernel replay record, not a claim of journal peer review.

I thank Paul Lee for the rebuild, explicit statement check, build diagnosis,
and inspectable verification artifacts.

## Contents

- `paper/erdos_848_kernel_checked_exact_extremal_bound.tex`: manuscript source.
- `paper/Li_Erdos_848_Kernel_Checked_Exact_Extremal_Bound_2026.pdf`: audited PDF.
- `paper/theorem-map.json`: paper-label to Lean-declaration map.
- `paper/lean-proof-components.json`: exhaustive numbered-result to Lean-module
  map.
- `paper/numeric-claims.json`: manuscript/Lean numeric bindings.
- `paper/math-implementation-map.json`: proof-step to implementation-declaration
  bindings.
- `paper/reference-evidence/`: cached citation evidence and exact reference
  audit manifest.
- `certificate-pipeline.json`: certificate-family build and replay record.
- `lean4/`: the exact 30,638-module publication source closure.
- `scripts/verify_public_repository.py`: public source/claim/hash gate.
- `scripts/build_release_package.py` and `scripts/verify_publication_package.py`:
  deterministic source-package construction and verification.
- `scripts/build_generated_certificate.py`: bounded resumable OLean builder.
- `scripts/install_release_cache.py`: hash-bound release-cache installer.
- `scripts/refresh_proof_contract.py`: atomic manuscript-hash refresher and
  drift check.
- `scripts/run_kernel_gates.py`: read-only trust-zero theorem and axiom gate.
- `scripts/verify_four_range_paper_arithmetic.py`: exact rational check of the
  four range budgets printed in the manuscript.

## Verification

The byte-inventory commands below apply to the pinned proof snapshot
`011a0d98f54fb31953a8f0896b4555a70ae56b83`. In a fresh checkout, select that
snapshot first. This main-branch README also contains later external-verification
notes, so its current bytes differ from the original snapshot's recorded README.
The original publication manifest and verification history are preserved.

Use the pinned manifest directly; do not run `lake update`, and do not use an
unbounded `lake build` for this generated closure.

```powershell
git switch --detach 011a0d98f54fb31953a8f0896b4555a70ae56b83
python -B scripts/verify_public_repository.py
python -B scripts/verify_paper_math_implementation.py
python -B scripts/verify_paper_lean_correspondence.py
python -B scripts/verify_paper_lean_numbers.py
python -B scripts/verify_reference_evidence.py --require-cited-coverage --require-entry-checks
python -B scripts/verify_four_range_paper_arithmetic.py
python -B scripts/build_generated_certificate.py --kind generic --module-prefix Erdos848 --generic-target Erdos848.PaperGeneratedCertificateProvider --workers 2 --max-active-leaves 2 --max-memory-mib 15360 --final-max-memory-mib 32768 --core-max-memory-mib 32768 --leaf-timeout-seconds 1800 --final-timeout-seconds 7200 --core-timeout-seconds 3600 --preflight-leaves 0 --stage all
python -B scripts/run_kernel_gates.py --memory-mib 32768
```

The precompiled cache was produced at tag `v1.0.5-kernel`, commit
`bb8e1b10b0066639ee3440ba983c3f9774667d42`.  The installer accepts that exact
release or a later paper-only public commit only after matching every Lean
source path and SHA-256, the pinned toolchain, the main theorem, and the axiom
contract.  Any Lean-source or proof-identity change fails closed.  The
`v1.0.5-kernel` GitHub Release provides the 30,638 project OLean files
as sub-2-GiB ZIP shards.
Download every cache asset into one directory, then run:

```powershell
python -B scripts/install_release_cache.py --asset-dir <download-directory> --prepare-dependencies --kernel --memory-mib 32768
```

The same bound source tree is archived automatically by the GitHub--Zenodo
integration under code concept DOI `10.5281/zenodo.21750213`; no code archive
is uploaded to Zenodo by hand.

The installer verifies the checked-out public commit, pinned Lean toolchain,
publication manifest, every ZIP shard, and every decompressed OLean before the
trust-zero gate.  Dependency preparation uses `lake exe cache get` against the
pinned manifest.  Never run `lake update`.

The only accepted logical dependencies are `propext`, `Classical.choice`, and
`Quot.sound`.  There is no project axiom, `sorry`, `admit`, `native_decide`,
or compiler-trust escape in the publication closure.

This tree was materialized from internal source commit `dc501cb3ff93c785c7921d98dcca5e3a24ec0f11`.

## Licensing

See `LICENSE.md` and `NOTICE.md`.
