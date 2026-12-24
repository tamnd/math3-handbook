---
title: Summary
---

- $h(G, S)$ is the infimum of $|\partial F| / |F|$ over the finite nonempty sets (@def:amen-constant). A finitely generated group is amenable if $h(G, S) = 0$ (@def:amen-group). This does not depend on $S$, and a quasi-isometry keeps it (@thm:amen-invariant).
- For $F_2$ we have $|\partial F| = 2|F| + 2c$ for a set with $c$ parts (@prop:amen-tree-boundary), so $h = 2$. Groups of subexponential growth are amenable (@prop:amen-growth).
- $G$ is amenable exactly if it has an invariant finitely additive measure (@thm:amen-measure). This is the definition for groups that are not finitely generated.
- $G$ is not amenable exactly if some map $G \to G$ of bounded distance takes each value twice (@thm:amen-two-to-one), and exactly if $G$ is paradoxical (@thm:amen-tarski).
- Subgroups, quotients, extensions and directed unions of amenable groups are amenable (@thm:amen-closure). Solvable groups are amenable, and groups with a free subgroup of rank $2$ are not.
- With $\kappa = h/|S|$ we have $\frac12\kappa^2 \leq 1 - \sqrt{1 - \kappa^2} \leq 1 - \|A\| \leq \kappa$ (@thm:amen-cheeger). So $G$ is amenable exactly if $\|A\| = 1$ (@thm:amen-kesten). For $F_2$ the norm is $\frac{\sqrt3}{2}$ (@prop:amen-free-norm).
- The roots $p_{2n}(1)^{1/2n}$ of the return chances increase to $\|A\|$ (@thm:amen-return).
- A linear group in characteristic $0$ is amenable exactly if a solvable subgroup has finite index (@thm:amen-tits, stated). In general a free subgroup is not necessary (@thm:amen-monod, stated), but a free action of $F_2$ by bounded moves is (@thm:amen-whyte, stated).
- Finite pieces give lower bounds for $\|A\|$ (@prop:amen-finite-bounds).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\partial F$ | the edges with one end in $F$ and one outside | @sec:amen-opening |
| $h(G, S)$ | the isoperimetric constant | @sec:amen-isoperimetric |
| $N_m(F)$ | the points at a distance of at most $m$ from $F$ | @sec:amen-isoperimetric |
| $b(m)$ | the number of elements of the ball $B(m)$ | @sec:amen-isoperimetric |
| $\mu(A)$ | an invariant finitely additive measure of $A$ | @sec:amen-measures |
| $\int f \, d\mu$ | the integral of a bounded function $f$ | @sec:amen-measures |
| $A f$ | the average of $f$ over the neighbours | @sec:amen-kesten |
| $\kappa$ | the quotient $h(G, S)/\lvert S \rvert$ | @sec:amen-kesten |
| $p_n(x)$ | the chance that the random walk is at $x$ after $n$ steps | @sec:amen-walks |
| $\delta_x$ | the function that is $1$ at $x$ and $0$ elsewhere | @sec:amen-walks |
| $\lambda_R$ | the lower bound for $\lVert A \rVert$ from the ball $B(R)$ | @sec:amen-computing |
