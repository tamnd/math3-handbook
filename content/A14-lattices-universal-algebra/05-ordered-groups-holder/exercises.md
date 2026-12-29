---
title: Exercises
---

::: exercise exr:ogh-coordinate {level=1}
Show that $\mathbb{Z}^n$ with the order by coordinates is an l-group, with joins and meets taken in each coordinate.
:::

::: exercise exr:ogh-lex-total {level=1}
Order $\mathbb{Z}^n$ lexicographically: $u < v$ when $u_i < v_i$ for the first $i$ with $u_i \ne v_i$. Show that this is a total order kept by addition. Show that it is Archimedean exactly when $n = 1$.
:::

::: exercise exr:ogh-inverse {level=1}
Let $G$ be a partially ordered group and $a < b$ in $G$. Show that $b^{-1} < a^{-1}$. Deduce that $g > 1$ exactly when $g^{-1} < 1$.
:::

::: exercise exr:ogh-cone-q {level=1}
Find the positive cone $P$ of $(\mathbb{Q}, +)$ with the usual order, and check the conditions of @prop:ogh-cone. Show that $-P$ is the positive cone of the reversed order.
:::

::: exercise exr:ogh-roots {level=2}
Let $G$ be an ordered group, $g, h \in G$ and $n \ge 1$ with $g^n = h^n$. Without @prop:ogh-torsion-free, show that $g = h$. Deduce directly that $G$ has no elements of finite order other than $1$.
:::

::: exercise exr:ogh-chain {level=2}
Show that the convex subgroups of an ordered group form a chain under inclusion.
:::

::: exercise exr:ogh-join-identity {level=2}
Let $G$ be an l-group and $x, y \in G$. Show that $(x \wedge y)^{-1} = x^{-1} \vee y^{-1}$ and $x \vee y = y (x \wedge y)^{-1} x$.
:::

::: exercise exr:ogh-parts {level=2}
Let $G$ be an l-group and $g \in G$. Show that $g = g^+ (g^-)^{-1}$ and $g^+ \wedge g^- = 1$.
:::

::: exercise exr:ogh-lex-convex {level=2}
Show that the convex subgroups of $\mathbb{Z} \times \mathbb{Z}$ with the lexicographic order are $\{(0, 0)\}$, $\{0\} \times \mathbb{Z}$ and the whole group.
:::

::: exercise exr:ogh-compute {level=2 compute=true}
In $\mathbb{Z} + \mathbb{Z}\sqrt{2}$ with $e = 1$ and $g = \sqrt{2}$, compute $m_n$ for $n \le 50$ with integer arithmetic only. Find the largest fraction $m_n/n$ and the smallest fraction $(m_n + 1)/n$ for $n \le 50$. Round the first down and the second up to $4$ decimals. Use the package `examples/A14/ordered`.
:::

::: exercise exr:ogh-orders-q {level=2}
Show that $(\mathbb{Q}, +)$ has exactly two total orders kept by addition.
:::

::: exercise exr:ogh-polynomials {level=2}
Order $\mathbb{Z}[x]$ by $p > 0$ when $p \ne 0$ and its leading coefficient is positive. Show that this makes $\mathbb{Z}[x]$ an ordered group that is not Archimedean. Show that its Archimedean classes are the sets of the positive polynomials of a fixed degree.
:::

::: exercise exr:ogh-subgroups-r {level=3}
(1) Show that each subgroup $S$ of $(\mathbb{R}, +)$ is either cyclic or dense in $\mathbb{R}$.

(2) Let $G$ be an Archimedean ordered group that is not cyclic, and let $e > 1$. Show that $G$ has no least element above $1$, and that $\varphi_e(G)$ is dense in $\mathbb{R}$.
:::

::: exercise exr:ogh-rational-functions {level=3}
Give $\mathbb{R}(x)$ the order of @ex:ogh-rational-functions. For $f = p/q \ne 0$ put $\deg f = \deg p - \deg q$. Show that the convex subgroups of $(\mathbb{R}(x), +)$ are $\{0\}$, the whole field, and the sets $R_k = \{0\} \cup \{ f \ne 0 : \deg f \le k \}$ for $k \in \mathbb{Z}$.
:::

::: exercise exr:ogh-maximal {level=3}
Let $G$ be an ordered abelian group, written additively, and let $C \ne G$ be a convex subgroup. Show that $G/C$ is Archimedean exactly when no convex subgroup $D$ satisfies $C \subsetneq D \subsetneq G$. Use @prop:ogh-quotient and the subgroups $C_g$ of @eq:ogh-cg.
:::

::: exercise exr:ogh-conrad {level=4}
Let $G$ be a group with a total order such that $g \le h$ gives $kg \le kh$ for all $k$. Suppose that for all $g, h > 1$ some $n \ge 1$ has $g < h^n$. Show that $g \le h$ also gives $gk \le hk$. So $G$ is an Archimedean ordered group, as Conrad found (@sec:ogh-next). Hint: show that $g^{-1} h g > 1$ for $h > 1$, first for $g > 1$.
:::

::: exercise exr:ogh-lean {level=2 lean=true}
In Lean, show that each Archimedean ordered field has an injective ring homomorphism into $\mathbb{R}$ that keeps the order. For such a map, `StrictMono f` says that it is injective. Start from `Real.nonemptyOrderRingHom`.

```lean
example (K : Type*) [Field K] [LinearOrder K] [IsStrictOrderedRing K] [Archimedean K] :
    ∃ f : K →+*o ℝ, StrictMono f := by
  sorry
```
:::

## Talk about it

- The proof of @thm:ogh-levi uses the axiom of choice twice. For which groups of this chapter can you write down an order without it?
- Hölder's map compares $g$ with a unit $e$ through integers only. Discuss how this matches a measurement with a ruler.
- *Teach it.* Explain at a blackboard why the lexicographic plane does not embed into $\mathbb{R}$. Then explain the four steps of the proof of @thm:ogh-holder.
- Project: Extend the package to compute $\varphi_e(g)$ for $g = a + b\sqrt{2}$ and $e = c + d\sqrt{2}$, with integer arithmetic only. Check the result against $(a + b\sqrt{2})/(c + d\sqrt{2})$.
