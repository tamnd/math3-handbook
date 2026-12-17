---
title: Solutions
---

## Check yourself

::: answer chk:wpg-discrete
1. No. The images $(t, 0)$ of $O$ fill the $x$-axis, so infinitely many lie in each disc about $O$.
2. By @prop:ipl-conjugation it is $\tau_{-(2, 0)} = \tau_{(-2, 0)}$.
3. Yes to both. The half turn maps the tile $[m, m + 1] \times [n, n + 1]$ onto $[-m - 1, -m] \times [-n - 1, -n]$, and $(-m - 1) + (-n - 1)$ has the parity of $m + n$. The vector $(2, 0)$ has an even sum.
:::

::: answer chk:wpg-frieze
1. The jump p11m. The letter D has a horizontal mirror and no other symmetry.
2. The spinning hop p2. The letter N has a half turn and no mirror.
3. No. Its square is $\tau_{(2/3, 0)}$, and $(2/3, 0) \notin \mathbb{Z}(1, 0)$.
:::

::: answer chk:wpg-lattices
1. No, since $\lVert (1, 2) \rVert < \lVert (3, 0) \rVert$. @alg:wpg-lattice-reduce gives $(1, 2)$, $(2, -2)$, with $\mathbf{u} \cdot \mathbf{v} = -2$. Then $0 < 4 < 5$, and the lattice is oblique.
2. $\lvert 2 \cdot 3 - 1 \cdot 1 \rvert = 5$.
3. No. By @thm:wpg-five-lattices, $H(\Lambda) = D_6$, which has no rotation of order $4$.
:::

::: answer chk:wpg-wallpaper
1. No. By @thm:wpg-ten-point-groups it would be $C_{10}$ or $D_5$, with a rotation of order $10$ or $5$.
2. Square, by @thm:wpg-ten-point-groups.
3. Yes. The point $O$ is fixed by the identity and by the half turn, one element for each of the two matrices of $G_0$.
:::

::: answer chk:wpg-seventeen
1. p1, p2, p3, p4 and p6.
2. cm. The proof of @thm:wpg-seventeen gives only cm for $D_1$ and $\Lambda_c$.
3. One. The elements with the other reflection matrix are glide reflections.
:::

::: answer chk:wpg-recognize
1. No. The groups with $n = 3$ are p3, which has no glide reflection, and p3m1 and p31m, which have mirrors.
2. The cell of $\Lambda_6$ has the area $\sqrt{3}/2$, and $\lvert D_6 \rvert = 12$, so the area is $\sqrt{3}/24$.
3. $\frac{1}{2} + 1 + \frac{1}{4} + \frac{1}{4} = 2$.
:::

::: answer chk:wpg-compute
1. Step 2 gives $k = 7$ and $\mathbf{v} = (0, 1)$, and step 3 returns $(1, 0)$, $(0, 1)$.
2. $R_{\pi/2}(1, 0) = (0, 1)$ is not in $\Lambda_6$, so the generator does not keep the lattice.
:::

## Exercises

::: solution exr:wpg-frieze-letters
1. The hop p1: L has no symmetry.
2. The sidle p1m1: a vertical line between b and d is a mirror, and the translations move by two letters.
3. The spinning jump p2mm: H has a vertical mirror, a horizontal mirror and a half turn.
4. The step p11g: the reflection in the middle line maps p onto b at the same place, so the reflection followed by a slide of one letter maps the border onto itself. There is no mirror and no half turn.
:::

::: solution exr:wpg-lattice-type
1. Reduced as $(0, 2)$, $(3, 0)$ with $\mathbf{u} \cdot \mathbf{v} = 0$ and different lengths: rectangular.
2. $\lVert \mathbf{u} \rVert = \lVert \mathbf{v} \rVert = 2$ and $2\mathbf{u} \cdot \mathbf{v} = 4 = \lVert \mathbf{u} \rVert^2$: hexagonal.
3. Equal lengths and $\mathbf{u} \cdot \mathbf{v} = 0$: square.
4. @alg:wpg-lattice-reduce gives the reduced basis $(-1, 1)$, $(1, 2)$. Then $\lVert \mathbf{u} \rVert^2 = 2 < 5$ and $2\lvert\mathbf{u} \cdot \mathbf{v}\rvert = 2$: centred rectangular.
:::

::: solution exr:wpg-hex-orders
For $n = 2$, $3$ and $6$. By @thm:wpg-five-lattices, $H(\Lambda_6) = D_6$, whose rotations have the orders $1$, $2$, $3$ and $6$. Order $4$ is excluded by the table and order $5$ by @thm:wpg-crystallographic.
:::

::: solution exr:wpg-reduce-hand
Here $\mathbf{u} \cdot \mathbf{v} / \lVert \mathbf{u} \rVert^2 = 63/37$, so $k = 2$ and $\mathbf{v} - 2\mathbf{u} = (-2, 1)$, which is shorter. Swap: $\mathbf{u} = (-2, 1)$, $\mathbf{v} = (6, 1)$. Now the ratio is $-11/5$, $k = -2$ and $\mathbf{v} + 2\mathbf{u} = (2, 3)$, with $13 \ge 5$. The reduced basis is $(-2, 1)$, $(2, 3)$. Since $\lVert \mathbf{u} \rVert < \lVert \mathbf{v} \rVert$ and $2\lvert\mathbf{u} \cdot \mathbf{v}\rvert = 2$ is neither $0$ nor $5$, the lattice is oblique. Its area is $\lvert 6 \cdot 3 - 1 \cdot 10 \rvert = 8$.
:::

::: solution exr:wpg-p4g-point-group
$G_0 = D_4 = \{I, R_{\pi/2}, R_\pi, R_{3\pi/2}, S_0, S_{\pi/4}, S_{\pi/2}, S_{3\pi/4}\}$. By the proof of @thm:wpg-seventeen, the elements with the matrices $S_0$ and $S_{\pi/2}$ are glide reflections with a nonzero slide, and those with $S_{\pi/4}$ and $S_{3\pi/4}$ include the reflections in the lines $y = x + 1/2 + k$ and $x + y = k + 1/2$. So the answer is $S_{\pi/4}$ and $S_{3\pi/4}$.
:::

::: solution exr:wpg-frieze-generators
Let $\tau = \tau_{(1, 0)}$ and $g = (S_0, (1/2, 0))$, with the table of @thm:wpg-seven-friezes. The hop is $\langle \tau \rangle$, the step $\langle g \rangle$ (since $g^2 = \tau$), the sidle $\langle \tau, S_{\pi/2} \rangle$, the spinning hop $\langle \tau, -I \rangle$, the jump $\langle \tau, S_0 \rangle$, the spinning sidle $\langle g, S_{\pi/2} \rangle$ and the spinning jump $\langle \tau, S_0, S_{\pi/2} \rangle$. A group with one generator is cyclic. The jump has the element $S_0$ of order $2$, and an infinite cyclic group has none. In the other four, a reflection or a half turn conjugates $\tau$ to $\tau^{-1}$, so they are not abelian. So only the hop and the step need one generator.
:::

::: solution exr:wpg-symmorphic-four
In the thirteen other rows every generator fixes $O$, so $O$ is fixed by an element with each matrix of $G_0$. For pg see @ex:wpg-symmorphic. In pmg and pgg the elements with the matrix $S_0$ are $(x, y) \mapsto (x + 1/2 + m, -y + c)$ for some $c$, with a nonzero slide, so none has a fixed point. In p4g the same holds for $S_0$ by the proof of @thm:wpg-seventeen. A conjugation by an affine bijection maps fixed points to fixed points, so the answer does not depend on the coordinates.
:::

::: solution exr:wpg-brick-wall
The translations by $(2, 0)$ and $(1, 1)$ map the wall onto itself, so $\Lambda = \mathbb{Z}(2, 0) + \mathbb{Z}(1, 1)$. The mirrors are the vertical lines $x = m$ and the horizontal lines $y = k + 1/2$ through the middles of the rows. The mortar lines between the rows are not mirrors, since the joints above and below are offset. So $n = 2$ with mirrors in two directions, and the half turn about $(3/2, 1)$ has its centre on no mirror. By the chart the group is cmm. The function `Identify` gives the same answer.
:::

::: hint exr:wpg-no-translations
The map $p$ is injective on $G$, so it is enough to show that $G_0$ is finite. If it is not, $G$ has infinitely many rotations. If they all have one centre, the images of a point other than the centre lie on a circle and are infinitely many. Otherwise the commutator of two rotations with different centres is a translation other than the identity.
:::

::: hint exr:wpg-crystallographic-cyclotomic
The polynomial is $x^2 - 2\cos(2\pi/n)\, x + 1$, and it has the root $e^{2\pi i/n}$. The degree of $e^{2\pi i/n}$ over $\mathbb{Q}$ is $\varphi(n)$, and $\varphi(n) \le 2$ only for $n = 1, 2, 3, 4, 6$.
:::

::: hint exr:wpg-forced-lattice
Take $\mathbf{u} \ne 0$ in $\Lambda$. Then $R\mathbf{u} \in \Lambda$ by @prop:wpg-point-group-acts, and it is not on the line $\mathbb{R}\mathbf{u}$.
:::

::: hint exr:wpg-pm-pg
The elements of pg are translations and glide reflections with a nonzero slide, so pg has no element of order $2$. The reflections of pm have the order $2$.
:::

::: hint exr:wpg-domain-p4g
In the coordinates of @thm:wpg-seventeen, the mirrors $x + y = 1/2$, $x - y = 1/2$ and their images bound a square with the centre $O$. Take a quarter of it, the triangle with the corners $O$, $(1/2, 0)$ and $(0, 1/2)$. Its area is $1/8$.
:::

::: hint exr:wpg-compute-name
The answers are p4g with the reduced basis $(-1, 0)$, $(0, 1)$ of a square lattice, and p31m with the reduced basis $(1, 0)$, $(-1/2, \sqrt{3}/2)$ of a hexagonal lattice. In the last case $(S_0, (0, 1/2))$ conjugates $R_{\pi/2}$ to a rotation about $(0, 1/2)$, and $R_{\pi/2}$ times this rotation is the translation by $(-1/2, -1/2)$, which is not in $\mathbb{Z}^2$.
:::

::: hint exr:wpg-fedorov
The paper is in Russian. [@schattschneider1978] gives the history and a table of the names in several notations.
:::

::: hint exr:wpg-polya-motif
The points with a nontrivial stabilizer lie on finitely many mirrors and rotation centres in each cell, so most points have a trivial stabilizer. A symmetry of the pattern maps the motif at $P$ onto a motif $g(\text{motif})$, and the motif has no symmetry.
:::

::: hint exr:wpg-full-symbols
The full symbol of pmg is p2mg. Each position after the digit stands for a direction of the cell.
:::

::: hint exr:wpg-magic-list
A star costs $1$ and each digit at least $1/4$, so a word has at most two stars and crosses together, or one $\mathrm{o}$. Then list the digits that can complete the cost to $2$: for the word with no star, the costs $(n - 1)/n$ must add up to $2$.
:::
