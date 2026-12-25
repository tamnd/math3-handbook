---
title: The Krull intersection theorem
---

The map $M \to \hat{M}$ has the kernel $\bigcap_n I^nM$, the elements that are close to $0$ to every order. For Noetherian rings the Artin-Rees lemma finds this kernel.

::: theorem thm:acmp-krull-intersection (Krull intersection theorem)
Let $A$ be a Noetherian ring, $I$ an ideal, $M$ a finitely generated $A$-module, and $N = \bigcap_{n \ge 0} I^nM$.

1. $IN = N$. There is an $r \in I$ with $(1 - r)N = 0$, and
$$ N = \{ x \in M : (1 - a)x = 0 \text{ for some } a \in I \} . $$
2. If $I$ lies in the Jacobson radical of $A$, then $N = 0$. In particular this holds when $A$ is local and $I \neq A$.
3. If $A$ is a domain and $I \neq A$, then $\bigcap_{n \ge 0} I^n = 0$.
:::

::: proof
1. Let $c$ be as in @thm:acmp-artin-rees for $N \subseteq M$. Since $N \subseteq I^{c+1}M$,
$$ N = N \cap I^{c+1}M = I(N \cap I^cM) = IN . $$
The module $N$ is finitely generated, by A4, @prop:noeth-fg-module. Apply the determinant trick (@lem:intx-determinant-trick) to the identity map of $N$. It gives $a_1, \dots, a_m \in I$ with $(1 + a_1 + \dots + a_m)N = 0$, so $r = -(a_1 + \dots + a_m)$ has $(1 - r)N = 0$. This proves one inclusion of the last claim. For the other, let $x = ax$ with $a \in I$. Then $x = a^nx \in I^nM$ for every $n$.
2. We have $IN = N$, and $I$ lies in the Jacobson radical. So $N = 0$ by Nakayama's lemma (A6, @thm:jrad-nakayama). In a local ring the Jacobson radical is the maximal ideal, which contains every $I \neq A$.
3. Take $M = A$. In part 1, $1 - r \neq 0$ since $1 \notin I$. In a domain $(1 - r)N = 0$ then gives $N = 0$.
:::

::: lean thm:acmp-krull-intersection
:::

Part 2 is the statement usually called the **Krull intersection theorem**. Part 3 has the same proof for a module $M$ over a domain in which $ax = 0$ implies $a = 0$ or $x = 0$. Some condition on $I$ is needed. In $\mathbb{Z}/6$ with $I = (3)$, the intersection is $N = (3)$, and $r = 3$ satisfies $(1 - 3) \cdot 3 = -6 = 0$. The completion of $\mathbb{Z}/6$ at $(3)$ is $\mathbb{Z}/3$, so it forgets $N$.

::: corollary cor:acmp-embeds (A Noetherian local ring embeds in its completion)
Let $A$ be a Noetherian local ring with maximal ideal $\mathfrak{m}$, and let $\hat{\ }$ be the $\mathfrak{m}$-adic completion.

1. For a finitely generated $A$-module $M$ the map $M \to \hat{M}$ is injective. In particular $A \to \hat{A}$ is injective.
2. Every submodule $N$ of $M$ is closed in the $\mathfrak{m}$-adic topology: $N = \bigcap_{n \ge 0} (N + \mathfrak{m}^nM)$.
3. For every ideal $J$ of $A$, $J\hat{A} \cap A = J$.
:::

::: proof
Part 1 is part 2 of the theorem, since the kernel is $\bigcap \mathfrak{m}^nM$. For part 2 apply the theorem to $M/N$, whose submodule $\mathfrak{m}^n(M/N)$ is $(N + \mathfrak{m}^nM)/N$. For part 3 let $a \in J\hat{A} \cap A$. The map $\hat{A} \to A/\mathfrak{m}^n$ sends $J\hat{A}$ to $(J + \mathfrak{m}^n)/\mathfrak{m}^n$. So $a \in J + \mathfrak{m}^n$ for all $n$, and $a \in J$ by part 2.
:::

::: lean cor:acmp-embeds
:::

Part 3 lets us decide in $\hat{A}$ whether an element of $A$ lies in an ideal, where computations with power series are possible.

## Where the theorem fails

::: example ex:acmp-roots-of-x (A local domain with $\mathfrak{m}^2 = \mathfrak{m}$)
Let $B$ be the ring of the polynomials over $k$ in $x, x^{1/2}, x^{1/4}, x^{1/8}, \dots$. It is the union of the polynomial rings $k[x^{1/2^j}]$, so it is a domain. Let $\mathfrak{n}$ be the ideal of the elements with constant term $0$, a maximal ideal, and $A = B_{\mathfrak{n}}$. Every generator $x^{1/2^j}$ is the square of $x^{1/2^{j+1}}$, so $\mathfrak{n}^2 = \mathfrak{n}$, and the maximal ideal $\mathfrak{m} = \mathfrak{n}A$ of $A$ satisfies $\mathfrak{m}^2 = \mathfrak{m}$. So $\bigcap \mathfrak{m}^n = \mathfrak{m} \neq 0$ in a local domain, and $\hat{A} = A/\mathfrak{m} = k$. By the theorem $A$ is not Noetherian. The chain $(x) \subsetneq (x^{1/2}) \subsetneq (x^{1/4}) \subsetneq \cdots$ shows this directly. The Artin-Rees lemma fails too. For $N = (x)$ we have $N \cap \mathfrak{m}^n = N$ for all $n$. A stable filtration would give $\mathfrak{m}N = N$, so $x = bx$ with $b \in \mathfrak{m}$, which is impossible in a domain.
:::

@fig:acmp-krull compares this ring with $\mathbb{Z}$.

::: figure fig:acmp-krull {fig=a7-acmp-krull width=0.85}
Left: the powers of $(2)$ in $\mathbb{Z}$, drawn as shrinking bars with only $0$ in all of them. Right: the powers of $\mathfrak{m}$ in the ring of @ex:acmp-roots-of-x. All the bars are equal, and $x$ lies in every power.
:::

The conclusion holds for some rings that are not Noetherian and fails for others. In the ring of germs at $0$ of smooth real functions on the line, the maximal ideal is $(x)$, a principal ideal. The function $e^{-1/x^2}$, with the value $0$ at $0$, has all derivatives $0$ at $0$. So it lies in $(x^n)$ for every $n$, and the intersection is not zero. Its Taylor series is $0$, and the map to the completion loses it.

::: pitfall
Part 3 of the theorem needs no local ring, but part 2 does need the Jacobson radical. The $\mathbb{Z}$-module $M = \mathbb{Z}/3$ with $I = (2)$ has $I^nM = M$ for all $n$, although $\mathbb{Z}$ is a Noetherian domain and $I \neq \mathbb{Z}$. Here $(1 - r)M = 0$ with $r = 4$.
:::

::: check chk:acmp-krull-intersection
1. Find $\bigcap_n I^n$ and an $r$ as in part 1 for $A = \mathbb{Z}/12$ and $I = (2)$.
2. Let $A = k[x]$ and $I = (x)$. Find $\bigcap_n I^nM$ for $M = k[x]/(x^3(x - 1))$.
3. Let $A$ be a Noetherian local ring and $J_1, J_2$ ideals with $J_1\hat{A} = J_2\hat{A}$. Show that $J_1 = J_2$.
:::
