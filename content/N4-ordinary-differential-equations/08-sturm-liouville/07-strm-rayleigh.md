---
title: The Rayleigh quotient
---

For a symmetric matrix the smallest eigenvalue is the minimum of the Rayleigh quotient, by @thm:rayleigh. Rayleigh used the same idea for the strings and the plates of his book on sound. A guess at the shape of the lowest mode gives an upper bound for its frequency, and a good guess gives a good bound. This section proves the principle for Sturm-Liouville problems and uses it to compare problems with different coefficients.

## The quotient

For Dirichlet conditions $y(a) = y(b) = 0$ we call a function admissible when it is continuous on $[a, b]$, piecewise of class $C^1$, not $0$, and vanishes at $a$ and $b$. Its Rayleigh quotient is
$$ R[y] = \frac{\displaystyle \int_a^b \big( p \, y'^2 + q \, y^2 \big) \, dt}{\displaystyle \int_a^b w \, y^2 \, dt} . $$ {#eq:strm-rayleigh}
For an eigenfunction $\varphi$ with the eigenvalue $\lambda$, integration by parts gives $\int (p \varphi'^2 + q \varphi^2) \, dt = \int \varphi \, L \varphi \, dt = \lambda \int w \varphi^2 \, dt$, since the boundary term $p \varphi' \varphi$ vanishes at both ends. So $R[\varphi] = \lambda$. The numerator is the energy of the string with the shape $y$, and the denominator is its kinetic energy in the mode, up to the factor $\omega^2$. An admissible $y$ need not have a second derivative: the tent of @fig:strm-expansion is admissible.

::: theorem thm:strm-rayleigh (Rayleigh's principle)
Consider a regular Sturm-Liouville problem.

1. With Dirichlet conditions, $R[y] \ge \lambda_1$ for every admissible $y$, with equality exactly for the multiples of the first eigenfunction $\varphi_1$.
2. For any conditions @eq:strm-conditions, let $y \ne 0$ be of class $C^2$, meet the conditions, and satisfy $\langle y, \varphi_j \rangle_w = 0$ for $j < k$. Then $\int_a^b y \, L y \, dt \ge \lambda_k \| y \|_w^2$, with equality exactly for the multiples of $\varphi_k$.
:::

::: proof
Part 1. By @thm:strm-oscillation, $\varphi_1$ has no zero in $(a, b)$, and we may take $\varphi_1 > 0$ there. Its zeros at $a$ and $b$ are simple, so for an admissible $y$ the quotient $v = y / \varphi_1$ is bounded near the ends, and it is continuous and piecewise $C^1$ on $(a, b)$. With $y = \varphi_1 v$ we have $p y'^2 = p \varphi_1'^2 v^2 + 2 p \varphi_1 \varphi_1' v v' + p \varphi_1^2 v'^2$, and the equation $(p \varphi_1')' = (q - \lambda_1 w) \varphi_1$ gives
$$ \big( p \varphi_1 \varphi_1' v^2 \big)' = (q - \lambda_1 w) \, y^2 + p \varphi_1'^2 v^2 + 2 p \varphi_1 \varphi_1' v v' . $$
Together,
$$ p y'^2 + q y^2 = \lambda_1 w y^2 + p \varphi_1^2 v'^2 + \big( p \varphi_1 \varphi_1' v^2 \big)' . $$
Integrate over $[a + \delta, b - \delta]$. The last term gives values at the two ends, which tend to $0$ as $\delta \to 0$, since $\varphi_1 \to 0$ there while $v$ and $\varphi_1'$ stay bounded. At the corners of $y$ the function $v$ is continuous, so the contributions of the pieces cancel. Hence
$$ \int_a^b \big( p y'^2 + q y^2 \big) \, dt = \lambda_1 \int_a^b w y^2 \, dt + \int_a^b p \, \varphi_1^2 \, v'^2 \, dt \ge \lambda_1 \int_a^b w y^2 \, dt , $$
with equality exactly when $v' = 0$ on each piece, that is when $y$ is a multiple of $\varphi_1$.

Part 2. Let $c_j = \langle y, \varphi_j \rangle_w$, and let $d_j = \langle L y / w, \varphi_j \rangle_w = \int \varphi_j \, L y \, dt$. By @prop:strm-lagrange, $d_j = \int y \, L \varphi_j \, dt = \lambda_j c_j$. Parseval's identity of @thm:strm-expansion, applied to $y + L y / w$ and $y - L y / w$ and subtracted, gives
$$ \int_a^b y \, L y \, dt = \langle y, L y / w \rangle_w = \sum_j c_j d_j = \sum_{j \ge k} \lambda_j c_j^2 \ge \lambda_k \sum_{j \ge k} c_j^2 = \lambda_k \| y \|_w^2 . $$
Equality holds exactly when $c_j = 0$ for all $j$ with $\lambda_j > \lambda_k$, that is when $y = c_k \varphi_k$.
:::

For conditions other than Dirichlet the boundary term of the integration by parts does not vanish. With $p(a) y'(a) = \cot\alpha \, y(a)$ and $p(b) y'(b) = \cot\beta \, y(b)$ it gives
$$ \int_a^b y \, L y \, dt = \int_a^b \big( p y'^2 + q y^2 \big) \, dt + \cot\alpha \, y(a)^2 - \cot\beta \, y(b)^2 , $$
where a term is left out when $\alpha = 0$ or $\beta = \pi$. The Neumann conditions give no boundary term at all. Part 2 of the theorem is stated with this left side, so for such conditions the numerator of the quotient contains the two boundary terms.

## Upper bounds from test functions

Part 1 turns each admissible function into an upper bound for $\lambda_1$. For the string of @ex:strm-euler, with $\lambda_1 = 20.7923$, the shape $\sin \pi t$ of the uniform string gives $R[\sin \pi t] = 21.2242$, and the parabola $t (1 - t)$ gives
$$ R[t (1 - t)] = \frac{\int_0^1 (1 - 2t)^2 \, dt}{\int_0^1 t^2 (1 - t)^2 (1 + t)^{-2} \, dt} = \frac{1/3}{0.015567} = 21.4126 . $$
The density is larger at the left end, so the lowest mode has its maximum left of the middle, at $t = 0.45$. @fig:strm-rayleigh shows the quotient of the family $y_c = t (1 - t)(1 + c t)$, which can shift its maximum. Its minimum is $20.976$ at $c = -0.35$, within $0.9$ percent of $\lambda_1$. The error in the eigenvalue is much smaller than the error in the shape. Near $\varphi_1$, the quotient changes only by the square of the change of the function, as for a symmetric matrix.

::: figure fig:strm-rayleigh {fig=n4-strm-rayleigh width=1.0}
The Rayleigh quotient $R[y_c]$ of $y_c = t(1 - t)(1 + ct)$ for the string $-y'' = \lambda y / (1 + t)^2$ with $y(0) = y(1) = 0$, for $-0.84 \le c \le 0.66$ (solid), and the first eigenvalue $\lambda_1 = 20.792$ (dashed). Every value lies above $\lambda_1$. The minimum $20.976$ at $c = -0.35$ is less than $1$ percent above it, and $R[y_0] = 21.413$.
:::

A lower bound needs another argument. Here $w \le 1$, so $R[y] \ge \int y'^2 / \int y^2 \ge \pi^2$ for every admissible $y$, by part 1 for the uniform string $-y'' = \lambda y$ on $[0, 1]$. So $9.87 \le \lambda_1 \le 20.98$. In the same way $w \ge \frac14$ gives $\lambda_1 \le 4 \pi^2$.

## Comparison of eigenvalues

The bounds of the last paragraph are a case of a general rule. If the coefficients of two problems with Dirichlet conditions on $[a, b]$ satisfy $p \le \tilde p$, $q \le \tilde q$ and $w \ge \tilde w$, then $R[y] \le \tilde R[y]$ for each admissible $y$, and part 1 gives $\lambda_1 \le \tilde\lambda_1$. So a stiffer string, a stronger restoring force or a lighter string has a higher fundamental tone. The rule holds for all the eigenvalues, by the min-max principle of Courant [@courant1920]:
$$ \lambda_k = \min_{E} \ \max \big\{ R[y] : y \in E , \ y \ne 0 \big\} , $$ {#eq:strm-minmax}
where $E$ runs over the subspaces of dimension $k$ of the space of continuous, piecewise $C^1$ functions that vanish at $a$ and $b$. This is the form of @exr:sym-courant-fischer for operators, and it needs no knowledge of the eigenfunctions. With it, $\lambda_k \le \tilde\lambda_k$ for all $k$, and the bounds $k^2 \pi^2 \le \lambda_k \le 4 k^2 \pi^2$ for the string of @ex:strm-euler follow from $\frac14 \le w \le 1$. N7 proves @eq:strm-minmax for self-adjoint operators with a compact inverse, and N9 uses it for the eigenvalues of the Laplacian.

::: check chk:strm-rayleigh
1. Compute $R[\sin \pi t]$ for $-y'' = \lambda y$ on $[0, 1]$ with Dirichlet conditions.
2. Why is the tent $\min(t, 1 - t)$ admissible, and what is its Rayleigh quotient for $-y'' = \lambda y$?
3. A string has the density $1 \le w \le 2$ on $[0, 1]$. Give bounds for $\lambda_1$.
:::
