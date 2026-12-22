---
title: Annihilator and support
---

The module $k[x]/(x)$ over $k[x]$ lives at the point $(x)$: at every other prime $\mathfrak{p}$ the element $x$ is a unit of $k[x]_{\mathfrak{p}}$ and kills the localization. The set of points where a module does not vanish is its support.

::: definition def:lclz-annihilator (Annihilator of a module)
The **annihilator of a module** $M$ over $A$ is the ideal $\operatorname{Ann}(M) = \{a \in A : am = 0 \text{ for all } m \in M\}$.
:::

::: lean def:lclz-annihilator
:::

::: definition def:lclz-support (Support of a module)
The **support of a module** $M$ over $A$ is the set $\operatorname{Supp} M = \{\mathfrak{p} \in \operatorname{Spec} A : M_{\mathfrak{p}} \neq 0\}$.
:::

::: lean def:lclz-support
:::

By @prop:lclz-exact-local, $M = 0$ exactly when $\operatorname{Supp} M$ is empty. For a cyclic module $A/I$ the annihilator is $I$. By @eq:lclz-quotient, $(A/I)_{\mathfrak{p}} = A_{\mathfrak{p}}/IA_{\mathfrak{p}}$, and by @lem:lclz-ideals this is $0$ exactly when $I$ meets $A \setminus \mathfrak{p}$, that is, when $I \not\subseteq \mathfrak{p}$. So
$$ \operatorname{Supp}(A/I) = V(I) . $$ {#eq:lclz-supp-cyclic}

::: theorem thm:lclz-support (The support of a finitely generated module)
Let $M$ be a finitely generated $A$-module. Then $\operatorname{Supp} M = V(\operatorname{Ann}(M))$. In particular $\operatorname{Supp} M$ is closed.
:::

::: proof
Let $\mathfrak{p}$ be a prime with $\operatorname{Ann}(M) \not\subseteq \mathfrak{p}$, and pick $a \in \operatorname{Ann}(M)$ with $a \notin \mathfrak{p}$. Then $m/s = am/(as) = 0$ for every $m/s \in M_{\mathfrak{p}}$, so $\mathfrak{p} \notin \operatorname{Supp} M$. This half needs no finiteness.

Conversely, let $m_1, \dots, m_n$ generate $M$, and suppose $M_{\mathfrak{p}} = 0$. Then each $m_i/1 = 0$, so $u_i m_i = 0$ for some $u_i \notin \mathfrak{p}$. The product $u = u_1 \cdots u_n$ is not in $\mathfrak{p}$ and kills every $m_i$, so $u \in \operatorname{Ann}(M)$ and $\operatorname{Ann}(M) \not\subseteq \mathfrak{p}$.
:::

::: lean thm:lclz-support
:::

Two modules over the plane show what the support sees (@fig:lclz-support). For $k[x, y]/(xy)$ the support is $V(xy)$, the two axes. For $k[x, y]/(x^2, xy)$ it is $V(x^2, xy) = V(x)$, the $y$-axis, since a prime that contains $x^2$ contains $x$. This module differs from $k[x, y]/(x)$, but only at the origin. At a prime $\mathfrak{p} \ni x$ with $y \notin \mathfrak{p}$, the element $y$ is a unit, so $x = xy/y$ lies in $(x^2, xy)A_{\mathfrak{p}}$, and the two localizations agree. The support forgets this embedded point, met in @ex:prsp-embedded.

::: figure fig:lclz-support {fig=a7-lclz-support width=0.9}
Supports drawn by their real points. Panel (a): the support of $k[x, y]/(xy)$, the two axes. Panel (b): the support of $k[x, y]/(x^2, xy)$, the $y$-axis. The ring marks the origin, the one point where this module is larger than $k[x, y]/(x)$.
:::

In the same way $k[x]/(x^2)$ and $k[x]/(x)$ have the same support $\{(x)\}$ over $k[x]$, although the first has dimension $2$ over $k$. Without finite generation the support need not be $V(\operatorname{Ann}(M))$, and it need not be closed. For $\mathbb{Q}$ over $\mathbb{Z}$ all is well: $\operatorname{Ann}(\mathbb{Q}) = 0$, and $\mathbb{Q}_{\mathfrak{p}} = \mathbb{Q} \neq 0$ at every prime, so $\operatorname{Supp}\mathbb{Q} = \operatorname{Spec}\mathbb{Z} = V(0)$. But $\operatorname{Supp}(\mathbb{Q}/\mathbb{Z})$ is the set of the nonzero primes, which is not closed (@exr:lclz-support-qz).

::: proposition prop:lclz-support-exact (Support in an exact sequence)
For an exact sequence $0 \to M' \to M \to M'' \to 0$, $\operatorname{Supp} M = \operatorname{Supp} M' \cup \operatorname{Supp} M''$.
:::

::: proof
The sequence $0 \to M'_{\mathfrak{p}} \to M_{\mathfrak{p}} \to M''_{\mathfrak{p}} \to 0$ is exact. So $M_{\mathfrak{p}} = 0$ exactly when $M'_{\mathfrak{p}} = 0$ and $M''_{\mathfrak{p}} = 0$.
:::

::: lean prop:lclz-support-exact
:::

So the support of $M \oplus N$ is $\operatorname{Supp} M \cup \operatorname{Supp} N$. For $\mathbb{Z}/12 \cong \mathbb{Z}/4 \oplus \mathbb{Z}/3$ it is $\{(2), (3)\}$, as $V(12)$ predicts. In the same way the support of $k[x]/(x^2(x - 1))$ over $k[x]$ is $V(x^2(x - 1)) = \{(x), (x - 1)\}$. At $(x)$ the factor $x - 1$ is a unit, and the local ring is $k[x]_{(x)}/(x^2)$, with a nilpotent. At $(x - 1)$ it is $k[x]_{(x - 1)}/(x - 1) \cong k$.

::: check chk:lclz-support
1. Find the support of $\mathbb{Z}/60$ over $\mathbb{Z}$, and of $\mathbb{Z} \oplus \mathbb{Z}/2$.
2. Find $\operatorname{Ann}(\mathbb{Z}/4 \oplus \mathbb{Z}/6)$ and the support of this module.
3. Over $k[x, y]$, find the support of $k[x, y]/(x) \oplus k[x, y]/(y - 1)$.
:::
