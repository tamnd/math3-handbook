---
title: Rules for computing
---

Conditional expectations are rarely computed from the definition. One uses rules, and each rule comes from @eq:cexp-defining and the uniqueness. On the die with the partition $\{1, 3, 5\}, \{2, 4, 6\}$, where $\mathbb{E}[X \mid \mathcal{G}]$ is $3$ on the odd and $4$ on the even outcomes, you can check each rule by hand.

## The basic rules

In this section $X$ and $X'$ are integrable, $a, b \in \mathbb{R}$, and $\mathcal{H} \subseteq \mathcal{G} \subseteq \mathcal{F}$ are σ-algebras.

::: theorem thm:cexp-properties (Properties of conditional expectation)
1. Linearity: $\mathbb{E}[aX + bX' \mid \mathcal{G}] = a \, \mathbb{E}[X \mid \mathcal{G}] + b \, \mathbb{E}[X' \mid \mathcal{G}]$.
2. Monotonicity: if $X \le X'$, then $\mathbb{E}[X \mid \mathcal{G}] \le \mathbb{E}[X' \mid \mathcal{G}]$, and $\lvert \mathbb{E}[X \mid \mathcal{G}] \rvert \le \mathbb{E}[\lvert X \rvert \mid \mathcal{G}]$.
3. Mean: $\mathbb{E}\big[\mathbb{E}[X \mid \mathcal{G}]\big] = \mathbb{E}[X]$.
4. Taking out what is known: if $Z$ is $\mathcal{G}$-measurable and $ZX$ is integrable, then $\mathbb{E}[ZX \mid \mathcal{G}] = Z \, \mathbb{E}[X \mid \mathcal{G}]$.
5. Tower rule: $\mathbb{E}\big[\mathbb{E}[X \mid \mathcal{G}] \bigm| \mathcal{H}\big] = \mathbb{E}[X \mid \mathcal{H}] = \mathbb{E}\big[\mathbb{E}[X \mid \mathcal{H}] \bigm| \mathcal{G}\big]$.

All equalities and inequalities hold almost surely.
:::

::: proof
1. The right side is $\mathcal{G}$-measurable and integrable, and it satisfies @eq:cexp-defining by the linearity of $\mathbb{E}$. By uniqueness it is a version of the left side.

2. By part 1, $\mathbb{E}[X' \mid \mathcal{G}] - \mathbb{E}[X \mid \mathcal{G}] = \mathbb{E}[X' - X \mid \mathcal{G}]$, which is $\ge 0$ by @thm:cexp-existence-l1. Since $\pm X \le \lvert X \rvert$, the second claim follows.

3. Take $G = \Omega$ in @eq:cexp-defining.

4. Let $Y = \mathbb{E}[X \mid \mathcal{G}]$. If $Z = \mathbf{1}_{G_0}$ with $G_0 \in \mathcal{G}$, then for $G \in \mathcal{G}$,
$$ \mathbb{E}[ZX \mathbf{1}_G] = \mathbb{E}[X \mathbf{1}_{G_0 \cap G}] = \mathbb{E}[Y \mathbf{1}_{G_0 \cap G}] = \mathbb{E}[ZY \mathbf{1}_G] , $$
since $G_0 \cap G \in \mathcal{G}$. By linearity the same holds for simple $\mathcal{G}$-measurable $Z$. Now let $X \ge 0$ and $Z \ge 0$, and take simple $\mathcal{G}$-measurable $Z_n \ge 0$ that increase to $Z$ (N6, @thm:mfn-simple-approx). Then $Y \ge 0$, and the monotone convergence theorem on both sides gives $\mathbb{E}[ZX \mathbf{1}_G] = \mathbb{E}[ZY \mathbf{1}_G]$. With $G = \Omega$ this shows that $ZY$ is integrable, so $ZY$ is a version of $\mathbb{E}[ZX \mid \mathcal{G}]$. In general write $Z = Z^+ - Z^-$ and $X = X^+ - X^-$, and add the four products. Each of them is integrable, since $\lvert Z^\pm X^\pm \rvert \le \lvert ZX \rvert$.

5. The first equality is N6, @prop:radn-tower. For the second, $\mathbb{E}[X \mid \mathcal{H}]$ is $\mathcal{H}$-measurable, so it is $\mathcal{G}$-measurable, and part 4 applied to the variable $1$, with $Z = \mathbb{E}[X \mid \mathcal{H}]$, gives the claim.
:::

::: lean thm:cexp-properties
:::

On the die, part 4 says that $\mathbb{E}[X \mathbf{1}_{\text{even}} \mid \mathcal{G}] = \mathbf{1}_{\text{even}} \, \mathbb{E}[X \mid \mathcal{G}]$, which is $4$ on the even outcomes and $0$ on the odd ones. Part 3 says $\frac12 \cdot 3 + \frac12 \cdot 4 = 3.5$. In the language of guesses, the tower rule says that a guess based on less information, made from a guess based on more information, is the guess based on less information. The smaller σ-algebra always wins.

## Independence

If the information is unrelated to $X$, it does not change the guess. Recall that σ-algebras $\mathcal{A}$ and $\mathcal{B}$ are independent when $\mathbb{P}(A \cap B) = \mathbb{P}(A)\mathbb{P}(B)$ for all $A \in \mathcal{A}$ and $B \in \mathcal{B}$ (@def:indep-sigma-algebras).

::: proposition prop:cexp-independent (Independent information)
1. If $\sigma(X)$ and $\mathcal{G}$ are independent, then $\mathbb{E}[X \mid \mathcal{G}] = \mathbb{E}[X]$.
2. If $\mathcal{K}$ is independent of $\sigma\big(\sigma(X), \mathcal{G}\big)$, then $\mathbb{E}[X \mid \sigma(\mathcal{G}, \mathcal{K})] = \mathbb{E}[X \mid \mathcal{G}]$.
:::

::: proof
1. A constant is $\mathcal{G}$-measurable. For $G \in \mathcal{G}$ the variables $X$ and $\mathbf{1}_G$ are independent, so $\mathbb{E}[X \mathbf{1}_G] = \mathbb{E}[X] \mathbb{P}(G)$ by @prop:indep-mean-product.

2. Let $Y = \mathbb{E}[X \mid \mathcal{G}]$, which is $\sigma(\mathcal{G}, \mathcal{K})$-measurable. First let $X \ge 0$ with $\mathbb{E}[X] > 0$. For $G \in \mathcal{G}$ and $K \in \mathcal{K}$, the variable $\mathbf{1}_K$ is independent of $X \mathbf{1}_G$ and of $Y \mathbf{1}_G$, so
$$ \mathbb{E}[X \mathbf{1}_{G \cap K}] = \mathbb{E}[X \mathbf{1}_G] \, \mathbb{P}(K) = \mathbb{E}[Y \mathbf{1}_G] \, \mathbb{P}(K) = \mathbb{E}[Y \mathbf{1}_{G \cap K}] . $$
The sets $G \cap K$ form a π-system that generates $\sigma(\mathcal{G}, \mathcal{K})$ and contains $\Omega$. The maps $A \mapsto \mathbb{E}[X \mathbf{1}_A]/\mathbb{E}[X]$ and $A \mapsto \mathbb{E}[Y \mathbf{1}_A]/\mathbb{E}[X]$ are probabilities that agree on it, so they agree on $\sigma(\mathcal{G}, \mathcal{K})$ by @thm:pspace-law-unique. This is @eq:cexp-defining for $\sigma(\mathcal{G}, \mathcal{K})$. If $\mathbb{E}[X] = 0$, then $X = 0$ almost surely, and there is nothing to prove. For general $X$, split $X = X^+ - X^-$.
:::

::: lean prop:cexp-independent
:::

Part 2 is used for Markov chains and martingales: noise that is independent of the past and of $X$ may be added to the information.

## Jensen's inequality and convergence

@fig:cexp-jensen shows the conditional version of Jensen's inequality on two cells, for $\varphi(x) = x^2$. On each cell the point $(\mathbb{E}[X \mid \mathcal{G}], \mathbb{E}[\varphi(X) \mid \mathcal{G}])$ is the centre of mass of points on the graph of $\varphi$. Since $\varphi$ is convex, the centre lies above the graph.

::: figure fig:cexp-jensen {fig=p3-cexp-jensen width=1.0 panels=2}
The conditional Jensen inequality for $\varphi(x) = x^2$ and the function $X$ of the opening, with the cells $[0, \frac12)$ and $[\frac12, 1)$. (a) $\varphi(X)$ (thin curve), its averages $\mathbb{E}[\varphi(X) \mid \mathcal{G}]$ on the cells (solid steps) and $\varphi(\mathbb{E}[X \mid \mathcal{G}])$ (dashed steps), which lie below. (b) The points $(X(\omega), X(\omega)^2)$ for $\omega$ in each cell, on the parabola, and their centres of mass (large dots), which lie above it.
:::

::: theorem thm:cexp-conditional-jensen (Conditional Jensen inequality)
Let $\varphi \colon \mathbb{R} \to \mathbb{R}$ be convex, and let $X$ and $\varphi(X)$ be integrable. Then
$$ \varphi\big(\mathbb{E}[X \mid \mathcal{G}]\big) \le \mathbb{E}[\varphi(X) \mid \mathcal{G}] \qquad \text{almost surely.} $$
:::

::: proof
For each rational $q$ let $\ell_q(x) = \varphi(q) + \varphi'_+(q)(x - q)$, where $\varphi'_+$ is the right derivative. By convexity $\ell_q \le \varphi$. Also $\varphi(x) = \sup_q \ell_q(x)$ for every $x$: take rationals $q_n \to x$ in a bounded interval. The slopes $\varphi'_+(q_n)$ are bounded there, since $\varphi'_+$ is nondecreasing, and $\varphi$ is continuous, so $\ell_{q_n}(x) \to \varphi(x)$.

By parts 1 and 2 of @thm:cexp-properties, $\ell_q(\mathbb{E}[X \mid \mathcal{G}]) = \mathbb{E}[\ell_q(X) \mid \mathcal{G}] \le \mathbb{E}[\varphi(X) \mid \mathcal{G}]$ outside a null set $N_q$. Outside the null set $\bigcup_q N_q$ this holds for all rational $q$ at once, and the supremum over $q$ gives the claim.
:::

::: lean thm:cexp-conditional-jensen
:::

The countable family of lines is the point of the proof. Each inequality between conditional expectations holds only outside its own null set, and a union of uncountably many null sets need not be null.

::: proposition prop:cexp-contraction (Contraction in $L^p$)
Let $1 \le p < \infty$ and $X \in L^p$. Then $\mathbb{E}\big[\lvert \mathbb{E}[X \mid \mathcal{G}] \rvert^p\big] \le \mathbb{E}\big[\lvert X \rvert^p\big]$. So if $X_n \to X$ in $L^p$, then $\mathbb{E}[X_n \mid \mathcal{G}] \to \mathbb{E}[X \mid \mathcal{G}]$ in $L^p$.
:::

::: proof
Apply @thm:cexp-conditional-jensen with the convex function $\lvert x \rvert^p$, and take expectations with part 3 of @thm:cexp-properties. For the second claim apply the first to $X_n - X$, with linearity.
:::

::: lean prop:cexp-contraction
:::

::: proposition prop:cexp-convergence (Conditional convergence theorems)
Let $X_n$ and $X$ be integrable.

1. Monotone convergence: if $0 \le X_n \uparrow X$, then $\mathbb{E}[X_n \mid \mathcal{G}] \uparrow \mathbb{E}[X \mid \mathcal{G}]$.
2. Fatou: if $X_n \ge 0$ and $\liminf_n X_n$ is integrable, then $\mathbb{E}[\liminf_n X_n \mid \mathcal{G}] \le \liminf_n \mathbb{E}[X_n \mid \mathcal{G}]$.
3. Dominated convergence: if $X_n \to X$ and $\lvert X_n \rvert \le W$ with $W$ integrable, then $\mathbb{E}[X_n \mid \mathcal{G}] \to \mathbb{E}[X \mid \mathcal{G}]$.

All statements hold almost surely.
:::

::: proof
1. By monotonicity the $Y_n = \mathbb{E}[X_n \mid \mathcal{G}]$ increase almost surely, and $Y_n \le Y = \mathbb{E}[X \mid \mathcal{G}]$. Their limit $Y_\infty \le Y$ is $\mathcal{G}$-measurable, and by monotone convergence $\mathbb{E}[Y_\infty \mathbf{1}_G] = \lim_n \mathbb{E}[X_n \mathbf{1}_G] = \mathbb{E}[X \mathbf{1}_G] = \mathbb{E}[Y \mathbf{1}_G]$. So $\mathbb{E}[Y - Y_\infty] = 0$ with $Y - Y_\infty \ge 0$, and $Y_\infty = Y$ almost surely.

2. Put $V_n = \inf_{m \ge n} X_m$. Then $0 \le V_n \uparrow \liminf_m X_m$, and $V_n \le X_m$ for $m \ge n$. By part 1 and monotonicity, $\mathbb{E}[\liminf_m X_m \mid \mathcal{G}] = \lim_n \mathbb{E}[V_n \mid \mathcal{G}] \le \liminf_m \mathbb{E}[X_m \mid \mathcal{G}]$.

3. Apply part 2 to $W + X_n \ge 0$ and to $W - X_n \ge 0$. This gives $\mathbb{E}[W \mid \mathcal{G}] \pm \mathbb{E}[X \mid \mathcal{G}] \le \mathbb{E}[W \mid \mathcal{G}] + \liminf_n \big(\pm \mathbb{E}[X_n \mid \mathcal{G}]\big)$. Subtract the finite value $\mathbb{E}[W \mid \mathcal{G}]$.
:::

::: lean prop:cexp-convergence
:::

::: check chk:cexp-properties
1. Let $X$ and $Z$ be independent and integrable. Find $\mathbb{E}[X + Z \mid Z]$ and $\mathbb{E}[XZ \mid Z]$.
2. Use @thm:cexp-conditional-jensen with $\varphi(x) = x^2$ to show that $\operatorname{Var}(X \mid \mathcal{G}) = \mathbb{E}[X^2 \mid \mathcal{G}] - \mathbb{E}[X \mid \mathcal{G}]^2 \ge 0$ for $X \in L^2$.
3. Find $\mathbb{E}[X \mid \mathcal{G}]$ when $\mathcal{G} = \{\emptyset, \Omega\}$, and when $\mathcal{G} = \mathcal{F}$.
:::
