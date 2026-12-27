# Variation of centered maximal averages on paths and lines

[Read the paper](paper.pdf) · [LaTeX source](paper.tex) · [Path checks](finite/results.tsv) · [Integer-line checks](integer-line/results.tsv)

**Correction to pages 1 and 12.** For a unit point mass at vertex zero, the smallest centered ball at vertex $i$ reaching zero is $[0,\min(2i,n-1)]$. Its size is $\min(2i+1,n)$. The two formulas now use this denominator, including the version with a constant background in Section 9. The output still decreases from $1$ to $1/n$ for the unit point mass, so the sharpness and equality statements are unchanged.

This repository studies two sharp variation conjectures for the centered Hardy–Littlewood maximal operator.

- **Finite paths.** For [Conjecture 5 of González-Riquelme, Kovač and Madrid](https://arxiv.org/pdf/2603.12462#page=4), we give proofs for several infinite families, estimates for arbitrary inputs, a stability result and a computer-assisted verification for all real inputs through length 18.
- **The integer line.** For [Conjecture Δ of Hagelstein, Kosz and Stempak](https://arxiv.org/pdf/2407.06734#page=2), we give an equivalent finite interval criterion, a rule for joining local proofs and an exact result for arbitrary constant tails with up to 12 intervening entries.
- **The real line.** A local estimate controls variation on an interval where the largest input value is bounded by the smallest maximal average. As a consequence, the boundary-corrected bound holds for equal high plateaus separated by sufficiently low, possibly positive and oscillatory, profiles. See [the example and precise scope](#positive-gaps-on-the-real-line).

**Both unrestricted conjectures remain open in this work.** This is an AI-assisted research draft. Independent review of the arguments, software and relation to prior work is welcome. No priority claim is made.

## Finite paths

For a real sequence on $P_n=\{0,\ldots,n-1\}$, set $B(i,r)=\{j\in P_n:|i-j|\le r\}$ and take the largest average centered at each vertex.

$$
Mf(i)=\max_{r\in\{0,\ldots,n-1\}}\frac{1}{|B(i,r)|}\sum_{j\in B(i,r)}|f(j)|.
$$

Only the vertices in the truncated interval enter the average. Write $\mathrm{Var}(f)=\sum_{i=0}^{n-2}|f(i+1)-f(i)|$. The conjecture asks whether

$$
\mathrm{Var}(Mf)\le \left(1-\frac1n\right)\mathrm{Var}(f)
$$

holds for all $n\ge 2$. A spike at one endpoint gives equality.

### Results for paths

| Scope | Conclusion | Paper |
| --- | --- | --- |
| At least two output peaks, with maximizing intervals missing their neighboring peak centers | Factor $1-1/(n-1)$, with no bound on the number of peaks | Theorem 3 |
| Arbitrary peak radii, at least two peaks | A quantitative error term for intervals reaching a neighboring center | Equation (10) |
| Up to three output peaks, or the separated crossings of Section 4 | Factor $1$ for any length | Theorem 5 |
| Any number of positive constant blocks separated by gaps after subtracting the minimum of $\lvert f\rvert$ | Conjectured factor, with an explicit estimate depending on each block's location and width | Theorem 6 |
| All real inputs, $2\le n\le18$ | Conjectured factor. With two or more peaks the factor improves to $1-1/(n-1)$ | Theorem 7 |
| Small total height shared by adjacent positive runs, including all separated blocks | Factor $1-1/(n-1)$ for at least two output peaks | Theorem 8 |
| Near equality under the hypotheses below | Explicit distance to a single endpoint spike, with optimal constant $2n$ for the specified comparison sequence when $n\ge 3$ | Corollary 9 |
| Equal high runs with zero exterior and low gaps satisfying Equation (20) | Factor $1-1/(n-1)$ even when arbitrarily many maximizing intervals cover the same gap | Theorem 15 and Corollary 16 |

A peak is a maximal constant stretch of **the output** above its neighbors. A boundary peak has only one neighbor. A contact peak contains a vertex $p$ at which $Mf(p)=|f(p)|$ and can use radius zero. Theorem 3 therefore covers any number of contact peaks when all peaks are of this kind. For a noncontact peak the theorem permits a positive radius smaller than both distances to its adjacent peak centers. Averaging intervals may overlap.

Theorem 6 adapts the interval comparison of [Hagelstein, Kosz and Stempak](https://arxiv.org/abs/2407.06734) to a finite path. The estimate in Equation (13) holds even for adjacent positive runs, though in that case it need not imply the conjectured factor.

### A criterion using only the input

Set $X_i=|f(i)|-\min_j |f(j)|$. At each boundary between two different positive heights, count the smaller height once. Write

$$
T=\sum_{0\le i<n-1,\ X_i\ne X_{i+1}} \min(X_i,X_{i+1}).
$$

The conjectured inequality holds for every length if $T\le \mathrm{Var}(X)/((n-1)(n+2))$. When the output has at least two peaks, this criterion gives the stronger factor $1-1/(n-1)$. In particular, $T=0$ for any number of constant positive blocks separated by zeros.

### What near equality implies

Suppose the criterion above holds, or $n\le18$, or Theorem 3 applies. For $\Delta=(1-1/n)\mathrm{Var}(f)-\mathrm{Var}(Mf)$, assume

$$
\Delta < \frac{\mathrm{Var}(f)}{n(n-1)}.
$$

After reversing the sequence and changing its global sign if needed, its first value is $H=\max_i|f(i)|$. Set $b=\min_i|f(i)|$ and $q=(H,b,\ldots,b)$. Then $\mathrm{Var}(f-q)\le 2n\Delta$. The paper gives an example attaining this constant for every $n\ge3$. In particular, exact equality for a nonconstant input in these classes forces a single endpoint spike above a constant background.

### Example

The input $(0,1,0,0,0,1,0)$ has two spikes. Its maximal averages are

$$
\left(\frac12,1,\frac13,\frac25,\frac13,1,\frac12\right).
$$

The middle peak uses an interval reaching both neighboring centers. The block estimate still applies. It bounds the output variation $37/15$ by $8/3$, whereas the conjectured bound alone gives $24/7$.

## The integer line

The centered operator on the integers averages over the entire interval of length $2r+1$. Write $x=|f|$, $a=x(-\infty)$ and $b=x(+\infty)$. The conjecture for functions of bounded variation is

$$
\mathrm{Var}_{\mathbb Z}(M_{\mathbb Z} f)\le \mathrm{Var}_{\mathbb Z}(x)-\tfrac12|a-b|.
$$

**Theorem 13** proves this whenever $x$ is constant on each side of an interval of at most twelve consecutive sites. The two tails can have different values. All entries in between are unrestricted. The verifier keeps one site from each tail, giving a window of length at most 14. Constant extension repeats the endpoint values. Truncation on a finite path changes the denominator instead.

**Proposition 10 and Corollary 12** reduce the unrestricted conjecture to a question about finite intervals. Choose alternating peak and valley positions and one centered interval at each peak. The question is whether one can choose a convex mixture of centered averages at each valley so that the cumulative mass of peak averages minus valley mixtures stays in $[0,1]$ at every cut. All intervals may be confined to the smallest interval containing the chosen peak intervals. A failure of this local test implies a finitely supported counterexample with nonnegative integer values.

**Proposition 14** joins certificates at a peak using radius zero when all earlier peak intervals end there or to its left and all later ones start there or to its right. This gives further families with no overall length bound. The paper specifies the hypotheses on each piece.

## Positive gaps on the real line

Theorem 17 is a local bound. Suppose $0\le x\le H$ is bounded and measurable, $G$ is its centered maximal function on the real line and $I=[A,B]$ has positive length. Assume $0<q<H$, $x\le q$ almost everywhere on $I$, and $G\ge q$ throughout $I$. Write $m$ for the mean of $x$ there. Then

$$
\mathrm{Var}_I(G) \le G(A)+G(B) - qF(\rho),\qquad \rho=\frac{q-m}{H-m}.
$$

Here $F(t)=t^2/(1-t)$ for $0\le t\le1/2$ and $F(t)=3t-1$ for $1/2\le t\le1$. The proof handles any finite sample in the interval. At a sampled peak, any centered average exceeding both neighboring valley values must reach both ends of the interval. Sharing the two valley estimates between neighboring peaks gives the bound. For background on zero intervals see [Bilz and Weigt, Proposition 1.7](https://arxiv.org/pdf/2107.12404#page=4).

**Example from Corollary 18.** Let $x$ be of bounded variation, equal to a height $H>0$ on finitely many closed plateaus, and zero beyond the outermost plateaus. In every bounded gap of length $D$, suppose both adjacent plateaus have length at least $D$. The function may take any values in $[0,H/10]$ inside the gap. Then the centered maximal function has variation at most that of $x$. The gap may be strictly positive everywhere, with infinitely many oscillations. The factor $1/10$ is sufficient. No optimality is claimed for it.

The more general statement allows different widths, a condition using the mean and infimum in each gap, and high plateaus extending to infinity. It retains the boundary term in Conjecture Δ and transfers to the integers. It imposes conditions on the data, so it leaves the unrestricted real-line problem open.

## Reproduce the checks

Use Python 3.9 or later, Bash, a C++17 compiler and Make on a Unix-like system. The mathematical checks have no third-party Python dependencies. Set the environment variable CXX to choose a compiler.

~~~sh
make check
~~~

The quick run checks paths through length 14 and integer-line windows through length 12. To regenerate the full finite verification and compare the Python test reports with the committed outputs, run

~~~sh
make full
~~~

The last order dominates the running time. The search and verifier exchange a stream of radius pairs, so no large output file is retained. To run either certificate computation separately, choose its command below.

~~~sh
./verify.sh 18
./verify-line.sh 14
~~~

### What the programs establish

- [verify.py](verify.py) constructs the measures in Proposition 4 using exact fractions. The [recorded run](verification.txt) covers all 112,221 geometries through length 14 and 2,000 seeded larger configurations.
- [crossing.py](crossing.py) checks the five ranges of Equation (12) in 151,184 local configurations and 2,000 seeded larger cases. See [the output](crossing-results.txt).
- [examples.py](examples.py) computes every maximal average directly on 88,569 ternary inputs of lengths 2 through 10. See [the example and output](examples-results.txt).
- [stability.py](stability.py) tests the noncontact bound and stability on 87,376 signed inputs and 4,000 seeded examples through length 80. See [the report](stability-results.txt).
- [finite/search.cpp](finite/search.cpp) produces witnesses for the 10,142,105 remaining geometric cases through order 18. [finite/check.cpp](finite/check.cpp) independently enumerates the cases, reconstructs the coefficients from interval endpoints and checks every prefix with integer arithmetic.
- [integer-line/examples.py](integer-line/examples.py) directly computes maximal averages for 9,837 ternary windows and the unequal-tail example of Section 13. See [the report](integer-line/examples-results.txt).
- [integer-line/search.cpp](integer-line/search.cpp) and [integer-line/check.cpp](integer-line/check.cpp) generate and check 2,789,231 residual cases. The verifier builds the measures from individual point masses. Fifty lists in this run use unequal weights at a valley.
- [gaps.py](gaps.py) tests the path estimate on 430,424 intervals. It also evaluates centered maximal averages at quarter-cell samples for step functions and checks the positive-gap examples. See [the report](gaps-results.txt). These sample sums give lower bounds on total variation.

The Python programs test the formulas. The two proofs for arbitrary real values use Sections 7 and 10–13 together with their respective C++ programs. For every admissible list of peak intervals the verifier checks an inequality between linear functionals, so the input values do not have to lie on any grid. The reduction to this finite list is part of the written proof.

## Build the manuscript

A TeX Live installation with pdfLaTeX and the newpx fonts is sufficient. The two vector figures are included.

~~~sh
make paper
~~~

To regenerate the figures, install ReportLab in a Python environment and run the following commands.

~~~sh
make figures
make paper
~~~

## Open questions

The next difficulty is to control several consecutive noncontact peaks whose averaging intervals reach across neighboring peak centers. The local cut estimate in Section 3 then acquires contributions from more distant intervals. Section 4 handles some such crossings with factor one. Sections 15–16 recover the stronger factor under a low-interval assumption. Mixed short and long intervals without this assumption remain difficult.

On the integer line, the unresolved step is to prove the local interval criterion for arbitrarily large lists that cannot be split by Proposition 14. The two problems have different boundary conditions.
