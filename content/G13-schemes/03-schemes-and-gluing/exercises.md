---
title: Exercises
---

::: exercise exr:schm-closed-points-p1 {level=1}
Find all closed points $x$ of $\mathbb{P}^1$ over $\mathbb{F}_2$ with $[\kappa(x) : \mathbb{F}_2] \le 3$. How many morphisms $\operatorname{Spec}\mathbb{F}_8 \to \mathbb{P}^1_{\mathbb{F}_2}$ are there, and which points do they hit?
:::

::: exercise exr:schm-z9 {level=1}
List the points of $\mathbb{P}^1_{\mathbb{Z}}(\mathbb{Z}/9)$. How many of them reduce to each point over $\mathbb{F}_3$?
:::

::: exercise exr:schm-disjoint {level=1}
Let $X$ and $Y$ be schemes.

1. Find the global functions on the disjoint union $X \sqcup Y$.
2. Show that $X \sqcup Y$ is affine exactly when $X$ and $Y$ are affine.
:::

::: exercise exr:schm-axes {level=1}
Find the generic points of the irreducible components of $\operatorname{Spec} k[x, y]/(xy)$ for a field $k$, and the local rings at these points. Do the same for $\operatorname{Spec}\mathbb{Z}[x]/(6x)$.
:::

::: exercise exr:schm-sections-meet {level=2}
1. Where do the sections $1$ and $7$ of $\mathbb{P}^1_{\mathbb{Z}}$ meet?
2. Show that no section of $\mathbb{P}^1_{\mathbb{Z}}$ avoids all three sections $0$, $1$ and $\infty$.
3. Find all numbers $t \in \mathbb{Q}$ whose section meets none of $0$, $1$ and $\infty$ over a prime $p \ne 2$.
:::

::: exercise exr:schm-open-noetherian {level=2}
Show that every open subscheme of a Noetherian scheme is Noetherian. Give a quasi-compact scheme with an open subscheme that is not quasi-compact.
:::

::: exercise exr:schm-quasi-compact {level=2}
Show that a scheme is quasi-compact exactly when it is a finite union of affine open sets. Deduce that $X_f$ is quasi-compact when $X$ is a quasi-compact scheme and $f \in \Gamma(X, \mathcal{O}_X)$.
:::

::: exercise exr:schm-local-maps {level=2}
1. Let $R$ be a local ring and $X$ a scheme. Show that the morphisms $\operatorname{Spec} R \to X$ are in bijection with the pairs $(x, \varphi)$ of a point $x \in X$ and a local homomorphism $\varphi : \mathcal{O}_{X,x} \to R$.
2. Let $X$ be the line with two origins over a field $k$. Find a morphism $\operatorname{Spec}(k \times k) \to X$ whose image lies in no affine open set.
:::

::: exercise exr:schm-noetherian-qs {level=2}
Show that every locally Noetherian scheme is quasi-separated. Is the intersection of two affine open sets of a Noetherian scheme always affine?
:::

::: exercise exr:schm-two-origins-plane {level=3}
Let $S$ be a polynomial ring over a field in $n \ge 2$ variables, or in infinitely many variables $x_1, x_2, \dots$, and let $o$ be the point of the ideal of all variables. Let $X$ be glued from two copies of $\operatorname{Spec} S$ along $\operatorname{Spec} S \setminus \{o\}$ by the identity.

1. Show that $X$ is quasi-separated for finitely many variables.
2. Show that $X$ is not quasi-separated for infinitely many variables.
3. Show that @eq:schm-qcqs is an isomorphism for this $X$ and all $f$ in both cases. So the condition in @lem:schm-qcqs is sufficient but not necessary.
:::

::: exercise exr:schm-stalks {level=3}
1. Show that a scheme is reduced exactly when all its stalks are reduced.
2. Give a scheme that is not integral, with only fields as stalks.
3. Let $X$ be a nonempty connected Noetherian scheme whose stalks are all domains. Show that $X$ is integral.
:::

::: exercise exr:schm-no-qc {level=3}
Let $k$ be a field.

1. Let $X = \bigsqcup_{n \ge 1} \operatorname{Spec} k[t]/(t^n)$ and $f = (t, t, \dots)$. Show that part 1 of @lem:schm-qcqs fails for $X$ and $f$.
2. Let $X = \bigsqcup_{n \ge 1} \operatorname{Spec} k[t]$ and $f = (t, t, \dots)$. Show that part 2 of the lemma fails, and that part 1 holds.
:::

::: exercise exr:schm-class-group {level=3}
Let $B = \mathbb{Z}[\sqrt{-5}]$, $w = 1 + \sqrt{-5}$ and $\bar{w} = 1 - \sqrt{-5}$, so $w\bar{w} = 6$.

1. Show that the vector $(2, w)$ on $D(2)$ and the vector $(\bar{w}, 3)$ on $D(3)$ give one morphism $h : \operatorname{Spec} B \to \mathbb{P}^1_{\mathbb{Z}}$.
2. Show that $h$ is not of the form $[a]$ for a unimodular vector $a \in B^2$. Use that the ideal $(2, w)$ is not principal (@prop:dede-class-z-sqrt-5).
:::

::: exercise exr:schm-finite-not-affine {level=3}
Let $R_1$ and $R_2$ be discrete valuation rings with the same field of fractions $K$. Glue $\operatorname{Spec} R_1$ and $\operatorname{Spec} R_2$ along the open point $\operatorname{Spec} K$ by the identity of $K$. The result $X$ has three points. Show that $X$ is affine exactly when $R_1 \ne R_2$. Hint: for $R_1 \ne R_2$ find a function with the value $0$ at one closed point and $1$ at the other.
:::

::: exercise exr:schm-origins-automorphisms {level=3}
Let $X$ be the line with two origins over a field $k$. Show that the group of the automorphisms of $X$ for which the pullback of functions is $k$-linear is $k^\times \times \mathbb{Z}/2$.
:::

::: exercise exr:schm-no-closed-point {level=4 source=schwede2005}
1. Show that every nonempty quasi-compact scheme has a closed point.
2. Let $k$ be a field, $K = k(x_1, x_2, \dots)$, and let $G$ be the group of the integer sequences with finitely many nonzero entries. Order $G$ lexicographically: $\alpha > 0$ if the first nonzero entry of $\alpha$ is positive. Construct a valuation $v : K^\times \to G$ for which $v(x_i)$ is the $i$-th unit vector.
3. Let $V$ be the valuation ring of $v$ and $\mathfrak{m}$ its maximal ideal. Show that the scheme $\operatorname{Spec} V \setminus \{\mathfrak{m}\}$ is nonempty and has no closed point.
:::

::: exercise exr:schm-count {level=2 compute=true}
1. Use @alg:schm-points to count the points of $\mathbb{P}^1$ and $\mathbb{P}^2$ over $\mathbb{Z}/m$ for all $m \le 100$, and compare with @prop:schm-counts.
2. For which $m \le 100$ has $\mathbb{P}^1$ the most points over $\mathbb{Z}/m$?
3. Find all $m$ for which $\mathbb{P}^1$ has exactly $12$ points over $\mathbb{Z}/m$. Why is a search up to $m = 11$ enough?
:::

::: exercise exr:schm-lean {level=2 lean=true}
Let $U$ be an affine open set of a scheme $X$ with $U = X$ as sets. Show in Lean that $X$ is an affine scheme.
:::

::: lean exr:schm-lean
:::

## Talk about it

1. A manifold is glued from open sets of $\mathbb{R}^n$, and all its charts look the same. What replaces the dimension of a chart for a scheme? Which facts about charts are no longer true?
2. The points of a scheme, the points with values in a field and the points with values in all rings are three answers to "what is a point?". When do you need each of them?
3. Why do we ask for a local ring in @thm:schm-local-points? Discuss what the units $v_{ij}$ on the overlaps measure.

Project: glue two affine lines over $\mathbb{Z}$ along $D(t^2 - t)$ and $D(u^2 - u)$ in as many ways as you can. Find the global functions of each result, and decide which results are isomorphic.
