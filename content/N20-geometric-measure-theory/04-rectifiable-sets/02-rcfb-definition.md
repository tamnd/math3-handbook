---
title: Rectifiable sets
---

In the whole chapter $m$ and $n$ are integers with $1 \le m \le n$. A set is measurable if it is $\mathcal{H}^m$-measurable.

::: definition def:rcfb-rectifiable (Rectifiable set)
A measurable set $E \subset \mathbb{R}^n$ is an $m$-**rectifiable set** if there are countably many Lipschitz maps $f_i \colon \mathbb{R}^m \to \mathbb{R}^n$ with
$$ \mathcal{H}^m \Big( E \setminus \bigcup_i f_i(\mathbb{R}^m) \Big) = 0 . $$ {#eq:rcfb-rectifiable}
:::

Some books say "countably $m$-rectifiable". For $m = 0$ the same words would give the countable sets, and we leave this case out. By @thm:lipf-kirszbraun it is enough that each $f_i$ is defined on a subset of $\mathbb{R}^m$.

The definition allows two things that the word "surface" does not suggest. Every set $E$ with $\mathcal{H}^m(E) = 0$ is $m$-rectifiable. And $E$ can have infinite measure: all of $\mathbb{R}^m$ is $m$-rectifiable. But $f_i$ maps the ball $B(0, k)$ to a set of measure at most $\operatorname{Lip}(f_i)^m \omega_m k^m$. So a rectifiable set is a countable union of sets of finite measure: its measure is *σ-finite*.

::: pitfall pit:rcfb-null (A null set can be wild)
Rectifiable means nothing for a null set. A Cantor set in the plane with the dimension $\frac12$ is $1$-rectifiable, because its length is $0$. In a statement on rectifiable sets, always read "up to a set of measure $\mathcal{H}^m$ zero".
:::

::: example ex:rcfb-dense (A dense set of finite length)
Let $q_1, q_2, \dots$ be the points of $\mathbb{Q}^2$, and let $S_j$ be a segment of the length $2^{-j}$ with the center $q_j$, in any direction. The set $E = \bigcup_j S_j$ is $1$-rectifiable, and $\mathcal{H}^1(E) \le \sum_j 2^{-j} = 1$. It is dense in the plane, as @fig:rcfb-dense suggests. The closure of $E$ has infinite area, so the closure says nothing about $E$. We shall see that $E$ nevertheless has a tangent line at almost every one of its points, because the other segments near such a point have a small total length.
:::

::: figure fig:rcfb-dense {fig=n20-rcfb-dense width=0.9}
(a) The first $60$ segments of a set as in @ex:rcfb-dense, inside a square. The lengths fall more slowly than $2^{-j}$ here, so that you can see more of them. (b) The small square of (a), enlarged. Most of the length in it comes from one segment.
:::

## Compact pieces

Two facts from measure theory are used all the time. Let $E$ be measurable with $\mathcal{H}^m(E) < \infty$. Then the measure $\mathcal{H}^m \llcorner E$ is a Radon measure (@sec:hcov-densities), and it is inner regular (@prop:rmk-inner-finite). So $E$ contains disjoint compact sets $K_1, K_2, \dots$ with $\mathcal{H}^m(E \setminus \bigcup_i K_i) = 0$. For σ-finite measure we apply this to countably many pieces. In particular, up to a null set a measurable set of σ-finite measure is a Borel set.

Let $M \subset \mathbb{R}^n$, and suppose that each $x \in M$ has an open neighborhood $W$ such that $M \cap W$ is the graph of a function $\varphi \colon U \to T^\perp$ of class $C^1$. Here $T \in \mathbf{G}(n, m)$, and $U \subset T$ is open. Then $M$ is an $m$-dimensional *submanifold of class $C^1$*. The *tangent space* $T_xM$ is the graph of $D\varphi$ at the point below $x$. We can take $T = T_xM$ and then a smaller $U$, on which $|D\varphi| \le \varepsilon$ for a given $\varepsilon > 0$.

::: theorem thm:rcfb-c1 (Rectifiable sets and surfaces of class $C^1$)
A measurable set $E \subset \mathbb{R}^n$ is $m$-rectifiable if and only if there are countably many $m$-dimensional submanifolds $M_i$ of class $C^1$ with $\mathcal{H}^m(E \setminus \bigcup_i M_i) = 0$.
:::

::: proof
Suppose first that such $M_i$ exist. The balls with rational centers and radii are a countable base of the open sets. So each $M_i$ is a countable union of graphs of functions $\varphi \colon U \to T^\perp$ with $|D\varphi| \le 1$ on a ball $U$. The map $u \mapsto u + \varphi(u)$ is Lipschitz on $U$, and it extends to $T \cong \mathbb{R}^m$ by @thm:lipf-kirszbraun. So $E$ is rectifiable.

For the converse it is enough to cover $f(\mathbb{R}^m)$ up to a null set, for one Lipschitz map $f$. By @thm:lipf-lusin there are maps $g_j$ of class $C^1$ with $|\{f \ne g_j\}| < \frac1j$. The set $Z = \bigcap_j \{f \ne g_j\}$ is a null set, so $\mathcal{H}^m(f(Z)) = 0$, and
$$ f(\mathbb{R}^m) \subset f(Z) \cup \bigcup_j g_j(\mathbb{R}^m) . $$
Let $g$ be one of the $g_j$. On a ball $g$ is Lipschitz, so @sec:arco-area applies there. By the area formula (@thm:arco-area) the points where $Dg$ is not injective have an image of measure at most $\int 0 \, dx = 0$.

Let $Dg(u)$ be injective, let $T$ be its image, and let $P$ be the orthogonal projection onto $T$. The map $P \circ g$ has an invertible derivative at $u$. By the inverse function theorem (@thm:bder-inverse-function) it maps an open neighborhood $U$ of $u$ to an open set of $T$, with an inverse $\psi$ of class $C^1$. So $g(U)$ is the graph of $(I - P) \circ g \circ \psi$, a submanifold. Countably many such $U$ cover all these points $u$.
:::

The next lemma has the form that most proofs need: compact pieces of graphs with a small constant.

::: lemma lem:rcfb-pieces (Nearly flat pieces)
Let $E \subset \mathbb{R}^n$ be $m$-rectifiable and $\varepsilon > 0$. There are disjoint compact sets $K_1, K_2, \dots \subset E$ with $\mathcal{H}^m(E \setminus \bigcup_i K_i) = 0$ such that the following holds for each $i$. The set $K_i$ lies in the graph $G_i$ of a $C^1$ function $\varphi_i \colon U_i \to T_i^\perp$ with the Lipschitz constant $\varepsilon$, on an open ball $U_i$ of some $T_i \in \mathbf{G}(n, m)$.
:::

::: proof
Cover each $M_i$ of @thm:rcfb-c1 by countably many graphs as above, with $|D\varphi| \le \varepsilon$ on a ball. This gives graphs $G_1, G_2, \dots$ of finite measure. The sets $E_i = E \cap G_i \setminus (G_1 \cup \dots \cup G_{i-1})$ are measurable and disjoint, and they cover almost all of $E$. Choose disjoint compact sets in each $E_i$ that fill it up to a null set, and number them all in one sequence.
:::

For the graph map $g_i(u) = u + \varphi_i(u)$ we have, with $T_i \cong \mathbb{R}^m$,
$$ |u - v| \le |g_i(u) - g_i(v)| \le \sqrt{1 + \varepsilon^2} \, |u - v| . $$ {#eq:rcfb-graph-map}
So up to a null set a rectifiable set consists of compact pieces, and each piece is a compact subset of $\mathbb{R}^m$ with almost unchanged distances.

::: check chk:rcfb-definition
1. Is $\mathbb{Q}^2$ a $1$-rectifiable subset of the plane? Is the plane itself $1$-rectifiable?
2. Which measurable sets of $\mathbb{R}^n$ are $n$-rectifiable?
3. Where does the proof of @thm:rcfb-c1 use that $f$ is Lipschitz and not only continuous?
:::
