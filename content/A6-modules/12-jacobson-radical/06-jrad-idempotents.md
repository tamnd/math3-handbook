---
title: Lifting idempotents
---

## The lifting step

Let $N$ be a two-sided ideal of $R$, and let $a \in R$ have an idempotent image in $R/N$, that is, $a^2 - a \in N$. We look for an idempotent $e$ with $e - a \in N$. In $R = \mathbb{Z}/72$ with $N = (6)$, the element $a = 3$ has $a^2 - a = 6 \in N$, and $3$ is not idempotent. The step
$$ a \mapsto b = 3a^2 - 2a^3 $$
works like Newton's method: it squares the error. Write $n = a^2 - a$ and $c = 1 - 2a$. Then $b - a = nc$, and $c^2 = 1 + 4n$, so
$$ b^2 - b = n + 2anc + n^2c^2 - nc = n(1 - c^2) + n^2c^2 = n^2(4n - 3) . $$
The elements $a$, $n$, $b$ and $c$ are polynomials in $a$, so they commute, and the computation is valid in any ring.

::: theorem thm:jrad-lifting-idempotents (Lifting idempotents)
Let $N$ be a nil two-sided ideal of $R$, and $a \in R$ with $n = a^2 - a \in N$. Define $a_0 = a$ and $a_{i+1} = 3a_i^2 - 2a_i^3$. If $n^m = 0$ and $2^k \geq m$, then $e = a_k$ is an idempotent with $e - a \in N$.
:::

::: proof
We show by induction that $a_i - a \in N$ and $a_i^2 - a_i = n^{2^i} u_i$ for a polynomial $u_i$ in $a$ with integer coefficients. For $i = 0$ take $u_0 = 1$. If it holds for $i$, let $n_i = a_i^2 - a_i \in N$. The computation above gives $a_{i+1} - a_i = n_i(1 - 2a_i) \in N$ and
$$ a_{i+1}^2 - a_{i+1} = n_i^2(4n_i - 3) = n^{2^{i+1}} u_i^2 (4n_i - 3) . $$
So $e = a_k$ has $e - a \in N$ and $e^2 - e = n^{2^k} u_k = 0$.
:::

::: lean thm:jrad-lifting-idempotents
:::

In $\mathbb{Z}/72$ with $a = 3$ the steps are $3 \mapsto 45 \mapsto 9$ (@fig:jrad-lifting). The errors $a_i^2 - a_i$ are $6$, $36$ and $0$, and indeed $6^2 = 36$ and $36^2 = 0$. The idempotent $9$ and its complement $1 - 9 = 64$ split $\mathbb{Z}/72 \cong \mathbb{Z}/8 \times \mathbb{Z}/9$, since $9 \equiv 1 \pmod 8$ and $9 \equiv 0 \pmod 9$. They lift the idempotents $3$ and $4$ of $\mathbb{Z}/6 \cong \mathbb{Z}/2 \times \mathbb{Z}/3$.

::: figure fig:jrad-lifting {fig=a6-jrad-lifting width=0.8}
The $72$ elements of $\mathbb{Z}/72$ on a circle, with the class $3 + (6)$ marked: the twelve elements $3, 9, 15, \dots, 69$. The step $a \mapsto 3a^2 - 2a^3$ sends $3$ to $45$ and $45$ to $9$, inside the class. The errors $a^2 - a$ are $6$, $36$ and $0$, so $9$ is idempotent.
:::

::: algorithm alg:jrad-lift (Lifting an idempotent) {lean="none: the proof needs the explicit iteration and its bound on the number of steps, which are not in Lean yet"}
Input: a ring $R$, a test for membership in a nil ideal $N$, an element $a$ with $a^2 - a \in N$, and a bound $s$ on the steps. Output: an idempotent $e$ with $e - a \in N$.

1. check that $a^2 - a \in N$
2. repeat at most $s$ times: if $a^2 = a$, stop; else replace $a$ by $3a^2 - 2a^3$, and check that the new $a$ is in the old class modulo $N$
3. check that $a^2 = a$, and return $e = a$
:::

The function `Lift` of `examples/A6/radical` works over any type with the ring operations it needs. The tests run it in $\mathbb{Z}/72$, $\mathbb{Z}/100$ and the $2 \times 2$ matrices over $\mathbb{Z}/4$.

```go file=examples/A6/radical/radical.go region=lift
for range maxSteps {
    e2 := r.Mul(e, e)
    if r.Equal(e2, e) {
        break
    }
    e = r.Sub(r.Scale(3, e2), r.Scale(2, r.Mul(e2, e))) // 3e^2 - 2e^3
    if !inN(r.Sub(e, a)) {
        return e, errors.New("radical: a step left the class of a")
    }
}
```

A full set of idempotents lifts as well. Idempotents $e_1, \dots, e_r$ are orthogonal when $e_i e_j = 0$ for $i \neq j$, and complete when $e_1 + \dots + e_r = 1$.

::: proposition prop:jrad-lift-orthogonal (Lifting orthogonal idempotents)
Let $N$ be a nil two-sided ideal of $R$, and $\bar e_1, \dots, \bar e_r$ complete orthogonal idempotents of $\bar R = R/N$. Then there are complete orthogonal idempotents $e_1, \dots, e_r$ of $R$ with images $\bar e_i$.
:::

::: proof
Induction on $r$. For $r = 1$, $\bar e_1 = 1$, and $e_1 = 1$. For $r \geq 2$, lift $\bar e_1$ to an idempotent $e_1$ by @thm:jrad-lifting-idempotents, and let $f = 1 - e_1$. The ring $S = fRf$ has the identity $f$, and its elements $y$ have $e_1 y = y e_1 = 0$. The map $S \to \bar f \bar R \bar f$ is onto, with kernel $S \cap N = fNf$, a nil ideal of $S$. The elements $\bar e_2, \dots, \bar e_r$ lie in $\bar f \bar R \bar f$, since $\bar f = 1 - \bar e_1$ and $\bar e_1\bar e_i = \bar e_i\bar e_1 = 0$. There they are complete orthogonal idempotents with sum $\bar f$. By induction they lift to complete orthogonal idempotents $e_2, \dots, e_r$ of $S$, with sum $f$. Then $e_1, \dots, e_r$ are orthogonal, with sum $e_1 + f = 1$.
:::

::: lean prop:jrad-lift-orthogonal
:::

## Principal indecomposable modules

If $e$ is an idempotent of $R$ and $e = f + f'$ with orthogonal idempotents $f, f' \neq 0$, then $Re = Rf \oplus Rf'$. Here $Rf \subseteq Re$, since $f = fe$, and in the same way $Rf' \subseteq Re$. Also $x = xe = xf + xf'$ for $x \in Re$, and $y = rf = sf'$ gives $y = yf = sf'f = 0$. Conversely, let $Re = A \oplus B$ with $A, B \neq 0$, and write $e = f + f'$ with $f \in A$ and $f' \in B$. For $x \in A$ we get $x = xe = xf + xf'$ with $xf \in A$ and $xf' \in B$, so $xf = x$ and $xf' = 0$. With $x = f$ this gives $f^2 = f$ and $ff' = 0$. Since $xf = x$ for each $x \in A$ and $A \neq 0$, also $f \neq 0$. The same holds for $B$, so $f$ and $f'$ are nonzero orthogonal idempotents.

::: definition def:jrad-principal-indecomposable (Principal indecomposable modules)
An idempotent $e \neq 0$ is a **primitive idempotent** when it is not the sum of two nonzero orthogonal idempotents, that is, when $Re$ is indecomposable. For a left Artinian ring $R$, a **principal indecomposable module** is a left module $Re$ with $e$ a primitive idempotent.
:::

::: lean def:jrad-principal-indecomposable
:::

Let $R$ be left Artinian with $J = J(R)$. Write the semisimple ring $\bar R = R/J$ as a direct sum of simple left ideals, $\bar R = \bar R \bar e_1 \oplus \dots \oplus \bar R \bar e_r$, with complete orthogonal idempotents $\bar e_i$. By @prop:jrad-lift-orthogonal they lift to $e_1, \dots, e_r$, and $R = Re_1 \oplus \dots \oplus Re_r$. For an idempotent $e$, the map $Re \to \bar R \bar e$ is onto with kernel $Re \cap J = Je$, since $x = xe$ for $x \in Re$. So $Re/Je \cong \bar R \bar e$. This quotient is the top of $Re$.

::: proposition prop:jrad-pim-simple (Principal indecomposable and simple modules) {lean="none: the proof needs the lifting of idempotents and projective covers in several steps, a long argument that is not in Lean yet"}
Let $R$ be a left Artinian ring and $J = J(R)$.

1. If $e$ is a primitive idempotent, then $Re/Je$ is simple.
2. For primitive idempotents $e$ and $f$, $Re \cong Rf$ exactly when $Re/Je \cong Rf/Jf$.
3. Each simple module is $Re_i/Je_i$ for one of the $e_i$ above.

So $P \mapsto P/JP$ is a bijection from the principal indecomposable modules to the simple modules, up to isomorphism.
:::

::: proof
1. $Re/Je \neq 0$ by @thm:jrad-nakayama, since $Re \neq 0$ is finitely generated. The left ideal $\bar R \bar e \cong Re/Je$ of $\bar R$ is semisimple. If it is not simple, then $\bar R \bar e = A \oplus B$ with $A, B \neq 0$, and $\bar e = \bar f + \bar f'$ with orthogonal idempotents. These lie in $\bar e \bar R \bar e$, since $\bar e \bar f = (\bar f + \bar f')\bar f = \bar f$ and $\bar f \bar e = \bar f$. The ring $eRe$ has the identity $e$, and $eRe \to \bar e \bar R \bar e$ is onto with the nilpotent kernel $eJe$. By @prop:jrad-lift-orthogonal, $e = f + f'$ with nonzero orthogonal idempotents $f, f' \in eRe$. This contradicts primitivity.

2. An isomorphism $Re \cong Rf$ sends $JRe = Je$ onto $Jf$. Conversely, let $\varphi : Re \to Rf/Jf$ be the composite of $Re \to Re/Je$ and the isomorphism. Since $Re$ is projective, as a summand of $R$, $\varphi$ lifts to $\psi : Re \to Rf$. Then $\psi(Re) + Jf = Rf$, so $\psi$ is onto by @thm:jrad-nakayama. As $Rf$ is projective, $\psi$ splits, and $Re \cong Rf \oplus \ker \psi$. Since $Re$ is indecomposable and $Rf \neq 0$, $\ker \psi = 0$.

3. $Re_i/Je_i \cong \bar R\bar e_i$ is simple by the choice of the $\bar e_i$. So each $e_i$ is primitive. If $e_i = f + f'$ with nonzero orthogonal idempotents, then $Re_i/Je_i \cong Rf/Jf \oplus Rf'/Jf'$. Both summands are nonzero by @thm:jrad-nakayama, which contradicts simplicity. Now let $S$ be simple. Since $S = \sum_i e_i S$, there are $i$ and $s \in S$ with $e_i s \neq 0$. The map $Re_i \to S$, $x \mapsto xs$, is not $0$, so it is onto. Its kernel contains $Je_i$, since $JS = 0$, and $Re_i/Je_i$ is simple. So the kernel is $Je_i$, and $S \cong Re_i/Je_i$.
:::

## Two examples

**The triangular ring $T_2(k)$.** The idempotents $E_{11}$ and $E_{22}$ are primitive, since $T_2(k)E_{jj}$ is the $j$-th column, and the columns are indecomposable, as computed below. So $T_2(k)$ has two principal indecomposable modules (@fig:jrad-pims):

- $P_1 = T_2(k) E_{11} = kE_{11}$, of dimension $1$. It is simple, and $P_1 \cong S_1$.
- $P_2 = T_2(k) E_{22} = kE_{12} + kE_{22}$, of dimension $2$. Its radical $JP_2 = kE_{12}$ is a copy of $S_1$, and its top $P_2/JP_2$ is $S_2$. The submodule $kE_{12}$ is its only submodule other than $0$ and $P_2$, so $P_2$ is indecomposable.

The lifts of $\bar e_1$ are not unique: each $E_{11} + bE_{12}$ is an idempotent of $T_2(k)$ with image $\bar e_1$. The lifting step does real work in $T_3(k)$: $a = E_{11} + E_{23}$ has $a^2 = E_{11}$, so $a^2 - a = -E_{23} \in J$, and one step gives $3E_{11} - 2E_{11} = E_{11}$.

::: figure fig:jrad-pims {fig=a6-jrad-pims width=0.8}
The two principal indecomposable modules of $T_2(k)$. Left: $P_1 = kE_{11}$, the first column, which is simple. Right: $P_2$, the second column, with top $S_2$, spanned by the image of $E_{22}$, above its radical $kE_{12} \cong S_1$. The arrow is left multiplication by $E_{12}$, which sends $E_{22}$ to $E_{12}$.
:::

**The group algebra $\mathbb{F}_p[C_p]$.** It is local, with $R/J \cong \mathbb{F}_p$. An idempotent $e$ of a local ring is $0$ or $1$: one of $e$ and $1 - e$ is a unit, since their sum is $1$, and $e(1 - e) = 0$. So $1$ is the only primitive idempotent, and $R$ is the only principal indecomposable module. Its top is the one simple module $\mathbb{F}_p$, and its radical layers are $p$ copies of $\mathbb{F}_p$, as for $\mathbb{F}_2[C_4]$ in @fig:jrad-loewy.

::: check chk:jrad-idempotents
1. Lift the idempotent $3$ of $\mathbb{Z}/6$ to $\mathbb{Z}/36$.
2. Is $a = E_{11} + E_{12}$ an idempotent of $T_2(k)$? Is $T_2(k) a = T_2(k) E_{11}$? Is $T_2(k) a \cong T_2(k) E_{11}$?
3. Find the principal indecomposable modules of $\mathbb{Z}/72$ and their tops.
:::
