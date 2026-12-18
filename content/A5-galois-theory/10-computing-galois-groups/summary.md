---
title: Summary
---

- The discriminant of $f = a\prod(x - \alpha_i)$ is $\Delta = a^{2n-2}\delta^2$ with $\delta = \prod_{i<j}(\alpha_i - \alpha_j)$ (@def:cgal-discriminant). It lies in $K$ and comes from the resultant of $f$ and $f'$, without the roots (@prop:cgal-cubic-formula, @alg:cgal-discriminant). For $x^3 + px + q$ it is $-4p^3 - 27q^2$.
- A permutation $\sigma$ of the roots sends $\delta$ to $\operatorname{sgn}(\sigma)\delta$. So the group of $f$ lies in $A_n$ exactly when $\Delta$ is a square in $K$ (@thm:cgal-discriminant-square).
- An irreducible cubic has group $A_3$ when $\Delta$ is a square and $S_3$ otherwise (@thm:cgal-cubic). The cubic must be irreducible (@pit:cgal-cubic-reducible).
- The transitive subgroups of $S_4$ are $S_4$, $A_4$, $D_4$, $C_4$ and $V_4$ (@prop:cgal-transitive-s4). The resolvent cubic has the roots $\alpha_1\alpha_2 + \alpha_3\alpha_4$ and its two conjugates (@def:cgal-resolvent-cubic). Its rational roots and $\Delta$ tell the five groups apart (@thm:cgal-quartic, @prop:cgal-c4-d4, @alg:cgal-quartic, @ex:cgal-quartic-groups).
- Dedekind's theorem: if $p \nmid \Delta(f)$, the degrees of the factors of $f$ modulo $p$ are the cycle lengths of an element of the group (@thm:cgal-dedekind). The patterns give lower bounds on the group, and two patterns often force $S_n$ (@ex:cgal-quintic-s5). The quartic $x^4 + 1$ is reducible modulo every prime (@prop:cgal-x4-plus-1).
- Chebotarev's theorem: the primes whose Frobenius class is $C$ have density $\lvert C\rvert/\lvert G\rvert$ (@thm:cgal-chebotarev). So each cycle type occurs as a pattern with the density of its share in $G$ (@cor:cgal-frobenius-density). Counting patterns modulo many primes guesses the group.
- The resolvent of $f$ for a polynomial $F$ in $n$ variables has the values of $F$ at the permuted roots as its roots, one per coset of the stabilizer $H$ (@def:cgal-resolvent). A simple rational root puts the group in a conjugate of $H$ (@prop:cgal-resolvent-root). The sextic resolvent decides whether an irreducible quintic is solvable, that is, whether its group lies in a conjugate of $F_{20}$, when its rational root is simple (@prop:cgal-quintic-f20, @prop:cgal-sextic-resolvent, @ex:cgal-sextic-four).
- Every finite abelian group is the Galois group of a subfield of a cyclotomic field (@thm:cgal-abelian-inverse). Hilbert's irreducibility theorem gives $S_n$ for every $n$ (@prop:cgal-hilbert-irreducibility). Whether every finite group occurs over $\mathbb{Q}$ is the open inverse Galois problem.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Delta(f)$, $\Delta$ | the discriminant of $f$ | @sec:cgal-discriminant |
| $\delta$ | the product of the differences $\alpha_i - \alpha_j$ with $i < j$ | @sec:cgal-discriminant |
| $\theta_1, \theta_2, \theta_3$ | the roots $\alpha_1\alpha_2 + \alpha_3\alpha_4$, $\alpha_1\alpha_3 + \alpha_2\alpha_4$, $\alpha_1\alpha_4 + \alpha_2\alpha_3$ of the resolvent cubic | @sec:cgal-quartics |
| $R$ | the resolvent cubic of a quartic | @sec:cgal-quartics |
| $\tau F$ | the polynomial $F$ with its variables permuted by $\tau$ | @sec:cgal-resolvents |
| $R_F$ | the resolvent of $f$ for $F$ | @sec:cgal-resolvents |
| $F_{20}$ | the group of the maps $k \mapsto ak + b$ of $\mathbb{Z}/5$ | @sec:cgal-resolvents |
