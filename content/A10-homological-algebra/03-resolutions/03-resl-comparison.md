---
title: The comparison theorem
---

## Lifting a morphism

On the resolution @eq:resl-over-z4 the identity of $\mathbb{Z}/2$ lifts to the identities in every degree, and also to the multiplications by $3$. The two lifts differ by multiplication by $2$, which is a differential. This holds in general, and each step uses the same lemma.

::: lemma lem:resl-lift (Lifting through an exact sequence)
Let $A \xrightarrow{f} B \xrightarrow{g} C$ be exact at $B$ in an abelian category, and let $P$ be projective. For each $x\colon P \to B$ with $gx = 0$ there is a $y\colon P \to A$ with $fy = x$.
:::

::: proof
The morphism $x$ factors through $\ker g$, and $\ker g = \operatorname{im} f$. The morphism $A \to \operatorname{im} f$ is epi, so $P \to \operatorname{im} f$ lifts to $A$.
:::

::: lean lem:resl-lift
:::

::: theorem thm:resl-comparison (Comparison theorem)
Let $f\colon M \to N$ be a morphism in an abelian category $\mathcal{A}$.

1. Let $P$ be a complex of projective objects with $P^i = 0$ for $i > 0$, and let $\varepsilon\colon P \to M$ be a morphism of complexes. Let $\eta\colon Q \to N$ be a quasi-isomorphism from a complex with $Q^i = 0$ for $i > 0$. Then there is a morphism of complexes $\varphi\colon P \to Q$ with $\eta\varphi = f\varepsilon$, and any two such morphisms are homotopic.
2. Let $I$ be a complex of injective objects with $I^i = 0$ for $i < 0$, and let $\eta\colon N \to I$ be a morphism of complexes. Let $\varepsilon\colon M \to Q$ be a quasi-isomorphism to a complex with $Q^i = 0$ for $i < 0$. Then there is a morphism of complexes $\varphi\colon Q \to I$ with $\varphi\varepsilon = \eta f$, and any two such morphisms are homotopic.
:::

::: lean thm:resl-comparison
:::

This is the **comparison theorem for resolutions**. In part 1 the terms of $Q$ need not be projective, and $P$ need not be exact. @fig:resl-lift shows one step of the proof.

::: figure fig:resl-lift {fig=a10-resl-lift width=0.95}
One step of the proof. The colored composite $P_n \to P_{n-1} \to Q_{n-1}$ goes to $0$ in $Q_{n-2}$. The lower row is exact at $Q_{n-1}$ and $P_n$ is projective, so the composite lifts to the dashed arrow $\varphi_n$.
:::

::: proof
Part 2 is part 1 in the category $\mathcal{A}^{\mathrm{op}}$. We prove part 1, and write $Q_n = Q^{-n}$ too. The row $\cdots \to Q_1 \to Q_0 \xrightarrow{\eta} N \to 0$ is exact.

*A lift exists.* Since $\eta$ is epi, $f\varepsilon\colon P_0 \to N$ lifts to $\varphi_0\colon P_0 \to Q_0$. For $n = 1$ we have $\eta\varphi_0 d = f\varepsilon d = 0$. For $n \geq 2$ we have $d\varphi_{n-1}d = \varphi_{n-2}dd = 0$. So in each case @lem:resl-lift gives $\varphi_n\colon P_n \to Q_n$ with $d\varphi_n = \varphi_{n-1}d$.

*Two lifts are homotopic.* Let $\theta = \varphi - \varphi'$ for two lifts. We construct $s_n\colon P_n \to Q_{n+1}$ with
$$ \theta_n = d s_n + s_{n-1} d , $$ {#eq:resl-homotopy-step}
where $s_{-1} = 0$. For $n = 0$ we have $\eta\theta_0 = 0$, so @lem:resl-lift gives $s_0$ with $ds_0 = \theta_0$. For $n \geq 1$,
$$ d(\theta_n - s_{n-1}d) = \theta_{n-1}d - ds_{n-1}d = (\theta_{n-1} - ds_{n-1})d = s_{n-2}dd = 0 . $$
So $\theta_n - s_{n-1}d$ lifts to $s_n\colon P_n \to Q_{n+1}$. With $s^{-n} = s_n$ these morphisms are a homotopy (@def:chcx-homotopy).
:::

::: corollary cor:resl-unique (Two resolutions of an object)
Let $P$ and $P'$ be projective resolutions of $M$. There is a homotopy equivalence $\varphi\colon P \to P'$ with $\varepsilon'\varphi = \varepsilon$, and it is unique up to homotopy. The same holds for two injective resolutions $I$ and $I'$ of $M$, with a homotopy equivalence $\varphi\colon I \to I'$ such that $\varphi\eta = \eta'$.
:::

::: lean cor:resl-unique
:::

@exr:resl-unique asks for the proof. Let $\mathcal{A}$ have enough projectives, and choose a projective resolution $P_M$ of every object $M$. A composite of lifts lifts the composite. So the classes of the lifts $P_M \to P_N$ make an additive functor $\mathcal{A} \to \mathsf{K}(\mathcal{A})$, and another choice of the resolutions gives an isomorphic functor. The same holds for injective resolutions.

## What every resolution shares

::: proposition prop:resl-invariant (Independence of the choice) {lean="none: the proof is long and is left to a later pass"}
Let $F\colon \mathcal{A} \to \mathcal{B}$ be an additive functor between abelian categories, and let $P$ and $P'$ be projective resolutions of $M$. Then $H^i(F(P)) \cong H^i(F(P'))$ for every $i$. If $H^{-n}(F(P)) \neq 0$, then every projective resolution of $M$ has a nonzero term of degree $-n$. The same holds for injective resolutions and the degree $n$.
:::

::: proof
$F$ keeps homotopy equivalences (@prop:chcx-additive-homotopy), and homotopic morphisms agree on cohomology (@prop:chcx-homotopy-cohomology). A nonzero cohomology needs a nonzero term.
:::

This answers the question of @sec:resl-opening. Chapter 4 gives the objects $H^i(F(P))$ a name.

::: example ex:resl-infinite (Rows that never end)
Let $F = - \otimes \mathbb{Z}/2$. Over $\mathbb{Z}/4$ it turns every map of @eq:resl-over-z4 into $0$. So $H^{-n}(F(P)) = \mathbb{Z}/2$ for every $n \geq 0$. Over $R = \mathbb{Z}[C_2]$ the ring elements $2$, $1 - g$ and $1 + g$ all act on $\mathbb{Z}/2$ as $0$. So $F$ turns every map of @eq:resl-over-zc2 into $0$, and $H^{-n}(F(P)) = (\mathbb{Z}/2)^2$ for every $n \geq 1$. So over both rings no projective resolution of $\mathbb{Z}/2$ is finite.
:::

## Two lifts and their homotopy

::: example ex:resl-compare (A short and a longer resolution)
Let $k$ be a field and $R = k[x]$, and let $x$ act on $k$ as $0$. The module $k$ has the resolution $P$ with $P_1 = P_0 = R$ and $d(r) = xr$. A second person takes two generators, both equal to $1$. So $Q_1 = Q_0 = R^2$, with $d(u, v) = (xu + v, -v)$ and $\eta(a, b) = a(0) + b(0)$. This $Q$ is a resolution. The map $d$ is one to one, and $\eta(a, b) = 0$ means that $a + b = xu$ for some $u$, so $(a, b) = d(u, -b)$.

*Morphisms.* We lift the identity of $k$ in both directions, by $\varphi_0(1) = \varphi_1(1) = (1, 0)$ and by $\psi_0(a, b) = a + b$, $\psi_1(u, v) = u$. Then $d\varphi_1(1) = (x, 0) = \varphi_0(x)$ and $\psi_0d(u, v) = xu = d\psi_1(u, v)$. Further $\psi\varphi = 1$, and $\varphi\psi$ is not the identity. Put $s_0(a, b) = (0, -b)$. In degree $0$ we get $ds_0(a, b) = (-b, b) = (a, b) - \varphi_0\psi_0(a, b)$. In degree $-1$ we get $s_0d(u, v) = (0, v) = (u, v) - \varphi_1\psi_1(u, v)$. So $1 - \varphi\psi = ds + sd$, and $P$ and $Q$ are homotopy equivalent.

*Another lift.* The first person can also send $1$ to the second generator: $\varphi'_0(1) = (0, 1)$. Then $\varphi'_1(1) = (1, -x)$, because $d(1, -x) = (0, x)$. The homotopy from $\varphi'$ to $\varphi$ is $s_0(1) = (0, 1)$. Indeed $ds_0(1) = (1, -1) = \varphi_0(1) - \varphi'_0(1)$ and $s_0d(1) = (0, x) = \varphi_1(1) - \varphi'_1(1)$. See @fig:resl-homotopy.
:::

::: figure fig:resl-homotopy {fig=a10-resl-homotopy width=0.95}
Two lifts of the identity of $k$ over $R = k[x]$, from the short resolution to the longer one. The dashed arrow $s_0$ joins them: $\varphi_0 - \varphi'_0 = ds_0$ on the right and $\varphi_1 - \varphi'_1 = s_0d$ on the left.
:::

::: algorithm alg:resl-lift (Lift of a map and homotopy between two lifts)
Input: over a finite dimensional algebra over a finite field, a complex $P$ of free modules of finite rank and a resolution $Q$ of $N$ by such modules. Further, maps $\varphi_0$ and $\varphi'_0$ on $P_0$ that lift the same $f\colon M \to N$, and a last degree $L$. Output: lifts $\varphi$ and $\varphi'$ in the degrees $n \leq L$, and a homotopy $s$ from $\varphi'$ to $\varphi$ in the degrees $n < L$.

1. For $n = 1, \dots, L$ and each basis element $e$ of $P_n$ solve $d(y) = \varphi_{n-1}(d(e))$ in $Q_n$, and put $\varphi_n(e) = y$. Find $\varphi'$ in the same way.
2. For $n = 0, \dots, L - 1$ and each basis element $e$ of $P_n$ solve $d(y) = \varphi_n(e) - \varphi'_n(e) - s_{n-1}(d(e))$ in $Q_{n+1}$, and put $s_n(e) = y$.
:::

In `examples/A10/resl` step 2 is a loop over the maps `t[n]` $= \varphi_n - \varphi'_n$.

```go file=examples/A10/resl/resl.go region=homotopy
var s []Map
for n := 0; n < len(t) && n < len(q); n++ {
    var rhs [][]int64
    for j, v := range t[n].Cols {
        if n > 0 {
            v = a.sub(v, a.Apply(s[n-1], p[n-1].Cols[j]), 1)
        }
        rhs = append(rhs, v)
    }
    sol, err := a.Solve(q[n], rhs)
    if err != nil {
        return nil, err
    }
    s = append(s, Map{Rank: len(q[n].Cols), Cols: sol})
}
```

::: check chk:resl-comparison
1. In the proof, where do we use that $P_n$ is projective, and where that the row of $Q$ is exact?
2. The two lifts of the start of this section are multiplication by $3$ and by $1$ on @eq:resl-over-z4. Find $s_n$ with $2 = ds_n + s_{n-1}d$ for all $n \geq 0$.
3. Find a projective resolution of $\mathbb{Z}$ over $\mathbb{Z}$ with $P_1 \neq 0$, and a homotopy equivalence from it to $\mathbb{Z}$.
:::
