---
title: Exercises
---

::: exercise exr:nest-t-values {level=1}
Compute $t_1, \dots, t_5$ of @eq:nest-agd from $t_0 = 1$ to four digits, and the momenta $(t_k - 1)/t_{k+1}$ for $k = 0, \dots, 4$. Compare them with $(k + 2)/2$ and with $k/(k + 3)$. Which steps of the method are steps of gradient descent?
:::

::: exercise exr:nest-t-lower {level=1}
Show that $t_k \ge (k + 2)/2$ for all $k$, from $\sqrt{1 + 4t^2} \ge 2t$. With @thm:nest-convex-rate, find a $k$ that makes $f(x_k) - f^* \le 10^{-6} L \lVert x_0 - x^* \rVert^2$. How many steps does the bound of @thm:gdes-convex-rate need for the same accuracy?
:::

::: exercise exr:nest-heavy-ball-step {level=1}
Let $f(x) = x^2$ on $\mathbb{R}$. Run five steps of the heavy ball @eq:nest-heavy-ball with $\alpha = \frac14$, $\beta = \frac12$ and $x_0 = x_{-1} = 1$, and three steps of gradient descent with the step $\frac14$. Find the roots of @eq:nest-char for this $f$. Does the momentum help here? Explain with $\kappa$.
:::

::: exercise exr:nest-heavy-ball-roots {level=2}
Let $f(x) = \frac{\lambda}{2} x^2$ with $\lambda > 0$, and let $0 \le \beta < 1$ and $\alpha > 0$. Show that the heavy ball converges to $0$ from every start if and only if $0 < \alpha \lambda < 2(1 + \beta)$. For which $\alpha \lambda$ are the roots of @eq:nest-char complex, and what is then their modulus?
:::

::: exercise exr:nest-heavy-ball-optimal {level=2}
Find the parameters @eq:nest-heavy-ball-parameters from two conditions: at $\lambda = \mu$ the polynomial @eq:nest-char has a double root $\sqrt\beta$, and at $\lambda = L$ a double root $-\sqrt\beta$. Show that they are the limits of the parameters of @eq:nest-chebyshev-step.
:::

::: exercise exr:nest-one-variable {level=2}
Run @alg:nest-agd-strong on $f(x) = \frac12 x^2$ from $x_0 = 1$, with $\mu = 1$ and some $L \ge 1$. Let $\kappa = L$ and $s = \sqrt\kappa$.

1. Show that $x_{k+1} = \theta(1 + \beta) x_k - \theta \beta x_{k-1}$ with $\theta = 1 - 1/\kappa$ and $\beta = (s - 1)/(s + 1)$.
2. Show that the characteristic polynomial has the double root $1 - 1/s$, and that $x_k = (1 + k/s)(1 - 1/s)^k$.
3. For $\kappa = 100$, find the least $k$ with $f(x_k) < 10^{-6}$. Why is it the count $84$ on @eq:gdes-valley from $(1, 1)$?
:::

::: exercise exr:nest-t-identity {level=2}
Prove @eq:nest-t-identity from the definition of $t_{k+1}$. Then show that $t_{k+1} - t_k \to \frac12$, that $t_k / k \to \frac12$, and that the momentum $m_k = (t_k - 1)/t_{k+1}$ satisfies $k(1 - m_k) \to 3$. Compare with the momentum $k/(k + 3)$.
:::

::: exercise exr:nest-worst-smooth {level=2}
Prove part 2 of @prop:nest-worst-function: the worst function $f_n$ of @eq:nest-worst is convex and L-smooth.
:::

::: exercise exr:nest-chebyshev-steps {level=2}
Let $\lambda_1 < \dots < \lambda_k$ be the roots of $c_k$ in @eq:nest-chebyshev. Show that $k$ gradient steps with the steps $1/\lambda_1, \dots, 1/\lambda_k$, in any order, give the polynomial $c_k$. For $\mu = 1$, $L = 100$ and $k = 8$, find the largest step and the factor by which that step multiplies the error component of $\lambda = L$. Why does the order of the steps matter in floating point arithmetic?
:::

::: exercise exr:nest-heavy-ball-proof {level=3}
Prove @thm:nest-heavy-ball-quadratic: show that every eigenvalue of $T$ has the modulus $\sqrt\beta$, and derive the bound with $C_\varepsilon$ from Gelfand's formula. Then show that the $\varepsilon$ cannot be dropped when $L$ is an eigenvalue of $A$: find the error component of $\lambda = L$ in closed form.
:::

::: exercise exr:nest-lower-convex-proof {level=3}
Prove @thm:nest-lower-convex with the function $f_{2k+1}$ of @eq:nest-worst, shifted to $x_0$. Fill in the algebra of the three steps of the proof: the zeros of $x_k - x_0$, the value $f(x_k)$, and the comparison with $\lVert x_0 - x^* \rVert^2$.
:::

::: exercise exr:nest-convex-rate-proof {level=3}
Write out steps 1 and 3 of the proof of @prop:nest-lyapunov in full, including the bound on $E_1$. Then let $(t_k)$ be any sequence with $t_0 = 1$, $t_k \ge 1$ and $t_{k+1}^2 - t_{k+1} \le t_k^2$, used in @eq:nest-agd in place of the sequence of the method. Prove that $f(x_k) - f^* \le L \lVert x_0 - x^* \rVert^2 / (2 t_{k-1}^2)$. Show that $t_k = (k + 2)/2$ is such a sequence, with the momentum $k/(k + 3)$, and that it gives the same bound as @thm:nest-convex-rate.
:::

::: exercise exr:nest-strong-rate-proof {level=3}
Complete the proof of @thm:nest-strong-rate.

1. Derive @eq:nest-strong-identities from @eq:nest-agd-strong and @eq:nest-strong-energy.
2. Prove the identity for $\lVert (1 - q) a + q b \rVert^2$ used in step 2 of the proof.
3. Write out steps 2 and 3 of the proof, and check that the values $f(y_k)$ and the terms in $\lVert y_k - x^* \rVert^2$ cancel in the sum.
4. Show that $\Phi_0 \le 2 \bigl( f(x_0) - f^* \bigr)$, so $\sqrt\kappa \log \bigl( 2(f(x_0) - f^*)/\varepsilon \bigr)$ steps suffice. Compare this count with the count $84$ on @eq:gdes-valley for $\kappa = 100$ and $\varepsilon = 10^{-6}$.
:::

::: exercise exr:nest-nesterov-1983 {level=4 source=nesterov1983}
Y. Nesterov's method of 1983 does not need $L$. At step $k$ it tries the steps $h_{k-1}, h_{k-1}/2, h_{k-1}/4, \dots$ from $y_k$ and accepts the first $h$ with $f(y_k - h g) \le f(y_k) - \frac{h}{2} \lVert g \rVert^2$, where $g = \nabla f(y_k)$.

1. Show that the accepted steps do not increase and that $h_k \ge \min(h_{-1}, 1/(2L))$.
2. Repeat the proof of @prop:nest-lyapunov with $1/L$ replaced by $h_k$ and $E_k = 2 h_{k-1} t_{k-1}^2 v_k + \lVert u_k \rVert^2$. Where is it needed that the steps do not increase?
3. Deduce that $f(x_k) - f^* \le 4L \lVert x_0 - x^* \rVert^2/(k + 1)^2$ when $h_{-1} \ge 1/(2L)$. Bound the extra function values that the search costs.
:::

::: exercise exr:nest-polyak-1964 {level=4 source=polyak1964}
B. Polyak proved a local rate of the heavy ball in 1964. Let $f$ be twice continuously differentiable near a minimizer $x^*$, with the eigenvalues of $\nabla^2 f(x^*)$ in $[\mu, L]$ and $\mu > 0$.

1. Write the heavy ball as a map of the pair $(x_k, x_{k-1})$, and find its derivative at $(x^*, x^*)$.
2. Show that with @eq:nest-heavy-ball-parameters the iterates converge to $x^*$ from every start close enough to $x^*$, with $\lVert x_k - x^* \rVert \le C (r + \varepsilon)^k$ and $r = (\sqrt\kappa - 1)/(\sqrt\kappa + 1)$.
3. With $\alpha = h^2$ and $\beta = 1 - ah$ as in @eq:nest-heavy-ball-ode, find the friction $a$ of the best parameters. Compare it with the friction that damps the motion $\ddot x + a \dot x + \mu x = 0$ the fastest.
:::

::: exercise exr:nest-counts-kappa {level=2 compute=true}
On @eq:gdes-valley from $(1, 1)$, count the steps to bring $f$ below $10^{-6}$ for $\kappa = 10$, $100$, $1000$ and $10^4$, with gradient descent with the step $1/L$ and with @alg:nest-agd-strong. Divide the counts by $\kappa$ and by $\sqrt\kappa$. Explain the limits of these ratios with @exr:nest-one-variable.
:::

::: exercise exr:nest-logistic-restart {level=2 compute=true}
Take $m = 1000$ samples $a_i \in \mathbb{R}^{20}$ and a vector $w_0$, all with standard normal entries, and the labels $b_i = \operatorname{sign}(a_i^{\mathsf T} w_0 + 0.5 \, \xi_i)$ with standard normal noise $\xi_i$. Minimize
$$ f(w) = \frac1m \sum_{i=1}^m \log \bigl( 1 + e^{-b_i a_i^{\mathsf T} w} \bigr) + \frac{10^{-3}}{2} \lVert w \rVert^2 , $$
from $w = 0$ with $L = \lVert A \rVert^2/(4m) + 10^{-3}$, where $A$ is the matrix with the rows $a_i^{\mathsf T}$. Compare gradient descent, @eq:nest-agd and @alg:nest-restart. Count the steps to $f - f^* < 10^{-4}$, $10^{-8}$ and $10^{-12}$, and explain the ripples of the plain method.
:::

::: exercise exr:nest-lean-t-sequence {level=2 lean=true}
The step $t \mapsto (1 + \sqrt{1 + 4t^2})/2$ of @eq:nest-agd satisfies @eq:nest-t-identity. Prove it in Lean with `Real.sq_sqrt` and `nlinarith`.

```lean
import Mathlib

theorem nest_t_sequence (t : ℝ) :
    ((1 + Real.sqrt (1 + 4 * t ^ 2)) / 2) ^ 2
      - (1 + Real.sqrt (1 + 4 * t ^ 2)) / 2 = t ^ 2 := by
  sorry
```
:::

::: lean exr:nest-lean-t-sequence
:::
