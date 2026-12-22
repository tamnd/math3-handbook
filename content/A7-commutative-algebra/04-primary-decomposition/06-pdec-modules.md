---
title: Modules
---

Noether's proof in A4, @thm:noeth-lasker-noether, splits an ideal into irreducible pieces and shows that each piece is primary. Nothing in it needs the ideal to sit inside $A$. This section runs the same proof for a submodule $N$ of a Noetherian module $M$, and finds the radicals as the associated primes of $M/N$.

## Primary and irreducible submodules

::: definition def:pdec-primary-submodule (Primary submodule)
Let $M$ be an $A$-module. A submodule $N \neq M$ is a **primary submodule** if every zero divisor on $M/N$ is nilpotent on $M/N$. That is, if $ax \in N$ for some $x \in M \setminus N$, then $a^n M \subseteq N$ for some $n \ge 1$.
:::

::: lean def:pdec-primary-submodule
:::

For $M = A$ this is a primary ideal. In general the ideal $\operatorname{Ann}(M/N)$ is primary. Let $ab \in \operatorname{Ann}(M/N)$ with $b \notin \operatorname{Ann}(M/N)$. Then $bx \notin N$ for some $x \in M$, and $a(bx) \in N$, so $a^n M \subseteq N$ and $a^n \in \operatorname{Ann}(M/N)$. So $\mathfrak{p} = \operatorname{rad}(\operatorname{Ann}(M/N))$ is prime, and we call $N$ a $\mathfrak{p}$-primary submodule. The prime $\mathfrak{p}$ is the set of the $a$ with $a^n M \subseteq N$ for some $n$. A finite intersection $N = N_1 \cap \dots \cap N_r$ of $\mathfrak{p}$-primary submodules is $\mathfrak{p}$-primary. The ideal $\operatorname{Ann}(M/N)$ is the intersection of the $\operatorname{Ann}(M/N_i)$, so its radical is $\mathfrak{p}$. If $ax \in N$ and $x \notin N$, then $x \notin N_j$ for some $j$, so $a \in \mathfrak{p}$, and $a^n M \subseteq N$ for some $n$.

::: definition def:pdec-irreducible (Irreducible submodule)
A submodule $N \neq M$ is an **irreducible submodule** of $M$ if $N = N_1 \cap N_2$ for submodules $N_1$ and $N_2$ implies $N = N_1$ or $N = N_2$. For $M = A$ it is an **irreducible ideal**.
:::

::: lean def:pdec-irreducible
:::

In $\mathbb{Z}$ the irreducible ideals are $(0)$ and the $(p^n)$ with $p$ prime and $n \ge 1$. An irreducible ideal is primary by @prop:pdec-irreducible-primary below, so it is on this list. Conversely, the ideals that contain $(p^n)$ form a chain, and $(0)$ is not the intersection of two nonzero ideals. In $k[x, y]$ the ideals $(x^2, y)$ and $(x, y^3)$ are irreducible (@exr:pdec-staircase), but $(x, y)^2 = (x^2, y) \cap (x, y^2)$ is not.

::: proposition prop:pdec-irreducible-primary (Irreducible submodules are primary)
Let $M$ be a Noetherian $A$-module.

1. Every submodule $N \neq M$ is an intersection of finitely many irreducible submodules.
2. Every irreducible submodule of $M$ is primary.
:::

::: proof
For part 1, suppose that the set of the submodules $N \neq M$ without such an expression is not empty. Since $M$ is Noetherian, it has a maximal element $N$. Then $N$ is not irreducible, so $N = N_1 \cap N_2$ with $N_1 \neq N$ and $N_2 \neq N$. Neither is $M$, since $N = M \cap N_2$ would give $N = N_2$. By maximality both are finite intersections of irreducible submodules, and so is $N$, a contradiction.

For part 2, let $N$ be irreducible and $\bar M = M/N$. Submodules of $\bar M$ match the submodules of $M$ that contain $N$, with intersections, so $0$ is irreducible in $\bar M$. Let $a \in A$ kill some $\bar x \neq 0$ in $\bar M$. The kernels $K_n$ of multiplication by $a^n$ on $\bar M$ form a rising chain, so $K_n = K_{n + 1}$ for some $n$. We claim $a^n \bar M \cap K_1 = 0$. If $y = a^n z$ and $ay = 0$, then $z \in K_{n + 1} = K_n$, so $y = 0$. Now $K_1 \neq 0$, since it holds $\bar x$. As $0$ is irreducible, $a^n \bar M = 0$, that is, $a^n M \subseteq N$.
:::

::: lean prop:pdec-irreducible-primary
:::

For $M = A$ this is the proof of A4, @thm:noeth-lasker-noether, with the kernels of $a^n$ in place of the annihilators $\operatorname{Ann}(b^n)$. A primary ideal need not be irreducible: $(x, y)^2$ is primary by @prop:pdec-maximal-radical.

## Decompositions of submodules

::: corollary cor:pdec-modules (Primary decomposition of modules)
Let $A$ be Noetherian, $M$ a finitely generated $A$-module, and $N \neq M$ a submodule.

1. There is a decomposition $N = N_1 \cap \dots \cap N_r$ with $N_i$ a $\mathfrak{p}_i$-primary submodule, the $\mathfrak{p}_i$ distinct, and no $N_i$ containing the intersection of the others.
2. For every such decomposition, $\{\mathfrak{p}_1, \dots, \mathfrak{p}_r\} = \operatorname{Ass}(M/N)$.
:::

::: proof
The module $M$ is Noetherian by A4, @prop:noeth-fg-module. Part 1 of @prop:pdec-irreducible-primary writes $N$ as a finite intersection of irreducible submodules, which are primary by part 2. Join the pieces with one radical, then drop the redundant ones, as for ideals.

For part 2, we first show that $\operatorname{Ass}(M/N_i) = \{\mathfrak{p}_i\}$. Let $\bar x \neq 0$ in $M/N_i$ and $a \bar x = 0$. Then $a^n M \subseteq N_i$ for some $n$, so $a \in \mathfrak{p}_i$. Hence $\operatorname{Ann}(\bar x) \subseteq \mathfrak{p}_i$. If $\operatorname{Ann}(\bar x) = \mathfrak{p}$ is prime, then it contains $\operatorname{Ann}(M/N_i)$, so it contains the radical $\mathfrak{p}_i$, and $\mathfrak{p} = \mathfrak{p}_i$. The set $\operatorname{Ass}(M/N_i)$ is not empty by @prop:pdec-ass-nonempty, so it is $\{\mathfrak{p}_i\}$.

The map $M/N \to \bigoplus_i M/N_i$ is injective, since its kernel is $\bigcap_i N_i / N = 0$. Part 1 of @prop:pdec-ass-exact gives $\operatorname{Ass}(M/N) \subseteq \operatorname{Ass}(\bigoplus_i M/N_i)$, and it shows by induction on $r$ that the latter lies in $\bigcup_i \operatorname{Ass}(M/N_i) = \{\mathfrak{p}_1, \dots, \mathfrak{p}_r\}$. Conversely, fix $i$ and put $N'_i = \bigcap_{j \neq i} N_j$. Then $N'_i \cap N_i = N$, so $N'_i / N$ maps injectively into $M/N_i$. It is not $0$, since the decomposition is minimal. So $\operatorname{Ass}(N'_i/N)$ is not empty, and it lies in $\operatorname{Ass}(M/N_i) = \{\mathfrak{p}_i\}$. Since $N'_i/N \subseteq M/N$, we get $\mathfrak{p}_i \in \operatorname{Ass}(M/N)$.
:::

::: lean cor:pdec-modules
:::

For $M = A$ and $N = I$ this gives @prop:pdec-ass-decomposition again, by another route. The second uniqueness theorem also holds for modules. Call $\mathfrak{p}_i$ isolated if no other $\mathfrak{p}_j$ lies inside it. Then $N_i$ is the set of the $x \in M$ with $sx \in N$ for some $s \notin \mathfrak{p}_i$. If $sx \in N \subseteq N_i$ with $s \notin \mathfrak{p}_i$, then $x \in N_i$, since $N_i$ is $\mathfrak{p}_i$-primary. Conversely, for each $j \neq i$ some $s_j \in \mathfrak{p}_j \setminus \mathfrak{p}_i$ has a power that maps $M$ into $N_j$. The product $s$ of these powers is outside $\mathfrak{p}_i$, and $sx \in N$ for every $x \in N_i$.

::: example ex:pdec-module-z (A module with an embedded prime)
Let $M = \mathbb{Z} \oplus \mathbb{Z}/2$ and $N = 0$. The element $(1, 0)$ has the annihilator $(0)$, and $(0, 1)$ has $(2)$, so both primes lie in $\operatorname{Ass} M$. Parts 1 and 2 of @prop:pdec-ass-exact, for $0 \to \mathbb{Z} \to M \to \mathbb{Z}/2 \to 0$, show that there are no others. So $\operatorname{Ass} M = \{(0), (2)\}$, and $(2)$ is embedded. Two decompositions are
$$ 0 = (0 \oplus \mathbb{Z}/2) \cap (\mathbb{Z} \oplus 0) = (0 \oplus \mathbb{Z}/2) \cap \mathbb{Z}(1, 1) . $$
The quotient by $0 \oplus \mathbb{Z}/2$ is $\mathbb{Z}$, so that piece is $(0)$-primary. The quotients by $\mathbb{Z} \oplus 0$ and by $\mathbb{Z}(1, 1)$ have two elements each, so these pieces are $(2)$-primary. The isolated piece $0 \oplus \mathbb{Z}/2$ is the torsion submodule in both, while the embedded piece moves.
:::

::: check chk:pdec-modules
1. Show that $2\mathbb{Z} \oplus 3\mathbb{Z} = (2\mathbb{Z} \oplus \mathbb{Z}) \cap (\mathbb{Z} \oplus 3\mathbb{Z})$ is a primary decomposition in $\mathbb{Z}^2$, and find $\operatorname{Ass}(\mathbb{Z}^2 / (2\mathbb{Z} \oplus 3\mathbb{Z}))$.
2. Is $0$ irreducible in $\mathbb{Z}/4$? In $\mathbb{Z}/6$?
3. For which $a \ge 1$ is $0 = (0 \oplus \mathbb{Z}/2) \cap \mathbb{Z}(a, 1)$ a primary decomposition in $\mathbb{Z} \oplus \mathbb{Z}/2$?
:::
