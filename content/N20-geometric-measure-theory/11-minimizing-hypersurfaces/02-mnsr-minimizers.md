---
title: Perimeter minimizers
---

From now on $n \ge 2$, and $U \subset \mathbb{R}^n$ is open. A set $E \subset \mathbb{R}^n$ with locally finite perimeter in $U$ has the outer normal $\nu_E$ and the reduced boundary $\partial^*E \subset U$ of @def:fper-reduced-boundary.

## The boundary that counts

The perimeter does not see null sets, but the topological boundary does. So we first choose a good set in the class of all sets that agree with $E$ almost everywhere. Let $U_1$ be the set of all $x \in U$ with $|B(x, r) \setminus E| = 0$ for some $r > 0$, and let $U_0$ be the set of all $x \in U$ with $|B(x, r) \cap E| = 0$ for some $r > 0$. These two sets are open and disjoint, and $U_1 \setminus E$ and $U_0 \cap E$ are null sets. We add $U_1$ to $E$ and we remove $U_0$. For the new set, which we call $E$ again,
$$ U \cap \partial E = \{ x \in U : 0 < |E \cap B(x, r)| < |B(x, r)| \text{ for all } r > 0 \} . $$ {#eq:mnsr-boundary}
This is the support of $|D1_E|$ in $U$. In fact, if $|D1_E|(B) = 0$ for a ball $B \subset U$, then $|E \cap B| = 0$ or $|B \setminus E| = 0$ by @thm:fper-relative. Conversely $D1_E = 0$ in $U_0$ and in $U_1$. *All sets in this chapter are Borel sets with* @eq:mnsr-boundary. A Borel set is always possible, since each measurable set agrees with a Borel set up to a null set.

::: definition def:mnsr-minimizer (Perimeter minimizer) {lean="none: Mathlib has no sets of finite perimeter"}
Let $E$ have locally finite perimeter in $U$. The set $E$ is a **perimeter minimizer** in $U$ if
$$ P(E; W) \le P(F; W) $$ {#eq:mnsr-minimizer}
for each open $W \Subset U$ and each measurable set $F$ for which the closure of $E \Delta F$ is a compact subset of $W$. Such a set $F$ is called a *competitor* in $W$.
:::

We say *minimizer* for short. The value $P(F; W) = \infty$ is allowed. If it is finite, then $F$ has locally finite perimeter in $U$, because $F$ is $E$ away from the compact set $A = \overline{E \Delta F}$. On $U \setminus A$ the measures $|D1_E|$ and $|D1_F|$ agree. So @eq:mnsr-minimizer says that
$$ P(E; A) \le P(F; A) , $$ {#eq:mnsr-compact-form}
and the choice of $W \supset A$ does not matter. The empty set and $\mathbb{R}^n$ are minimizers. A half-space is a minimizer in $\mathbb{R}^n$ (@exr:mnsr-half-space), and with $E$ its complement is a minimizer. The sets of Section 11.1 are not.

::: example ex:mnsr-strip (A strip)
Let $E = \{ 0 < x_2 < d \}$ in the plane. Remove the rectangle $[0, L] \times (0, d)$ from $E$. The boundary loses two sides of length $L$ and gains two sides of length $d$. So the strip is no minimizer in $U$ if $U$ contains a closed rectangle $[p, p + L] \times [0, d]$ with $L > d$. Each of the two lines is the boundary of a minimizer, but their union is not. *Least perimeter is a property of the whole boundary, not of its small pieces.*
:::

## Bounds in small balls

Let $x \in U$ and $\overline{B}(x, R) \subset U$. For $r < R$ we write $B_r = B(x, r)$. We need the perimeter of $E \setminus B_r$. Let $r$ be one of the radii of @lem:fper-cut, which are almost all radii. Let $X$ be a field of class $C^1$ with compact support in an open set $W$, where $\overline{B}_r \subset W \Subset U$, and let $|X| \le 1$. We subtract @eq:fper-cut from the formula @eq:fper-normal for $E$:
$$ \int_{E \setminus B_r} \operatorname{div} X \, dy = \int_{W \setminus B_r} X \cdot \nu_E \, d|D1_E| - \int_{E \cap \partial B_r} X \cdot \frac{y - x}{r} \, d\mathcal{H}^{n-1} . $$
The supremum over $X$ gives
$$ P(E \setminus B_r; W) \le P(E; W \setminus B_r) + \mathcal{H}^{n-1}(E \cap \partial B_r) . $$ {#eq:mnsr-outside}
If $E$ is a minimizer, then $E \setminus B_r$ is a competitor, and we get
$$ P(E; B_r) \le \mathcal{H}^{n-1}(E \cap \partial B_r) . $$ {#eq:mnsr-cap-bound}
In words: the part of the boundary in the ball has at most the area of the cap that closes the hole (@fig:mnsr-density).

::: figure fig:mnsr-density {fig=n20-mnsr-density width=0.95}
(a) A set $E$ and a ball around a boundary point. (b) The competitor $E \setminus B_r$. It loses the boundary in the ball and gains the arc $E \cap \partial B_r$. (c) The volume $|E \cap B_r|$ of a half-plane and the lower bound $r^2/2$ of @prop:mnsr-density.
:::

::: proposition prop:mnsr-density (Density bounds) {lean="none: Mathlib has no sets of finite perimeter"}
Let $E$ be a minimizer in $U$, and let $\overline{B}(x, r) \subset U$.

1. $P(E; B(x, r)) \le n \omega_n r^{n-1}$.
2. If $x \in \partial E$, then $|E \cap B(x, r)| \ge c_n r^n$ and $|B(x, r) \setminus E| \ge c_n r^n$ with $c_n = n^{-n/2}$.
3. If $x \in \partial E$, then $P(E; B(x, r)) \ge c'_n r^{n-1}$, where $c'_n > 0$ depends only on $n$.
:::

::: proof
*Part 1.* Take $R > r$ with $\overline{B}(x, R) \subset U$. By @eq:mnsr-cap-bound $P(E; B_\rho) \le \mathcal{H}^{n-1}(\partial B_\rho) = n \omega_n \rho^{n-1}$ for almost every $\rho \in (r, R)$. Let $\rho \to r$.

*Part 2.* Let $m(\rho) = |E \cap B_\rho|$ for $0 < \rho \le r$. This function is Lipschitz, and $m'(\rho) = \mathcal{H}^{n-1}(E \cap \partial B_\rho)$ for almost every $\rho$. By @eq:mnsr-boundary $m(\rho) > 0$. The isoperimetric inequality (@cor:fper-isoperimetric), @lem:fper-cut and @eq:mnsr-cap-bound give for almost every $\rho$
$$ m^{(n-1)/n} \le \frac{P(E \cap B_\rho)}{2\sqrt n} = \frac{P(E; B_\rho) + m'}{2\sqrt n} \le \frac{m'}{\sqrt n} . $$ {#eq:mnsr-volume-ode}
So $\big( m^{1/n} \big)' = \frac1n m^{1/n - 1} m' \ge \frac{1}{\sqrt n}$. The function $m^{1/n}$ is Lipschitz on each interval $[\rho_0, r]$ with $\rho_0 > 0$, and it tends to $0$ for $\rho \to 0$. Hence $m(r)^{1/n} \ge \frac{r}{\sqrt n}$. The complement of $E$ is a minimizer with the same boundary, so it has the same bound.

*Part 3.* By part 2 and @thm:fper-relative $(c_n r^n)^{(n-1)/n} \le C(n) \, P(E; B(x, r))$.
:::

The bound in part 2 comes from the constant $\frac{1}{2\sqrt n}$ of Chapter 6. The best isoperimetric constant, which Chapter 7 finds, gives $2^{-n} \omega_n$ in place of $n^{-n/2}$. For $n = 2$ this is $0.785$ and not $0.5$. We need only that the bounds are positive and depend only on $n$.

::: example ex:mnsr-half-space (The constants for a half-space)
Let $E$ be a half-space and $x \in \partial E$. Then $|E \cap B(x, r)| = \frac{\omega_n}{2} r^n$ and $P(E; B(x, r)) = \omega_{n-1} r^{n-1}$.

| $n$ | $n^{-n/2}$ | $\omega_n / 2$ | $\omega_{n-1}$ | $n \omega_n$ |
| --- | --- | --- | --- | --- |
| $2$ | $0.50000$ | $1.57080$ | $2.00000$ | $6.28319$ |
| $3$ | $0.19245$ | $2.09440$ | $3.14159$ | $12.56637$ |
| $4$ | $0.06250$ | $2.46740$ | $4.18879$ | $19.73921$ |
| $8$ | $0.00024$ | $2.02936$ | $4.72477$ | $32.46970$ |

The bounds of @prop:mnsr-density are right, but they are far from the values for a half-space. In Section 11.5 we find the best lower bound for the perimeter: it is $\omega_{n-1} r^{n-1}$. The upper bound becomes better by the factor $\frac12$ in @exr:mnsr-upper-bound.
:::

::: corollary cor:mnsr-boundary (All boundaries agree)
Let $E$ be a minimizer in $U$. Then $\mathcal{H}^{n-1}\big( (U \cap \partial E) \setminus \partial^*E \big) = 0$ and $|D1_E| = \mathcal{H}^{n-1} \llcorner (U \cap \partial E)$.
:::

::: proof
By part 2 of @prop:mnsr-density no point of $U \cap \partial E$ has density $0$ or $1$ for $E$. So $U \cap \partial E \subset \partial^eE$, and @thm:fper-federer gives the first claim. It implies the second one with @thm:fper-degiorgi.
:::

For a general set of finite perimeter this is false. The set of @ex:fper-dense has a topological boundary of infinite area.

## Limits of minimizers

We say that $E_j \to E$ in $L^1_{\mathrm{loc}}(U)$ if $|(E_j \Delta E) \cap K| \to 0$ for each compact $K \subset U$. The sets may be minimizers in different open sets. This is important for magnified pictures, where the window grows.

::: theorem thm:mnsr-compactness (Compactness of minimizers) {lean="none: Mathlib has no sets of finite perimeter"}
Let $U_j$ and $U$ be open sets such that each compact subset of $U$ lies in $U_j$ for all large $j$. Let $E_j$ be a minimizer in $U_j$.

1. A subsequence of $E_j$ converges in $L^1_{\mathrm{loc}}(U)$ to a set $E$.

Suppose now that $E_j \to E$ in $L^1_{\mathrm{loc}}(U)$.

2. The set $E$ is a minimizer in $U$.
3. $D1_{E_j} \to D1_E$ and $|D1_{E_j}| \to |D1_E|$ weak-star as measures on $U$. So $P(E_j; B) \to P(E; B)$ for each ball $B \Subset U$ with $P(E; \partial B) = 0$.
4. If $x_j \in \partial E_j$ and $x_j \to x \in U$, then $x \in \partial E$. Each point of $U \cap \partial E$ is a limit of points $x_j \in \partial E_j$. For a compact set $K \subset U$ and $\varepsilon > 0$ we have for all large $j$: each point of $K \cap \partial E_j$ has a distance less than $\varepsilon$ from $\partial E$, and each point of $K \cap \partial E$ has a distance less than $\varepsilon$ from $\partial E_j$.
:::

The cases $U_j = U$ and $U = \mathbb{R}^n$ are the most important ones. Take for example $U_j = B(0, R_j)$ with $R_j \to \infty$.

::: proof
*Part 1.* A compact set $K \subset U$ has a finite cover by balls $B(x, r)$ with $\overline{B}(x, r) \subset U$. By part 1 of @prop:mnsr-density the numbers $P(E_j; B(x, r))$ are bounded for large $j$. So part 2 of @thm:fper-compactness, with a diagonal sequence for growing compact sets, gives a limit $E$ of locally finite perimeter.

*The comparison.* Let $F$ be a set of locally finite perimeter in $U$ for which $A = \overline{E \Delta F}$ is a compact subset of $U$. Let $W \Subset U$ be open with $A \subset W$. Take $\eta \in C_c^\infty(W)$ with $0 \le \eta \le 1$ and $\eta = 1$ in a neighborhood of $A$. We glue the functions, not the sets:
$$ u_j = \eta \, 1_F + (1 - \eta) \, 1_{E_j} , \qquad |Du_j| \le \eta \, |D1_F| + (1 - \eta) \, |D1_{E_j}| + |\nabla\eta| \, |1_F - 1_{E_j}| \, dx . $$ {#eq:mnsr-glue}
The second formula follows from the product rule $D(\eta v) = \eta \, Dv + v \nabla\eta \, dx$. We have $0 \le u_j \le 1$. By @thm:fper-coarea $|Du_j|(W) = \int_0^1 P(\{ u_j > t \}; W) \, dt$. For $0 < t < 1$ the set $\{ u_j > t \}$ agrees with $E_j$ outside the support of $\eta$, so it is a competitor for $E_j$ in $W$ when $\overline{W} \subset U_j$. Hence $P(E_j; W) \le |Du_j|(W)$. The number $P(E_j; W)$ is finite. We subtract $\int_W (1 - \eta) \, d|D1_{E_j}|$ and obtain
$$ \int \eta \, d|D1_{E_j}| \le \int \eta \, d|D1_F| + \sup |\nabla\eta| \cdot \big| (E_j \Delta E) \cap \operatorname{supp} \eta \big| . $$ {#eq:mnsr-comparison}
In the last term we used $F = E$ outside $A$ and $\nabla\eta = 0$ on $A$. This term tends to $0$.

*Part 3.* Take $F = E$ and $A = \emptyset$. Then @eq:mnsr-comparison holds for each $\eta \in C_c^\infty(U)$ with $0 \le \eta \le 1$, and $\limsup_j \int \eta \, d|D1_{E_j}| \le \int \eta \, d|D1_E|$. On the other hand the sets $\{ \eta > t \}$ are open. So @prop:fper-semicontinuous and the lemma of Fatou (@thm:mct-fatou) give
$$ \int \eta \, d|D1_E| = \int_0^1 |D1_E|(\{ \eta > t \}) \, dt \le \liminf_{j \to \infty} \int \eta \, d|D1_{E_j}| . $$
Hence the integrals converge for smooth $\eta \ge 0$. The masses are bounded on compact sets, and each function in $C_c(U)$ is a uniform limit of differences of such $\eta$ with supports in one compact set. So $|D1_{E_j}| \to |D1_E|$ weak-star, and $D1_{E_j} \to D1_E$ by @prop:fper-semicontinuous. The statement on balls is @prop:hcov-weak-limits.

*Part 2.* Let $F$ be a competitor for $E$ with $P(F; W) < \infty$. In @eq:mnsr-comparison let $j \to \infty$. By part 3 we get $\int \eta \, d|D1_E| \le \int \eta \, d|D1_F|$. Outside $A$ the two measures agree, and $\eta = 1$ on $A$. So $P(E; A) \le P(F; A)$, which is @eq:mnsr-compact-form.

*Part 4.* Let $x_j \in \partial E_j$ and $x_j \to x \in U$. Take $r > 0$ with $\overline{B}(x, 2r) \subset U$. For large $j$ the ball $B(x_j, r)$ lies in $B(x, 2r)$. So $|E_j \cap B(x, 2r)| \ge c_n r^n$ and $|B(x, 2r) \setminus E_j| \ge c_n r^n$ by @prop:mnsr-density. In the limit $E$ has the same bounds. This holds for all small $r$, and so $x \in \partial E$. Now let $x \in U \cap \partial E$, and suppose that a ball $B(x, r) \Subset U$ contains no point of $\partial E_j$ for infinitely many $j$. Then $P(E_j; B(x, r)) = 0$ for these $j$, and $P(E; B(x, r)) = 0$ by @prop:fper-semicontinuous. But $x$ is in the support of $|D1_E|$. The uniform statements follow, because $K \cap \partial E$ and $K$ are compact: a sequence of points that violates one of them has a limit point in $K$, and this contradicts what we proved.
:::

A limit of sets of finite perimeter can lose perimeter, as the zigzags of @ex:vrfd-zigzag do. *Minimizers in the limit lose nothing*. This is the content of part 3, and nearly every proof of this chapter uses it. The minimality enters through the coarea formula: some level of the glued function is at least as good as the average.

::: check chk:mnsr-minimizers
1. Is a disc in the plane a minimizer in $\mathbb{R}^2$? Is it one in a small disc around one of its boundary points?
2. Let $E$ be a minimizer in $U$ and $V \subset U$ open. Is $E$ a minimizer in $V$?
3. Where does the proof of part 4 of @thm:mnsr-compactness use minimality? Give sets $E_j$ of finite perimeter with $E_j \to \emptyset$ in $L^1_{\mathrm{loc}}(\mathbb{R}^2)$ and $0 \in \partial E_j$ for all $j$.
:::
