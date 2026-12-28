# A level-set bound for the variation of centered maximal averages

[Paper (PDF)](levels.pdf) · [LaTeX source](levels.tex) · [Conjecture 5](https://arxiv.org/pdf/2603.12462#page=4)

For a real input on a finite path, put $x=|f|-\min|f|$. A positive run is a maximal consecutive string of sites where $x>0$. Theorem 1 proves the sharp variation estimate whenever each such run is nondecreasing up to a maximum and nonincreasing thereafter. A single minimum between runs suffices, and the number of runs is unrestricted.

## Reading guide

- **Sections 2–8** associate two input peaks to each noncontact output peak. Counting the changes in those choices separately at each height controls repeated appearances of the same input site.
- **Sections 9–14** quantify the loss from positive valleys. Theorem 10 and Corollary 11 cover additional families above a common positive base, with explicit restrictions on heights and spacing.
- **Sections 15–17** prove a boundary-corrected estimate on the integer and real lines when every strict dip between two higher values forces the intervening infimum to equal the global infimum.

The [ordered choices draft](../ordered-variation/) develops the comparison further. The [tensor powers draft](../tensor-path-variation/) uses Theorem 1 to restrict the structure of a potential counterexample.

This AI-assisted working draft has not undergone peer review. It leaves the unrestricted variation conjecture unresolved and makes no priority claim.

## Build

Run the following in this directory with TeX Live and the New PX fonts installed.

```sh
for pass in 1 2 3
do
  pdflatex -interaction=nonstopmode -halt-on-error levels.tex || exit 1
done
```
