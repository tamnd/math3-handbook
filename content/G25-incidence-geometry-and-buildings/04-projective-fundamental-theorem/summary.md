---
title: Summary
---

- A $\sigma$-semilinear map is additive and has $f(x\alpha) = f(x)\sigma(\alpha)$ (@def:fprj-semilinear). In coordinates $f(x) = A\sigma(x)$ (@eq:fprj-coordinates). The map $\mu_c(x) = xc$ fixes each point (@ex:fprj-scalar).
- For $\dim V \ge 3$, also infinite, each bijection $\mathbf{P}(V) \to \mathbf{P}(V')$ that maps lines onto lines is $\mathbf{P}(f)$ for a bijective semilinear $f$. For $\dim V \ge 2$, $f$ is unique up to a factor $c$ on the right, which changes $\sigma$ to $c^{-1}\sigma c$ (@thm:fprj-fundamental).
- $\mathrm{P}\Gamma\mathrm{L}(V) = \Gamma\mathrm{L}(V)/\{\mu_c\}$, and $\mathrm{PGL}_n(D)$ is a normal subgroup with the quotient $\operatorname{Aut}(D)/\operatorname{Inn}(D)$ (@eq:fprj-quotient). Over $\mathbb{F}_{p^e}$ the factor is $e$ (@cor:fprj-order). In equal finite dimension, collinear points to collinear points is enough (@prop:fprj-one-way).
- $\mathrm{PGL}_{n+1}(D)$ is transitive on ordered frames, with the stabilizer $\{\mathbf{P}(aI)\} \cong \operatorname{Inn}(D)$. Among all collineations the stabilizer is $\operatorname{Aut}(D)$ for $n \ge 2$ (@thm:fprj-frames).
- The matrices $I + tE_{ij}$ generate $\mathrm{SL}_m(F)$ (@lem:fprj-sl-generated). The elations of $\mathbf{P}^n(F)$ are the maps $\mathbf{P}(I + u\varphi)$ with $\varphi u = 0$, and they generate the image of $\mathrm{SL}_{n+1}(F)$ (@thm:fprj-elations).
- Each bijection of $\mathbf{P}^1(D)$ is semilinear if and only if $|D| \le 4$ (@prop:fprj-line). If $2 \ne 0$, a bijection of lines that keeps harmonic quadruples is semilinear (@thm:fprj-von-staudt).
- For $\dim V \ge 3$ each correlation is $U \mapsto U^{\perp}$ for a nondegenerate sesquilinear form, unique up to a factor on the left. It is a polarity if and only if the form is reflexive (@thm:fprj-correlation).
- For $\dim V \ge 2$, if a nondegenerate reflexive form is alternating, then $D$ is a field and $\dim V$ is even. Otherwise it is a multiple of a Hermitian form for an anti-automorphism $\sigma'$ with $\sigma'^2 = 1$ (@thm:fprj-birkhoff-von-neumann).
- For $\dim V \ge 2$ and $|D| \ge 3$ each bijection $V \to V'$ that maps lines onto lines is $x \mapsto f(x) + b$ with $f$ semilinear (@thm:fprj-affine).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbf{P}(f)$ | the map $[x] \mapsto [f(x)]$ of the points for an injective semilinear map $f$ | @sec:fprj-semilinear |
| $\mu_c$ | the map $x \mapsto xc$ of a vector space over a division ring | @sec:fprj-semilinear |
| $\Gamma\mathrm{L}(V)$ | the group of the bijective semilinear maps of $V$ | @sec:fprj-groups |
| $\mathrm{P}\Gamma\mathrm{L}(V)$ | the projective semilinear group, the collineations $\mathbf{P}(f)$ of $\mathbf{P}(V)$ | @sec:fprj-groups |
| $\mathrm{PGL}(V)$ | the group of the projective transformations $\mathbf{P}(A)$ of $\mathbf{P}(V)$ with $A$ linear | @sec:fprj-groups |
| $E_{ij}$ | the matrix with $1$ in the place $(i, j)$ and $0$ elsewhere | @sec:fprj-elations |
| $V^{*}$ | the dual space, a left vector space over $D$ | @sec:fprj-polarities |
| $U^{\circ}$ | the annihilator of a subspace in the dual space, or back in $V$ | @sec:fprj-polarities |
| $U^{\perp}$ | the vectors $y$ with $B(x, y) = 0$ for all $x \in U$ | @sec:fprj-polarities |
