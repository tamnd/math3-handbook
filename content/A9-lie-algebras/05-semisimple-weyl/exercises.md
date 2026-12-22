---
title: Exercises
---

Unless an exercise says otherwise, $L$ is a semisimple Lie algebra over $\mathbb{C}$, and modules have finite dimension.

::: exercise exr:ssla-parts {level=1}
Find the abstract Jordan decomposition of
$$ x = \begin{bmatrix} 3 & 1 & 0 \\ -1 & 1 & 0 \\ 0 & 0 & -4 \end{bmatrix} \in \mathfrak{sl}_3(\mathbb{C}) $$
and the eigenvalues of $\operatorname{ad} x$.
:::

::: exercise exr:ssla-casimir-c2 {level=1}
Compute the Casimir element of $\operatorname{tr}(xy)$ on $\mathbb{C}^2$ from the basis $e + f$, $h$, $e - f$ of $\mathfrak{sl}_2$. Check that it is $\tfrac32I$.
:::

::: exercise exr:ssla-line-e {level=1}
Find all submodules of $\mathbb{C}^2$ for $\mathbb{C}e$, for $\mathfrak{b}_2$ and for $\mathfrak{sl}_2$. In each case, which ones have a complement?
:::

::: exercise exr:ssla-cube {level=1}
Write $V(1) \otimes V(1) \otimes V(1)$ as a direct sum of modules $V(m)$ of $\mathfrak{sl}_2$. What are the eigenvalues of $ef + \tfrac12h^2 + fe$ on it?
:::

::: exercise exr:ssla-derivation-parts {level=2}
Prove @lem:ssla-derivation-parts again. Let $b : L \otimes L \to L$ be the linear map with $b(x \otimes y) = [x, y]$. Show that $D$ is a derivation exactly when $Db = bD'$ with $D' = D \otimes 1 + 1 \otimes D$. Find the parts of $D'$.
:::

::: exercise exr:ssla-casimir-commutes {level=2}
Prove @prop:ssla-casimir-commutes again. Let $\beta$ be nondegenerate, symmetric and invariant on a Lie algebra $L$ over a field $k$. Use the isomorphism $L \otimes L \to \operatorname{End}(L)$ that sends $u \otimes v$ to $z \mapsto \beta(v, z)u$. Which element goes to $\operatorname{id}$?
:::

::: exercise exr:ssla-casimir-scalar {level=2}
Let $L$ be simple, and let $V$ be an irreducible module that is not trivial.

1. Show that $\beta_V = j\kappa$ for a number $j \neq 0$.
2. Show that $c_\kappa$ acts on $V$ as $j\dim L/\dim V$. Find $j$ for $V(m)$.
:::

::: exercise exr:ssla-sl-n {level=2}
Show that the Casimir element of $\operatorname{tr}(xy)$ on $\mathfrak{sl}_n$ acts on $\mathbb{C}^n$ as $(n^2 - 1)/n$, by a computation with matrix units. So it is $8/3$ for $n = 3$.
:::

::: exercise exr:ssla-codim-one {level=2}
Let $V$ be an $L$-module, and $W$ a submodule of codimension $1$. Prove @lem:ssla-codim-one again by induction on $\dim V$. Pass to a faithful action, and use $V = \ker c^N \oplus \operatorname{im} c^N$ for $c = c_V$ and $N = \dim V$.
:::

::: exercise exr:ssla-converse {level=2}
Let $L \neq 0$ be any Lie algebra of finite dimension over $\mathbb{C}$ such that every submodule of every module has a complement. Show that $L$ is semisimple.
:::

::: exercise exr:ssla-compute-sl3 {level=2 compute=true}
Use the Go functions `Gram`, `Dual` and `Casimir` to compute the Casimir element of $\mathfrak{sl}_3$ with the trace form of $\mathbb{C}^3$. Check the scalar $8/3$ on $\mathbb{C}^3$ and the scalar $6$ on the adjoint module.
:::

::: exercise exr:ssla-lean {level=2 lean=true}
Prove in Lean that an operator on a space of finite dimension over a perfect field is the sum of a semisimple and a nilpotent operator that commute. Use `Module.End.exists_isNilpotent_isSemisimple`.

```lean
import Mathlib

example (K V : Type*) [Field K] [PerfectField K] [AddCommGroup V] [Module K V]
    [FiniteDimensional K V] (f : Module.End K V) :
    ∃ s n : Module.End K V, s.IsSemisimple ∧ IsNilpotent n ∧ Commute s n ∧ f = s + n := by
  sorry
```
:::

::: exercise exr:ssla-weyl {level=3}
Prove @thm:ssla-weyl from @prop:ssla-whitehead. For a submodule $W \subseteq V$, take any linear projection $\pi$ of $V$ onto $W$. Study the maps $x\pi$ in $\operatorname{Hom}(V, W)$.
:::

::: exercise exr:ssla-preserve-jordan {level=3}
Prove @thm:ssla-preserve-jordan without @prop:ssla-parts-in-l. Let $\varphi(x) = s + n$ be the decomposition of the operator $\varphi(x)$. Show that $s - \varphi(x_s)$ commutes with $\varphi(L)$, and study it on the irreducible submodules.
:::

::: exercise exr:ssla-whitehead {level=3}
Prove @prop:ssla-whitehead without @lem:ssla-codim-one.

1. Let $V$ be faithful and irreducible, with $c_V = \lambda$. Show that $\delta(x) = xv$ for $v = \lambda^{-1}\sum_i x_i\delta(y_i)$.
2. Prove the proposition for every irreducible $V$, and then for every $V$ by induction on $\dim V$.
:::

::: exercise exr:ssla-so4 {level=3}
Let $L = A \times B$ with $A = B = \mathfrak{sl}_2(\mathbb{C})$. By @prop:lalg-so4 this is $\mathfrak{so}_4(\mathbb{C})$. Let $(a, b)$ act on $V(m) \otimes V(n)$ by $a \otimes 1 + 1 \otimes b$. Show that these modules are irreducible, that no two are isomorphic, and that every irreducible $L$-module is isomorphic to one of them.
:::

::: exercise exr:ssla-casimir-waerden {level=4 source=casimirwaerden1935}
This is the idea of the first algebraic proof, for $\mathfrak{sl}_2(\mathbb{C})$. Do not use Section 5.5, @prop:sltw-complete-reducibility or @exr:sltw-second-proof. Part 2 repeats the main step of Section 2.7, and parts 1 and 3 are new. Let $c = ef + \tfrac12h^2 + fe$, and let $W \subseteq V$ be modules with $W \cong V(m)$ and $V/W \cong V(n)$.

1. Let $m \neq n$. Show that $W$ has a complement.
2. Let $m = n$. Show that $ef^{m+1}v = (m + 1)f^m(h - m)v$ for every $v \in V$ with $ev = 0$. Deduce that $h$ is diagonal on the generalized eigenspace of $h$ for $m$, and that $W$ has a complement.
3. Prove complete reducibility for all modules of $\mathfrak{sl}_2(\mathbb{C})$.
:::

::: exercise exr:ssla-weyl-su2 {level=4 source=weyl1925}
Let $V$ be a module of $\mathfrak{sl}_2(\mathbb{C})$. Use two facts from [@hall2015]. There is a continuous representation $\Phi$ of $G = \operatorname{SU}(2)$ on $V$ with $\Phi(\exp x) = \exp(x_V)$ for $x \in \mathfrak{su}_2$. There is a linear integral on the continuous functions on $G$, with $\int F\,dg \ge 0$ for $F \ge 0$, $\int 1\,dg = 1$ and $\int F(ug)\,dg = \int F(g)\,dg$ for $u \in G$.

1. Show that $V$ has a hermitian inner product with $\langle \Phi(g)v, \Phi(g)w \rangle = \langle v, w \rangle$ for all $g \in G$.
2. Show that every $x \in \mathfrak{su}_2$ acts by a skew-hermitian operator. Deduce Weyl's theorem for $\mathfrak{sl}_2(\mathbb{C})$.
3. Deduce that $h$ is diagonalizable on $V$ with integer eigenvalues.
:::
