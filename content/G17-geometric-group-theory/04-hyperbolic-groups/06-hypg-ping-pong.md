---
title: Ping-pong
---

How can one prove that two elements $a, b$ generate a free group? One would have to look at each reduced word in $a$ and $b$. The next lemma does it with one action and two sets. The elements throw a point from one set to the other, like a ball between two players.

::: lemma lem:hypg-ping-pong (Ping-pong lemma)
Let a group act on a set $X$, and let $a, b$ be two of its elements. Let $A, B \subseteq X$ be disjoint and not empty, with
$$ a^n(B) \subseteq A \quad \text{and} \quad b^n(A) \subseteq B \qquad \text{for all } n \neq 0 . $$
Then $a$ and $b$ are a basis of a free group of rank $2$.
:::

This is the **ping-pong lemma** for two elements.

::: proof
Let $w$ be a reduced word in $a, b$ that is not empty. We show that $w \neq 1$. First let $w = a^{n_1}b^{n_2}a^{n_3} \cdots a^{n_k}$ begin and end with a power of $a$, with all $n_i \neq 0$. The last power maps $B$ into $A$, the one before maps this into $B$, and so on. So $w(B) \subseteq A$. Since $B$ is not empty and disjoint from $A$, we have $w \neq 1$. If $w$ has another form, take $n \neq 0$ such that $w$ does not begin with $a^{-n}$ as its full first power, and does not end with $a^n$ as its full last power. Then $a^nwa^{-n}$ has the first form, so it is not $1$, and $w \neq 1$.
:::

::: example ex:hypg-sanov (Two matrices)
The matrices $a = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ and $b = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}$ generate a free group of rank $2$. They act on $\mathbb{R}^2$ by $a^n(x, y) = (x + 2ny, y)$ and $b^n(x, y) = (x, y + 2nx)$. Let $A$ be the set of all $(x, y)$ with $|x| > |y|$, and $B$ the set with $|x| < |y|$. For $(x, y) \in B$ and $n \neq 0$ we have $|x + 2ny| \geq 2|y| - |x| > |y|$, so $a^n(B) \subseteq A$. In the same way $b^n(A) \subseteq B$. On $\mathbb{H}^2$ the matrices act by $z \mapsto z + 2$ and $z \mapsto \frac{z}{2z + 1}$, and @fig:hypg-pingpong shows the regions there.
:::

::: figure fig:hypg-pingpong {fig=g17-hypg-pingpong width=0.62}
The motions $a$ and $b$ of @ex:hypg-sanov in the disc. Four half-discs touch at the four ideal points $-1, 0, 1, \infty$. $a$ maps the outside of $A_-$ onto $A_+$, and $b$ maps the outside of $B_-$ onto $B_+$. The part between them is mapped by each $a^n$ with $n \neq 0$ into $A_- \cup A_+$, and by $b^n$ into $B_- \cup B_+$.
:::

::: pitfall
The hypothesis must hold for all $n \neq 0$, so $a$ and $b$ have infinite order. For elements of finite order one can ask it for all $n$ with $a^n \neq 1$ or $b^n \neq 1$. This gives the free product of $\langle a \rangle$ and $\langle b \rangle$ if one of the two orders is at least $3$. If both orders are $2$, there is no second power of $a$ for the last step of the proof, and the claim is false. Let $a$ and $b$ both be the exchange of two points $1$ and $2$, with $A = \{ 1 \}$ and $B = \{ 2 \}$. The inclusions hold, but $ab = 1$.
:::

## Free subgroups of hyperbolic groups

If $E(g) = G$ for an element $g$ of infinite order, then $G$ has a cyclic subgroup of finite index. In all other cases there is an $x \in G$ outside $E(g)$.

::: theorem thm:hypg-free-subgroup (Free subgroups)
Let $G$ be a hyperbolic group, let $g \in G$ have infinite order, let $x \in G$ with $x \notin E(g)$, and let $h = xgx^{-1}$. Then $g^N$ and $h^N$ are a basis of a free group of rank $2$ for all large $N$. So a hyperbolic group either is finite, or has a subgroup of finite index isomorphic to $\mathbb{Z}$, or contains a free group of rank $2$.
:::

::: proof
Fix $\delta$, and let $R$ be a number of @thm:hypg-morse that holds for the quasi-geodesics $s \mapsto g^{\lfloor s \rfloor}$ and $s \mapsto h^{\lfloor s \rfloor}$.

*The numbers $(g^i \mid h^j)_1$ with $i, j \neq 0$ are bounded.* Suppose not. Then they are unbounded already for some fixed signs of $i$ and $j$. Say both are positive, as the other cases are the same with $g^{-1}$ or $h^{-1}$. Let $l \geq 0$. Choose $i, j > 0$ such that $(g^i \mid h^j)_1$ is larger than $|h^{j'}|$ for all $j' \leq l$ and larger than $2|x| + |g^l| + R + 2\delta$. Then $j > l$, since $(g^i \mid h^j)_1 \leq |h^j|$. The quasi-geodesic $x, xg, \dots, xg^j$ passes through $xg^l$, so some $u \in [x, xg^j]$ is within $R$ of $xg^l$. In the quadrilateral $1, x, xg^j, h^j$ two sides have the length $|x|$, since $h^j = xg^jx^{-1}$. So $u$ is within $|x| + 2\delta$ of some $u' \in [1, h^j]$. Now $|u'| \leq |x| + 2\delta + R + |xg^l| < (g^i \mid h^j)_1$. By @lem:hypg-product $u'$ is within $4\delta$ of a point of $[1, g^i]$, which is within $R$ of a power of $g$. So $xg^l$ is within $T_0 = 2R + |x| + 6\delta$ of $\langle g \rangle$.

Hence for each $l \geq 0$ there are an integer $a_l$ and $b_l \in B(T_0)$ with $xg^l = g^{a_l}b_l$. Since the ball is finite, $b_l = b_{l'}$ for some $l < l'$. Then $xg^{l' - l}x^{-1} = (xg^{l'})(xg^l)^{-1} = g^{a_{l'} - a_l}$. It is not $1$, as $g$ has infinite order. So $x \in E(g)$, a contradiction.

*The free group.* Let $m \geq R$ be a bound for all $(g^i \mid h^j)_1$ with $i, j \neq 0$. For $i > 0$ the point $1$ is within $R$ of each geodesic from $g^{-i}$ to $g^i$, so $(g^{-i} \mid g^i)_1 \leq R \leq m$ by @lem:hypg-product, and the same holds for $h$. By part 1 of @thm:hypg-centralizer, $|g^N|$ and $|h^N|$ are larger than $2m + 6\delta$ for all large $N$. Let $w = s_1s_2 \cdots s_n$ with $n \geq 1$ be a reduced word in $g^N$ and $h^N$, where each $s_i$ is one of these two elements or an inverse. The points $x_i = s_1 \cdots s_i$ satisfy
$$ (x_{i-1} \mid x_{i+1})_{x_i} = (s_i^{-1} \mid s_{i+1})_1 \leq m , $$
since $s_{i+1} \neq s_i^{-1}$. By @lem:hypg-broken with $\eta = 3\delta$ we have $x_n \neq x_0$, so $w \neq 1$.

*The three cases.* If $G$ is infinite, take $g$ from @prop:hypg-infinite-order. If $E(g) = G$, then $\langle g \rangle$ has finite index in $G$ (@thm:hypg-centralizer). If not, there is an $x$ as above.
:::

The quasi-geodesic of the powers of $g$ stays near a geodesic line, and $x$ carries it to a line for $h$. The condition $x \notin E(g)$ keeps the two lines apart: they are close only on a bounded part (@fig:hypg-axes). Then long powers of $g$ and $h$ play ping-pong.

::: figure fig:hypg-axes {fig=g17-hypg-axes width=0.62}
Two motions of the octagon group and their axes in the disc. Each motion shifts its axis along itself. The axes end at four different points of the circle. The shaded discs show for each motion $u$ where $u^n$ with $n \neq 0$ maps the rest of the disc.
:::

::: check chk:hypg-ping-pong
1. Do the matrices $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ and $\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$ generate a free group of rank $2$? Compute $ab^{-1}a$ and its powers.
2. Which of the three cases of @thm:hypg-free-subgroup holds for $\mathbb{Z}/2 * \mathbb{Z}/2$, and which for $\pi_1(M_2)$?
:::
