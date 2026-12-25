---
title: Weakly mixing and not mixing
---

For Markov shifts and toral maps weak mixing and mixing agree. To separate them we build a map from intervals: cut a tower into columns and put the columns on top of each other, as you would do with a stack of cards.

::: definition def:wmx-cutting-stacking (Cutting and stacking)
A tower of height $h$ is a list of disjoint intervals $L_0, \dots, L_{h-1}$ of the same length, its levels, each of the form $[a, b)$. The map of the tower moves $L_i$ onto $L_{i+1}$ by a translation, for $i < h - 1$. It is not defined on the top level $L_{h-1}$.

One step of **cutting and stacking** cuts all levels into $c$ equal parts, so that the tower splits into $c$ columns. It may add new intervals of the same length, called spacers, on the top of some columns. Then it stacks the columns from left to right, each on the top of the one before. The map of the new tower extends the old one.
:::

Take $L_0 = [0, \frac23)$ as the first tower, with the height $h_0 = 1$. In each step cut into three columns, and put one spacer on the middle column: the leftmost interval of $[\frac23, 1)$ of the right length that is not yet in use (@fig:wmx-chacon-towers). So
$$ h_{n+1} = 3 h_n + 1 , \qquad h_n = \tfrac12 (3^{n+1} - 1) = 1, 4, 13, 40, 121, \dots , $$ {#eq:wmx-heights}
and the levels of tower $n$ have the length $w_n = \frac23 \cdot 3^{-n}$. Since $h_n w_n = 1 - 3^{-n-1}$, tower $n$ fills the interval $[0, 1 - 3^{-n-1})$. The common extension $T$ of the maps of all towers is **Chacon's map**.

::: figure fig:wmx-chacon-towers {fig=n16-wmx-chacon-towers width=0.95}
The first three towers of Chacon's map. Grey levels are spacers.
:::

The level $i$ of tower $n$ is cut into three parts, and they are the levels $i$, $h_n + i$ and $2h_n + 1 + i$ of tower $n + 1$. So $T^{h_n}$ moves the left third of each level onto its middle third, and $T^{h_n + 1}$ moves the middle third onto the right third (@fig:wmx-chacon-return).

::: figure fig:wmx-chacon-return {fig=n16-wmx-chacon-return width=0.9}
A level $L$ of tower $n$ inside tower $n + 1$, for $n = 1$. The left third comes back to $L$ after $h_n = 4$ steps, the middle third after $h_n + 1 = 5$ steps.
:::

::: lemma lem:wmx-full-level (Levels that are almost full)
Let $m(A) > 0$ and $0 < \varepsilon < 1$. For each large $n$ there is a level $L$ of tower $n$ with $m(A \cap L) > (1 - \varepsilon) \, m(L)$.
:::

::: proof
Let $\mathcal{F}_n$ be the finite σ-algebra whose atoms are the levels of tower $n$ and the rest $R_n = [1 - 3^{-n-1}, 1)$. Each atom of $\mathcal{F}_n$ is a union of atoms of $\mathcal{F}_{n+1}$. The lengths of the atoms tend to $0$, so together these σ-algebras generate the Borel sets. By @lem:indep-approximation there are $D_n \in \mathcal{F}_n$ with $m(A \mathbin{\triangle} D_n) \to 0$. Suppose that no level of tower $n$ has the property. Then $m(A \cap D_n) \le (1 - \varepsilon) m(D_n) + m(R_n)$, and $m(A) \le m(A \setminus D_n) + (1 - \varepsilon) m(D_n) + m(R_n)$. If this happens for infinitely many $n$, then in the limit $m(A) \le (1 - \varepsilon) m(A)$, which is false.
:::

::: theorem thm:wmx-chacon (Chacon)
Chacon's map $T$ is a one-to-one map of $[0, 1)$ onto $(0, 1)$ that keeps $m$. The system is ergodic and weakly mixing, and it is not mixing.
:::

::: proof
*The map.* The top level of tower $n + 1$ is the right third of the top level of tower $n$. So the top levels are the intervals $[\frac23 - w_n, \frac23)$, and no point is in all of them. The towers fill $[0, 1)$, so $T$ is defined at each point. In the same way the bottom levels are $[0, w_n)$, so each point but $0$ is in the image. Two different points lie in two different places of some tower below its top level, so $T$ is one-to-one. It is a translation on each of countably many intervals, so it is measurable and $m(T^{-1}E) = m(E)$.

*Ergodic.* Let $T^{-1}A = A$, $m(A) > 0$ and $\varepsilon > 0$, and take a level $L$ of a tower $n$ from the lemma. A power of $T$ moves $L$ onto any other level $L'$ by a translation, and it moves $A \cap L$ onto $A \cap L'$. So $m(A \cap L') > (1 - \varepsilon) m(L')$ for all levels, and $m(A) > (1 - \varepsilon)(1 - 3^{-n-1})$. With $n \to \infty$ and $\varepsilon \to 0$ we get $m(A) = 1$.

*Weakly mixing.* Let $f \circ T = \lambda f$. By @prop:wmx-eigenvalue-group we may assume $\lvert f \rvert = 1$. Let $\varepsilon > 0$. The circle is covered by finitely many discs of radius $\varepsilon$, so there is a number $c$ such that $A = \{ \lvert f - c \rvert < \varepsilon \}$ has positive measure. Take a tower $n$ with the height $h = h_n$ and a level $L$ of it with $m(L \setminus A) < \frac13 m(L)$. Let $L^1, L^2, L^3$ be the thirds of $L$. The sets $L^1 \setminus A$ and $T^{-h}(L^2 \setminus A)$ together have a measure less than $\frac13 m(L) = m(L^1)$. So there is a set of positive measure of points $x \in L^1$ with $x \in A$ and $T^h x \in A$. For almost all of them $f(T^h x) = \lambda^h f(x)$, so $\lvert \lambda^h - 1 \rvert = \lvert f(T^h x) - f(x) \rvert < 2 \varepsilon$. The same argument with $L^2$, $L^3$ and $T^{h+1}$ gives $\lvert \lambda^{h+1} - 1 \rvert < 2 \varepsilon$. So $\lvert \lambda - 1 \rvert = \lvert \lambda^{h+1} - \lambda^h \rvert < 4 \varepsilon$. This holds for each $\varepsilon > 0$, so $\lambda = 1$. Since $T$ is ergodic, $f$ is constant. By @thm:wmx-eigenfunctions $T$ is weakly mixing.

*Not mixing.* Let $A$ be a level of tower $1$, with $m(A) = \frac29$. For $n \ge 1$ it is a union of levels of tower $n$, and the left third of each of them comes back to the same level after $h_n$ steps. So $m(A \cap T^{-h_n}A) \ge \frac13 m(A) = \frac{2}{27}$ for each $n \ge 1$. But $m(A)^2 = \frac{4}{81} < \frac{2}{27}$.
:::

Two return times with the difference $1$ exclude eigenvalues, and one return time with a positive share excludes mixing.

::: example ex:wmx-chacon (The peaks)
Let $B = [0, \frac23)$ be the first tower. Its points in tower $n$ are the levels that are no spacers. Read from the bottom, write $0$ for a level in $B$ and $1$ for a spacer. The words are $B_0 = 0$, $B_1 = 0010$ and $B_{n+1} = B_n B_n 1 B_n$.

What does $T^{h_n}$ do to a level $L$ of tower $n$? A point of $L$ passes the top of tower $n$ once. If it meets no spacer there, it returns to $L$. If it meets one, it comes to the place below $L$, which is a level of tower $n$ or the spacer. Let $p_n$ be the share of $L$ without a spacer. The left third has none, the middle third has one, and the right third passes the top of tower $n + 1$. So $p_n = \frac13 + \frac13 p_{n+1}$ for each $n$, and $p_n = \frac13 + \frac19 + \frac1{27} + \cdots = \frac12$.

The word $B_n$ has $3^n$ zeros and $\frac12 (3^n - 1)$ ones. It starts and ends with $0$, and no two ones are neighbors. So the pair $00$ occurs in it $3^n - 1 - \frac12(3^n - 1) = \frac12 (3^n - 1)$ times. We get
$$ m(B \cap T^{-h_n}B) = \tfrac12 w_n \Big( 3^n + \tfrac12 (3^n - 1) \Big) = \tfrac12 - \frac{1}{2 \cdot 3^{n+1}} . $$ {#eq:wmx-peaks}
For $h_n = 1, 4, 13, 40$ this is $0.3333$, $0.4444$, $0.4815$, $0.4938$. The limit is $\frac12$ and not $m(B)^2 = \frac49$.
:::

::: check chk:wmx-chacon
1. Write the word $B_2$ and count its zeros and ones.
2. Change the construction: put no spacer at all. Which numbers $\lambda$ are eigenvalues of the new map?
3. Where does the proof of weak mixing use the spacer?
:::
