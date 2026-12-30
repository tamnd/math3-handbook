---
title: Existence by projection
---

N6 obtained $\mathbb{E}[X \mid \mathcal{G}]$ from the theorem of Radon and Nikodym. For a variable with a finite second moment there is a shorter way, which also explains the name "best guess": project $X$ on the variables that the information determines. Then monotone limits reach every integrable $X$.

## The space of the known variables

Let $L^2 = L^2(\Omega, \mathcal{F}, \mathbb{P})$, with the inner product $\langle X, Z \rangle = \mathbb{E}[XZ]$. It is a Hilbert space by the theorem of Riesz and Fischer (N6, @thm:lsp-riesz-fischer). Let $L^2(\mathcal{G})$ be the set of the classes in $L^2$ that contain a $\mathcal{G}$-measurable variable. It is a subspace, and it is closed. Let $Z_n \in L^2(\mathcal{G})$ be $\mathcal{G}$-measurable and converge to $Z$ in $L^2$. Then $Z_n \to Z$ in probability, and a subsequence converges almost surely (@prop:pexp-subsequence). The variable $Z' = \limsup_k Z_{n_k}$, set to $0$ where it is infinite, is $\mathcal{G}$-measurable and equal to $Z$ almost surely. So the class of $Z$ lies in $L^2(\mathcal{G})$.

In the opening example $L^2(\mathcal{G}_k)$ is the space of the step functions on the $2^k$ dyadic intervals, of dimension $2^k$. The average on each interval is the orthogonal projection on this space. P1 drew the same picture for $\sigma(Z)$ in @fig:ce-projection.

::: theorem thm:cexp-l2-projection (Conditional expectation as a projection)
Let $X \in L^2$, and let $Y$ be the orthogonal projection of $X$ on $L^2(\mathcal{G})$. Then $Y$ is a version of $\mathbb{E}[X \mid \mathcal{G}]$.
:::

::: proof
By the projection theorem (N6, @thm:lsp-projection, part 3), $Y \in L^2(\mathcal{G})$, so we may take $Y$ to be $\mathcal{G}$-measurable, and $X - Y$ is orthogonal to $L^2(\mathcal{G})$. For $G \in \mathcal{G}$ the indicator $\mathbf{1}_G$ lies in $L^2(\mathcal{G})$, so $\mathbb{E}[(X - Y) \mathbf{1}_G] = 0$, which is @eq:cexp-defining. Finally $Y \in L^2 \subseteq L^1$, since $\mathbb{E}\lvert Y \rvert \le (\mathbb{E}[Y^2])^{1/2}$.
:::

::: lean thm:cexp-l2-projection
:::

The projection theorem also says that $Y$ is the nearest point of $L^2(\mathcal{G})$ to $X$. In the language of guesses:

::: proposition prop:cexp-best-predictor (The best guess in mean square)
Let $X \in L^2$. For each $\mathcal{G}$-measurable $Z$ with $\mathbb{E}[Z^2] < \infty$,
$$ \mathbb{E}\big[(X - Z)^2\big] = \mathbb{E}\big[(X - \mathbb{E}[X \mid \mathcal{G}])^2\big] + \mathbb{E}\big[(\mathbb{E}[X \mid \mathcal{G}] - Z)^2\big] . $$
So $\mathbb{E}[X \mid \mathcal{G}]$ has the smallest mean square error among such $Z$, and it is the only one, up to a null set.
:::

::: proof
Let $Y = \mathbb{E}[X \mid \mathcal{G}]$. Then $X - Y$ is orthogonal to $Y - Z \in L^2(\mathcal{G})$, and the formula is Pythagoras for $X - Z = (X - Y) + (Y - Z)$. The last term is $0$ only if $Z = Y$ almost surely.
:::

::: lean prop:cexp-best-predictor
:::

For $\mathcal{G} = \sigma(W)$ this is P1, @thm:best-predictor. The table of the opening gives the smallest errors for the σ-algebras $\mathcal{G}_k$. As $\mathcal{G}_k$ grows, $L^2(\mathcal{G}_k)$ grows, so the error can only fall.

## Integrable variables

::: theorem thm:cexp-existence-l1 (Existence for integrable variables)
Let $X$ be integrable. Then $\mathbb{E}[X \mid \mathcal{G}]$ exists. If $X \ge 0$, then $\mathbb{E}[X \mid \mathcal{G}] \ge 0$ almost surely.
:::

::: proof
First let $X \in L^2$ with $X \ge 0$, and let $Y$ be the projection. The set $G = \{Y < 0\}$ is in $\mathcal{G}$, and $\mathbb{E}[Y \mathbf{1}_G] = \mathbb{E}[X \mathbf{1}_G] \ge 0$. A variable that is negative on $G$ has a negative integral over $G$ unless $\mathbb{P}(G) = 0$. So $Y \ge 0$ almost surely. Applied to differences, the projection keeps the order: if $X \le X'$ in $L^2$, then $Y \le Y'$ almost surely.

Next let $X \ge 0$ be integrable. The variables $X_n = \min(X, n)$ are bounded, so they lie in $L^2$, and they increase to $X$. Let $Y_n$ be their projections. By the first step $0 \le Y_1 \le Y_2 \le \cdots$ outside a null set $N$. Put $Y = \lim_n Y_n$ outside $N$ and $Y = 0$ on $N$. Since $N \in \mathcal{G}$, the variable $Y$ is $\mathcal{G}$-measurable. For $G \in \mathcal{G}$, the monotone convergence theorem (N6, @thm:mct-monotone), used twice, gives
$$ \mathbb{E}[Y \mathbf{1}_G] = \lim_n \mathbb{E}[Y_n \mathbf{1}_G] = \lim_n \mathbb{E}[X_n \mathbf{1}_G] = \mathbb{E}[X \mathbf{1}_G] . $$
With $G = \Omega$ this shows $\mathbb{E}[Y] = \mathbb{E}[X] < \infty$. So $Y$ is integrable, and $Y$ is a version of $\mathbb{E}[X \mid \mathcal{G}]$.

For a general integrable $X$, write $X = X^+ - X^-$ and put $Y = \mathbb{E}[X^+ \mid \mathcal{G}] - \mathbb{E}[X^- \mid \mathcal{G}]$. Both terms satisfy @eq:cexp-defining, so the difference does too.
:::

::: lean thm:cexp-existence-l1
:::

This proof uses only the projection theorem and monotone limits. It is a second proof of N6, @thm:radn-conditional-exists for probabilities, and of P1, @thm:conditional-expectation-exists. John von Neumann ran the argument the other way, and obtained the theorem of Radon and Nikodym from a projection in $L^2$.

::: check chk:cexp-projection
1. Let $\mathcal{G}$ be generated by one event $A$ with $0 < \mathbb{P}(A) < 1$. Find an orthonormal basis of $L^2(\mathcal{G})$, and write the projection of $X$ in this basis.
2. Use @prop:cexp-best-predictor to show $\mathbb{E}\big[\mathbb{E}[X \mid \mathcal{G}]^2\big] \le \mathbb{E}[X^2]$ for $X \in L^2$.
3. In the proof of @thm:cexp-existence-l1, why is the null set $N$ in $\mathcal{G}$?
:::
