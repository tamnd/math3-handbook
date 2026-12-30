---
title: The stable range and beyond
---

Fix a stem $s \ge 0$ and follow the groups $\pi_{n+s}(S^n)$ for growing $n$. Part 1 of @thm:freu-spheres with $k := n + s$ applies when $n + s \le 2n - 2$, that is, when $n \ge s + 2$. So from $n = s + 2$ on, all groups of the stem are isomorphic. The places $(n, k)$ with $k \le 2n - 2$ form the **stable range** of the spheres (@fig:freu-range). The common group of a stem in this range is the stable stem $\pi^{\mathrm{s}}_s$.

::: figure fig:freu-range {fig=f11-freu-range width=0.7}
The plane of $n$ and $k$. Below the line $k = n$ all groups $\pi_k(S^n)$ are trivial. The places on or below the line $k = 2n - 2$ form the stable range, where one step along a stem gives an isomorphism. The places above the line $k = 2n - 2$ form the unstable range.
:::

For types this book proves only part of the table. We have $\pi^{\mathrm{s}}_0 \cong \mathbb{Z}$ by part 2 of @thm:freu-spheres, and the trivial groups below the diagonal by @exr:freu-below. The row $n = 1$ is @cor:scir-circle-groups, and $\pi_3(S^2) \cong \mathbb{Z}$ is @cor:freu-dimension. The other entries of @fig:freu-table are cited facts about spaces [@toda1962], and the stable stems $\pi^{\mathrm{s}}_1 \cong \pi^{\mathrm{s}}_2 \cong \mathbb{Z}/2$ and $\pi^{\mathrm{s}}_3 \cong \mathbb{Z}/24$ among them. No proof in this book uses a cited entry.

The table also shows that the bound is sharp. On the stems $s = 1$ and $s = 3$ the groups change from $n = s + 1$ to $n = s + 2$, that is, at $k = 2n - 1$. There the theorem gives only a surjection, and the cited groups show that the surjection is not injective.

## The classical theorem

Freudenthal proved the theorem for spheres in 1938, as a theorem about maps of spheres [@freudenthal1938]. In the form of [@hatcher2002, Section 4.2], it says the following. Let $X$ be an $(n-1)$-connected CW complex. Then the suspension $\pi_i(X) \to \pi_{i+1}(\Sigma X)$ is an isomorphism for $i < 2n - 1$ and a surjection for $i = 2n - 1$. With $n$ in place of $n - 1$, this is the range of @cor:freu-suspension-groups.

Classical texts count the connectivity of a map one higher than this volume. A map of spaces that gives isomorphisms on $\pi_i$ for $i < N$ and a surjection for $i = N$ is called $N$-connected there, and it is $(N - 1)$-connected here. So in the classical count, $\sigma$ of an $n$-connected space is $(2n + 1)$-connected, as the table after @def:trnc-connected records. Connectivity of types and of spaces has the same index.

In Volume G5, cellular approximation shows that each map $S^k \to S^n$ with $k < n$ is homotopic to a constant (@cor:cell-spheres-homotopy). This is the fact about spaces that matches @exr:freu-below. The two proofs are of different kinds: one is about spaces and the other about types, and neither one proves the other.

## Beyond Freudenthal

The theorem of Blakers and Massey compares a pushout with its gluing data. For a family of types $C(a, b)$ over $A \times B$ that defines a pushout, assume that each $\sum_b C(a, b)$ is $n$-connected and each $\sum_a C(a, b)$ is $m$-connected. Then the map from $C(a, b)$ to the type of paths from $\mathrm{inl}(a)$ to $\mathrm{inr}(b)$ is $(n + m)$-connected. Hou (Favonia), Finster, Licata and Lumsdaine formalized a proof in type theory [@favoniaetal2016]. For $A := B := \mathbf{1}$ and $C(\star, \star) := X$ the pushout is $\Sigma X$, and the claim is that $\mathrm{merid}$ is $2n$-connected, as in @thm:freu-freudenthal. We cite this theorem and do not prove it.

The stem $s = 1$ enters the stable range at $n = 3$, with the group $\pi_4(S^3)$. Brunerie proved $\pi_4(S^3) \cong \mathbb{Z}/2$ in type theory in his thesis [@brunerie2016]. His proof is constructive and defines an integer, the Brunerie number, with $\pi_4(S^3) \cong \mathbb{Z}/n$ for that integer $n$. Ljungström and Mörtberg formalized the result in Cubical Agda, with a new and shorter proof that the number is $\pm 2$ [@ljungstrommortberg2023]. They also computed a variant of the number to be $-2$. With @thm:freu-spheres this gives $\pi_{n+1}(S^n) \cong \mathbb{Z}/2$ for all $n \ge 3$, as @exr:freu-stem-one asks.

Two preprints of 2026 continue this work. Neither one is refereed at the time of writing. On 4 December 2026 Cagne posted a proof that the Brunerie number is $\pm 2$ through the James-Hopf invariant, formalized in Cubical Agda [@cagne2026]. Its abstract says that the proof uses neither cohomology rings nor the Gysin sequence. On 9 November 2026 Kryazhev posted a construction of relative homotopy groups in type theory and a proof that the cohomological Serre spectral sequence is multiplicative [@kryazhev2026]. Its abstract lists computations of cohomology rings of classifying spaces and of loop spaces of spheres.

For spaces far more is known. Wang and Xu showed that the $2$-primary part of the stable stem $s = 61$ is zero [@wangxu2017]. Isaksen, Wang and Xu computed the stable stems from dimension $0$ to $90$, with some uncertainties that they list [@isaksenwangxu2023]. No proof in this book depends on these results.

Chapter 11 leaves the spheres. It turns to precategories and univalent categories, and proves the structure identity principle: isomorphic groups are equal as elements of the type of groups, and the same holds for orders and other structures.

::: check chk:freu-known

1. From which $n$ on is the stem $s = 5$ in the stable range?
2. A map of spaces is $3$-connected in the classical count. How is it called in this volume?
3. Which entries of @fig:freu-table does this book prove for types?
:::
