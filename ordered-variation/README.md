# Ordered choices in the variation problem for centered maximal averages

[Read the draft](ordered.pdf) · [LaTeX source](ordered.tex)

This 29-page working draft studies [Conjecture 5 of González-Riquelme, Kovač and Madrid](https://arxiv.org/pdf/2603.12462#page=4). The proofs use inequalities, finite averaging and order arguments. No numerical search is used as a proof. This is an AI-assisted research draft without peer review or a claim of priority. **The unrestricted sharp bound is not established.**

## Reading guide

- **Sections 2–5.** Theorem 2 assigns a distinct input site to each valley used twice. The argument retains input minima of different heights and applies before choosing any averaging radii.
- **Sections 6–11.** Proposition 3 averages over a common priority order. It gives a sufficient spectral test indexed by the noncontact peaks in one gap. Theorem 8 expresses the local loss using the two portions added to an attaining interval.
- **Sections 12–17.** A constant layer of adequate width adds the same amount to the input and output variations on the integer line. Combining this identity with a joining inequality gives examples with every finite ordered branching pattern. The depth is unrestricted. The construction imposes explicit conditions on the widths and separations. Proposition 14 transfers the estimate to a finite path when the support is strictly interior.
- **Sections 18–19.** Theorem 15 gives five equivalent statements. They include the sharp finite-path estimate when the two normalized endpoints vanish, variation contraction on finitely supported integer inputs, and majorization of slopes for an operator using only centered intervals entirely inside a finite domain. This auxiliary operator averages the signed input directly. The equivalence does not assert that all three statements are true.
- **Sections 20–28.** Theorems 16–17 prove the slope estimate on any two runs of consecutive edges and for any three selected slopes. Theorem 19 handles arbitrarily many runs under an explicit separation condition. Corollary 20 gives a test for the original clipped operator, with all endpoint terms retained.

## What remains

For the slope approach, one must handle the remaining ordered partial sums on dense collections of three or more runs, with at least four selected and four unselected edges. Even a full proof of majorization would leave the general path endpoint savings to be accounted for. The independent comparison in Theorem 2 would require enough total gain in equation (2) over all gaps and the exterior regions.

## Related papers

- [A level-set bound for the variation of centered maximal averages](../level-set-variation/) develops the interval comparison used in Section 10.
- [Tensor powers and valley comparisons for centered maximal averages](../tensor-path-variation/) supplies the four averages used in Section 7.
- [Variation of centered maximal averages across positive components](../component-variation/) explains the mass condition in Section 15.
- [Sharp peak counts for centered maximal averages](../sharp-peak-counts/) gives the comparison of tails adapted in Section 21.

## Build

Run the following from this directory with TeX Live, pdfLaTeX, New PX, microtype, titlesec, enumitem, fancyhdr and hyperref installed. No external figures, data tables or companion files are needed.

```sh
for pass in 1 2 3
do
  pdflatex -interaction=nonstopmode -halt-on-error ordered.tex || exit 1
done
```
