# Variation of centered maximal averages across positive components

[Paper (PDF)](components.pdf) · [LaTeX source](components.tex) · [Conjecture 5](https://arxiv.org/pdf/2603.12462#page=4)

This paper separates the contribution of averages confined to one positive component from those meeting several. It gives an explicit error term when the components interact.

## Reading guide

- **Theorem 1** allows up to two interior peaks per component away from the path endpoints. A boundary component may have one interior peak and an additional peak touching the endpoint. The mean of each span of consecutive components containing at least two must not exceed the smallest positive value of the normalized input.
- **Theorem 2** gives a quantitative comparison for arbitrary inputs and retains the contribution of intervals that cross components.
- **Corollary 7** gives versions for the integer and real lines.
- **Theorem 8** shows that if the optimal path constant exceeds the conjectured value, every maximizer must have a strict increase in the endpoint-weighted peak count.

The [ordered choices draft](../ordered-variation/) uses the mass condition in its recursive construction. The [level-set draft](../level-set-variation/) removes separation restrictions when each positive component is unimodal.

This AI-assisted working draft has not undergone peer review. It leaves the unrestricted variation conjecture unresolved and makes no priority claim.

## Build

Run the following in this directory with TeX Live and the New PX fonts installed.

```sh
for pass in 1 2 3
do
  pdflatex -interaction=nonstopmode -halt-on-error components.tex || exit 1
done
```
