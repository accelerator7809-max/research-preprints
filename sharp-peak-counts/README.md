# Sharp peak counts for centered maximal averages

[Paper (PDF)](transport.pdf) · [LaTeX source](transport.tex) · [Finite-path conjecture](https://arxiv.org/pdf/2603.12462#page=4) · [Boundary correction on the lines](https://arxiv.org/abs/2407.06734)

This self-contained, AI-assisted working draft presents analytic proofs. The results have not undergone peer review. No priority claim is made. The general variation conjectures remain open in this work.

## How many peaks can averaging create?

Write $x=|f|$ and let $M$ be the centered Hardy–Littlewood maximal operator. A peak on a path is a maximal plateau higher than its neighbors. A boundary peak has one neighbor. The count on an ordered set uses strictly alternating high and low values, as in equation (1).

**Theorem 1** gives the sharp bound

$$
\mathcal P(Mf)\le \frac{k(k+1)}{2}
\qquad\text{if}\qquad \mathcal P(x)\le k .
$$

For every positive integer $k$, an explicit family attains the bound on a sufficiently long finite path, on the integer line and on the real line. The proof assigns each output peak without a contact to a distinct pair of interior input peaks. It uses a strict superlevel set on one side and a weak superlevel set on the other.

## Which variation estimates follow?

- **Finite paths.** Theorem 11 proves $\operatorname{Var}(Mf)\le(1-1/n)\operatorname{Var}(|f|)$ when the input magnitude has at most two interior peak plateaus. Both endpoints may also be peaks. This covers every input whose magnitude changes on at most five edges. Theorem 13 gives an equality characterization and sharp local stability.
- **The integer and real lines.** Theorem 14 gives $\operatorname{Var}(Mf)+|a-b|/2\le\operatorname{Var}(|f|)$ under the corresponding interior peak condition. Here $a,b$ are the two limits of $|f|$ at infinity. Asymmetric finite windows retain the condition when these limits differ.
- **Arbitrarily many peaks.** Theorem 2 treats two ranges of attaining radii in any order, subject to the stated conditions on valley distances. Corollary 18 allows varying scales under an endpoint order condition.

Peak counting alone does not bound the sum of the changes in height between successive peaks and valleys. The paper leaves the unrestricted variation estimates unresolved.

## Reading guide

| Sections | Contents |
| --- | --- |
| 1–2 | Results and conventions |
| 3–4 | Edge flows, convex separation and ties among maximizing averages |
| 5–6 | Injection of noncontact peaks into pairs of interior peaks |
| 7–15 | Endpoint weights, the two-interior-peak proof and stability |
| 16–19 | Transfer to both lines and a family attaining the peak bound |
| 20–27 | Estimates at two scales and explicit examples |

## Building the paper

The source contains all proofs and references. With TeX Live and the New PX fonts, run

```sh
pdflatex -halt-on-error transport.tex
pdflatex -halt-on-error transport.tex
pdflatex -halt-on-error transport.tex
```

No numerical verification, search program or external figure is needed.
