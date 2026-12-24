---
title: Summary
---

- For $1 < p < \infty$, each $f \ne 0$ in $L^p$ has a norming function $u_f \in L^q$ with $\lVert u_f \rVert_q = 1$ and $\int f u_f = \lVert f \rVert_p$ (@def:refl-norming). The functional $\varphi_g(f) = \int f g$ has the norm $\lVert g \rVert_q$, attained exactly at $u_g$ (@prop:refl-holder-norm). @alg:refl-norming computes $u_f$ for a step function.
- For $1 < p < \infty$ and each measure, the map $g \mapsto \varphi_g$ is an isometric isomorphism of $L^q$ onto $(L^p)^*$ (@thm:refl-lp-dual). The proof uses the Radon-Nikodym theorem for a finite measure, and then passes to $\sigma$-finite and to arbitrary measures. The density of a functional can be found by $F(x) = \varphi(\mathbf{1}_{[0, x]})$ (@ex:refl-volterra-density).
- For a $\sigma$-finite measure the dual of $L^1$ is $L^\infty$ (@thm:refl-l1-dual), and without $\sigma$-finiteness this can fail (@ex:refl-infinite-atom). The dual of $L^\infty[0, 1]$ is larger than $L^1[0, 1]$: a Banach limit of the means near $0$ is a functional that no $h \in L^1$ gives (@prop:refl-linfty-dual). The dual of $L^\infty(\mu)$ is $\operatorname{ba}(\mu)$, the bounded additive set functions (@thm:refl-ba).
- A normed space is reflexive when its canonical embedding $J$ is onto $X^{**}$ (@def:refl-reflexive). The spaces $L^p$ and $\ell^p$ with $1 < p < \infty$ are reflexive (@prop:refl-ellp). The bidual of $c_0$ is $\ell^\infty$ (@prop:refl-c0-bidual). A separable reflexive space has a separable dual (@lem:refl-separable), and so $c_0$, $\ell^1$, $L^1[0, 1]$ and $C[0, 1]$ are not reflexive (@thm:refl-not-reflexive). James's space is isometric to its bidual and still not reflexive.
- Helly's lemma finds vectors of $X$ that agree with a vector of $X^{**}$ on finitely many functionals, with almost the same norm (@lem:refl-helly). The modulus of convexity $\delta_X(\varepsilon)$ measures how round the unit ball is (@def:refl-modulus), and @alg:refl-modulus computes it for $\ell^p$ in the plane. Each uniformly convex Banach space is reflexive (@thm:refl-milman-pettis).
- Closed subspaces, isomorphic spaces and quotients of reflexive spaces are reflexive (@thm:refl-subspace, @prop:refl-isomorphic, @cor:refl-quotient). The space $W^{1,p}$ of the absolutely continuous functions with a derivative in $L^p$ is reflexive for $1 < p < \infty$, and not for $p = 1$ (@ex:refl-sobolev). A Banach space is reflexive exactly when its dual is (@thm:refl-dual-reflexive), so $\ell^\infty$ and $L^\infty[0, 1]$ are not reflexive.
- In a reflexive space each bounded functional attains its norm on the closed unit ball (@prop:refl-attain), and James proved the converse. On $C[0, 1]$ the functional $\int_0^{1/2} f - \int_{1/2}^1 f$ does not attain its norm. The distance from $x_0$ to $\ker \varphi$ is $|\varphi(x_0)| / \lVert \varphi \rVert$, and it is attained exactly when $\varphi$ attains its norm (@prop:refl-no-nearest). @alg:refl-attain computes near-maximizers on $C[0, 1]$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $u_f$ | the norming function of $f$ in $L^p$, the function $\lvert f \rvert^{p - 1} \operatorname{sgn} f$ divided by the norm of $f$ to the power $p - 1$ | @sec:refl-examples |
| $\varphi_g$ | the functional $f \mapsto \int f g$ on $L^p$, for a function $g$ in $L^q$ | @sec:refl-examples |
| $W^{1,p}$ | the space of the absolutely continuous functions $f$ on $[0, 1]$ with $f'$ in $L^p$, with the norm of $f$ plus the norm of $f'$ in $L^p$ | @sec:refl-properties |
| $\operatorname{ba}(\mu)$ | the space of the bounded additive set functions that vanish on the null sets of a measure $\mu$, with the total variation | @sec:refl-l1-dual |
| $\delta_X(\varepsilon)$ | the modulus of convexity of a normed space $X$ | @sec:refl-milman-pettis |
