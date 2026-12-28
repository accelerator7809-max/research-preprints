# Tensor powers and valley comparisons for centered maximal averages

[Paper (PDF)](powers.pdf) · [LaTeX source](powers.tex) · [Conjecture 5](https://arxiv.org/pdf/2603.12462#page=4)

This paper gives a sharp comparison between a noncontact peak and its two neighboring valleys. It also reformulates the full path problem using tensor products and nonnegative matrices.

## Reading guide

- **Sections 2–7** give the two-valley estimate and sufficient conditions for short and long lists of intervening peaks.
- **Sections 8–10** prove $\Gamma_s=\gamma^s$ for each fixed schedule, even when the comparisons on different factors are correlated.
- **Sections 11–15** give an equivalent spectral-radius test. Establishing its bound for all allowed schedules, thresholds and divisions is still necessary to obtain the general result by this route.
- **Sections 16–18** use the [level-set theorem](../level-set-variation/) to show that a minimal family of layers supporting a violation would have a branch. Every proper partition of the layers would force a tie between two maximizing averages at a comparison site.

The [ordered choices draft](../ordered-variation/) gives a separate sufficient matrix test indexed by peaks in a single gap.

This AI-assisted working draft has not undergone peer review. It leaves the unrestricted variation conjecture unresolved and makes no priority claim.

## Build

Run the following in this directory with TeX Live and the New PX fonts installed.

```sh
for pass in 1 2 3
do
  pdflatex -interaction=nonstopmode -halt-on-error powers.tex || exit 1
done
```
