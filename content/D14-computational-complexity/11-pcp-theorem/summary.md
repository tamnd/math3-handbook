---
title: Summary
---

- A set is in $\mathrm{PCP}(r, q)$ if it has a polynomial-time verifier with $r(n)$ coins that reads $q(n)$ bits of a proof. The verifier always accepts some proof for each member, and it rejects each proof for each other word with probability at least $\frac12$ (@def:pcpg-verifier).
- $\mathrm{NP} \subseteq \mathrm{PCP}(O(\log n), O(1))$ holds exactly if for some constants $q \geq 1$ and $0 < \varepsilon < 1$ it is $\mathrm{NP}$-hard to tell $\mathrm{val}(I) = 1$ from $\mathrm{val}(I) \leq 1 - \varepsilon$ for constraints on $q$ bits (@thm:pcpg-equivalence).
- A constraint graph with at least one edge and without loops can be made $130$-regular with $\lambda \leq 122 + 5 \sqrt 2$ and $65$ satisfied loops at each vertex. The unsat value falls at most by the factor $4200$, and $0$ stays $0$ (@lem:pcpg-degree, @lem:pcpg-expanderize).
- Let $G$ be a $d$-regular constraint graph with $\lambda(G) \leq \lambda < d$ and at least one loop at each vertex, where each letter satisfies each loop. Then $\mathrm{UNSAT}(G^t) \geq \beta \sqrt t \min(\mathrm{UNSAT}(G), \frac1t)$ for all $t \geq 1$, where $\beta > 0$ depends only on $d$, $\lambda$, the number of loops and the size of the alphabet (@thm:pcpg-powering).
- If the linearity test rejects $f$ with probability $\delta$, then $1 - 2 \delta = \sum_\alpha \hat f(\alpha)^3$, and some linear function differs from $f$ on at most the part $\delta$ of the points (@thm:pcpg-blr).
- Each set in $\mathrm{NP}$ has a verifier with polynomially many coins and $112$ questions (@thm:pcpg-exponential). One run on a system of quadratic equations reads $8$ bits and rejects each proof with probability at least $\frac{1}{20}$ if there is no solution (@lem:pcpg-long-proof).
- There is an assignment tester with $10$ bits and the strength $\frac{1}{20}$ for all circuits (@lem:pcpg-tester). With it, an alphabet with at most $2^h$ letters becomes one with $1024$ letters. The unsat value falls at most by the factor $1600$, and the number of edges grows by a factor that depends only on $h$ (@thm:pcpg-composition).
- One round turns a constraint graph $G$ over $\{0,1\}^{10}$ with at least one edge and without loops into a graph of the same kind with at most $K |E|$ edges. Its unsat value is at least $\min(2 \, \mathrm{UNSAT}(G), \gamma)$, and $0$ stays $0$ (@thm:pcpg-round).
- $\mathrm{NP} = \mathrm{PCP}(O(\log n), O(1))$ (@thm:pcpg-main).
- For some $\varepsilon > 0$ it is $\mathrm{NP}$-hard to tell satisfiable $3$-CNF formulas from those in which each assignment violates at least the part $\varepsilon$ of the clauses. This holds for clauses with exactly three literals on three different variables (@cor:pcpg-max-three-sat).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathrm{PCP}(r, q)$ | the sets with a verifier with $r$ coins and $q$ questions | @sec:pcpg-verifiers |
| $\mathrm{val}(I)$ | the largest part of the constraints of $I$ that one assignment satisfies | @sec:pcpg-verifiers |
| $G = (V, E, \Sigma, C)$ | a constraint graph with the alphabet $\Sigma$ and the constraints $C$ | @sec:pcpg-constraint-graphs |
| $\mathrm{UNSAT}(G)$ | the least part of the edges of $G$ that an assignment violates | @sec:pcpg-constraint-graphs |
| $\lambda(G)$ | the largest absolute value of an eigenvalue of $G$ other than the first one | @sec:pcpg-constraint-graphs |
| $G^t$ | the power of $G$, with one edge for each walk with $t$ steps | @sec:pcpg-powering |
| $\beta$, $\kappa$ | the constants of the gap amplification | @sec:pcpg-powering |
| $\mathrm{dist}(f)$ | the distance from $f$ to a nearest linear function | @sec:pcpg-linearity |
| $\chi_\alpha$ | the function $(-1)^{\alpha \cdot x}$ of $x$ | @sec:pcpg-linearity |
| $\hat f(\alpha)$ | the Fourier coefficient of $f$ at $\alpha$ | @sec:pcpg-linearity |
| $\Sigma_0$ | the alphabet $\{0, 1\}^{10}$ | @sec:pcpg-testers |
| $H(a)$ | the long word of the letter $a$ | @sec:pcpg-composition |
| $\gamma$, $K$ | the gap at which the rounds stop, and the growth of the size in one round | @sec:pcpg-proof |
