---
title: Regular local rings are domains
label: sec:rlr-domain
---

The local ring of the axes $xy = 0$ at the origin is not a domain, and it has dimension $1$ and embedding dimension $2$. Two components through a point force an extra tangent direction. We prove that this holds in general: a regular local ring is a domain, so only one component passes through a regular point. @prop:rlr-completion will exclude two branches of one component too.

## An element to divide by

The proof divides by an element $x$ of $\mathfrak{m}$ and uses induction on the dimension. The quotient $A/(x)$ has embedding dimension one less if $x \notin \mathfrak{m}^2$. Its dimension is one less if $x$ avoids the minimal primes. We need both at once. Prime avoidance (@prop:kpit-avoidance) does not cover this directly, since $\mathfrak{m}^2$ is not a prime.

::: lemma lem:rlr-avoid (Avoiding primes and the square)
Let $(A, \mathfrak{m}, k)$ be a local ring with $\mathfrak{m} \ne \mathfrak{m}^2$, and let $\mathfrak{p}_1, \dots, \mathfrak{p}_r$ be primes different from $\mathfrak{m}$. Then some $x \in \mathfrak{m}$ lies outside $\mathfrak{m}^2$ and outside all the $\mathfrak{p}_i$.
:::

::: proof
We may drop each $\mathfrak{p}_i$ that lies in another one, so assume that there are no inclusions. Choose $y \in \mathfrak{m}$ with $y \notin \mathfrak{m}^2$. Number the primes so that $y \in \mathfrak{p}_i$ for $i \le s$ and $y \notin \mathfrak{p}_i$ for $i > s$. Put
$$ J = \mathfrak{m}^2 \cap \mathfrak{p}_{s+1} \cap \dots \cap \mathfrak{p}_r . $$
Let $i \le s$. A prime that contains the intersection $J$ contains $\mathfrak{m}^2$ or some $\mathfrak{p}_j$ with $j > s$. The first would give $\mathfrak{m} \subseteq \mathfrak{p}_i$, and the second is excluded. So $J \not\subseteq \mathfrak{p}_i$. By @prop:kpit-avoidance there is $z \in J$ outside $\mathfrak{p}_1, \dots, \mathfrak{p}_s$. For $s = 0$ take $z = 0$.

Put $x = y + z$. Since $z \in \mathfrak{m}^2$, $x \notin \mathfrak{m}^2$. For $i \le s$ we have $y \in \mathfrak{p}_i$ and $z \notin \mathfrak{p}_i$. For $i > s$ we have $z \in \mathfrak{p}_i$ and $y \notin \mathfrak{p}_i$. In both cases $x \notin \mathfrak{p}_i$.
:::

::: lean lem:rlr-avoid
:::

## The theorem

::: theorem thm:rlr-domain (Regular local rings are domains)
Every regular local ring is an integral domain.
:::

::: proof
We use induction on $d = \dim A$: we divide by a suitable $x$, and then show that a minimal prime is $0$ by Nakayama's lemma.

Let $d = 0$. Then $\operatorname{edim} A = 0$, so $\mathfrak{m} = 0$ and $A$ is a field.

Let $d \ge 1$. Then $\operatorname{edim} A = d \ne 0$, so $\mathfrak{m} \ne \mathfrak{m}^2$. The ring $A$ has finitely many minimal primes (@thm:prsp-components). None of them is $\mathfrak{m}$, since otherwise $\mathfrak{m}$ would be the only prime and $d = 0$. So @lem:rlr-avoid gives $x \in \mathfrak{m}$ outside $\mathfrak{m}^2$ and outside all minimal primes.

Put $B = A/(x)$. A prime $\mathfrak{p}$ with $\dim A/\mathfrak{p} = d$ is minimal, so it does not contain $x$, and $\dim B = d - 1$ by @prop:hsam-hypersurface. By @lem:rlr-cut also $\operatorname{edim} B = d - 1$. So $B$ is regular, and by induction it is a domain. Hence $(x)$ is a prime ideal of $A$.

The prime $(x)$ contains a minimal prime $\mathfrak{p}$ of $A$, and $x \notin \mathfrak{p}$. Let $a \in \mathfrak{p}$. Then $a = xb$ for some $b \in A$. As $\mathfrak{p}$ is prime and $x \notin \mathfrak{p}$, $b \in \mathfrak{p}$. So $\mathfrak{p} = x\mathfrak{p} \subseteq \mathfrak{m}\mathfrak{p}$, and $\mathfrak{p} = 0$ by Nakayama's lemma (A6, @thm:jrad-nakayama). Since $0$ is a prime ideal, $A$ is a domain.
:::

::: lean thm:rlr-domain
:::

The converse is false: the local ring of the cusp at the origin is a domain and is not regular. The theorem has a meaning for geometry. If two components of a variety pass through a point, then the local ring at this point has two minimal primes, so it is not regular.

::: example ex:rlr-two-branches (The node and the axes)
At the origin the axes $xy = 0$ have two minimal primes, $(x)$ and $(y)$, so the local ring is not regular. The node $y^2 = x^2 + x^3$ is subtler. Its local ring is a domain, for $x^2(1 + x)$ is not a square in $k(x)$. In the completion $1 + x$ has a square root $g$ when $\operatorname{char} k \ne 2$ (@prop:acmp-hensel). There $(y - xg)(y + xg) = 0$, and neither factor is $0$, since the equation has no linear part. So the two branches appear.
:::

::: check chk:rlr-domain
1. In the proof, where does $x \notin \mathfrak{m}^2$ enter, and where does $x \notin \mathfrak{p}$?
2. Let $A$ be the local ring of $k[x, y]/(x^2, xy)$ at the origin. Compute $\dim A$ and $\operatorname{edim} A$. Which element shows that $A$ is not a domain?
3. Can the local ring of $k[x, y, z]/(xz, yz)$ at the origin be regular?
:::
