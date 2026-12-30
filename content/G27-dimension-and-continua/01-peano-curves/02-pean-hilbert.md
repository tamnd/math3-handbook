---
title: The Hilbert curve
---

Hilbert simplified Peano's curve in 1891 [@hilbert1891]. He cut the square into four squares and the interval into four intervals. The curve runs through the squares in the order of the intervals, with the same rule inside each square. This section turns his picture into a fixed point of a contraction. The fixed point is continuous by construction, and its properties follow from one identity.

## Four maps and a contraction

The square $I^2$ is the union of the four squares of side $\tfrac12$. We number them $0$ (lower left), $1$ (upper left), $2$ (upper right) and $3$ (lower right). Let $w_0, w_1, w_2, w_3 \colon \mathbb{R}^2 \to \mathbb{R}^2$ be the maps

$$ \begin{aligned} w_0(x, y) &= \big( \tfrac{y}{2}, \tfrac{x}{2} \big), & w_1(x, y) &= \big( \tfrac{x}{2}, \tfrac{y}{2} + \tfrac12 \big), \\ w_2(x, y) &= \big( \tfrac{x}{2} + \tfrac12, \tfrac{y}{2} + \tfrac12 \big), & w_3(x, y) &= \big( 1 - \tfrac{y}{2}, \tfrac12 - \tfrac{x}{2} \big). \end{aligned} $$

Each $w_i$ is a similarity with ratio $\tfrac12$: it multiplies all distances by $\tfrac12$. It maps $I^2$ onto the square number $i$. With $a = (0, 0)$ and $b = (1, 0)$ we get

$$ \begin{aligned} w_0(a) &= a, & w_0(b) &= w_1(a) = (0, \tfrac12), & w_1(b) &= w_2(a) = (\tfrac12, \tfrac12), \\ w_3(b) &= b, & w_2(b) &= w_3(a) = (1, \tfrac12). \end{aligned} $$ {#eq:pean-joins}

So a path from $a$ to $b$, copied into the four squares by the four maps, gives four paths that join end to end.

Let $\mathcal{P}$ be the set of maps $\gamma \colon I \to I^2$ with $\gamma(0) = a$ and $\gamma(1) = b$, with the metric $d_\infty(\gamma, \gamma') = \sup_t \lvert \gamma(t) - \gamma'(t) \rvert$. It is complete: a Cauchy sequence converges in each coordinate by @thm:nsp-ck-banach, and the limit stays in $\mathcal{P}$. For $\gamma \in \mathcal{P}$ define $\Phi \gamma \colon I \to I^2$ by

$$ (\Phi \gamma)(t) = w_i \big( \gamma(4t - i) \big) \qquad \text{for } t \in \big[ \tfrac{i}{4}, \tfrac{i+1}{4} \big], \ i = 0, 1, 2, 3 . $$ {#eq:pean-phi}

At $t = \tfrac{i+1}{4}$ the two rules give $w_i(b)$ and $w_{i+1}(a)$, which agree by @eq:pean-joins. So $\Phi \gamma$ is well defined, and it is continuous by the pasting lemma (@thm:tmap-pasting). It starts at $w_0(a) = a$ and ends at $w_3(b) = b$, so $\Phi \gamma \in \mathcal{P}$. For $t$ in the $i$-th quarter, $\lvert (\Phi \gamma)(t) - (\Phi \gamma')(t) \rvert = \tfrac12 \lvert \gamma(4t - i) - \gamma'(4t - i) \rvert$, so

$$ d_\infty(\Phi \gamma, \Phi \gamma') \le \tfrac12 \, d_\infty(\gamma, \gamma') . $$

By Banach's fixed point theorem (@thm:cmap-banach), $\Phi$ has exactly one fixed point, and the iterates $\Phi^n \gamma$ of each $\gamma \in \mathcal{P}$ converge to it uniformly.

::: definition def:pean-hilbert-curve (Hilbert curve) {lean="none: Mathlib has no Hilbert curve; the tie waits for Math3/G27/Ch01Peano.lean"}
The **Hilbert curve** is the unique map $H \colon I \to I^2$ with $H(0) = (0, 0)$, $H(1) = (1, 0)$ and $\Phi H = H$.
:::

## Cells

A word is a finite string $w = i_1 i_2 \dots i_n$ of digits in $\{0, 1, 2, 3\}$, of length $n$. Let $S_w = w_{i_1} \circ w_{i_2} \circ \dots \circ w_{i_n}$, with $S_w$ the identity for the empty word. The cell of $w$ is $Q_w = S_w(I^2)$, and its time interval is

$$ J_w = \big[ \, 0.i_1 i_2 \dots i_n, \ 0.i_1 i_2 \dots i_n + 4^{-n} \big] \qquad \text{in base } 4 . $$

The intervals $J_w$ of the words of length $n$ cut $I$ into $4^n$ intervals of length $4^{-n}$, in the order of the words as numbers in base $4$. The identity $\Phi H = H$ reads $H(\tfrac{i + s}{4}) = w_i(H(s))$ for $s \in I$. Applying it $n$ times gives

$$ H \big( 0.i_1 \dots i_n + 4^{-n} s \big) = S_w \big( H(s) \big) \qquad \text{for } s \in I . $$ {#eq:pean-self-similar}

So $H$ runs through the cell $Q_w$ during the time $J_w$, and on $J_w$ it is a copy of the whole curve, shrunk by $2^{-n}$.

::: proposition prop:pean-hilbert-onto (The Hilbert curve fills the square) {lean="none: Mathlib has no Hilbert curve; the tie waits for Math3/G27/Ch01Peano.lean"}
Let $n \ge 0$.

1. The cells $Q_w$ of the words of length $n$ are the $4^n$ squares $[\tfrac{p}{2^n}, \tfrac{p+1}{2^n}] \times [\tfrac{q}{2^n}, \tfrac{q+1}{2^n}]$, each once, and $H(J_w) \subseteq Q_w$.
2. The cells of two consecutive time intervals share an edge.
3. $H$ maps $I$ onto $I^2$.
4. For all $s, t \in I$,
$$ \lvert H(s) - H(t) \rvert \le 2 \sqrt{5} \, \lvert s - t \rvert^{1/2} . $$
No such bound holds with an exponent larger than $\tfrac12$.
:::

::: proof
*Part 1.* The map $w_i$ is a similarity of ratio $\tfrac12$ from $I^2$ onto the square $i$. It maps lines of the grid of spacing $2^{1-n}$ to lines of the grid of spacing $2^{-n}$. So it maps the grid squares of side $2^{1-n}$ in $I^2$ one to one onto the grid squares of side $2^{-n}$ in the square $i$. By induction on $n$, the cells $Q_{i u} = w_i(Q_u)$ with $u$ of length $n - 1$ are the grid squares of side $2^{-n}$ in the square $i$, each once. The four values of $i$ give all $4^n$ grid squares. Since $H(I) \subseteq I^2$, @eq:pean-self-similar gives $H(J_w) = S_w(H(I)) \subseteq S_w(I^2) = Q_w$.

*Part 2.* We use induction on $n$. For $n = 1$ the four squares come in the order lower left, upper left, upper right, lower right, and consecutive ones share an edge. Let $n \ge 2$, and let $w$ and $w'$ be consecutive words of length $n$. If they start with the same digit, $w = i u$ and $w' = i u'$ with $u, u'$ consecutive, then $Q_w = w_i(Q_u)$ and $Q_{w'} = w_i(Q_{u'})$ share an edge, since $Q_u$ and $Q_{u'}$ do and $w_i$ is a similarity. Otherwise $w = i 3 \dots 3$ and $w' = (i+1) 0 \dots 0$. By part 1, $Q_{3 \dots 3}$ is the grid square that contains $H(1) = b$, the one at the corner $b$ of $I^2$. So $Q_w = w_i(Q_{3 \dots 3})$ is the cell of side $2^{-n}$ at the corner $p = w_i(b)$ of the square $i$. In the same way $Q_{w'}$ is the cell at the corner $w_{i+1}(a) = p$ of the square $i + 1$. By @eq:pean-joins, $p$ is a common corner of the squares $i$ and $i + 1$, at an end of their common edge. The two cells are mirror images in the line of this edge, so they share an edge.

*Part 3.* The set $H(I)$ is compact, so it is closed. By part 1 it meets every grid square of side $2^{-n}$, for every $n$, so every point of $I^2$ is within $\sqrt{2} \cdot 2^{-n}$ of $H(I)$. So $H(I)$ is dense in $I^2$ and closed, and $H(I) = I^2$.

*Part 4.* Let $s < t$, and take $n \ge 0$ with $4^{-n-1} < t - s \le 4^{-n}$. The time $s$ lies in some $J_w$ of length $4^{-n}$, and $t \le s + 4^{-n}$, so $t$ lies in $J_w$ or in the next interval $J_{w'}$. By part 2 the union $Q_w \cup Q_{w'}$ is a rectangle of sides $2^{-n}$ and $2^{1-n}$, with diameter $\sqrt{5} \cdot 2^{-n}$. Part 1 puts $H(s)$ and $H(t)$ in this union. So

$$ \lvert H(s) - H(t) \rvert \le \sqrt{5} \cdot 2^{-n} = 2 \sqrt{5} \cdot (4^{-n-1})^{1/2} < 2 \sqrt{5} \, (t - s)^{1/2} . $$

For the last claim, the two ends of $J_w$ map to $S_w(a)$ and $S_w(b)$ by @eq:pean-self-similar, which are $2^{-n}$ apart, while the times are $4^{-n}$ apart. A bound $C \lvert s - t \rvert^{\alpha}$ with $\alpha > \tfrac12$ would give $2^{-n} \le C \, 4^{-n \alpha}$ for all $n$, which fails for large $n$.
:::

The program `curves` checks the bound of part 4 on all pairs of times $k / 4^5$. The largest value of $\lvert H(s) - H(t) \rvert^2 / \lvert s - t \rvert$ there is $\tfrac{14}{3}$, far below $20$, so our constant is not the best one.

::: example ex:pean-hilbert-steps (Four steps of the Hilbert curve)
Join the centres of the cells of the words of length $n$ in the order of the words. This gives the $n$-th polygon of centres, which @fig:pean-hilbert draws for $n = 1, 2, 3, 4$. Write $(i, j)$ for the cell $[i 2^{-n}, (i+1) 2^{-n}] \times [j 2^{-n}, (j+1) 2^{-n}]$. For $n = 1$ the order is $(0,0), (0,1), (1,1), (1,0)$. For $n = 2$ it is $(0,0), (1,0), (1,1), (0,1)$, then $(0,2), (0,3), (1,3), (1,2)$, then $(2,2), (2,3), (3,3), (3,2)$, then $(3,1), (2,1), (2,0), (3,0)$. The first block is the order for $n = 1$ with $x$ and $y$ exchanged, as $w_0$ prescribes. By @eq:pean-self-similar the value at the start of $J_w$ is $H(0.i_1 \dots i_n) = S_w(a)$. So $H(\tfrac{k}{16})$ for $k = 0, 1, 2, 3, 4$ is $(0, 0)$, $(\tfrac14, 0)$, $(\tfrac14, \tfrac14)$, $(\tfrac14, \tfrac12)$ and $(0, \tfrac12)$. For a time with repeating digits, the value at the repeating part is a fixed point. For instance $\tfrac13 = 0.111\dots$ in base $4$, and $H(\tfrac13)$ is the fixed point $(0, 1)$ of $w_1$. In the same way $H(\tfrac23) = (1, 1)$, the fixed point of $w_2$. Then $H(\tfrac16) = w_0(H(\tfrac23)) = (\tfrac12, \tfrac12)$, and also $H(\tfrac12) = w_2(a) = (\tfrac12, \tfrac12)$ and $H(\tfrac56) = w_3(H(\tfrac13)) = (\tfrac12, \tfrac12)$. The centre of the square is a value at three times.
:::

::: figure fig:pean-hilbert {fig=g27-pean-hilbert width=0.95}
The polygons of centres of the Hilbert curve for $n = 1, 2, 3, 4$. The grey grid shows the cells of side $2^{-n}$. Each polygon starts in the cell at the lower left corner and ends in the cell at the lower right corner, and consecutive cells share an edge.
:::

## No continuous bijection

The Hilbert curve takes some values more than once. This cannot be avoided.

::: proposition prop:pean-no-bijection (No continuous bijection of the interval onto the square) {lean="none: this library has not stated it yet"}
There is no continuous bijection $f \colon I \to I^2$.
:::

::: proof
Suppose that $f$ is one. The interval is compact and $I^2$ is Hausdorff, so $f$ is a homeomorphism by @thm:tcpt-homeomorphism. Let $p = f(\tfrac12)$. The space $I \setminus \{ \tfrac12 \}$ has two components, $[0, \tfrac12)$ and $(\tfrac12, 1]$. The space $I^2 \setminus \{ p \}$ is connected. Two of its points $u, v$ are joined by the segment $[u, v]$ if it misses $p$. Otherwise they are joined by the two segments $[u, z]$ and $[z, v]$ for a point $z$ of $I^2$ off the line through $u$ and $v$. This contradicts @prop:mcon-cut-points.
:::

Section 1.5 shows which compact metric spaces are images of $I$: the connected and locally connected ones.

::: check chk:pean-hilbert
1. Find $H(\tfrac34)$ and $H(\tfrac{1}{12})$. Use $\tfrac{1}{12} = 0.0111\dots$ in base $4$.
2. The proof of part 3 used that $H(I)$ is closed. Where does that come from?
3. Is there a continuous bijection of $I$ onto a circle? Of $[0, 1)$ onto a circle?
:::
