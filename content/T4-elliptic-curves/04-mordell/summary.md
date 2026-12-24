---
title: Summary
---

- Mordell's theorem: $E(\mathbb{Q}) \cong \mathbb{Z}^r \times E(\mathbb{Q})_{\mathrm{tors}}$ (@thm:mord-mordell, @def:mord-rank).
- Only finitely many rationals have bounded height, and the naive height of a point is $h(x)$ (@prop:mord-finite-height, @def:mord-naive-height).
- Three height properties and a finite $\Gamma/2\Gamma$ make $\Gamma$ finitely generated (@thm:mord-descent). The naive height has them, by the resultant of $\Phi$ and $\Psi$ (@thm:mord-height-lemmas).
- On $y^2 = x^3 + ax^2 + bx$ the 2-isogeny and its dual compose to 2 (@prop:mord-two-isogeny). The map $\alpha$ takes values among the divisors of $b$, and $2^r = |\alpha(\Gamma)|\,|\bar{\alpha}(\bar{\Gamma})|/4$ (@prop:mord-alpha-image, @thm:mord-weak, @prop:mord-index-formula).
- The general case passes to the splitting field (@lem:mord-kernel), and Weil's theorem covers number fields (@thm:mord-weil).
- The canonical height $\lim h(2^nP)/4^n$ is a quadratic form that vanishes exactly on the torsion, $0.0511114$ for $(0, 0)$ on $y^2 + y = x^3 - x$ (@prop:mord-canonical-quadratic).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $r$ | the rank of the group $E(\mathbb{Q})$ of an elliptic curve over $\mathbb{Q}$ | @sec:mord-statement |
| $H(x)$ | the height $\max(\lvert p \rvert, \lvert q \rvert)$ of a rational number $p/q$ in lowest terms | @sec:mord-heights |
| $h(x)$ | the logarithmic height $\log H(x)$ of a rational number, and the naive height $h(x(P))$ of a point | @sec:mord-heights |
| $T$ | the point $(0, 0)$ of order 2 on $y^2 = x^3 + ax^2 + bx$ | @sec:mord-weak |
| $\bar{E}$ | the curve $y^2 = x^3 - 2ax^2 + (a^2 - 4b)x$ paired with $y^2 = x^3 + ax^2 + bx$ by the 2-isogeny | @sec:mord-weak |
| $\phi$ | the 2-isogeny from $y^2 = x^3 + ax^2 + bx$ to $y^2 = x^3 - 2ax^2 + (a^2 - 4b)x$ | @sec:mord-weak |
| $\psi$ | the 2-isogeny back from $y^2 = x^3 - 2ax^2 + (a^2 - 4b)x$ to $y^2 = x^3 + ax^2 + bx$ | @sec:mord-weak |
| $\alpha(P)$ | the map from $E(\mathbb{Q})$ to $\mathbb{Q}^\times/\mathbb{Q}^{\times 2}$ that sends a point to the class of its $x$-coordinate | @sec:mord-weak |
| $\hat{h}(P)$ | the canonical height of a point $P$, the limit of $h(2^n P)/4^n$ | @sec:mord-canonical |
