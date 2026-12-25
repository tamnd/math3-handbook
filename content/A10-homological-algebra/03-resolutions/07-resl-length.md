---
title: The length of a resolution
---

## Schanuel's lemma

::: proposition prop:resl-schanuel (Schanuel's lemma) {lean="none: the proof is long and is left to a later pass"}
Let $0 \to K \to P \to M \to 0$ and $0 \to K' \to P' \to M \to 0$ be exact sequences in an abelian category, with $P$ and $P'$ projective. Then $K \oplus P' \cong K' \oplus P$.
:::

This is **Schanuel's lemma**. The proof compares both sides with one object, the pullback of $P$ and $P'$ over $M$ in @fig:resl-schanuel. @exr:resl-schanuel asks for it.

::: figure fig:resl-schanuel {fig=a10-resl-schanuel width=0.95}
The pullback $W$ of the two epis. The colored row and the colored column are exact and end in projective objects, so both split. Hence $W \cong K' \oplus P$ and $W \cong K \oplus P'$.
:::

## Dimensions

::: definition def:resl-syzygy (Syzygies) {lean="none: the definition is left to a later pass, with the results that use it"}
Let $P$ be a projective resolution of $M$. Put $\Omega_0(P) = M$, $\Omega_1(P) = \ker \varepsilon$ and $\Omega_n(P) = \ker d_{n-1}$ for $n \geq 2$. For modules, $\Omega_n(P)$ is the $n$-th **syzygy module** of $M$ in the resolution $P$.
:::

The rows $0 \to \Omega_{n+1}(P) \to P_n \to \Omega_n(P) \to 0$ are exact for all $n \geq 0$. For @eq:resl-over-z4 every syzygy is $\mathbb{Z}/2$.

::: definition def:resl-dimension (Projective and injective dimension)
The **projective dimension** $\operatorname{pd} M$ is the least $n \geq 0$ such that $M$ has a projective resolution of length at most $n$. The **injective dimension** $\operatorname{id} M$ is the least $n \geq 0$ such that $M$ has an injective resolution of length at most $n$. If there is no such $n$, the dimension is $\infty$.
:::

::: lean def:resl-dimension
:::

So $\operatorname{pd} M = 0$ exactly when $M$ is projective, and $\operatorname{pd} 0 = 0$. A short resolution gives an upper bound. The next theorem says that one resolution decides.

::: theorem thm:resl-syzygy (One resolution decides) {lean="none: the proof is long and is left to a later pass"}
Let $\mathcal{A}$ be an abelian category with enough projectives, $M$ an object and $n \geq 0$. The following are equivalent.

1. $\operatorname{pd} M \leq n$.
2. $\Omega_n(P)$ is projective for one projective resolution $P$ of $M$.
3. $\Omega_n(P)$ is projective for every projective resolution $P$ of $M$.
:::

::: proof
*1 implies 2.* Take a resolution $P$ of length at most $n$. The epi $P_n \to \Omega_n(P)$ has the kernel $\Omega_{n+1}(P)$, which is a quotient of $P_{n+1} = 0$. So $\Omega_n(P) \cong P_n$.

*2 implies 1.* For $n = 0$ the object $M$ is its own resolution. For $n \geq 1$ the sequence $0 \to \Omega_n(P) \to P_{n-1} \to \cdots \to P_0 \to M \to 0$ is a projective resolution of length at most $n$.

*3 implies 2*, since a resolution exists.

*2 implies 3.* Call two objects $X$ and $X'$ *stably equal* when $X \oplus A \cong X' \oplus A'$ for some projective objects $A$ and $A'$. Let $P$ and $P'$ be two resolutions, with the syzygies $\Omega_i$ and $\Omega'_i$. We show by induction that $\Omega_i$ and $\Omega'_i$ are stably equal. This holds for $i = 0$. Let $\Omega_i \oplus A \cong \Omega'_i \oplus A'$, and call this object $Z$. The sequences $0 \to \Omega_{i+1} \to P_i \oplus A \to Z \to 0$ and $0 \to \Omega'_{i+1} \to P'_i \oplus A' \to Z \to 0$ are exact, and their middle terms are projective. By @prop:resl-schanuel, $\Omega_{i+1} \oplus P'_i \oplus A' \cong \Omega'_{i+1} \oplus P_i \oplus A$. So the claim holds for $i + 1$. If $\Omega_n$ is projective, then $\Omega'_n$ is a direct summand of the projective object $\Omega_n \oplus A$, so it is projective.
:::

The dual theorem holds for injective resolutions $I$, with the objects $\operatorname{coker}(I^{n-2} \to I^{n-1})$ in place of $\Omega_n(P)$.

::: example ex:resl-dimensions (The field k over three rings)
Let $k$ be a field, and let every variable act on $k$ as $0$.

1. *Over $k[x]$.* The resolution $0 \to R \xrightarrow{x} R \to k \to 0$ gives $\operatorname{pd} k \leq 1$. On a free module $x$ acts with kernel $0$, so $k$ is not a submodule of a free module and not projective. Hence $\operatorname{pd} k = 1$.
2. *Over $k[x, y]$.* The Koszul resolution (@thm:proj-koszul) has length $2$. Its matrices have the entries $x$ and $\pm y$, so $- \otimes_R k$ turns all its maps into $0$, and the cohomology in degree $-2$ is $k$. By @prop:resl-invariant no resolution is shorter. Hence $\operatorname{pd} k = 2$.
3. *Over $k[x]/(x^2)$.* All maps of the resolution of @prop:proj-periodic are $x$, and $- \otimes_R k$ turns them into $0$. The cohomology is $k$ in every degree $-n$, so $\operatorname{pd} k = \infty$.
:::

Over $\mathbb{Z}$ we have $\operatorname{id} \mathbb{Z} = 1$ and $\operatorname{id} \mathbb{Z}/n = 1$ for $n \geq 2$, by @ex:resl-z-injective, since these groups are not divisible. Over a principal ideal domain no module has a larger injective dimension (@exr:resl-pid).

## Minimal free resolutions

Take a local ring $R$ that is a finite dimensional algebra over a field $k$, with $R/\mathfrak{m} = k$ for the maximal ideal $\mathfrak{m} = J(R)$. A free resolution $P$ with terms of finite rank is *minimal* when $d_n(P_n) \subseteq \mathfrak{m}P_{n-1}$ for all $n \geq 1$.

::: proposition prop:resl-minimal-free (Minimal free resolutions) {lean="none: the statement uses minimal free resolutions over a local ring, which Mathlib does not have"}
Let $R$ be such an algebra and $M$ a finitely generated module.

1. $M$ has a minimal free resolution $P$.
2. The rank of $P_n$ is $\dim_k H^{-n}(k \otimes_R P)$. So it depends only on $M$, and the rank of the term $P'_n$ in any resolution of $M$ by free modules of finite rank is at least as large.
:::

::: proof
For a finitely generated module $K$ choose elements whose images form a basis of $K/\mathfrak{m}K$. They generate $K$ (@prop:jrad-minimal-generators), so they give an epi $f\colon R^r \to K$. If $f(v) = 0$, the image of $v$ in $k^r \cong K/\mathfrak{m}K$ is $0$, so $v \in \mathfrak{m}R^r$. Hence $\ker f \subseteq \mathfrak{m}R^r$, and $\ker f$ is finite dimensional over $k$. Apply this to $K = M$, then to $\ker \varepsilon$, then to $\ker d_1$, and so on. This gives part 1.

In $k \otimes_R P$ all maps are $0$, because $k \otimes_R \mathfrak{m}P_{n-1} \to k \otimes_R P_{n-1}$ is $0$. So $H^{-n}(k \otimes_R P) = k \otimes_R P_n$, and its dimension is the rank of $P_n$. By @prop:resl-invariant the same space is the cohomology of $k \otimes_R P'$, and it is a quotient of a subspace of $k \otimes_R P'_n$.
:::

::: algorithm alg:resl-minimal (Minimal free resolution)
Input: a finite dimensional local algebra $R$ over $\mathbb{F}_p$ with $R/\mathfrak{m} = \mathbb{F}_p$, as a table of products of basis elements $1, b_1, \dots, b_m$ with $b_i \in \mathfrak{m}$; a basis of a submodule $K \subseteq \mathfrak{m}R^r$; a number $N$. Output: the first maps $d_1, \dots, d_N$ of the minimal resolution of $R^r/K$.

1. Reduce the products $b_iv$, for the basis elements $v$ of $K$, to a basis of $\mathfrak{m}K$.
2. Go through the basis of $K$. Keep an element when it is not in the span of $\mathfrak{m}K$ and the elements kept before. The kept elements are the images of the next basis.
3. Compute the kernel of the new map by linear algebra. Replace $K$ by it, and go to step 1 until there are $N$ maps.
:::

```go file=examples/A10/resl/resl.go region=minimal
for len(res) < n {
    span := &Span{p: a.P}
    for _, v := range k {
        for i := 1; i < a.Dim; i++ {
            span.Add(a.Scale(i, v), nil) // the span is mK
        }
    }
    d := Map{Rank: rank}
    for _, v := range k {
        if span.Add(v, nil) { // v is new modulo mK
            d.Cols = append(d.Cols, v)
        }
    }
    res = append(res, d)
    k, rank = a.Kernel(d), len(d.Cols)
}
```

::: example ex:resl-ranks (Ranks that grow)
For $k = \mathbb{F}_2$, $R = k[x]/(x^2)$ and $M = k$ the program finds the rank $1$ in each degree, as in @ex:resl-dimensions. For $R = k[x, y]/(x^2, y^2)$ it finds the ranks $1, 2, 3, 4, \dots$. The ideal $\mathfrak{m}$ has the generators $x$ and $y$, so $P_1 = R^2$. The kernel of $(a, b) \mapsto ax + by$ needs the three generators $(x, 0)$, $(0, y)$ and $(y, -x)$. @exr:resl-ranks asks for the first ten ranks and for a proof.
:::

::: check chk:resl-length
1. What is $\operatorname{pd} \mathbb{Z}/6$ over $\mathbb{Z}$, and over $\mathbb{Z}/6$?
2. Let $0 \to K \to P \to M \to 0$ be exact with $P$ projective and $\operatorname{pd} M = 3$. What is $\operatorname{pd} K$?
3. Let $R$ be as in @prop:resl-minimal-free, and let $s \neq 0$ in $R$ with $s\mathfrak{m} = 0$. Such an $s$ exists, since a power of $\mathfrak{m}$ is $0$. Let $P$ be a minimal resolution of $M$. Show that no $d_n$ with $n \geq 1$ and $P_n \neq 0$ is one to one, and that $\operatorname{pd} M$ is $0$ or $\infty$.
:::
