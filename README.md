# Exponential lower bounds on multipoint and Lasserre relaxations for Euclidean sphere packing

**janahesse580 · v1.0.0 · 2026-12-27 · Research preprint · Not peer reviewed**

[中文说明](README.zh-CN.md) · [Versioned release](https://github.com/janahesse580-star/sphere-packing-moment-bounds/releases/tag/v1.0.0) · [Citation](CITATION.cff)

Version DOI [10.5281/zenodo.25690919](https://doi.org/10.5281/zenodo.25690919)

**[Read the paper](paper/moments.pdf)** (14 pages) · [LaTeX](paper/moments.tex) · [Literature comparison](docs/moments-comparison.md)

## Results

The question here is how small two **upper-bound programs** can be when the order of the test depends on dimension. We use minimum distance one, unit ball volume $V_n$, center intensity $\rho$ and density $\rho V_n/2^n$. All logarithms in the formulas below are natural.

**Theorem 1.1** gives a lower bound for the value of the [Euclidean multipoint program, Definition 2.2](https://arxiv.org/abs/2206.15373v1).

$$
\mathcal P_{n,k}\ge 2^{-n}\frac{\exp((1-\log 2)n/2)}{24e^2 k\sqrt n}
\qquad(n,k\ge 2).
$$

The exponential rate for subexponential $k$ is familiar from the pair problem. The additional assertion concerns all anchor sets for a shared system of weights, even for growing $k$. The values of this program alone cannot yield a $2^{-n+o(n)}$ bound if $\limsup_n (\log k_n)/n<(1-\log 2)/2$.

**Theorem 1.2** treats the [positive-measure Lasserre hierarchy, Definition 6.15](https://arxiv.org/abs/2108.10936v1). At every integer level $t\ge2$ and dimension $n\ge2$ it gives

$$
\mathcal L_{n,t} \ge 2^{-n}\frac{\exp(\beta_t n)}{(t+1)^{80}},
\qquad
\beta_t=\min_{2\le d\le t}\frac{\log(2d/(d+1))}{2(d+1)}.
$$

Here $t\beta_t\to(\log 2)/2$. The obstruction to exponent one is strict for every fixed level. For $t\log(t+1)=o(n)$ the gain over $2^{-n}$ is at least superpolynomial. Its exponential rate can vanish for growing $t$. The proof tests all mixed degrees at a specified level by separating matching terms from residual bipartite graphs.

**Proposition B.1** exhibits oscillation of the normalized logarithm of a formal intensity in models satisfying two-window inequalities with explicitly defined model constants. The comparison does not identify those constants with suprema over actual point sets. The construction of truncated measures in this paper gives no improvement to real packing densities and makes no assumption of point-process realizability.

## Checks

* [check_moments.py](code/moments/check_moments.py) tests 324,780 anchor entries and 91,893 entries of centered moment matrices across 1,099 labelled forbidden graphs. It also examines 140,448 weighted bipartite subgraphs, matching counts and selected scalar inequalities.
* [check_windows.py](code/moments/check_windows.py) verifies the scalar bounds in the window argument by rational enclosures and computes survival and second moments by summing 124,469 weighted orders of competing clocks.

Both programs use only the Python standard library. The finite identities and inequalities are checked exactly. Their verification does not establish positivity of the continuous matrix, which is proved in Sections 5–8 of the article.

## Reproduce

Use Python 3.12 in a clean virtual environment. The reference logs use CPython 3.12.16. From the top of the extracted release run

```sh
python -m venv .venv
# Activate the environment, for example "source .venv/bin/activate" on Unix
# or ".venv\Scripts\Activate.ps1" in PowerShell.
python -m pip install -r requirements.txt
python verify.py
```

The [manifest](SHA256SUMS.txt) lists the SHA-256 digest of every distributed file except itself. Keep the original bytes, including LF line endings. The verifier checks those digests, runs each script under `code/` with assertions enabled and compares standard output to the corresponding log under `results/`. For a digest check alone use `python verify.py --skip-examples`. On systems with different numerical libraries, inspect any last-digit changes. The optional `--allow-output-differences` prints changes while still requiring every script to succeed. The recorded checks used strict comparison. Finite tests help detect errors and do not prove asymptotic assertions.

For a clean typesetting check install [Tectonic](https://tectonic-typesetting.github.io/) and run

```sh
python verify.py --skip-examples --pdf
```

The build uses Tectonic 0.17.0 (build 20260731). The first run may need Internet access for TeX packages. Each standalone source includes its bibliography. The verifier uses a temporary directory, checks the compilation log and leaves the published PDFs unchanged. PDF metadata and font subsets can differ between builds. The manifest identifies the distributed PDFs.

## Research process and status

janahesse580 set the objectives, directed the research and authorized public release. OpenAI Codex performed substantial mathematical development, proof revision, literature searches, programming, verification and writing. The checks were internal. There has been no external peer review. The literature comparison is limited to the sources examined and makes no priority guarantee. The question whether $-\log_2(\Delta_n)/n$ converges for the optimal density of unrestricted Euclidean sphere packings remains open.

## Reuse

The original paper material, TeX sources, documentation and result logs are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original programs are under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE) for scope and [CITATION.cff](CITATION.cff) for citation metadata.

## Suggested citation

janahesse580 (2026). *Exponential lower bounds on multipoint and Lasserre relaxations for Euclidean sphere packing*. Version 1.0.0. Zenodo. [10.5281/zenodo.25690919](https://doi.org/10.5281/zenodo.25690919).
