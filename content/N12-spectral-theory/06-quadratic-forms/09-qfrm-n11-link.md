---
title: Sobolev spaces on domains
---

## The same spaces in N11 {#sec:qfrm-link-n11 link=N11}

N11 defines $H_0^1(U)$ as the closure of $C_c^\infty(U)$ in $H^1(U)$ (@def:esb-sobolev-space). Extension by $0$ keeps the norm of a test function, so $Q_U = H_0^1(U)$, and by @prop:esb-energy-space it is the energy space of N9. On a Lipschitz domain, @thm:esb-trace-kernel describes it as the set of $u \in H^1(U)$ with the trace $0$. For $p = 2$, parts 2 and 3 of @prop:esb-zero-rules contain the membership statements of parts 1 and 3 of @lem:qfrm-lattice. Applied to $U \cap B$ for a large ball $B$, @prop:esb-zero-boundary contains the second statement of part 2. The chapter proves these facts again because N11 is outside the closure of N12.

For bounded $U$, N11 solves $-\Delta u = f$ in $H_0^1(U)$ by the theorem of Lax and Milgram (part 2 of @thm:ewk-existence). This weak solution is $u = (-\Delta_U)^{-1} f$. If $U$ is bounded with a boundary of class $C^2$, @thm:edq-boundary gives $u \in H^2(U)$, so
$$ D(-\Delta_U) = H^2(U) \cap H_0^1(U) , $$
with the graph norm equivalent to the norm of $H^2(U)$ by @eq:edq-global. The same holds for convex $U$ (@thm:edq-convex). At an inner corner it fails: @prop:edq-corner treats the function of @sec:qfrm-opening, and @ex:edq-l-shape is our L-shape.

N11 proves @lem:qfrm-compact-embedding as the Rellich-Kondrachov theorem (@thm:esm-rellich-kondrachov), on Lipschitz domains also for $H^1(U)$. It treats the Neumann and Robin problems with the forms of @sec:qfrm-extensions (@thm:ewk-neumann, @prop:ewk-robin) and bounds the error of finite elements (@thm:ewk-fem).

N11 Chapter 8 continues @thm:qfrm-dirichlet-compact. @thm:eei-spectrum gives the min-max formula. Part 3 of @cor:eei-monotone, stated for every $\lambda_k$ on bounded sets, contains the inequality of @prop:qfrm-domain-inclusion for bounded sets, and on a bounded connected domain with smooth boundary @thm:eei-principal makes the first eigenvalue simple with a positive eigenfunction. By the inequality of Faber and Krahn (@eq:eei-faber-krahn), the L-shape, with area $3$, has $\lambda_1 \ge 18.168 / 3 = 6.056$.

::: check chk:qfrm-link-n11
1. Show that extension by $0$ maps $H_0^1(U)$ of N11 isometrically onto $Q_U$.
2. The square $(0, 1)^2$ is convex. Which functions $u \in H_0^1$ of the square lie in the domain of $-\Delta_U$, by @thm:edq-convex?
:::
