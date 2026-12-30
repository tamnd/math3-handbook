---
title: Numbers
---

The axioms of a topos do not give an infinite object: $\mathsf{FinSet}$ is a topos. This section adds the natural numbers in Lawvere's form. This is an object with a start and a step, through which each recursion factors in exactly one way.

## The definition

::: definition def:etop-nno (Natural numbers object) {lean="none: Mathlib has no natural numbers objects, and this chapter has no Lean ties"}
Let $\mathcal{E}$ be a category with a terminal object. A **natural numbers object** in $\mathcal{E}$ is an object $N$ with maps $0 \colon 1 \to N$ and $s \colon N \to N$, with this property. For each object $X$, each map $x \colon 1 \to X$ and each map $f \colon X \to X$, there is exactly one map $h \colon N \to X$ with
$$ h \, 0 = x , \qquad h \, s = f \, h . $$
:::

In sets, $\mathbb{N}$ with $0$ and $s(n) = n + 1$ is a natural numbers object: $h(n) = f^n(x)$ is the only solution. Two natural numbers objects are isomorphic by exactly one isomorphism that respects $0$ and $s$, as for every universal property. @fig:etop-recursion draws the definition.

::: figure fig:etop-recursion {fig=f10-etop-recursion width=0.9}
Left: the two equations $h 0 = x$ and $h s = f h$ of a natural numbers object. Right: why $\mathsf{FinSet}$ has none. With $X = \{0, 1, 2, 3\}$, $x = 0$ and the step $f(i) = \min(i + 1, 3)$, the map $h$ must take the four values $0, 1, 2, 3$ on $0, s0, s^2 0, s^3 0$. The program computes $h$ on $\mathbb{N}$ up to $9$ and checks both equations and the four values.
:::

The category $\mathsf{FinSet}$ has no natural numbers object. Suppose that $(N, 0, s)$ were one, and let $k$ be the number of elements of $N$. Take $X = \{0, 1, \dots, k\}$, $x = 0$ and $f(i) = \min(i + 1, k)$. Then $h(s^i 0) = f^i(0) = \min(i, k)$, so $h$ takes $k + 1$ values on a set with $k$ elements. In the same way, $\mathsf{Set}_{<\kappa}$ has a natural numbers object exactly when $\kappa > \aleph_0$. For $\kappa > \aleph_0$ the set $\mathbb{N}$ lies in $\mathsf{Set}_{<\kappa}$, and the map $h$ of sets is a map of the subcategory.

## Recursion with parameters

Addition needs a recursion with a parameter: $a + 0 = a$ and $a + s(k) = s(a + k)$ define a map $N \times N \to N$, not a map $N \to N$. In a cartesian closed category the parameter is free.

::: proposition prop:etop-recursion (Recursion with parameters) {lean="none: this chapter has no Lean ties"}
Let $\mathcal{E}$ be a cartesian closed category with a natural numbers object $(N, 0, s)$. Let $g \colon A \to X$ and $f \colon X \times A \to X$ be maps. Then there is exactly one map $h \colon N \times A \to X$ with
$$ h \, (0 \times 1_A) = g \, \pi_A , \qquad h \, (s \times 1_A) = f \, (h, \pi_A) , $$
where the first equation is between maps $1 \times A \to X$, and $\pi_A$ is the projection onto $A$.
:::

::: proof
Let $x_0 \colon 1 \to X^A$ be the transpose of $g \pi_A \colon 1 \times A \to X$, and let $F \colon X^A \to X^A$ be the transpose of $f(\operatorname{ev}, \pi_A) \colon X^A \times A \to X$. By @def:etop-nno there is exactly one $k \colon N \to X^A$ with $k 0 = x_0$ and $k s = F k$. Put $h = \operatorname{ev}(k \times 1_A)$. Then
$$ h (0 \times 1_A) = \operatorname{ev}(x_0 \times 1_A) = g \pi_A , \qquad h (s \times 1_A) = \operatorname{ev}(F k \times 1_A) = f(\operatorname{ev}, \pi_A)(k \times 1_A) = f(h, \pi_A) . $$
Now let $h'$ satisfy both equations, with the transpose $k'$. The transpose of $h'(0 \times 1_A)$ is $k' 0$, so $k' 0 = x_0$. The transpose of $h'(s \times 1_A)$ is $k' s$, and the transpose of $f(h', \pi_A) = f(\operatorname{ev}, \pi_A)(k' \times 1_A) = \operatorname{ev}(F k' \times 1_A)$ is $F k'$. So $k' s = F k'$, and $k' = k$ by uniqueness. Thus $h' = h$.
:::

The proof needs the exponential $X^A$. For categories without exponentials, some books take the form with parameters as the definition. In a topos the two forms agree, by @thm:etop-ccc.

Three examples, each with $A = N$:

1. *Addition.* With $g = 1_N$ and $f = s \pi_1$, the map $\mathrm{add} \colon N \times N \to N$ satisfies $\mathrm{add}(0, a) = a$ and $\mathrm{add}(s k, a) = s \, \mathrm{add}(k, a)$.
2. *Multiplication.* With $g = 0 \, !_N$ and $f = \mathrm{add}$, the map $\mathrm{mul}$ satisfies $\mathrm{mul}(0, a) = 0$ and $\mathrm{mul}(s k, a) = \mathrm{mul}(k, a) + a$.
3. *Order.* In a topos, let $\leq_N \, \rightarrowtail N \times N$ be the image of $(\pi_2, \mathrm{add}) \colon N \times N \to N \times N$, the map $(k, m) \mapsto (m, k + m)$. In sets, $(m, n) \in \leq_N$ when $n = k + m$ for some $k$, that is, when $m \leq n$. This definition uses only images, and so it works in each topos with a natural numbers object. We do not prove here that $\leq_N$ is a partial order in each topos.

Here and below, an equation such as $\mathrm{add}(s k, a) = s \, \mathrm{add}(k, a)$ is short for the equation of maps in the proposition.

## Grothendieck toposes

::: proposition prop:etop-nno-grothendieck (Natural numbers in sheaves) {lean="none: this chapter has no Lean ties"}
Let $(\mathcal{C}, J)$ be a small site, and let $L = \mathbf{a} \Delta \colon \mathsf{Set} \to \mathsf{Sh}(\mathcal{C}, J)$, where $\Delta$ sends a set to the constant presheaf. Then $L \mathbb{N}$, with $L(0)$ and $L(s)$, is a natural numbers object in $\mathsf{Sh}(\mathcal{C}, J)$. Its addition is $L(+)$.
:::

::: proof
*The adjunction.* Let $\Gamma(F) = \mathsf{Sh}(\mathcal{C}, J)(1, F)$. By @prop:pshf-global, $\Delta$ is a left adjoint of the functor $P \mapsto \operatorname{Hom}(1, P)$ on presheaves, and $\mathbf{a}$ is a left adjoint of the inclusion by @thm:shfs-sheafification. The composite of the two adjunctions (@prop:adj-compose) gives $L \dashv \Gamma$. The functor $\Delta$ preserves finite limits, since they are formed at each stage, and so does $\mathbf{a}$ (@thm:shfs-sheafification). So $L$ preserves finite products, and $L 1 \cong 1$. We use this isomorphism to read $L(0)$ as a map $1 \to L \mathbb{N}$.

*Recursion.* Let $F$ be a sheaf, $x \colon 1 \to F$ and $f \colon F \to F$. By the adjunction, maps $h \colon L \mathbb{N} \to F$ correspond to functions $h^\flat \colon \mathbb{N} \to \Gamma F$. By naturality of the bijection in both variables, $h L(0) = x$ holds exactly when $h^\flat(0) = x$, as an element of $\Gamma F$. Also $h L(s) = f h$ holds exactly when $h^\flat s = \Gamma(f) h^\flat$. In sets there is exactly one such function, $h^\flat(n) = \Gamma(f)^n(x)$. So there is exactly one $h$.

*Addition.* As $L$ preserves finite products, $L(+) \colon L\mathbb{N} \times L \mathbb{N} \to L \mathbb{N}$ satisfies the two equations of addition, which are the images under $L$ of the equations in $\mathsf{Set}$. By the uniqueness in @prop:etop-recursion, $L(+) = \mathrm{add}$.
:::

Two edge cases deserve a check. If $J$ makes every sieve cover, each sheaf has one element at each stage, and the topos is *degenerate*: all its objects are terminal. Then $L \mathbb{N} = 1$, with $0$ and $s$ the identity, and this is a natural numbers object, since each object has exactly one map to $1$. If the empty sieve covers a stage $c$, then each sheaf $F$ has exactly one element at $c$, and so has $L \mathbb{N}$. For a space $X$, the empty open set is covered by the empty family, and $L \mathbb{N}(\varnothing)$ has one element, the empty function.

On a space, $L \mathbb{N}$ is the constant sheaf $\underline{\mathbb{N}}$ of the locally constant functions to $\mathbb{N}$ (@def:shv-constant). Indeed, $\Delta \mathbb{N}$ is the constant presheaf, and its sheafification is $\underline{\mathbb{N}}$ by @prop:shv-constant. The two sheafifications are isomorphic, since both are left adjoints of the inclusion. The map $L(+)$ adds two locally constant functions point by point.

::: example ex:etop-constant-sheaf (Adding sections of the constant sheaf)
Let $X = \{0, 1, 2, 3\}$ with the open sets generated by $\{0\}$, $\{0, 1\}$, $\{2\}$ and $\{2, 3\}$. The space $X$ has the two components $\{0, 1\}$ and $\{2, 3\}$, both open, so a section of $\underline{\mathbb{N}}$ over $X$ is a pair of numbers. The sections $m = (4, 4, 2, 2)$ and $n = (3, 3, 5, 5)$, listed point by point, have the sum $(7, 7, 7, 7)$. The function `Add` in `examples/F10/finitetopos` computes the sum at each point by the recursion of addition.
:::

## Induction

::: proposition prop:etop-induction (Induction and the form of N) {lean="none: this chapter has no Lean ties"}
Let $(N, 0, s)$ be a natural numbers object in a topos.

1. Let $m \colon A \rightarrowtail N$ be a subobject such that $0$ factors through $m$ and $s m$ factors through $m$. Then $A = N$.
2. The map $[0, s] \colon 1 + N \to N$ is an isomorphism. So $s$ is a mono, and the pullback of $0$ and $s$ is $0$.
:::

::: proof
*1.* Let $0 = m a_0$ and $s m = m t$. By @def:etop-nno for $(A, a_0, t)$ there is a map $k \colon N \to A$ with $k 0 = a_0$ and $k s = t k$. Then $m k 0 = 0$ and $m k s = m t k = s m k$. The map $1_N$ satisfies the same two equations, so $m k = 1_N$ by uniqueness. So $m$ is a mono with a section, and it is an isomorphism.

*2.* By @def:etop-nno for $X = 1 + N$, $x = \iota_1$ and $f = \iota_2 [0, s]$, there is a map $\psi \colon N \to 1 + N$ with $\psi 0 = \iota_1$ and $\psi s = \iota_2 [0, s] \psi$. Then $[0, s] \psi$ sends $0$ to $[0, s] \iota_1 = 0$, and $[0, s] \psi s = [0, s] \iota_2 [0, s] \psi = s [0, s] \psi$. By uniqueness, $[0, s] \psi = 1_N$. Next, $\psi [0, s] \iota_1 = \psi 0 = \iota_1$ and $\psi [0, s] \iota_2 = \psi s = \iota_2 [0, s] \psi = \iota_2$. So $\psi [0, s] = 1_{1 + N}$. The last claims hold since sums in a topos are disjoint (@prop:etop-exactness).
:::

Part 1 is the rule of induction for subobjects: a property that holds at $0$ and passes from $n$ to $s(n)$ holds everywhere. In Chapter 6 the property can be written as a formula, and then part 1 is the usual induction rule.

::: check chk:etop-numbers
1. In sets, find the map $h$ of @def:etop-nno for $X = \{0, 1\}$, $x = 0$ and $f(i) = 1 - i$.
2. Write the two equations that define $n \mapsto 2^n$ by recursion with $g$ and $f$ as in @prop:etop-recursion.
3. Use part 2 of @prop:etop-induction to show that the set $\{0, 1, 2\}$, with $0$ and $s(i) = \min(i + 1, 2)$, is not a natural numbers object in $\mathsf{FinSet}$.
:::
