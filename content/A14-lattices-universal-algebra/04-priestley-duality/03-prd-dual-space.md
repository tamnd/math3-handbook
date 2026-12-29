---
title: The dual space
---

A *bounded distributive lattice* is a distributive lattice with a least element $0$ and a largest element $1$. The lattice with one element, where $0 = 1$, counts as one. A *bounded homomorphism* is a lattice homomorphism $h$ with $h(0) = 0$ and $h(1) = 1$.

Homomorphisms must keep the bounds. The constant map $h \colon \mathbf{2} \to \mathbf{2}$ with value $1$ is a lattice homomorphism. The inverse image of the prime filter $\{1\}$ under $h$ is all of $\mathbf{2}$, which is not a proper filter. So a homomorphism that moves a bound need not pull prime filters back to prime filters, and it has no dual map.

Let $L$ be a bounded distributive lattice, and let $X(L)$ be the set of its prime filters, ordered by inclusion. As a set, $X(L)$ is the set $\operatorname{PF}(L)$ of Chapter 2. A prime filter contains $1$, since it is a nonempty up-set. It does not contain $0$, since it is proper. A homomorphism of $L$ onto $\mathbf{2}$ keeps the order, so it keeps the bounds. A bounded homomorphism into $\mathbf{2}$ is onto. So by @prop:mdi-two-element, $F \mapsto \chi_F$ is a bijection of $X(L)$ onto the set of the bounded homomorphisms $L \to \mathbf{2}$.

We identify $F$ with $\chi_F$, an element of the product $2^L$. Give $\{0, 1\}$ the discrete topology, $2^L$ the product topology (@def:spq-product), and $X(L)$ the subspace topology. The sets of the $f$ with $f(a) = 1$, and of the $f$ with $f(a) = 0$, form a subbasis of $2^L$. On $X(L)$ they become the sets
$$ \widehat{a} = \{F \in X(L) : a \in F\} $$ {#eq:prd-hat}
and their complements. This is the set $\sigma(a)$ of @eq:mdi-sigma. For a Boolean algebra it is the set $\widehat{a}$ of @eq:stn-hat, by @prop:stn-prime-ultrafilter.

::: theorem thm:prd-dual-space (The dual space) {lean="none: Mathlib has Order.PFilter.IsPrime and PriestleySpace at commit fc4f59e577f and no dual space of a lattice; the tie waits for Math3/A14/Ch04Priestley.lean"}
Let $L$ be a bounded distributive lattice.

1. The set $X(L)$ is closed in $2^L$, and it is compact.
2. For all $a, b \in L$, $\widehat{a \wedge b} = \widehat{a} \cap \widehat{b}$ and $\widehat{a \vee b} = \widehat{a} \cup \widehat{b}$. Also $\widehat{0} = \varnothing$, $\widehat{1} = X(L)$, and each $\widehat{a}$ is a clopen up-set.
3. The space $X(L)$ with the order of inclusion is a Priestley space.
:::

::: proof
(1) A map $f \colon L \to \mathbf{2}$ is a bounded homomorphism exactly when $f(0) = 0$, $f(1) = 1$, and the following holds for all $a, b \in L$:
$$ f(a \wedge b) = f(a) \wedge f(b) , \quad f(a \vee b) = f(a) \vee f(b) . $$
Fix $a$ and $b$. The map $f \mapsto (f(a), f(b), f(a \wedge b), f(a \vee b))$ of $2^L$ into the finite discrete space $2^4$ is continuous. The equations ask that its value lie in a certain subset of $2^4$, and each such subset is closed. So the set of the $f$ that satisfy them is closed. The two conditions on the bounds also give closed sets. The set $X(L)$ is the intersection of all these closed sets, so it is closed. The space $2^L$ is compact by @thm:tych-tychonoff, so $X(L)$ is compact by @thm:tcpt-closed-subset.

(2) The two equations hold since $\sigma$ is a lattice homomorphism (@thm:mdi-representation). No prime filter contains $0$, and each contains $1$. The set $\widehat{a}$ and its complement are open, so $\widehat{a}$ is clopen. If $a \in F$ and $F \subseteq G$, then $a \in G$, so $\widehat{a}$ is an up-set.

(3) Let $F \not\subseteq G$ be prime filters, and choose $a \in F \setminus G$. Then $\widehat{a}$ is a clopen up-set that contains $F$ and not $G$. With (1), this shows that $X(L)$ is a Priestley space.
:::

The space $X(L)$ is the *dual space* of $L$. @fig:prd-dual-space shows the next example.

::: example ex:prd-omega-dual (The dual space of the chain ω + 1)
Let $C$ be the chain $0 < 1 < 2 < \dots < \omega$. Each proper filter of a chain is prime, since $a \vee b$ is the larger of $a$ and $b$. Let $F$ be a proper filter. If $F$ contains a number, let $m$ be the least one; then $m \ge 1$ and $F = \mathord{\uparrow} m$. Otherwise $F = \{\omega\} = \mathord{\uparrow} \omega$. So $X(C)$ consists of the filters $\mathord{\uparrow} 1 \supsetneq \mathord{\uparrow} 2 \supsetneq \mathord{\uparrow} 3 \supsetneq \cdots$ and the filter $\mathord{\uparrow} \omega$, which lies below them all.

For a number $n$ we get $\widehat{n} = \{\mathord{\uparrow} 1, \dots, \mathord{\uparrow} n\}$, and $\widehat{\omega} = X(C)$. So $\{\mathord{\uparrow} k\} = \widehat{k} \setminus \widehat{k - 1}$ is open for $k \ge 1$, and each $\mathord{\uparrow} k$ is isolated. A basic neighbourhood of $\mathord{\uparrow} \omega$ is the set of the $F \in X(C)$ that agree with $\mathord{\uparrow} \omega$ at finitely many $c_1, \dots, c_r \in C$. Take a number $n$ with $n \ge c_i$ for each number $c_i$. For $k > n$ the filter $\mathord{\uparrow} k$ contains $c_i$ exactly when $c_i = \omega$, as $\mathord{\uparrow} \omega$ does. So each neighbourhood of $\mathord{\uparrow} \omega$ contains $X(C) \setminus \widehat{n}$, and the sequence $\mathord{\uparrow} k$ converges to $\mathord{\uparrow} \omega$. The map $\mathord{\uparrow} (n + 1) \mapsto n$, $\mathord{\uparrow} \omega \mapsto \omega$ is a homeomorphism onto the space $\omega + 1$ of @ex:prd-omega, and it reverses the order.

An up-set of $X(C)$ that contains $\mathord{\uparrow} \omega$ is all of $X(C)$. An up-set that contains $\mathord{\uparrow} k$ contains $\mathord{\uparrow} 1, \dots, \mathord{\uparrow} k$. So the other up-sets are the sets $\widehat{n}$ and the set $N$ of all $\mathord{\uparrow} k$ with $k \ge 1$. The set $N$ is open, but its closure contains $\mathord{\uparrow} \omega$. So the clopen up-sets are the sets $\widehat{c}$ with $c \in C$, and they form a copy of $C$.
:::

::: figure fig:prd-dual-space {fig=a14-prd-dual-space width=0.8}
Left: the chain $C = \omega + 1$. Right: its dual space $X(C)$, with larger filters higher. The isolated points $\mathord{\uparrow} k$ converge down to $\mathord{\uparrow} \omega$, and the clopen up-set $\widehat{2}$ is marked.
:::

::: check chk:prd-dual-space

1. Find $X(\mathbf{2})$ as a subset of $2^{\mathbf{2}}$.
2. What is $X(L)$ for the lattice $L$ with one element?
:::
