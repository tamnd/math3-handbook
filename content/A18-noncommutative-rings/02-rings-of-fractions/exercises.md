---
title: Exercises
---

::: exercise exr:oreq-x-d2 {level=1}
Write $\partial^3 x$ in normal order in $A_1(k)$. Use it to find nonzero $u, v \in A_1(k)$ with $u x = v \partial^2$, and write $x \partial^{-2}$ as a left fraction in $D_1(k)$.
:::

::: exercise exr:oreq-central {level=1}
Let $S$ be a multiplicative set of $R$ whose elements are central. Show that $S$ is a left denominator set.
:::

::: exercise exr:oreq-matrices {level=1}
Let $R = M_2(\mathbb{Z})$ and let $S$ be the set of matrices $n I$ with $n$ a nonzero integer. Show that $S$ is a left denominator set and that $S^{-1} R$ is isomorphic to $M_2(\mathbb{Q})$.
:::

::: exercise exr:oreq-free-not-ore {level=1}
In the free algebra $k\langle a, b \rangle$, show that $R a \cap R b = 0$ and $a R \cap b R = 0$. So it is neither a left nor a right Ore domain.
:::

::: exercise exr:oreq-same-fraction {level=2}
Let $S$ be a left denominator set of $R$, let $s \in S$ and $r \in R$, and let $t \in R$ with $t s \in S$. Show that $\varphi(t)$ is a unit of $S^{-1} R$ and that the pairs $(s, r)$ and $(t s, t r)$ give the same fraction.
:::

::: exercise exr:oreq-units {level=2}
Let $R$ be a domain and $S$ a left denominator set with $0 \notin S$. Show that $S^{-1} R$ is a domain. Show that $s^{-1} r$ is a unit of $S^{-1} R$ if and only if $u r \in S$ for some $u \in R$.
:::

::: exercise exr:oreq-plid {level=2}
Let $R$ be a domain in which every left ideal is $R d$ for some $d$. Show that $R$ is a left Ore domain without @prop:oreq-noetherian-domain. Hint: if $R a \cap R b = 0$, write $R a + R b = R d$ and find an element $e$ with $e^2 = e$.
:::

::: exercise exr:oreq-left-not-right {level=2}
Let $K$ be a field and $\sigma : K \to K$ a one to one ring homomorphism that is not onto. Build $R = K[t; \sigma]$ as in @sec:oreq-free-embeds. Show that $R$ is a left Ore domain, and that $t R \cap b t R = 0$ for every $b \in K$ that is not in $\sigma(K)$.
:::

::: exercise exr:oreq-opposite {level=2}
A multiplicative set $S$ satisfies the right Ore condition if for all $r \in R$ and $s \in S$ there are $r' \in R$ and $s' \in S$ with $r s' = s r'$. It is right reversible if $s r = 0$ with $s \in S$ gives $r s' = 0$ for some $s' \in S$. Show that $S$ is a left denominator set of $R$ if and only if it satisfies both right conditions in the opposite ring $R^{\mathrm{op}}$. Deduce that a domain $R$ is left Ore if and only if $R^{\mathrm{op}}$ is right Ore.
:::

::: exercise exr:oreq-intermediate {level=2}
Let $R$ be a left Ore domain with division ring of left fractions $D$, and let $T$ be a subring of $D$ that contains $R$. Show that $T$ is a left Ore domain and that $D$ is its division ring of left fractions.
:::

::: exercise exr:oreq-directed-union {level=2}
Let $R$ be the union of subrings $R_i$, each a left Ore domain, such that for all $i, j$ some $R_l$ contains $R_i$ and $R_j$. Show that $R$ is a left Ore domain.
:::

::: exercise exr:oreq-noetherian-reversible {level=2}
Let $R$ be a left Noetherian ring and $S$ a multiplicative set with the left Ore condition. Show that $S$ is left reversible. Hint: look at the left ideals $\{ x : x s^n = 0 \}$.
:::

::: exercise exr:oreq-compute {level=2 compute=true}
Use `CommonLeftMultiple` of `examples/A18/ore`, or your own program with exact rational arithmetic. Take $100$ pairs $(a, b)$ of elements of $B_3 \subset A_1(\mathbb{Q})$ with random small integer coefficients. For each pair, find the least $m$ such that $p a = q b$ for some $p, q \in B_m$, not both $0$. How often is $m = 6$ needed? Why is $m = 6$ always enough?
:::

::: exercise exr:oreq-finite-dim {level=3}
Let $k$ be a field and $R$ a $k$-algebra of finite dimension over $k$ that is a domain. Show that $R$ is a division ring.
:::

::: exercise exr:oreq-countable {level=3}
Show that the elements $a b, a b^2, a b^3, \dots$ of $k\langle a, b \rangle$ generate a free algebra on countably many letters. Deduce that a domain that contains a free algebra on two letters contains one on countably many letters.
:::

::: exercise exr:oreq-lean {level=2 lean=true}
In Lean 4 with Mathlib, fill in the two proofs. The fields say that the nonzero divisors of a commutative domain form an Ore set, with $s' = s$ and $r' = r$ in the Ore condition $s' r = r' s$.

```lean
example {R : Type*} [CommRing R] [IsDomain R] :
    OreLocalization.OreSet (nonZeroDivisors R) where
  ore_right_cancel r₁ r₂ s h := sorry
  oreNum r _ := r
  oreDenom _ s := s
  ore_eq r s := sorry
```
:::

## Talk about it

- Why does the definition of a fraction need a common left multiple, when a commutative ring needs none?
- Where in the proof of @thm:oreq-localization does the order of the factors change the argument?
- The free algebra lies in a division ring, but it is not Ore. What does the Ore condition then measure?
- *Teach it.* Explain to a friend why $x^{-1} \partial + \partial^{-1} x$ needs the identity $x^2 \partial = (x \partial - 1) x$.
- Project: write a program that adds and multiplies left fractions in $D_1(\mathbb{Q})$, with `CommonLeftMultiple` for the Ore condition, and test the ring laws on random fractions.
