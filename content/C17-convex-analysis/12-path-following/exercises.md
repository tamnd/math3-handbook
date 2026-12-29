---
title: Exercises
---

::: exercise exr:pfol-steps {level=1}
Take a barrier with $\nu = 100$. (a) How many short steps of @thm:pfol-short-step does the bound of the theorem require to make $t$ larger by the factor $10^6$? (b) How many steps does the factor $1 + \gamma/(\beta + \sqrt{\nu})$ of the method need for the same growth? (c) At $t = 10^4$, what does @prop:pfol-gap give for the gap?
:::

::: exercise exr:pfol-purify {level=1}
In the program of the volume, minimize $c^{\mathsf{T}} x$ with $c = (-3, -2)$. Start the purification of @thm:pfol-rounding at the point $x(10) = (2.9433, 0.9392)$ of @tbl:pfol-volume with the direction $d = (1, 0)$. Carry out every step, and check that it ends at the optimal vertex.
:::

::: exercise exr:pfol-orthant-scaling {level=1}
Let $x$ and $s$ be positive vectors in $\mathbb{R}^n$ and $\varphi(x) = - \sum_i \log x_i$. Show that $w_i = \sqrt{x_i / s_i}$ gives the unique $w > 0$ with $\varphi''(w) x = s$. Show that $x_i / w_i = w_i s_i = \sqrt{x_i s_i}$. This is the diagonal case of $W^{-1/2} X W^{-1/2} = W^{1/2} S W^{1/2}$ in the proof of @thm:pfol-nesterov-todd.
:::

::: exercise exr:pfol-description {level=2}
The interval $[0, 1]$ is the set of $x$ with $x \ge 0$, written $k$ times, and $1 - x \ge 0$. Its logarithmic barrier is $\varphi_k(x) = - k \log x - \log(1 - x)$, with $\nu = k + 1$. For the program $\min \{ x : 0 \le x \le 1 \}$, find the analytic centre and the central path $x(t)$. Show that $t \, x(t) \to k$ as $t \to \infty$. What does this say about the dependence of the path on the description of $Q$?
:::

::: exercise exr:pfol-length {level=2}
Let $x(t)$ be the central path of @def:pfol-central-path. Show that $\lVert x'(t) \rVert_{x(t)} \le \sqrt{\nu}/t$, so the length of the path from $t_0$ to $t_1$, measured in the local norms, is at most $\sqrt{\nu} \log(t_1 / t_0)$. A full Newton step for $f_t$ from $x$ has the length $\lambda_t(x)$ in the local norm at $x$. Explain why this makes a factor $1 + O(1/\sqrt{\nu})$ for $t$ in each step natural.
:::

::: exercise exr:pfol-lorentz {level=2}
Let $L = \{ (x_0, \bar x) \in \mathbb{R} \times \mathbb{R}^k : x_0 \ge \lvert \bar x \rvert \}$ and $\varphi(x) = - \log(x_0^2 - \lvert \bar x \rvert^2)$. Compute $- \varphi'(x)$ on $\operatorname{int} L$. Show that it lies in $\operatorname{int} L$, which is $\operatorname{int} L^*$ since $L$ is self-dual, and that $\langle - \varphi'(x), x \rangle = 2$. On the central path of a conic program over $L$, what is the gap?
:::

::: exercise exr:pfol-correlation {level=2}
Generalize @ex:pfol-sdp-path. Maximize $\langle J - I, X \rangle$ over $X \in \mathbb{S}^n_+$ with $x_{ii} = 1$, where $J$ is the matrix of ones. By symmetry $X(t) = (1 - x) I + x J$ and $S(t) = (1 - y) I - J$. Show that $t = x / ((1 - x)(1 + (n - 1) x))$. Find the limits $X^*$ and $S^*$, and check that they are strictly complementary.
:::

::: exercise exr:pfol-embedding {level=2}
Here is a simple form of the self-dual embedding of @sec:pfol-primal-dual. Take (P) $\min \{ c^{\mathsf{T}} x : A x = b, \ x \ge 0 \}$ and its dual (D) $\max \{ b^{\mathsf{T}} y : A^{\mathsf{T}} y + s = c, \ s \ge 0 \}$. Consider the solutions $(y, x, \tau, s, \kappa)$ of
$$ A x - b \tau = 0 , \qquad A^{\mathsf{T}} y + s - c \tau = 0 , \qquad c^{\mathsf{T}} x - b^{\mathsf{T}} y + \kappa = 0 , \qquad x, s \ge 0 , \ \tau, \kappa \ge 0 . $$

1. Show that $x^{\mathsf{T}} s + \tau \kappa = 0$ for every solution.
2. If $\tau > 0$, show that $x/\tau$ and $(y/\tau, s/\tau)$ are optimal for (P) and (D).
3. If $\kappa > 0$, show that (P) or (D) is infeasible.
4. Find all solutions for $A = c = 1$ and $b = 1$, and then for $b = -1$.
:::

::: exercise exr:pfol-geometric-mean {level=2}
For positive definite $A$ and $B$ put $A \# B = A^{1/2} (A^{-1/2} B A^{-1/2})^{1/2} A^{1/2}$. (a) Show that $Z = A \# B$ is the unique positive definite solution of $Z A^{-1} Z = B$. (b) Show that $A \# B = B \# A$. (c) Show that the scaling point of @thm:pfol-scaling-point is $W = X \# S^{-1}$, and that $A \# B = (A B)^{1/2}$ when $A$ and $B$ commute.
:::

::: exercise exr:pfol-predictor {level=2 compute=true}
Use the program of this chapter, or your own, on the program of the volume from $x(1)$. (a) Count the short steps of @thm:pfol-short-step until $t \ge 10^6$. (b) Implement the predictor and corrector steps of @sec:pfol-short-step. Follow the tangent as far as the decrement for the new $t$ stays at most $1/2$. Then make full Newton steps until it is at most $1/9$. Count the rounds and the linear systems until $t \ge 10^6$.
:::

::: exercise exr:pfol-lean {level=2 lean=true}
For a linear program in standard form, the point of the central path has $A x = b$, $A^{\mathsf{T}} y + s = c$ and $x_i s_i = 1/t$. Prove in Lean with Mathlib that the gap is $n/t$.
```lean
open Matrix in
theorem pfol_lp_gap {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) (b : Fin m → ℝ)
    (c x s : Fin n → ℝ) (y : Fin m → ℝ) (t : ℝ)
    (hx : A *ᵥ x = b) (hs : Aᵀ *ᵥ y + s = c) (hxs : ∀ i, x i * s i = 1 / t) :
    c ⬝ᵥ x - b ⬝ᵥ y = n / t
```
:::

::: exercise exr:pfol-weighted {level=3}
Let $w_1, \dots, w_n > 0$. For a linear program in standard form with both programs strictly feasible, the weighted path has feasible $x(t), s(t) > 0$ with $x_i(t) s_i(t) = w_i / t$. Assume that it exists and is bounded for $t \ge 1$. Show that it converges, and that its limit $x^*$ is the unique maximizer of $\sum_{i \in B} w_i \log x_i$ on the optimal face, with $B$ as in @thm:pfol-limit.
:::

::: exercise exr:pfol-doubling {level=3}
Take $\varphi_m(x) = - m \log x - \log(1 - x)$ on $[0, 1]$ and $c = 1$, as in @exr:pfol-description, with $\nu = m + 1$. Show that $\lambda_{(1 + u) t}(x(t)) \to u \sqrt{m}$ as $t \to \infty$. Conclude that a method which keeps $\lambda_{t^+}(x(t)) \le 1/4$ for all large $t$ needs $u \le 1/(4 \sqrt{\nu - 1})$. So for one Newton step per update of $t$, the order $1 + O(1/\sqrt{\nu})$ of the factor in @thm:pfol-short-step cannot be improved.
:::

## Talk about it

- The gap on the central path is $\nu/t$ for every program with the same barrier. Which features of the data does the method never see?
- The theory allows a factor near $1 + 1/(9\sqrt{\nu})$ for $t$, but a long-step method may multiply $t$ by $10$ and follow with several Newton steps. When is that a better use of the work?
- The path of a linear program ends at the analytic centre of the optimal face, not at a vertex. When is this an advantage, and when is it a nuisance?
- The theorems of @sec:pfol-limits use programs with huge numbers. Do you expect such programs to appear in practice?
