---
title: Summary
---

- A simple eigenvalue moves by about $\kappa(\lambda) \lVert E \rVert$, and an eigenvector by about $\lVert E \rVert$ over a gap (@def:ept-left-eigenvector, @alg:ept-eigencondition).
- The Bauer-Fike theorem bounds the move by $\kappa(V) \lVert E \rVert$, and Henrici's theorem by the departure from normality, with an $n$-th root (@def:ept-departure, @thm:ept-henrici).
- Hermitian eigenvalues move by at most $\lVert E \rVert$, and by $\lVert E \rVert_F$ in the sum of squares. A Rayleigh quotient is within $\lVert r \rVert$ of an eigenvalue, and within $\lVert r \rVert^{2}$ over a gap (@thm:ept-hoffman-wielandt, @prop:ept-residual, @prop:ept-kato-temple).
- An invariant subspace turns by at most $\lVert E \rVert$ over the gap to the other eigenvalues, measured by canonical angles (@def:ept-canonical-angles, @thm:ept-davis-kahan).
- The pseudospectrum $\Lambda_\varepsilon(A)$ holds the eigenvalues of all $A + E$ with $\lVert E \rVert < \varepsilon$, where $\sigma_{\min}(z I - A) < \varepsilon$ (@thm:ept-pseudospectra, @prop:ept-normal-pseudospectra, @alg:ept-pseudospectra-grid).
- The field of values is convex and contains the eigenvalues. For a $2 \times 2$ matrix it is an elliptical disc (@prop:ept-spectrum-in-field, @prop:ept-elliptical-range, @thm:ept-toeplitz-hausdorff, @alg:ept-field-boundary).
- The numerical abscissa is the initial growth rate of $\lVert e^{tA} \rVert$. The Kreiss constant bounds $\sup_k \lVert A^k \rVert$ from below and, up to the factor $e n$, from above (@thm:ept-kreiss).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{dep}(A)$ | the departure from normality of $A$ | @sec:ept-normality |
| $\Theta(\mathcal{X}, \mathcal{Y})$ | the diagonal matrix of the canonical angles between $\mathcal{X}$ and $\mathcal{Y}$ | @sec:ept-subspaces |
| $\Lambda_\varepsilon(A)$ | the $\varepsilon$-pseudospectrum of $A$ | @sec:ept-pseudospectra |
| $W(A)$ | the field of values of $A$ | @sec:ept-field |
| $\omega(A)$ | the numerical abscissa of $A$ | @sec:ept-field |
| $K(A)$ | the Kreiss constant of $A$ | @sec:ept-field |
