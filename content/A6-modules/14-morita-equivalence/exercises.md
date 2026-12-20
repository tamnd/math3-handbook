---
title: Exercises
---

::: exercise exr:mrt-simple-modules {level=1}
Use @thm:mrt-matrix to show that $M_3(\mathbb{Q})$ has one simple left module up to isomorphism. Then find all the left ideals of $M_3(\mathbb{Q})$ that are simple as left modules.
:::

::: exercise exr:mrt-center-matrix {level=1}
Find the center of $M_n(\mathbb{Z})$ by a direct computation with the matrix units, and compare the answer with @thm:mrt-center.
:::

::: exercise exr:mrt-z2-columns {level=1}
Show that the column module $\mathbb{Z}^2$ over $M_2(\mathbb{Z})$ is a progenerator with endomorphism ring $\mathbb{Z}$, and that it is not free.
:::

::: exercise exr:mrt-count-f3 {level=1}
Let $N$ be the set of $2 \times 3$ matrices over $\mathbb{F}_3$, a left module over $M_2(\mathbb{F}_3)$ by $X \mapsto AX$. How many submodules has $N$?
:::

::: exercise exr:mrt-two-units {level=2}
Let $R$ be a ring and $e = E_{11} + E_{22}$ in $S = M_3(R)$. Show that $e$ is full and $eSe \cong M_2(R)$, so that $M_3(R) \sim M_2(R)$. Which $M_2(R)$-module does the column module $R^3$ give?
:::

::: exercise exr:mrt-basic-product {level=2}
Find the basic ring of $M_2(k) \times M_3(k)$ for a field $k$, with an idempotent $e$ as in @thm:mrt-basic.
:::

::: exercise exr:mrt-k-kk {level=2}
Without the center, show that a field $k$ and $k \times k$ are not Morita equivalent. Count the simple modules up to isomorphism.
:::

::: exercise exr:mrt-z6 {level=2}
Let $R = \mathbb{Z}/6$. Show that $\mathbb{Z}/2$ is a finitely generated projective $R$-module that is not a generator. Find all the progenerators of $R$ up to isomorphism, and the ring $\operatorname{End}_R(P)^{\mathrm{op}}$ for $P = \mathbb{Z}/2 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/3$.
:::

::: exercise exr:mrt-t3 {level=2}
Let $\Lambda = T_3(k)$ be the ring of upper triangular $3 \times 3$ matrices over a field $k$. Compute $\Lambda e\Lambda$ for $e = E_{11}$, $E_{22}$, $E_{33}$ and $E_{11} + E_{33}$. Which sums of the $E_{ii}$ are full? Is $\Lambda$ basic?
:::

::: exercise exr:mrt-converse {level=3}
Let $F \colon R\text{-Mod} \to S\text{-Mod}$ be an equivalence with inverse $G$, and put $P = G(S)$. Show that $P$ is a progenerator, that $\operatorname{End}_R(P)^{\mathrm{op}} \cong S$, and that $F \cong \operatorname{Hom}_R(P, -)$.
:::

::: exercise exr:mrt-artinian {level=3}
Show that "left Artinian" and "left Noetherian" are Morita invariant properties of rings.
:::

::: exercise exr:mrt-local {level=3}
Let $R$ be a local ring. Show that the rings Morita equivalent to $R$ are, up to isomorphism, the rings $M_n(R)$ with $n \geq 1$.
:::

::: exercise exr:mrt-trace {level=3}
The trace ideal $\tau(P)$ of a left $R$-module $P$ is the sum of the images of all maps $P \to R$.

1. Show that $\tau(P)$ is a two-sided ideal, and that $P$ is a generator exactly when $\tau(P) = R$.
2. Show that $\tau(P)P = P$ when $P$ is projective.
3. Find $\tau(\mathbb{Z}/2)$ over $\mathbb{Z}/6$.
:::

::: exercise exr:mrt-basic-unique {level=3}
Let $R$ be left Artinian. Show that the ring $eRe$ of @thm:mrt-basic does not depend on the choice of the $e_i$ and the $i_j$, up to isomorphism. Then show that Morita equivalent left Artinian rings have isomorphic basic rings.
:::

::: exercise exr:mrt-morita1958 {level=4 source=morita1958}
Morita's paper of 1958 shows that the bimodule of an equivalence is a progenerator on both sides. Let $P$ be a progenerator of $R\text{-Mod}$ and $S = \operatorname{End}_R(P)^{\mathrm{op}}$.

1. Show that $P$ is a progenerator as a right $S$-module.
2. Show that $r \mapsto (p \mapsto rp)$ is a ring isomorphism $R \to \operatorname{End}_S(P_S)$.
:::

::: exercise exr:mrt-bass1968 {level=4 source=bass1968}
Bass's book of 1968 describes an equivalence by a pair of bimodules. Let $P$ be a progenerator of $R\text{-Mod}$, $S = \operatorname{End}_R(P)^{\mathrm{op}}$ and $Q = \operatorname{Hom}_R(P, R)$, an $(S, R)$-bimodule with $(sf)(p) = f(p \cdot s)$ and $(fr)(p) = f(p)r$.

1. Show that $p \otimes f \mapsto f(p)$ is an isomorphism $P \otimes_S Q \to R$ of $(R, R)$-bimodules.
2. Show that $f \otimes p \mapsto (x \mapsto f(x)p)$ is an isomorphism $Q \otimes_R P \to S$ of $(S, S)$-bimodules.
3. Deduce that $Q \otimes_R -$ is an inverse equivalence of $P \otimes_S -$.
:::

::: exercise exr:mrt-compute-basic {level=2 compute=true}
For a prime $p$ and sizes $n_1, \dots, n_r$, let $R = M_{n_1}(\mathbb{F}_p) \times \dots \times M_{n_r}(\mathbb{F}_p)$, as block diagonal matrices, and let $e$ have one $1$ in each block. For $p = 2$ with sizes $(2, 2, 3)$, $p = 3$ with $(1, 2, 2)$, and $p = 5$ with $(3, 1, 1, 2)$, find $\dim R$, $\dim ReR$ and $\dim eRe$ with a program, such as `BasicAlgebra` of `examples/A6/morita`. Explain why $\dim eRe = r$, and why the program must reject $e = 1$ when some $n_i > 1$.
:::

::: exercise exr:mrt-lean {level=1 lean=true}
In Mathlib, `Matrix.single i j c` is the matrix with the entry $c$ in place $(i, j)$ and $0$ elsewhere, and `IsIdempotentElem a` says $a \cdot a = a$. Show that $E_{11}$ is an idempotent of $M_2(\mathbb{Q})$.

```lean
example : IsIdempotentElem (Matrix.single (0 : Fin 2) (0 : Fin 2) (1 : ℚ)) := by
  sorry
```
:::
