---
title: Exercises
---

::: exercise exr:pdic-sort {level=1}
Sort by size: $\varepsilon_0^2$, $\varepsilon_1$, $\omega^{\varepsilon_0 + 1}$ and $\varphi_2(0)$. Write each one as a code.
:::

::: exercise exr:pdic-normal-forms {level=1}
Write as codes: $\omega^{\omega^{\varepsilon_2}}$, the sum $\omega + \varepsilon_0 + \omega^{\varepsilon_0}$, and $\varphi_1(\varphi_3(1) + \varepsilon_0) \cdot \omega$.
:::

::: exercise exr:pdic-tree-pairs {level=1}
Decide by hand if the first tree is embeddable in the second one.

1. In $S$ the root has two children, a leaf and a node with two leaves. In $T$ the root has two children, a leaf and a node with one child, and this one has two leaves.
2. In $S$ the root has two children, and each of them has one leaf. In $T$ the root has two children, a leaf and a node with three leaves.
:::

::: exercise exr:pdic-rank {level=1}
Let $C(x)$ be the formula $\forall X^1 \, ( X^1(x) \rightarrow X^1(0) )$. Which $x$ satisfy it? Find the rank of $\forall x \, ( C(x) \rightarrow x = 0 )$. Find a set $A$ of level 0 such that the instance with $A$ already shows that $C(5)$ is false, and give the rank of this instance. May $C$ itself stand in the place of $X^1$?
:::

::: exercise exr:pdic-epsilon-table {level=2}
Let $e_0 = \varepsilon_0$, let $e_{\beta + 1}$ be the limit of the tower $e_\beta + 1, \; \omega^{e_\beta + 1}, \; \omega^{\omega^{e_\beta + 1}}, \dots$, and let $e_\lambda = \sup_{\beta < \lambda} e_\beta$ for limits $\lambda$. Show that $\varphi_1(\beta) = e_\beta$ for all $\beta$.
:::

::: exercise exr:pdic-gamma-normal {level=2}
Show that $\alpha \mapsto \varphi_{\alpha}(0)$ is a normal function. Conclude that it has a fixed point above each ordinal, and describe a sequence with the next fixed point after $\Gamma_0$ as its limit.
:::

::: exercise exr:pdic-two-powers {level=2}
Show over $\mathsf{RCA}_0$ that $\mathsf{ACA}_0$ is equivalent to "if $X$ is a well-order, then $\omega^{\omega^X}$ is a well-order". Use @thm:pdic-girard-hirst for both directions.
:::

::: exercise exr:pdic-product {level=2}
Let $Q$ and $R$ be well-quasi-orders. Show that the pairs $(q, r)$, with $(q, r) \le (q', r')$ if $q \le q'$ and $r \le r'$, are a well-quasi-order. Conclude part 2 of the lemma of Dickson (@thm:noeth-dickson).
:::

::: exercise exr:pdic-special-case {level=2}
Let $g(T)$ be defined like $h(T)$ in @sec:pdic-kruskal, but without the special case: for three children always take $\varphi_{a_2}(a_1)$. Find trees $S$ and $T$ such that $S$ is embeddable in $T$ and $g(S) > g(T)$. *Hint.* Begin with a child whose ordinal is $\varphi_2(0)$.
:::

::: exercise exr:pdic-closed-words {level=2}
Let $W$ be a set of words over a finite alphabet. Suppose that with a word $w$ it contains each word that we get if we put more letters into $w$, at any places. Show that there are finitely many words $m_1, \dots, m_k$ such that $w \in W$ exactly if some $m_i$ can be found in $w$, in the sense of @lem:pdic-higman with $=$ for the letters. Why is $W$ computable, however it was defined?
:::

::: exercise exr:pdic-not-well {level=2}
Show that the finite sets of natural numbers with $\subseteq$ have no infinite falling sequence and are still not a well-quasi-order. Then show that a quasi-order is a well-quasi-order exactly if it has no infinite falling sequence and no infinite set of members no two of which are comparable. *Hint.* Colour the pairs $i < j$ in three ways, and use @thm:indp-ramsey.
:::

::: exercise exr:pdic-epsilon-reachable {level=2}
We show that $\varepsilon_0$ is reachable. For a code $a$ below $\varepsilon_0$ let $J(a)$ be the formula $\forall X^1 \, \mathrm{TI}(a, X^1)$, with $\mathrm{TI}$ as in @def:onot-ti-schema.

1. What is the rank of $J(a)$?
2. Show that $\vdash^{\omega \cdot 2}_{\omega} \neg J(a), J(\omega^a)$. *Hint.* For a formula $A$ of level 0 use @lem:gent-jump and @thm:gent-embedding.
3. Let $\omega_0 = 1$ and $\omega_{n + 1} = \omega^{\omega_n}$. Show that $\vdash^{\omega \cdot 2 + n}_{\omega + 1} J(\omega_n)$ for each $n$.
4. Find a derivation of $\mathrm{TI}_{\prec}(X)$ for the order $\prec$ of the codes below $\varepsilon_0$, with a height below $\omega \cdot 4$ and cut ranks below $\omega + 1$.
:::

::: exercise exr:pdic-closed-ordinals {level=3}
Show for each ordinal $\kappa > 0$: we have $\varphi_{\alpha}(\beta) < \kappa$ for all $\alpha, \beta < \kappa$ exactly if $\varphi_{\kappa}(0) = \kappa$.
:::

::: exercise exr:pdic-epsilon-descent {level=3}
Let $X$ be a linear order, and let $s_0 > s_1 > s_2 > \dots$ be a sequence in $\varepsilon_X$ (@sec:pdic-girard-hirst). We want a falling sequence in $X$.

1. Let $x$ be the largest index of a sign $\varepsilon_x$ in $s_0$. Show that $s_0$ lies below one of the towers $\varepsilon_x + 1, \; \omega^{\varepsilon_x + 1}, \; \omega^{\omega^{\varepsilon_x + 1}}, \dots$
2. Use @exr:onot-descent-back several times to get a falling sequence of expressions that are all below $\varepsilon_x$. What do you know about their indices?
3. Repeat this. How many jumps of the sequence $(s_i)$ does the whole construction use?
:::

::: exercise exr:pdic-low-trees {level=3}
The *height* of a tree is the largest number of edges on a path from the root to a leaf. Show with @lem:pdic-higman, and without a smallest bad sequence of trees, that the trees of height at most 2 are a well-quasi-order. Then show the same for the height at most $n$, for each $n$. Why does this not prove the theorem of Kruskal?
:::

::: exercise exr:pdic-epsilon-numbers {level=4 source=feferman2005}
We show: if $\alpha \ge \omega^2$ and $\alpha + \omega$ is reachable, then $\varepsilon_{\alpha} + \omega$ is reachable. Here $\alpha$ is below $\Gamma_0$, $\prec$ is the order of the codes of @def:pdic-code, and $J(a)$ is the formula $\forall X^1 \, \mathrm{TI}(a, X^1)$ for these codes. You may use that @lem:gent-jump holds for them with the same proof, and that each true closed formula without $X$ and without set quantifiers has a derivation of finite height without cuts.

1. *A direct derivation.* Let $A(x)$ be a formula of a rank below $\omega \cdot 2$, and let $\mathrm{Prog}(A)$ be $\forall x \, ( \forall y \prec x \; A(y) \rightarrow A(x) )$. Show by induction on the code $x$, whose ordinal is $\xi$, that
$$ \vdash^{\omega \cdot 2 + 5 \cdot (\xi + 1)}_{0} \neg \mathrm{Prog}(A), A(x) . $$ {#eq:pdic-direct}

2. *One step up.* Let $A(x) = J(\varepsilon_x)$. Show that $\vdash^{\omega \cdot 3 + c}_{\omega + 1} \mathrm{Prog}(A)$ for a number $c$. *Hint.* Each code below $\varepsilon_x$ lies below a tower of powers of $\omega$ that begins with $1$ or with $\varepsilon_y + 1$ for some $y \prec x$.
3. Join the two derivations by a cut. Show that $J(\varepsilon_{\alpha})$ has a derivation with a height below $\alpha + \omega$ and cut ranks below $\omega \cdot 2$. Why is $\alpha \ge \omega^2$ needed?
4. Pass to $J(\varepsilon_{\alpha} + \omega)$ and to $\mathrm{TI}_{\sqsubset}(X)$ for an order of this type. Conclude that each ordinal below $\varphi_2(0)$ is reachable.
:::

::: exercise exr:pdic-longest-bad {level=2 compute=true}
Look at the bad sequences $T_1, T_2, \dots, T_n$ of trees in which $T_i$ has at most $k + i$ nodes, as in @thm:indp-friedman. Find a longest one for $k = 1$ and for $k = 2$, first by hand and then with the function `LongestBad` of the package `trees`. Why does the search end for each $k$ if one gives it enough time?
:::

::: exercise exr:pdic-lean-falling {level=1 lean=true}
Mathlib defines `WellQuasiOrdered r` by: for each `f : ℕ → α` there are `m < n` with `r (f m) (f n)`. Prove in Lean that a well-quasi-order has no infinite falling sequence.

```lean
example {α : Type*} [Preorder α]
    (h : WellQuasiOrdered (fun x y : α => x ≤ y))
    (f : ℕ → α) : ¬ StrictAnti f := by
  sorry
```
:::
