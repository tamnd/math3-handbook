---
title: Summary
---

- A spectral sequence is a list of pages $E_r$. The differential $d_r$ goes from $(p, q)$ to $(p + r, q - r + 1)$, and $E_{r+1}$ is the cohomology of $E_r$ (@def:spsq-spectral-sequence).
- All pages are subquotients of the first one. The cocycles $Z_r$ shrink, and the coboundaries $B_r$ grow (@prop:spsq-cycles-boundaries). In the first quadrant each place is constant from some page on (@prop:spsq-first-quadrant).
- The long exact sequences of a filtered complex form one exact couple. Its derived couples give the pages (@thm:spsq-derived-couple), and there is a formula for each page (@prop:spsq-explicit).
- Over a field one elimination with an ordered basis finds all pages (@prop:spsq-adapted, @alg:spsq-pages).
- $E_2^{p,q} \Rightarrow H^{p+q}$ says that the limit page has the layers of a finite filtration of $H$ (@def:spsq-convergence). The edge morphisms are $E_2^{n,0} \to H^n \to E_2^{0,n}$ (@prop:spsq-edge).
- A morphism that is an isomorphism on one page is an isomorphism on the limits, if it is compatible with morphisms of the limits (@thm:spsq-mapping).
- The low corner gives the five-term exact sequence (@thm:spsq-five-term). Two rows give a long exact sequence (@prop:spsq-two-rows), and two columns give short exact ones (@prop:spsq-two-columns).
- The limit page determines the limit only up to extensions (@ex:spsq-extension). Over a field, or for finite layers of coprime orders, it is the direct sum of the layers (@prop:spsq-no-extension).
- With products, $d_r$ obeys the sign rule @eq:spsq-leibniz, and one value can determine all others (@ex:spsq-leibniz). The limit page can hide products (@ex:spsq-two-rings).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $E_r^{p,q}$ | the term of page $r$ of a spectral sequence at the place $(p, q)$ | @sec:spsq-pages |
| $d_r$ | the differential of page $r$ of a spectral sequence, of the bidegree $(r, 1 - r)$ | @sec:spsq-pages |
| $Z_r^{p,q}$ | the subobject of the first page at $(p, q)$ that lives to page $r$ | @sec:spsq-pages |
| $B_r^{p,q}$ | the subobject of the first page at $(p, q)$ that is a coboundary before page $r$ | @sec:spsq-pages |
| $E_\infty^{p,q}$ | the term of the limit page of a spectral sequence at the place $(p, q)$ | @sec:spsq-pages |
| $F^pH^n$ | the step $p$ of the decreasing filtration on the limit $H^n$ of a spectral sequence | @sec:spsq-convergence |
| $E_2^{p,q} \Rightarrow H^{p+q}$ | the convergence of a spectral sequence to its limit | @sec:spsq-convergence |
