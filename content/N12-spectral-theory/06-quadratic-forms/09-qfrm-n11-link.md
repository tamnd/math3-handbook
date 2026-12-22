---
title: Sobolev spaces on domains
---

## The same spaces in N11 {#sec:qfrm-link-n11 link=N11}

N11 studies the equation $-\Delta u = f$ on a domain with the tools of this chapter, and it names the spaces in its own way. The form domain $Q_U$ of @def:qfrm-dirichlet-laplacian is the closure of $C_c^\infty(U)$ in $H^1(\mathbb{R}^n)$. N11 defines $H_0^1(U)$ as the closure of $C_c^\infty(U)$ in $H^1(U)$ (@def:esb-sobolev-space). Extension by $0$ keeps the norm of a test function, so the two closures are the same space, and $Q_U = H_0^1(U)$. By @prop:esb-energy-space it is also the energy space of N9. On a Lipschitz domain, @thm:esb-trace-kernel describes it as the set of $u \in H^1(U)$ with the trace $0$, and @prop:esb-zero-boundary is the second statement of part 2 of @lem:qfrm-lattice for all bounded open sets.

The operator comes from the same construction. For bounded $U$, N11 solves $-\Delta u = f$ in $H_0^1(U)$ by the theorem of Lax and Milgram (part 2 of @thm:ewk-existence). Since $-\Delta_U$ has a positive lower bound, this weak solution is $u = (-\Delta_U)^{-1} f$, found as the operator $G$ in the proof of @thm:qfrm-representation. So the questions of N11 about weak solutions are questions about the domain of $-\Delta_U$. By part 4 of @thm:qfrm-representation, $D(-\Delta_U)$ is the set of $u \in H_0^1(U)$ with $\Delta u \in L^2(U)$, and nothing more can be said for a general open set.

N11 Chapter 4 says more for good boundaries. If $U$ is bounded with a boundary of class $C^2$, @thm:edq-boundary gives $u \in H^2(U)$ for every weak solution, so
$$ D(-\Delta_U) = H^2(U) \cap H_0^1(U) , $$
with the graph norm equivalent to the norm of $H^2(U)$ by @eq:edq-global. The same holds for convex $U$ (@thm:edq-convex), for example for the square. At an inner corner it fails: @prop:edq-corner computes the energy and the second derivatives of the corner function $r^{2/3} \sin \frac{2\theta}3$ of @sec:qfrm-opening, and @ex:edq-l-shape is our L-shape.

N11 Chapter 2 proves the compactness of @lem:qfrm-compact-embedding as the Rellich-Kondrachov theorem (@thm:esm-rellich-kondrachov), and on Lipschitz domains also for $H^1(U)$. This gives compact resolvents for the Neumann Laplacian of such a domain, beyond the box of @prop:qfrm-neumann-box. N11 Chapter 3 treats the Neumann and Robin problems as weak problems (@thm:ewk-neumann, @prop:ewk-robin), with the forms of @sec:qfrm-extensions, and it proves the error bound of the finite element method for the equation (@thm:ewk-fem).

N11 Chapter 8 continues @thm:qfrm-dirichlet-compact. @thm:eei-spectrum gives the eigenfunctions and the min-max formula for $-\operatorname{div}(A \nabla u)$, and part 3 of @cor:eei-monotone is the comparison $\lambda_1(U) \ge \lambda_1(V)$ for $U \subset V$ that follows from @prop:qfrm-domain-inclusion. For smooth domains @thm:eei-principal shows that the first eigenvalue is simple, with a positive eigenfunction; @thm:qfrm-beurling-deny gives the positivity of the heat operators that lies behind it. Among all regions of the same area the disk has the smallest first eigenvalue (@eq:eei-faber-krahn). For the L-shape, with area $3$, this gives $\lambda_1 \ge 18.168 / 3 = 6.056$, below the value $9.6397$ of @sec:qfrm-computing.

::: check chk:qfrm-link-n11
1. Show that extension by $0$ maps $H_0^1(U)$ of N11 isometrically onto $Q_U$.
2. The square $(0, 1)^2$ is convex. Which functions $u \in H_0^1$ of the square lie in the domain of $-\Delta_U$, by @thm:edq-convex?
:::
