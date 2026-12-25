---
title: Krull dimension
---

A point lies on a curve, and a curve lies on a surface. In @fig:prsp-opening the closed point $(2, x)$ lies on the fibre $V(2)$, which lies in the whole surface $V(0)$. By @thm:prsp-irreducible these irreducible closed sets are the primes $(2, x) \supsetneq (2) \supsetneq (0)$. Counting the steps in such chains gives a dimension for every ring.

::: definition def:prsp-chain (Chain of prime ideals)
A **chain of prime ideals** of length $n$ in a ring $A$ is a sequence $\mathfrak{p}_0 \subsetneq \mathfrak{p}_1 \subsetneq \dots \subsetneq \mathfrak{p}_n$ of prime ideals of $A$.
:::

::: lean def:prsp-chain
:::

The length counts the strict inclusions, not the primes. A single prime is a chain of length $0$.

::: definition def:prsp-krull-dimension (Krull dimension)
The **Krull dimension** $\dim A$ of a nonzero ring $A$ is the supremum of the lengths of the chains of prime ideals of $A$. It is a number $0, 1, 2, \dots$ or $\infty$. For the zero ring we put $\dim 0 = -\infty$.
:::

::: lean def:prsp-krull-dimension
:::

::: definition def:prsp-height (Height of a prime ideal)
The **height of a prime ideal** $\mathfrak{p}$ of $A$ is the supremum $\operatorname{ht}(\mathfrak{p})$ of the lengths of the chains of prime ideals $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_n = \mathfrak{p}$ that end at $\mathfrak{p}$.
:::

::: lean def:prsp-height
:::

The zero ring has no chains, and the supremum of the empty set is $-\infty$. The height of $\mathfrak{p}$ looks down from $\mathfrak{p}$, and the minimal primes are the primes of height $0$. Chapter 2 shows that $\operatorname{ht}(\mathfrak{p})$ is the dimension of a ring that sees only the primes inside $\mathfrak{p}$, the localization at $\mathfrak{p}$.

::: example ex:prsp-dim-small (Rings of dimension 0 and 1)
A field has the one prime $(0)$, so its dimension is $0$. The ring $k[x]/(x^2)$ has one prime, so its dimension is $0$ too. The ring $\mathbb{Z}/12$ has the primes $(2)$ and $(3)$, and neither contains the other, so $\dim\mathbb{Z}/12 = 0$. A ring of dimension $0$ is a ring in which every prime is maximal.

Let $A$ be a principal ideal domain that is not a field, as $\mathbb{Z}$ or $k[x]$. A nonzero prime is $(p)$ with $p$ irreducible, and it is maximal (A4, @prop:ufd-pid-irreducible-maximal). So every chain has the form $(0) \subsetneq (p)$ or is shorter. A nonzero nonunit lies in a maximal ideal, which is not $(0)$, so such a chain exists and $\dim A = 1$. Here $\operatorname{ht}(0) = 0$ and $\operatorname{ht}(p) = 1$.
:::

By @thm:prsp-irreducible a chain of primes $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_n$ is the same as a chain $V(\mathfrak{p}_0) \supsetneq \dots \supsetneq V(\mathfrak{p}_n)$ of irreducible closed sets. So $\dim A$ is the supremum of the lengths of the chains of irreducible closed subsets of $\operatorname{Spec} A$. This definition makes sense for every topological space. Mathlib states it as `topologicalKrullDim` and proves that it equals `ringKrullDim` for a spectrum. For $\operatorname{Spec}\mathbb{Z}$ the longest chains are $\operatorname{Spec}\mathbb{Z} \supsetneq \{(p)\}$, of length $1$, so $\operatorname{Spec}\mathbb{Z}$ is a curve.

::: proposition prop:prsp-dim-zx (The dimension of $\mathbb{Z}[x]$)
$\dim\mathbb{Z}[x] = 2$.
:::

::: proof
The chain $(0) \subsetneq (2) \subsetneq (2, x)$ has length $2$. Here $(2)$ is prime since $\mathbb{Z}[x]/(2) \cong \mathbb{F}_2[x]$ is a domain, and $(2, x)$ is maximal since $\mathbb{Z}[x]/(2, x) \cong \mathbb{F}_2$. The inclusions are strict, since $x \notin (2)$ and $2 \neq 0$. So $\dim\mathbb{Z}[x] \ge 2$.

For the reverse bound we use two facts that @exr:prsp-dim-zx proves. First, a nonzero prime $P$ with $P \cap \mathbb{Z} = 0$ is $(f)$ for an irreducible $f$ of positive degree. Second, every prime strictly larger than such an $(f)$ contains a prime number. Let $P_0 \subsetneq \dots \subsetneq P_n$ be a chain. The ideals $P_i \cap \mathbb{Z}$ are primes of $\mathbb{Z}$ that grow with $i$, so the first few are $0$ and the others are one ideal $(p)$. By the second fact, at most two primes of the chain meet $\mathbb{Z}$ in $0$, namely $(0)$ and one $(f)$. The primes with $P_i \cap \mathbb{Z} = (p)$ lie in $V(p) \cong \operatorname{Spec}\mathbb{F}_p[x]$, of dimension $1$, so there are at most two of them. If there are two, the smaller is $(p)$, the generic point of the fibre. So a chain of length $3$ would be $(0) \subsetneq (f) \subsetneq (p) \subsetneq P_3$. Then $p$ divides $f$, which is impossible for an irreducible $f$ of positive degree. So $n \le 2$.
:::

::: lean prop:prsp-dim-zx
:::

The same count shows what the three kinds of point are. The closed points $(p, f)$ have height $2$, the primes $(p)$ and $(f)$ have height $1$, and $(0)$ has height $0$. @fig:prsp-chain shows the chain of the proof as a surface, a curve and a point.

::: figure fig:prsp-chain {fig=a7-prsp-chain width=0.9}
The chain $(0) \subsetneq (2) \subsetneq (2, x)$ in $\operatorname{Spec}\mathbb{Z}[x]$, read as closed sets: the whole surface $V(0)$, the fibre $V(2)$ over $2$, and the closed point $V(2, x)$. A chain of primes of length $2$ is a chain of irreducible closed sets of length $2$.
:::

::: proposition prop:prsp-height-dim (Height and dimension)
For every prime $\mathfrak{p}$ of a ring $A$,
$$ \operatorname{ht}(\mathfrak{p}) + \dim A/\mathfrak{p} \le \dim A . $$ {#eq:prsp-height-dim}
:::

::: proof
Take a chain $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_r = \mathfrak{p}$ in $A$ and a chain $\mathfrak{q}_0 \subsetneq \dots \subsetneq \mathfrak{q}_s$ in $A/\mathfrak{p}$. By the correspondence theorem the $\mathfrak{q}_i$ are $\mathfrak{p}'_i/\mathfrak{p}$ for primes $\mathfrak{p} \subseteq \mathfrak{p}'_0 \subsetneq \dots \subsetneq \mathfrak{p}'_s$ of $A$. Then $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_r \subseteq \mathfrak{p}'_0 \subsetneq \dots \subsetneq \mathfrak{p}'_s$, and dropping $\mathfrak{p}'_0$ if it equals $\mathfrak{p}$ leaves a chain of length at least $r + s$. So $r + s \le \dim A$, and taking suprema over both chains gives @eq:prsp-height-dim.
:::

::: lean prop:prsp-height-dim
:::

The inequality can be strict. Let $A = k[x] \times k$. By @eq:prsp-spec-product, $\operatorname{Spec} A$ is a line together with one more point, the prime $\mathfrak{p} = k[x] \times 0$. Then $\dim A = 1$, while $\operatorname{ht}(\mathfrak{p}) = 0$ and $\dim A/\mathfrak{p} = \dim k = 0$. For the domains of finite type over a field, Chapter 6 shows that equality holds.

## Polynomial rings

In $k[x_1, \dots, x_n]$ the chain
$$ (0) \subsetneq (x_1) \subsetneq (x_1, x_2) \subsetneq \dots \subsetneq (x_1, \dots, x_n) $$ {#eq:prsp-poly-chain}
has length $n$. Each ideal is prime, since the quotient by $(x_1, \dots, x_i)$ is $k[x_{i + 1}, \dots, x_n]$, a domain. The inclusions are strict, since $x_{i + 1} \notin (x_1, \dots, x_i)$, as setting $x_1 = \dots = x_i = 0$ shows. So $\dim k[x_1, \dots, x_n] \ge n$. Chapter 6 proves equality. The ring $k[x_1, x_2, \dots]$ in infinitely many variables contains the chain @eq:prsp-poly-chain for every $n$, so its dimension is $\infty$, although it is a domain.

Chapter 7 shows that every prime of a Noetherian ring has finite height, and it states Nagata's example of a Noetherian ring of infinite dimension.

::: check chk:prsp-dimension
1. Find $\dim\mathbb{Z}/n$ for $n \ge 2$, and $\dim(\mathbb{Z} \times \mathbb{Z})$.
2. Find the height of $(3, x^2 + 1)$ in $\mathbb{Z}[x]$ by a chain of length $2$ that ends there.
3. Find a chain of length $3$ in $k[x, y, z]$ that starts at $(0)$ and passes through $(xy - z)$.
:::
