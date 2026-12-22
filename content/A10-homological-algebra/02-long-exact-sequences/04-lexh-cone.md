---
title: The cone
---

## A complex between two complexes

The kernel and the cokernel of a morphism $f\colon A \to B$ of complexes do not decide if $f$ is a quasi-isomorphism in a simple way, since both can have cohomology. One complex does decide it. It is the complex $E$ of @lem:chcx-row-cone.

::: definition def:lexh-cone (Cone of a morphism)
Let $f\colon A \to B$ be a morphism of complexes in an additive category. The **cone of a morphism** $f$ is the complex $\operatorname{cone}(f)$ with
$$ \operatorname{cone}(f)^i = A^{i+1} \oplus B^i, \qquad d(a, b) = (-da,\ fa + db) . $$ {#eq:lexh-cone}
It comes with the two morphisms of complexes
$$ B \xrightarrow{\ \iota\ } \operatorname{cone}(f) \xrightarrow{\ \pi\ } A[1], \qquad \iota(b) = (0, b), \qquad \pi(a, b) = a . $$ {#eq:lexh-iota-pi}
:::

As in Chapter 1 the letters $a$ and $b$ stand for morphisms from an object $X$. In a category of modules they are elements. We have $d^2(a, b) = (d^2a,\ -fda + dfa + d^2b) = 0$. The minus sign in the first component makes this work, and it is also the sign of the shift $A[1]$. So $\iota$ and $\pi$ commute with the differentials, and $A[1]$ appears with its own differential, as promised in @sec:chcx-shift. @fig:lexh-cone shows the three arrows.

::: figure fig:lexh-cone {fig=a10-lexh-cone width=0.95}
The cone of $f$. The upper row is $A[1]$, with the differential $-d$, and the lower row is $B$. The colored arrow $f$ joins them. A square with two paths gives $fda$ and $-fda$, so $d^2 = 0$.
:::

::: example ex:lexh-cones (Three cones)
1. *One map of objects.* Let $u\colon M \to N$ be a morphism of an abelian category, read as a morphism of complexes in degree $0$. Then $\operatorname{cone}(u)$ is $M \xrightarrow{u} N$ in the degrees $-1$ and $0$. Its cohomology is $H^{-1} = \ker u$ and $H^0 = \operatorname{coker} u$. So the cone contains the kernel and the cokernel at the same time, in different degrees.
2. *Multiplication by $6$ on $\mathbb{Z}$.* The cone is $\mathbb{Z} \xrightarrow{6} \mathbb{Z}$, with $H^{-1} = 0$ and $H^0 = \mathbb{Z}/6$. In general, if $C$ is a complex of torsion-free groups, the cone of $n\colon C \to C$ has the cohomology of $C/nC$. @prop:lexh-ses-cone gives the reason.
3. *The identity.* $\operatorname{cone}(1_A)$ has the terms $A^{i+1} \oplus A^i$ and $d(a, a') = (-da,\ a + da')$. Put $h(a, a') = (a', 0)$. Then
$$ dh(a, a') + hd(a, a') = (-da',\ a') + (a + da',\ 0) = (a, a') . $$ {#eq:lexh-cone-identity}
So $\operatorname{cone}(1_A)$ is contractible, for every complex $A$.
:::

## The sequence of a cone

::: proposition prop:lexh-cone-sequence (The sequence of the cone)
Let $f\colon A \to B$ be a morphism of complexes in an abelian category. The sequence
$$ 0 \to B \xrightarrow{\ \iota\ } \operatorname{cone}(f) \xrightarrow{\ \pi\ } A[1] \to 0 $$ {#eq:lexh-cone-ses}
is exact, and its connecting morphism $H^i(A[1]) = H^{i+1}(A) \to H^{i+1}(B)$ is $H^{i+1}(f)$. So there is a long exact sequence
$$ \cdots \to H^i(A) \xrightarrow{H^i(f)} H^i(B) \xrightarrow{H^i(\iota)} H^i(\operatorname{cone}(f)) \xrightarrow{H^i(\pi)} H^{i+1}(A) \xrightarrow{H^{i+1}(f)} H^{i+1}(B) \to \cdots . $$ {#eq:lexh-cone-long}
:::

::: proof
The sequence is exact in each degree. Let $a\colon X \to A^{i+1}$ satisfy $da = 0$. It lifts to $(a, 0)$, and $d(a, 0) = (0, fa) = \iota(fa)$. By @prop:lexh-delta-formula the connecting morphism sends $[a]$ to $[fa]$.
:::

::: corollary cor:lexh-cone-qis (The cone decides)
A morphism $f$ of complexes in an abelian category is a quasi-isomorphism exactly when $\operatorname{cone}(f)$ is acyclic.
:::

::: proof
In @eq:lexh-cone-long all $H^i(\operatorname{cone}(f))$ are $0$ exactly when all $H^i(f)$ are isomorphisms.
:::

This is @lem:chcx-row-cone again, with a shorter proof. The complex $\operatorname{cone}(f)$ is a double complex with two columns, one for $A$ and one for $B$, and it is the smallest example of the filtered complexes of Chapter 9.

::: algorithm alg:lexh-cone (The matrices of the cone)
Input: two bounded complexes of free modules of finite rank and the matrices $f^i$ of a morphism $A \to B$. Output: the matrices of the differential of $\operatorname{cone}(f)$.

1. For each $i$ use the basis of $A^{i+1}$, followed by the basis of $B^i$.
2. Put $-d_A^{i+1}$ into the block from $A^{i+1}$ to $A^{i+2}$, $f^{i+1}$ into the block from $A^{i+1}$ to $B^{i+1}$, and $d_B^i$ into the block from $B^i$ to $B^{i+1}$.
:::

```go file=examples/A10/lexh/cone.go region=cone
put(d, 0, 0, -1, a.D(i+1))
put(d, a.Dim(i+2), 0, 1, f(i+1))
put(d, a.Dim(i+2), a.Dim(i+1), 1, b.D(i))
```

## Contractible cones

An acyclic cone means that $f$ is a quasi-isomorphism. A contractible cone means more.

::: theorem thm:lexh-cone-contractible (Contractible cones)
A morphism $f\colon A \to B$ of complexes in an additive category is a homotopy equivalence exactly when $\operatorname{cone}(f)$ is contractible.
:::

::: proof
Let $h$ be a homotopy with $dh + hd = 1$ on $\operatorname{cone}(f)$. It has four components:
$$ h(a, b) = (pa + gb,\ ta + qb) $$
with $p\colon A^{i+1} \to A^i$, $g\colon B^i \to A^i$, $t\colon A^{i+1} \to B^{i-1}$ and $q\colon B^i \to B^{i-1}$, for every $i$. We compute
$$ \begin{aligned} dh(a, b) &= \bigl(-dpa - dgb,\ fpa + fgb + dta + dqb\bigr), \\ hd(a, b) &= \bigl(-pda + gfa + gdb,\ -tda + qfa + qdb\bigr) . \end{aligned} $$ {#eq:lexh-contraction}
The sum is $(a, b)$. Compare the terms with $b$ in the first component: $gd = dg$, so $g\colon B \to A$ is a morphism of complexes. The terms with $a$ in the first component give $gf - 1 = dp + pd$. The terms with $b$ in the second component give $1 - fg = dq + qd$. So $g$ is an inverse of $f$ in $\mathsf{K}(\mathcal{A})$.

Conversely, let $g$ be a morphism of complexes with $gf - 1 = dp + pd$ and $1 - fg = dq + qd$. Put $h_0(a, b) = (pa + gb,\ qb)$. This is $h$ with $t = 0$, and @eq:lexh-contraction gives
$$ dh_0 + h_0d = 1 + N, \qquad N(a, b) = \bigl(0,\ (fp + qf)a\bigr) . $$
Here $N^2 = 0$. Also, $dh_0 + h_0d$ commutes with $d$, since $d(dh_0 + h_0d) = dh_0d = (dh_0 + h_0d)d$. So $N$ commutes with $d$. Put $h = h_0(1 - N)$. Then
$$ dh + hd = (dh_0 + h_0d)(1 - N) = (1 + N)(1 - N) = 1 . $$
So $\operatorname{cone}(f)$ is contractible.
:::

The correction by $N$ is needed because the two homotopies $p$ and $q$ were chosen independently. The theorem and @cor:lexh-cone-qis put the two notions of Chapter 1 side by side. Contractible complexes belong to homotopy equivalences, and acyclic complexes to quasi-isomorphisms.

::: check chk:lexh-cone
1. Let $A$ be a complex in an abelian category. What is the cone of $0\colon A \to 0$, and what is the cone of $0\colon 0 \to A$?
2. Let $P$ be $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ in the degrees $-1$ and $0$, with the quasi-isomorphism $f\colon P \to \mathbb{Z}/2$. Write $\operatorname{cone}(f)$. Is it acyclic, and is it contractible?
3. What goes wrong with $d(a, b) = (da,\ fa + db)$?
:::
