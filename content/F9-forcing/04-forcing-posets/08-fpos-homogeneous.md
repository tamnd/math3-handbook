---
title: Symmetry
---

In $\operatorname{Fn}(\omega, 2)$ the values 0 and 1 play the same part. This section uses such symmetries to compare conditions that are incompatible.

## A swap

Let $p = \{(0, 1), (2, 0)\}$ and $q = \{(0, 0), (2, 0), (3, 1)\}$. They are incompatible, because of the place 0. Now exchange the values 0 and 1 at the place 0, in all conditions. The condition $p$ becomes $i(p) = \{(0, 0), (2, 0)\}$, and this is compatible with $q$. The exchange $i$ changes the names of the conditions, but not the relations between them. @fig:fpos-swap shows a smaller case.

::: figure fig:fpos-swap {fig=f9-fpos-swap width=0.95}
The exchange of 0 and 1 at the place 0 as a map of $\operatorname{Fn}(2, 2)$ to itself. The conditions $p = 1{\cdot}$ and $q = 01$ are incompatible. The image $i(p) = 0{\cdot}$ is compatible with $q$. The arrows show how the conditions move. Those that are not at the start or the end of an arrow stay where they are.
:::

::: definition def:fpos-homogeneous (Weakly homogeneous poset)
An *automorphism* of a forcing poset $\mathbb{P}$ is a bijection $i: \mathbb{P} \to \mathbb{P}$ with $i(\mathbb{1}) = \mathbb{1}$ and with $p \le q \iff i(p) \le i(q)$ for all $p, q \in \mathbb{P}$. A forcing poset $\mathbb{P}$ is a **weakly homogeneous poset** if for all $p, q \in \mathbb{P}$ there is an automorphism $i$ of $\mathbb{P}$ such that $i(p)$ and $q$ are compatible.
:::

The word "weakly" is there because we do not ask that $i(p) = q$. This would be too much: no automorphism sends $\mathbb{1}$ to another condition.

::: proposition prop:fpos-cohen-homogeneous (Partial functions are homogeneous)
Let $I$ and $J \ne \emptyset$ be sets, and let $\kappa$ be an infinite cardinal. Then $\operatorname{Fn}(I, J, \kappa)$ is weakly homogeneous. If $I$, $J$ and $\kappa$ are in $M$ and $\kappa$ is an infinite cardinal in $M$, then the automorphisms for $\operatorname{Fn}(I, J, \kappa)^M$ can be found in $M$.
:::

::: proof
Let $p$ and $q$ be conditions. For $x \in \operatorname{dom}(p) \cap \operatorname{dom}(q)$ let $\pi_x: J \to J$ be the map that exchanges $p(x)$ and $q(x)$ and leaves all other values where they are. For the other $x \in I$ let $\pi_x$ be the identity. For a condition $r$ let $i(r)$ be the function with the same domain and with $i(r)(x) = \pi_x(r(x))$. Then $i(r)$ is a condition, since it has as many elements as $r$. The map $i$ keeps $\supseteq$ and $\emptyset$, and $i(i(r)) = r$, since $\pi_x \circ \pi_x$ is the identity. So $i$ is an automorphism. At each common place $x$ of $p$ and $q$ we have $i(p)(x) = \pi_x(p(x)) = q(x)$. So $i(p)$ and $q$ are compatible.

The first statement is a theorem of ZFC, so it is true in $M$. This is the second statement. The formula for $i$ uses only $p$, $q$, $I$ and $J$.
:::

## What symmetry gives

::: proposition prop:fpos-invariant (Invariant sets of conditions)
Let $\mathbb{P}$ be weakly homogeneous, and let $U \subseteq \mathbb{P}$ be a nonempty open set with $i[U] = U$ for each automorphism $i$ of $\mathbb{P}$. Then $U$ is dense.
:::

::: proof
Take $p \in U$, and let $q \in \mathbb{P}$. There is an automorphism $i$ such that $i(p)$ and $q$ have a common extension $r$. Now $i(p) \in U$, and $U$ is open, so $r \in U$ and $r \le q$.
:::

Here is the use of it. Let $\sigma$ be a statement about the generic object that mentions no special condition, and let $U$ be the set of the conditions that guarantee $\sigma$. Automorphisms do not change $U$. So if one condition guarantees $\sigma$, then $U$ is dense, each generic filter meets $U$, and $\sigma$ holds for *all* generic filters. Chapter 5 makes the word "guarantee" precise, and Chapter 6 uses the argument.

An automorphism $i \in M$ is a dense embedding of $\mathbb{P}$ into $\mathbb{P}$. So if $G$ is generic over $M$, then $i[G]$ is generic over $M$ too (@lem:fpos-dense-embedding). For example, let $s: \omega \to 2$ be in $M$, and exchange 0 and 1 at each place $k$ with $s(k) = 1$. If $g$ is the function of a generic filter, then so is $g'$ with $g'(k) = g(k) + s(k) \bmod 2$. In particular, you can change finitely many values of a generic real, and it stays generic.

::: example ex:fpos-not-homogeneous (A poset with two different sides)
Let $\mathbb{P} = \{\mathbb{1}, a, b, a_1, a_2\}$ with $a_1, a_2 < a$, where $a \perp b$ and $a_1 \perp a_2$. An automorphism must send $a$ to $a$, since only $a$ and $\mathbb{1}$ have two incompatible extensions. So $i(a) = a$ is incompatible with $b$ for each automorphism $i$, and $\mathbb{P}$ is not weakly homogeneous. The set $\{a, a_1, a_2\}$ is open and invariant, but it is not dense. Some generic filters contain $a$, and one contains $b$.
:::

::: pitfall
Weak homogeneity does not say that all generic filters are equal, or that $g(0)$ has the same value for all of them. The statement "$g(0) = 1$" mentions the special place 0 and the value 1. An automorphism can change it.
:::

::: check chk:fpos-homogeneous
1. Let $p = \{(0, 1), (1, 1), (4, 0)\}$ and $q = \{(1, 0), (4, 0), (5, 1)\}$. Describe the automorphism of the proof, and give $i(p)$ and $i(q)$.
2. Is the poset $\{\mathbb{1}, a, b\}$ with $a \perp b$ weakly homogeneous?
3. Which of these sets are invariant under all automorphisms of $\operatorname{Fn}(\omega, 2)$: $\{p : |p| \ge 3\}$, $\{p : 0 \in \operatorname{dom}(p)\}$?
:::
