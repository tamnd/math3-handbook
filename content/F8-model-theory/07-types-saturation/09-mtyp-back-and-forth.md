---
title: Back and forth between saturated models
---

Section 7.4 reduced elimination of quantifiers to types. In $\aleph_0$-saturated models a type over a finite set is realized as soon as it is consistent. This turns the reduction into a method: extend a map between finite tuples by one element at a time. We apply it to the discrete orders, and find all their models.

## The method

::: theorem thm:mtyp-back-and-forth (Elimination by back and forth)
Let $T$ be an $\mathcal{L}$-theory. Assume the following for all $\aleph_0$-saturated models $\mathfrak{M}$ and $\mathfrak{N}$ of $T$, each $n \geq 0$, and all $a \in M^n$ and $b \in N^n$ with $\operatorname{qftp}(a) = \operatorname{qftp}(b)$: for each $c \in M$ there is a $d \in N$ with $\operatorname{qftp}(a, c) = \operatorname{qftp}(b, d)$. Then $T$ eliminates quantifiers.
:::

::: proof
*Claim.* If $\mathfrak{M}, \mathfrak{N}$ are $\aleph_0$-saturated models of $T$ and $\operatorname{qftp}(a) = \operatorname{qftp}(b)$, then $\operatorname{tp}(a) = \operatorname{tp}(b)$. We show by induction on $\varphi(x)$ that $\mathfrak{M} \models \varphi(a)$ if and only if $\mathfrak{N} \models \varphi(b)$, for all such $\mathfrak{M}, \mathfrak{N}, a, b$ at once. Atomic formulas hold by assumption, and the connectives follow from the induction. Let $\varphi = \exists y \, \psi(x, y)$ and $\mathfrak{M} \models \psi(a, c)$. The assumption gives $d$ with $\operatorname{qftp}(a, c) = \operatorname{qftp}(b, d)$, and by induction $\mathfrak{N} \models \psi(b, d)$. The other direction is the same with $\mathfrak{M}$ and $\mathfrak{N}$ exchanged, since the assumption holds for all pairs.

*Tuples in any models.* Let $a$ and $b$ be tuples of length $n \geq 1$ in models $\mathfrak{M}'$ and $\mathfrak{N}'$ of $T$ with the same quantifier-free type. By @cor:mtyp-saturated-size they have $\aleph_0$-saturated elementary extensions $\mathfrak{M}$ and $\mathfrak{N}$. The quantifier-free types and the types of $a$ and $b$ do not change, so the claim gives $\operatorname{tp}(a) = \operatorname{tp}(b)$. By @cor:mtyp-elimination each formula with $n \geq 1$ free variables is equivalent modulo $T$ to a quantifier-free one.

*Sentences.* If $\mathcal{L}$ has a constant symbol, @cor:mtyp-elimination ends the proof. If not, the empty tuples of any two models have the same quantifier-free type, since the only quantifier-free sentences are built from $\bot$. The claim with $n = 0$ shows that all $\aleph_0$-saturated models of $T$ satisfy the same sentences, and so do all models of $T$. So $T$ is complete or has no model, and @cor:mtyp-elimination applies again.
:::

The case $n = 0$ is the reason for @ex:qelm-empty. Without constants, the assumption for $n = 0$ asks that each element of $\mathfrak{M}$ has a partner in $\mathfrak{N}$ with the same quantifier-free type. In that example, a model in which all elements are in $P$ and one in which none is break this.

## Discrete orders

Let $\mathcal{L} = \{<, S, S^{-1}\}$ with function symbols $S$ and $S^{-1}$. Let $T_{\mathrm{dis}}$ say that $<$ is a linear order, that $S(S^{-1}(x)) = x = S^{-1}(S(x))$, that $x < S(x)$, and that no $y$ lies strictly between $x$ and $S(x)$. Write $S^k$ for $S$ applied $k$ times, and $S^{-k}$ for $S^{-1}$ applied $k$ times. Each term is equivalent modulo $T_{\mathrm{dis}}$ to some $S^k(x)$ with $k \in \mathbb{Z}$.

In a model, $S$ is increasing: if $x < y$, then $S(x) \leq y < S(y)$, since nothing lies between $x$ and $S(x)$. The *distance* from $a$ to $b$ is $k$ if $b = S^k(a)$, and $\infty$ if there is no such $k$. Let $a \sim b$ mean finite distance. The class of $a$ is $\{S^k(a) : k \in \mathbb{Z}\}$, ordered like $\mathbb{Z}$. It is convex: if $a < z < S^k(a)$ with $k \geq 1$, then $z = S^j(a)$ with $0 < j < k$, by induction on $k$. So the classes are ordered by $[a] < [b]$ if $a < b$ and $a \not\sim b$. For a linear order $I$, the set $I \times \mathbb{Z}$ with the lexicographic order and $S(i, k) = (i, k + 1)$ is a model.

::: theorem thm:mtyp-discrete-orders (Discrete orders without ends)

1. $T_{\mathrm{dis}}$ eliminates quantifiers and is complete. So it axiomatizes $\operatorname{Th}(\mathbb{Z}, <, S, S^{-1})$.
2. Each model of $T_{\mathrm{dis}}$ is isomorphic to $I \times \mathbb{Z}$ for some nonempty linear order $I$, the order of its classes.
3. $I \times \mathbb{Z}$ is $\aleph_0$-saturated if and only if $I$ is dense without endpoints. The countable saturated model is $\mathbb{Q} \times \mathbb{Z}$.
4. $\mathbb{Z}$, as the first copy in $\mathbb{Z} + \mathbb{Z} = \{0, 1\} \times \mathbb{Z}$, is an elementary substructure.
:::

::: proof
1. We check the assumption of @thm:mtyp-back-and-forth. Let $\operatorname{qftp}(a) = \operatorname{qftp}(b)$ in $\aleph_0$-saturated models $\mathfrak{M}, \mathfrak{N}$, and $c \in M$. The type $\operatorname{qftp}(a)$ fixes the distances between the $a_i$ and the order of the elements $S^k(a_i)$, so the classes of the $b_i$ lie in the same order as those of the $a_i$.

*$c$ is at finite distance from some $a_i$,* say $c = S^k(a_i)$. Let $d = S^k(b_i)$. A quantifier-free formula $\theta(x, y)$ becomes $\theta(x, S^k(x_i))$, a quantifier-free formula in $x$, so $\operatorname{qftp}(a, c) = \operatorname{qftp}(b, d)$.

*$c$ is at infinite distance from all $a_i$.* The class of $c$ lies above the classes of some $a_i$ and below those of the others. Let $\Sigma(y)$ say $S^k(b_i) < y$ for all $k$ and the $b_i$ with $[a_i] < [c]$, and $y < S^k(b_j)$ for all $k$ and the $b_j$ with $[c] < [a_j]$. A finite part of $\Sigma$ has a solution. Let $b_i$ lie in the largest class below and $b_j$ in the smallest class above. Then $S^m(b_i)$ for large $m$ works, since $b_j$ is above the whole class of $b_i$. If no class lies below, use $S^{-m}(b_j)$, and if $n = 0$, any $d$. So $\Sigma$ is a partial type over a finite set, and some $d \in N$ realizes it (@lem:mtyp-one-variable). Each atomic formula with $y$ compares $S^m(y)$ with some $S^l(x_i)$ or some $S^l(y)$, and it has the same truth value at $(a, c)$ and at $(b, d)$.

So $T_{\mathrm{dis}}$ eliminates quantifiers. Since $\mathcal{L}$ has no constants, the proof of @thm:mtyp-back-and-forth shows that $T_{\mathrm{dis}}$ is complete. Chapter 4 proved the elimination by hand in @exr:qelm-integer-order.

2. Choose an element $e_i$ in each class $i$, by the axiom of choice. The map $S^k(e_i) \mapsto (i, k)$ is onto $I \times \mathbb{Z}$, and it respects $<$ and $S$ by convexity.

3. If $I$ has a largest element $i$, the type $\{S^k((i, 0)) < y : k \in \mathbb{Z}\}$ is a partial type over $\{(i, 0)\}$, and $I \times \mathbb{Z}$ omits it. A smallest element is the same. If $i < j$ in $I$ have nothing between them, then $I \times \mathbb{Z}$ omits $\{S^k((i, 0)) < y < S^k((j, 0)) : k \in \mathbb{Z}\}$, which is a partial type as in part 1. Conversely, let $I$ be dense without endpoints, $A$ finite and $p \in S_1(A)$, realized by $c$ in an elementary extension. If $c = S^k(a)$ with $a \in A$, then $c$ is in $I \times \mathbb{Z}$. Otherwise the class of $c$ lies between two classes of elements of $A$, or beyond them all. Since $I$ is dense without endpoints, some $(i, 0)$ lies in the same position. By the computation of part 1, $(i, 0)$ and $c$ have the same quantifier-free type over $A$, so the same type, by the elimination. By @thm:dfn-cantor each countable dense order without endpoints is isomorphic to $\mathbb{Q}$.

4. The first copy is closed under $S$ and $S^{-1}$, so it is a substructure, and it is a model. Since $T_{\mathrm{dis}}$ eliminates quantifiers, it is an elementary substructure (@prop:qelm-elementary).
:::

@fig:mtyp-discrete shows an $\aleph_0$-saturated model.

::: figure fig:mtyp-discrete {fig=f8-mtyp-discrete width=0.95}
The model $\mathbb{Q} \times \mathbb{Z}$: copies of $\mathbb{Z}$ in a row, one for each rational number. Between two copies and beyond each copy lie more copies. The picture shows five copies and a few points of each.
:::

::: example ex:mtyp-z-plus-z (The order Z + Z is not homogeneous)
Let $\mathfrak{M} = \mathbb{Z} + \mathbb{Z}$. A quantifier-free formula in one variable $x$ compares terms $S^k(x)$ and $S^l(x)$, and its truth does not depend on $x$. By the elimination all elements have the same type over $\emptyset$. So $f \colon (0, 0) \mapsto (1, 0)$ is partial elementary. Take $b = (1, 0)$. A partner $c$ with $f \cup \{(b, c)\}$ partial elementary must satisfy $S^k((1, 0)) < c$ for all $k$, since $S^k((0, 0)) < (1, 0)$ for all $k$. No element of $\mathfrak{M}$ does. As $\lvert \{(0, 0)\} \rvert < \lvert M \rvert$, the model is not homogeneous, and no automorphism maps $(0, 0)$ to $(1, 0)$.
:::

::: check chk:mtyp-back-and-forth

1. Which atomic formulas in $x$ and $y$ does $\operatorname{qftp}((0, 3), (0, 5))$ contain in $\mathbb{Z} + \mathbb{Z}$? Give a $d$ with $\operatorname{qftp}((0, 3), (1, 2)) = \operatorname{qftp}((0, 3), d)$ and $d \neq (1, 2)$.
2. Is $\mathbb{Z} + \mathbb{Z}$ an $\aleph_0$-saturated model? Is $\mathbb{R} \times \mathbb{Z}$?
3. Why does $(\mathbb{Z}, <)$, without $S$ and $S^{-1}$, fail to eliminate quantifiers?
:::
