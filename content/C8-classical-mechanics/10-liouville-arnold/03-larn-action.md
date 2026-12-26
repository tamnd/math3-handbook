---
title: An action of $\mathbb{R}^n$
---

On a compact regular component $\mathcal{T}$ there are $n$ commuting flows. Together they are one object: the group $\mathbb{R}^n$ moves the points of $\mathcal{T}$. This step needs no symplectic form, so we state it for any manifold.

In this section and the next one, $Y$ is a connected manifold of dimension $n$. On it are complete smooth fields $X_1, \dots, X_n$ with $[X_i, X_j] = 0$ for all $i, j$, and they are linearly independent at each point. Let $g_i^s$ be the flow of $X_i$. For $\tau = (\tau_1, \dots, \tau_n) \in \mathbb{R}^n$ let
$$ g^\tau = g_1^{\tau_1} \circ g_2^{\tau_2} \circ \dots \circ g_n^{\tau_n} . $$ {#eq:larn-action}

::: proposition prop:larn-action (The action of $\mathbb{R}^n$)
The map $(\tau, x) \mapsto g^\tau(x)$ is a smooth action of the group $\mathbb{R}^n$ on $Y$: $g^0 = \mathrm{id}$ and $g^{\tau + \sigma} = g^\tau \circ g^\sigma$. For $a \in \mathbb{R}^n$ the curve $s \mapsto g^{sa}(x)$ is the integral curve of $\sum_ia_iX_i$ through $x$.
:::

::: proof
The map is smooth as a composition of smooth flows. By @thm:vff-commuting-flows the maps $g_i^s$ and $g_j^r$ commute. So we can collect the factors:
$$ g^\tau \circ g^\sigma = (g_1^{\tau_1} \circ g_1^{\sigma_1}) \circ \dots \circ (g_n^{\tau_n} \circ g_n^{\sigma_n}) = g^{\tau + \sigma} . $$
Each factor can be put first. So the derivative of $\tau \mapsto g^\tau(x)$ in the direction $e_i$ is $X_i(g^\tau(x))$, and by the chain rule $\frac{d}{ds}g^{sa}(x) = \sum_ia_iX_i(g^{sa}(x))$.
:::

::: lean prop:larn-action
:::

Fix a point $x_0 \in Y$. The orbit map is
$$ \Theta \colon \mathbb{R}^n \to Y , \qquad \Theta(\tau) = g^\tau(x_0) , \qquad d\Theta_\tau(e_i) = X_i(\Theta(\tau)) . $$ {#eq:larn-orbit-map}
Its differential carries a basis to a basis. By @thm:inverse-function in charts, $\Theta$ is a [[local-diffeomorphism|local diffeomorphism]].

::: lemma lem:larn-open-orbit (One orbit)
The action is transitive: $\Theta$ is surjective.
:::

::: lean lem:larn-open-orbit
:::

You prove this in @exr:larn-open-orbit. The idea is short. Each orbit is open, since the orbit map is a local diffeomorphism. The complement of an orbit is a union of other orbits, so it is open too. A connected manifold is not a union of two disjoint nonempty open sets.

So $\Theta$ wraps the space $\mathbb{R}^n$ around $Y$. It cannot be injective if $Y$ is compact, since then $\mathbb{R}^n$ would be [[homeomorphism|homeomorphic]] to $Y$. The next section finds out how often $\Theta$ takes each value.

::: example ex:larn-action-oscillators (Two oscillators)
Let $\mathcal{T}$ be the product of the circles $F_i = f_i > 0$ in @ex:larn-oscillators with $n = 2$. Each $g_i^s$ turns the pair $(q^i, p_i)$ and leaves the other pair. The flow of $F_i$ solves $(q^i)' = p_i$, $p_i' = -\nu_i^2q^i$, so it has the period $2\pi/\nu_i$. Hence $g^\tau(x) = x$ exactly when $\tau_1 \in \frac{2\pi}{\nu_1}\mathbb{Z}$ and $\tau_2 \in \frac{2\pi}{\nu_2}\mathbb{Z}$.
:::

::: check chk:larn-action
1. The fields $\partial_x$ and $x\,\partial_y$ on $\mathbb{R}^2$ do not commute. Compute both compositions of their flows.
2. Let $Y = \mathbb{R} \times S^1$ with the fields $\partial_x + \partial_\theta$ and $\partial_\theta$. Compute $g^\tau$ and all $\tau$ with $g^\tau(x_0) = x_0$.
3. Which part of the proof of @lem:larn-open-orbit fails for $\mathbb{R}$ acting on $\mathbb{R}^2$ by translations along the first axis?
:::
