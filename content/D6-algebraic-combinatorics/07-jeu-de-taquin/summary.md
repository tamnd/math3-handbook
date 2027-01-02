---
title: Summary
---

- A forward slide moves the hole at an inner corner to the outside, and it moves the smaller neighbor, or the lower one of two equal neighbors. A reverse slide moves a hole from an outer cell to the inside. Slides keep skew tableaux, and each kind undoes the other (@prop:jdtq-slide).
- The plactic monoid is the monoid of words modulo Knuth equivalence (@def:jdtq-plactic). Two words are Knuth equivalent if and only if they have the same insertion tableau, so each class holds exactly one reading word of a tableau (@thm:jdtq-plactic-classes). Knuth moves keep the restrictions to the intervals of letters (@lem:jdtq-restriction).
- A slide does not change the Knuth class of the reading word (@prop:jdtq-slide-knuth). So all orders of slides take a skew tableau $T$ to one tableau, its rectification $\operatorname{Rect}(T) = P(w(T))$ (@thm:jdtq-rectification).
- The product $T \cdot U = P(w(T)\, w(U))$ is the insertion of the reading word of $U$ into $T$, and it is the rectification of $T \ast U$. It makes the tableaux a monoid that is isomorphic to the plactic monoid (@prop:jdtq-product).
- In the ring $R_m$ of formal sums of tableaux, the sums $S_\lambda$ of all tableaux of shape $\lambda$ satisfy Pieri's rules (@prop:jdtq-tableau-pieri). They form a commutative subring, isomorphic to the ring of symmetric polynomials in $m$ variables, by $T \mapsto x^T$ (@thm:jdtq-plactic-symmetric). So the number of pairs $(T, U)$ of shapes $\lambda$ and $\mu$ with $T \cdot U = V$ is the coefficient $c^\nu_{\lambda\mu}$ of $s_\nu$ in $s_\lambda s_\mu$ (@cor:jdtq-product-count).
- For a word with distinct letters, the reverse word has the transposed insertion tableau (@thm:jdtq-reversal).
- Evacuation $\operatorname{ev}_m(T) = P(w(T)^*)$ is an involution on the tableaux of each shape, and it reverses the weight. It can be computed by slides, and it describes $Q(w^*)$ (@def:jdtq-evacuation, @thm:jdtq-evacuation).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{W}$ | the monoid of words with positive letters | @sec:jdtq-plactic |
| $\operatorname{Pl}$, $\operatorname{Pl}_m$ | the plactic monoid, and the one with letters at most $m$ | @sec:jdtq-plactic |
| $[u]$ | the Knuth class of the word $u$ | @sec:jdtq-plactic |
| $u\vert_{\le j}$, $u\vert_{> j}$ | the subwords of the letters at most $j$ and of the letters above $j$ | @sec:jdtq-plactic |
| $T\vert_{\le j}$, $T\vert_{> j}$ | the parts of a skew tableau with the entries at most $j$ and above $j$ | @sec:jdtq-rectification |
| $\operatorname{Rect}(T)$ | the rectification of a skew tableau $T$ | @sec:jdtq-rectification |
| $T \cdot U$ | the product of the tableaux $T$ and $U$ | @sec:jdtq-product |
| $T \ast U$ | the skew tableau with $U$ above and right of $T$ | @sec:jdtq-product |
| $\operatorname{Tab}$, $\operatorname{Tab}_m$ | the tableaux, and those with entries at most $m$ | @sec:jdtq-product |
| $\Phi$ | the isomorphism $T \mapsto [w(T)]$ from $\operatorname{Tab}$ onto $\operatorname{Pl}$ | @sec:jdtq-product |
| $R_m$ | the ring of formal sums of the tableaux in $\operatorname{Tab}_m$ | @sec:jdtq-ring |
| $S_\lambda$ | the sum of the tableaux of shape $\lambda$ in $R_m$ | @sec:jdtq-ring |
| $A_m$ | the subring of $R_m$ that the $S_\lambda$ span | @sec:jdtq-ring |
| $H_\alpha$ | the product $S_{(\alpha_1)} S_{(\alpha_2)} \cdots$ of row sums | @sec:jdtq-ring |
| $\psi$ | the map $T \mapsto x^T$ from $R_m$ to the polynomials | @sec:jdtq-ring |
| $c^\nu_{\lambda\mu}$ | the coefficient of $s_\nu$ in $s_\lambda s_\mu$ | @sec:jdtq-ring |
| $w^r$ | the reverse of the word $w$ | @sec:jdtq-evacuation |
| $w^*$ | the reverse of $w$ with each letter $a$ replaced by $m + 1 - a$ | @sec:jdtq-evacuation |
| $T^{\mathsf T}$ | the transpose of a tableau with distinct entries | @sec:jdtq-evacuation |
| $\operatorname{ev}_m$ | evacuation of the tableaux with entries at most $m$ | @sec:jdtq-evacuation |
| $\partial$ | promotion of standard tableaux | @sec:jdtq-evacuation |
