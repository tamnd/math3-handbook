---
title: Measures on the fibers
---

Let sets $A_1, \dots, A_r$ of positive measure form a partition that generates $\mathcal{Y}$. Then $\mathbb{E}[f \mid \mathcal{Y}](x)$ is the integral of $f$ for the measure $\mu(\,\cdot \mid A_i)$ with $x \in A_i$. We want such measures for each $\mathcal{Y}$, also when the parts are null sets.

::: definition def:edc-conditional-measures (Conditional measures)
Let $(X, \mathcal{B}, \mu)$ be a standard probability space and $\mathcal{Y} \subseteq \mathcal{B}$ a σ-algebra. A family of probability measures $\mu_x$ on $\mathcal{B}$, one for each $x \in X$, is a family of **conditional measures of a σ-algebra** $\mathcal{Y}$ if for each bounded measurable $f$ the function $x \mapsto \int f \, d\mu_x$ is $\mathcal{Y}$-measurable, and
$$ \int f \, d\mu_x = \mathbb{E}[f \mid \mathcal{Y}](x) \qquad \text{for almost every } x . $$ {#eq:edc-conditional}
:::

The null set of @eq:edc-conditional may depend on $f$. For real variables P3 has such measures (@thm:cexp-regular-exists) and the formula for the integral, the [[disintegration-of-measure|disintegration]].

::: theorem thm:edc-disintegration (Conditional measures)
Let $(X, \mathcal{B}, \mu)$ be a standard probability space and $\mathcal{Y} \subseteq \mathcal{B}$ a σ-algebra.

1. Conditional measures $\mu_x$ of $\mathcal{Y}$ exist. If $\mu'_x$ are conditional measures of $\mathcal{Y}$ too, then $\mu'_x = \mu_x$ for almost every $x$.
2. If $f$ is integrable for $\mu$, then $f$ is integrable for $\mu_x$ for almost every $x$, and @eq:edc-conditional holds. In particular $\int f \, d\mu = \int \big( \int f \, d\mu_x \big) d\mu(x)$.
3. Let $\pi$ be a factor map to a system on a standard space, and let $\mathcal{Y} = \pi^{-1}\mathcal{C}$. Then there are probability measures $\mu_y$ for $y \in Y$ with $\mu_x = \mu_{\pi(x)}$ for almost every $x$, and $\mu_y(\pi^{-1}\{y\}) = 1$ for $\nu$-almost every $y$. For each $A \in \mathcal{B}$ the function $y \mapsto \mu_y(A)$ is measurable.
4. Let $T$ be invertible and $\mathcal{Y}$ invariant. Then $T_* \mu_x = \mu_{Tx}$ for almost every $x$. For the measures of part 3 and an invertible factor this says $T_* \mu_y = \mu_{Sy}$ for $\nu$-almost every $y$.
:::

For countably many $f$ one null set is enough. Outside it the numbers $\mathbb{E}[f \mid \mathcal{Y}](x)$ determine a positive functional, and the theorem of Riesz gives the measure.

::: proof
*Existence.* Let $X$ be a Borel subset of the compact metric space $K$. The space $C(K)$ of the real continuous functions is separable (@cor:sw-separable). So there is a countable dense subset $D$ that contains $1$ and is a vector space over $\mathbb{Q}$. For $f \in D$ choose a $\mathcal{Y}$-measurable version of $\mathbb{E}[f \mid \mathcal{Y}]$, where $f$ is restricted to $X$, and call its values $L_x(f)$. By @thm:cexp-properties there is a null set $N \in \mathcal{Y}$ such that for $x \notin N$
$$ L_x(1) = 1 , \qquad L_x(pf + qg) = p L_x(f) + q L_x(g) , \qquad \lvert L_x(f) \rvert \le \max_K \lvert f \rvert $$ {#eq:edc-functional}
for all $f, g \in D$ and $p, q \in \mathbb{Q}$, since these are countably many conditions. For $x \notin N$ the map $L_x$ is uniformly continuous on $D$. So it extends to a linear functional on $C(K)$ with the same bound. It is positive: if $0 \le f \le 2c$, then $\lvert f - c \rvert \le c$, so $\lvert L_x(f) - c \rvert \le c$ and $L_x(f) \ge 0$. By @thm:rmk-riesz there is a measure $\mu_x$ on $K$ with $L_x(f) = \int f \, d\mu_x$, and $\mu_x(K) = L_x(1) = 1$. For $x \in N$ let $\mu_x = \mu$.

*Bounded functions.* Let $\mathcal{H}$ be the class of the bounded Borel functions $f$ on $K$ for which $x \mapsto \int f \, d\mu_x$ is $\mathcal{Y}$-measurable and equal to $\mathbb{E}[f \mid \mathcal{Y}]$ almost everywhere. It contains $D$, and it is closed under linear combinations. If $f_n \in \mathcal{H}$ are uniformly bounded and converge at each point to $f$, then $f \in \mathcal{H}$ by dominated convergence (@prop:cexp-convergence). So $\mathcal{H}$ contains $C(K)$. It also contains $1_F$ for closed $F$, since $1_F = \lim_n \max(0, 1 - n \, d(\cdot, F))$. The closed sets form a π-system that generates the Borel sets, and the sets $B$ with $1_B \in \mathcal{H}$ form a Dynkin system. So $\mathcal{H}$ contains all indicator functions (@thm:salg-pi-lambda), and then all bounded Borel functions. For $f = 1_{K \setminus X}$ we get $\mu_x(K \setminus X) = 0$ for almost every $x$. For the other $x$ we put $\mu_x = \mu$ again. So the $\mu_x$ are measures on $X$.

*Uniqueness.* For almost every $x$ we have $\int f \, d\mu'_x = \int f \, d\mu_x$ for all $f \in D$. By density this holds for all $f \in C(K)$, so $\mu'_x = \mu_x$ by the uniqueness in @thm:rmk-riesz.

*Part 2.* For $f \ge 0$ let $f_n = \min(f, n)$. Then $\int f_n \, d\mu_x$ increases to $\int f \, d\mu_x$, and $\mathbb{E}[f_n \mid \mathcal{Y}]$ increases to $\mathbb{E}[f \mid \mathcal{Y}]$, which is finite almost everywhere. So @eq:edc-conditional holds for $f$, and by linearity for each integrable function. Integrate over $x$.

*Part 3.* For $f \in D$ the version $L_x(f)$ is a function of $\pi(x)$ by @thm:pspace-doob-dynkin, say $\varphi_f(\pi(x))$ with a measurable $\varphi_f$ on $Y$. Now repeat the construction with $\varphi_f(y)$ in place of $L_x(f)$. It gives measures $\mu_y$ such that $\mu_y(A)$ is measurable in $y$, and the measures $\mu_{\pi(x)}$ are conditional measures of $\mathcal{Y}$. By part 1 they are equal to $\mu_x$ almost everywhere. The claim on the fibers follows from @lem:edc-constant below: $Y$ is a subset of a compact metric space, so countably many continuous functions $h_1, h_2, \dots$ on $Y$ separate its points. Each $h_k \circ \pi$ is $\mathcal{Y}$-measurable. So for almost every $x$ the equation $h_k(\pi(z)) = h_k(\pi(x))$ holds for all $k$ and for $\mu_x$-almost every $z$, that is, $\pi(z) = \pi(x)$. The set of the $y$ with $\mu_y(\pi^{-1}\{y\}) = 1$ is measurable, and $\nu = \pi_*\mu$. So it has the measure $1$.

*Part 4.* Let $f \in D$. By @prop:edc-equivariance and @eq:edc-conditional, for almost every $x$
$$ \int f \, d(T_* \mu_x) = \int f \circ T \, d\mu_x = \mathbb{E}[f \circ T \mid \mathcal{Y}](x) = \mathbb{E}[f \mid \mathcal{Y}](Tx) = \int f \, d\mu_{Tx} . $$ {#eq:edc-move}
Since $D$ is countable, one null set is enough for all $f \in D$. So $T_* \mu_x = \mu_{Tx}$ for almost every $x$.
:::

::: lemma lem:edc-constant (Functions of $\mathcal{Y}$ are constant on the parts)
Let $\mu_x$ be conditional measures of $\mathcal{Y}$ on a standard space.

1. If $N$ is a null set for $\mu$, then $\mu_x(N) = 0$ for almost every $x$.
2. Let $g$ be equal almost everywhere to a $\mathcal{Y}$-measurable function. Then for almost every $x$ we have $g(z) = g(x)$ for $\mu_x$-almost every $z$.
3. For almost every $x$ we have $\mu_z = \mu_x$ for $\mu_x$-almost every $z$.
:::

::: proof
Part 1 is @eq:edc-conditional for $f = 1_N$. For part 2 we may suppose that $g$ is real, bounded and $\mathcal{Y}$-measurable, by part 1 and since we can replace $g$ by $\arctan g$. Then $\mathbb{E}[g \mid \mathcal{Y}] = g$ and $\mathbb{E}[g^2 \mid \mathcal{Y}] = g^2$. So $\int ( g(z) - g(x) )^2 \, d\mu_x(z) = g(x)^2 - 2 g(x)^2 + g(x)^2 = 0$ for almost every $x$. For part 3 use part 2 for the functions $x \mapsto \int f \, d\mu_x$ with $f \in D$.
:::

The proof uses only parts 1 and 2 of the theorem.

::: example ex:edc-density (A density on the square)
Let $\mu$ have the density $x + y$ on the unit square, and let $\mathcal{Y}$ be the σ-algebra of the first coordinate. The line over $x$ gets the density $\int_0^1 (x + t) \, dt = x + \frac12$. For bounded $f$ and $A = C \times [0, 1]$, Fubini's theorem gives
$$ \int_A f \, d\mu = \int_C \Big( \int_0^1 f(x, t) \, \frac{x + t}{x + \frac12} \, dt \Big) \big( x + \tfrac12 \big) \, dx . $$
So $\mu_x$ is the measure on the line over $x$ with the density $\frac{x + t}{x + 1/2}$. @fig:edc-fibers shows five of them. The mean of $y$ on the line is $\frac{3x + 2}{6x + 3}$. It falls from $\frac23$ at $x = 0$ to $\frac59$ at $x = 1$.
:::

::: figure fig:edc-fibers {fig=n16-edc-fibers width=0.95 panels=2}
Left: the measure with the density $x + y$ on the square, as the darkness, and five vertical lines. Right: the densities of the conditional measures on the five lines. Each one has the integral $1$.
:::

For the map of @sec:edc-opening and $\mathcal{Y} = \mathcal{I}$ the conditional measures are $\delta_x \times m$, by @eq:edc-circles. Chapter 11 compares functions on one fiber, in the norm of $L^2(\mu_x)$. Part 4 of the theorem moves this norm along the orbit:
$$ \int \lvert f \circ T \rvert^2 \, d\mu_x = \int \lvert f \rvert^2 \, d\mu_{Tx} \qquad \text{for almost every } x . $$ {#eq:edc-fiber-norm}

::: pitfall pit:edc-atoms (The set of all $x$ with the same answers)
For $\mathcal{Y} = \pi^{-1}\mathcal{C}$ the measure $\mu_x$ lives on the fiber of $x$. For a general $\mathcal{Y}$ it need not live on the intersection of all sets of $\mathcal{Y}$ that contain $x$. Let $T$ be an irrational rotation and $\mathcal{Y} = \mathcal{I}$. The two-sided orbit of $x$ is a set of $\mathcal{I}$ and has the measure $0$. But the system is ergodic, so $\mu_x = m$ for almost every $x$.
:::

::: check chk:edc-disintegration
1. Let $\mu$ be a probability measure on $[0, 1)$ and $\mathcal{Y} = \{\emptyset, [0, 1)\}$. What is $\mu_x$? What is it for $\mathcal{Y} = \mathcal{B}$?
2. In the proof the set $D$ is countable. Where does the proof fail for $D = C(K)$?
3. Compute the conditional measures of the first coordinate for the measure with the density $4xy$ on the unit square. What does the result say about $x$ and $y$?
:::
