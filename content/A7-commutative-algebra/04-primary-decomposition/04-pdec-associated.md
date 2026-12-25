---
title: Associated primes
---

The first uniqueness theorem finds the radicals through the ideals $\operatorname{rad}(I : x)$. Over a Noetherian ring we can drop the radical: the primes are annihilators of single elements of $A/I$. This view works for every module.

## Annihilators of elements

For an element $x$ of an $A$-module $M$, its annihilator $\operatorname{Ann}(x) = \{a \in A : ax = 0\}$ is an ideal. It is the annihilator of the submodule $Ax$, and $Ax \cong A/\operatorname{Ann}(x)$.

::: definition def:pdec-associated-prime (Associated prime)
Let $M$ be an $A$-module. A prime $\mathfrak{p}$ of $A$ is an **associated prime** of $M$ if $\mathfrak{p} = \operatorname{Ann}(x)$ for some $x \in M$. The set of the associated primes is $\operatorname{Ass} M$, or $\operatorname{Ass}_A M$ when the ring needs a name.
:::

::: lean def:pdec-associated-prime
:::

So $\mathfrak{p} \in \operatorname{Ass} M$ exactly when $M$ has a submodule isomorphic to $A/\mathfrak{p}$. For $M = A/I$ and $x \in A$, the annihilator of the class $\bar x$ is $(I : x)$. So the associated primes of $A/I$ are the primes among the ideals $(I : x)$. Some authors call them the associated primes of $I$.

::: example ex:pdec-ass-z12 (The associated primes of $\mathbb{Z}/12$)
In $M = \mathbb{Z}/12$ the annihilator of the class of $x$ is $(12 : x) = (12 / \gcd(12, x))$. It is $(2)$ for $x = 6$ and $(3)$ for $x = 4$, while $x = 2$ and $x = 3$ give the ideals $(6)$ and $(4)$, which are not prime. So $\operatorname{Ass} \mathbb{Z}/12 = \{(2), (3)\}$, the radicals of $(12) = (4) \cap (3)$.
:::

::: example ex:pdec-ass-xy (The associated primes of $k[x, y]/(x^2, xy)$)
Let $M = k[x, y]/I$ with $I = (x^2, xy)$. By @ex:pdec-colon-xy, the class of $y$ has the annihilator $(I : y) = (x)$, and the class of $x$ has $(I : x) = (x, y)$. Both are prime, so they lie in $\operatorname{Ass} M$. @prop:pdec-ass-decomposition below shows that there are no others.
:::

## Existence and zero divisors

::: proposition prop:pdec-ass-nonempty (Associated primes exist)
Let $A$ be Noetherian and $M$ an $A$-module. Every maximal element of the set of ideals $\operatorname{Ann}(x)$ with $x \neq 0$ is prime. So if $M \neq 0$, then $\operatorname{Ass} M$ is not empty, and every $\operatorname{Ann}(x)$ with $x \neq 0$ lies in an associated prime.
:::

::: proof
Let $\operatorname{Ann}(x)$ be maximal in the set. It is not $A$, since $x \neq 0$. Let $ab \in \operatorname{Ann}(x)$ with $b \notin \operatorname{Ann}(x)$. Then $bx \neq 0$, and $\operatorname{Ann}(bx)$ contains $\operatorname{Ann}(x)$ and $a$. By maximality $\operatorname{Ann}(bx) = \operatorname{Ann}(x)$, so $a \in \operatorname{Ann}(x)$. For the rest, the set is not empty when $M \neq 0$. Since $A$ is Noetherian, every member of the set lies in a maximal one.
:::

::: lean prop:pdec-ass-nonempty
:::

An element $a \in A$ is a zero divisor on $M$ if $ax = 0$ for some $x \neq 0$ in $M$. For $M = A \neq 0$ these are $0$ and the zero divisors of A4, @def:rng-zero-divisor.

::: theorem thm:pdec-zero-divisors (Zero divisors and associated primes)
Let $A$ be Noetherian and $M$ an $A$-module. The set of the zero divisors on $M$ is the union of the associated primes of $M$.
:::

::: proof
Each element of $\mathfrak{p} = \operatorname{Ann}(x) \in \operatorname{Ass} M$ kills $x \neq 0$, so it is a zero divisor. Conversely, if $ax = 0$ with $x \neq 0$, then $a \in \operatorname{Ann}(x)$, which lies in an associated prime by @prop:pdec-ass-nonempty.
:::

::: lean thm:pdec-zero-divisors
:::

@exr:pdec-zero-divisors gives an example where the chain condition fails. For $\mathbb{Z}/12$ the zero divisors are the classes in $(2) \cup (3)$ (@fig:pdec-zero-divisors). With @prop:pdec-ass-decomposition below, $a$ is a zero divisor mod $I$ exactly when $a$ lies in the union of the radicals of a minimal decomposition.

::: figure fig:pdec-zero-divisors {fig=a7-pdec-zero-divisors width=0.6}
The twelve classes of $\mathbb{Z}/12$ on a circle. The classes in $(2)$ are $0, 2, 4, 6, 8, 10$, and those in $(3)$ are $0, 3, 6, 9$. Together they are the eight zero divisors on $\mathbb{Z}/12$, with $0$ among them. The other four classes $1, 5, 7, 11$ are the units.
:::

## Exact sequences and localization

::: proposition prop:pdec-ass-exact (Associated primes in exact sequences and localizations)
Let $M$ be an $A$-module.

1. For an exact sequence $0 \to M' \to M \to M'' \to 0$, we have $\operatorname{Ass} M' \subseteq \operatorname{Ass} M \subseteq \operatorname{Ass} M' \cup \operatorname{Ass} M''$.
2. For a prime $\mathfrak{p}$, $\operatorname{Ass}(A/\mathfrak{p}) = \{\mathfrak{p}\}$.
3. Let $A$ be Noetherian and $S$ a multiplicative set. Then $\operatorname{Ass}_{S^{-1}A} S^{-1}M$ consists of the $S^{-1}\mathfrak{p}$ for the $\mathfrak{p} \in \operatorname{Ass} M$ that do not meet $S$.
:::

::: proof
For part 2, an element $\bar x \neq 0$ of the domain $A/\mathfrak{p}$ has $a \bar x = 0$ exactly when $a \in \mathfrak{p}$. So every nonzero element has the annihilator $\mathfrak{p}$, and $0$ has the annihilator $A$.

For part 1, view $M'$ as a submodule of $M$. An element of $M'$ has the same annihilator in $M$, which gives the first inclusion. Let $\mathfrak{p} = \operatorname{Ann}(x)$ with $x \in M$, so $Ax \cong A/\mathfrak{p}$. If $Ax \cap M' \neq 0$, it holds a $y \neq 0$, and $\operatorname{Ann}(y) = \mathfrak{p}$ by part 2, so $\mathfrak{p} \in \operatorname{Ass} M'$. If $Ax \cap M' = 0$, then $Ax$ maps isomorphically onto its image in $M''$, so the image of $x$ has the annihilator $\mathfrak{p}$, and $\mathfrak{p} \in \operatorname{Ass} M''$.

For part 3, let $\mathfrak{p} = \operatorname{Ann}(x)$ with $\mathfrak{p} \cap S = \emptyset$. If $(a/s)(x/1) = 0$, then $tax = 0$ for some $t \in S$, so $ta \in \mathfrak{p}$ and $a \in \mathfrak{p}$. So $\operatorname{Ann}(x/1) = S^{-1}\mathfrak{p}$, a prime by @thm:lclz-prime-correspondence. Conversely, let $\operatorname{Ann}(x/s)$ be a prime of $S^{-1}A$. By the same theorem it is $S^{-1}\mathfrak{p}$ for a prime $\mathfrak{p}$ that misses $S$, namely its contraction. Since $A$ is Noetherian, $\mathfrak{p} = (a_1, \dots, a_n)$. From $(a_i/1)(x/s) = 0$ we get $t_i \in S$ with $t_i a_i x = 0$. Put $t = t_1 \cdots t_n$. Then $\mathfrak{p} \subseteq \operatorname{Ann}(tx)$. If $b tx = 0$, then $(b/1)(x/s) = 0$, so $b \in \mathfrak{p}$. Hence $\operatorname{Ann}(tx) = \mathfrak{p}$, and $\mathfrak{p} \in \operatorname{Ass} M$.
:::

::: lean prop:pdec-ass-exact
:::

::: proposition prop:pdec-ass-finite (Finitely many associated primes)
Let $A$ be Noetherian and $M$ a finitely generated $A$-module. Then $M$ has a chain of submodules $0 = M_0 \subsetneq M_1 \subsetneq \dots \subsetneq M_n = M$ with $M_i / M_{i - 1} \cong A/\mathfrak{p}_i$ for primes $\mathfrak{p}_i$. For every such chain, $\operatorname{Ass} M \subseteq \{\mathfrak{p}_1, \dots, \mathfrak{p}_n\}$. In particular $\operatorname{Ass} M$ is finite.
:::

::: proof
The module $M$ is Noetherian by A4, @prop:noeth-fg-module. If $M \neq 0$, @prop:pdec-ass-nonempty gives $x_1$ with $\operatorname{Ann}(x_1) = \mathfrak{p}_1$ prime, and we put $M_1 = A x_1 \cong A/\mathfrak{p}_1$. If $M_1 \neq M$, the same step in $M/M_1$ gives $M_2 \supsetneq M_1$ with $M_2/M_1 \cong A/\mathfrak{p}_2$, and so on. The chain rises strictly, so it reaches $M$. For the inclusion, part 1 of @prop:pdec-ass-exact applied to $0 \to M_{i - 1} \to M_i \to A/\mathfrak{p}_i \to 0$ gives $\operatorname{Ass} M_i \subseteq \operatorname{Ass} M_{i - 1} \cup \{\mathfrak{p}_i\}$, by part 2. Induction on $i$ finishes the proof.
:::

::: lean prop:pdec-ass-finite
:::

The inclusion can be strict. For $M = \mathbb{Z}$ the chain $0 \subsetneq 2\mathbb{Z} \subsetneq \mathbb{Z}$ has the factors $\mathbb{Z}$ and $\mathbb{Z}/2$, so the primes $(0)$ and $(2)$. But $\operatorname{Ass} \mathbb{Z} = \{(0)\}$, since every nonzero integer has the annihilator $(0)$.

## Associated primes and supports

::: theorem thm:pdec-ass-supp (Associated primes and the support)
Let $A$ be Noetherian and $M$ a finitely generated $A$-module. Then $\operatorname{Ass} M \subseteq \operatorname{Supp} M$, and the minimal elements of $\operatorname{Ass} M$ and of $\operatorname{Supp} M$ are the same. They are the minimal primes over $\operatorname{Ann}(M)$.
:::

::: proof
Let $\mathfrak{p} = \operatorname{Ann}(x)$. No $s \notin \mathfrak{p}$ kills $x$, so $x/1 \neq 0$ in $M_{\mathfrak{p}}$, and $\mathfrak{p} \in \operatorname{Supp} M$.

Let $\mathfrak{p}$ be a minimal element of $\operatorname{Supp} M$. Then $M_{\mathfrak{p}} \neq 0$, and $A_{\mathfrak{p}}$ is Noetherian by @prop:nart-stability. So $M_{\mathfrak{p}}$ has an associated prime, by @prop:pdec-ass-nonempty. By part 3 of @prop:pdec-ass-exact, it is $\mathfrak{p}' A_{\mathfrak{p}}$ for some $\mathfrak{p}' \in \operatorname{Ass} M$ with $\mathfrak{p}' \subseteq \mathfrak{p}$. Now $\mathfrak{p}' \in \operatorname{Supp} M$ by the first part, so $\mathfrak{p}' = \mathfrak{p}$ by minimality. So the minimal elements of $\operatorname{Supp} M$ lie in $\operatorname{Ass} M$. They are minimal there too, since $\operatorname{Ass} M \subseteq \operatorname{Supp} M$.

By @thm:lclz-support, $\operatorname{Supp} M = V(\operatorname{Ann}(M))$, so its minimal elements are the minimal primes over $\operatorname{Ann}(M)$. By @prop:prsp-minimal-exist every element of $\operatorname{Supp} M$ contains one of them. Let $\mathfrak{p}$ be minimal in $\operatorname{Ass} M$. It contains a minimal element $\mathfrak{p}_0$ of $\operatorname{Supp} M$, which lies in $\operatorname{Ass} M$. So $\mathfrak{p} = \mathfrak{p}_0$.
:::

::: lean thm:pdec-ass-supp
:::

For $M = A/I$ the theorem says that the minimal primes of $I$ are associated primes of $A/I$, and that every associated prime contains one of them. With @eq:lclz-supp-cyclic, $\operatorname{Supp}(A/I) = V(I)$. @fig:pdec-ass-supp draws both sets for $I = (x^2, xy)$.

::: figure fig:pdec-ass-supp {fig=a7-pdec-ass-supp width=0.85}
Left, the support of $k[x, y]/(x^2, xy)$ in $\operatorname{Spec} k[x, y]$: all the primes that contain $(x)$, that is, the generic point of the line $x = 0$ and its closed points. Right, its two associated primes: the generic point $(x)$ of the line, and the origin $(x, y)$, which is embedded.
:::

## The primes of a decomposition

::: proposition prop:pdec-ass-decomposition (The radicals are the associated primes)
Let $A$ be Noetherian and $I = \mathfrak{q}_1 \cap \dots \cap \mathfrak{q}_r$ a minimal primary decomposition, with $\mathfrak{p}_i = \operatorname{rad}(\mathfrak{q}_i)$. Then $\operatorname{Ass}(A/I) = \{\mathfrak{p}_1, \dots, \mathfrak{p}_r\}$.
:::

::: proof
If $(I : x)$ is prime, then it equals its radical, so it is some $\mathfrak{p}_i$ by @thm:pdec-first-uniqueness. Conversely, fix $i$ and pick $x_i \in \bigcap_{j \neq i} \mathfrak{q}_j$ with $x_i \notin \mathfrak{q}_i$. Then $(I : x_i) = (\mathfrak{q}_i : x_i)$ is $\mathfrak{p}_i$-primary by @lem:pdec-colon-primary. By @prop:nart-radical-power it contains $\mathfrak{p}_i^n$ for some $n \ge 1$, so $\mathfrak{p}_i^n x_i \subseteq I$. Take the least such $n$, and $y \in \mathfrak{p}_i^{n - 1} x_i$ with $y \notin I$, where $\mathfrak{p}_i^0 = A$. Then $\mathfrak{p}_i y \subseteq I$, and $y \notin \mathfrak{q}_i$, since $y$ lies in every other $\mathfrak{q}_j$. So $(I : y) = (\mathfrak{q}_i : y)$ is $\mathfrak{p}_i$-primary and contains $\mathfrak{p}_i$. Hence $(I : y) = \mathfrak{p}_i$.
:::

::: lean prop:pdec-ass-decomposition
:::

So for $I = (x^2, xy)$, $\operatorname{Ass}(A/I) = \{(x), (x, y)\}$, as @ex:pdec-ass-xy expected. In $\mathbb{Z}/12$ the proposition recovers @ex:pdec-ass-z12.

::: check chk:pdec-associated
1. Find $\operatorname{Ass} \mathbb{Z}/8$ and $\operatorname{Ass} (\mathbb{Z} \oplus \mathbb{Z}/6)$.
2. Which classes in $k[x, y]/(x^2, xy)$ have the annihilator $(x, y)$?
3. Is $1 + x$ a zero divisor in $k[x, y]/(x^2, xy)$?
:::
