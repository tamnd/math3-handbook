---
title: Zeros of high multiplicity
---

In @fig:ldec-sudan the zero of $Q$ is a double one where two factors meet. Guruswami and Sudan ask for multiple zeros at all received points. Each point then costs more linear conditions, but each agreement also gives more zeros of $Q(x, f(x))$. We first define a multiple zero in two variables.

Let $F$ be a field and $Q = \sum q_{ij} x^i y^j \in F[x, y]$. The binomial theorem gives
$$ Q(x + a, y + b) = \sum_{u, v} \Bigl( \sum_{i, j} \binom{i}{u} \binom{j}{v} q_{ij} a^{i-u} b^{j-v} \Bigr) x^u y^v , $$ {#eq:ldec-shift}
where the inner sum has the terms with $i \ge u$ and $j \ge v$.

::: definition def:ldec-hasse (Hasse derivative)
For $u, v \ge 0$ the $(u, v)$-th **Hasse derivative** of $Q$ is
$$ Q^{[u,v]}(x, y) = \sum_{i \ge u, \, j \ge v} \binom{i}{u} \binom{j}{v} q_{ij} x^{i-u} y^{j-v} . $$
So $Q^{[u,v]}(a, b)$ is the coefficient of $x^u y^v$ in $Q(x + a, y + b)$.
:::

::: lean def:ldec-hasse
:::

In one variable, $g^{[u]} = \sum_i \binom{i}{u} g_i x^{i-u}$ satisfies $u! \, g^{[u]} = g^{(u)}$, the usual $u$-th derivative. If $u! = 0$ in $F$, then $g^{(u)}$ is always 0, but $g^{[u]}$ need not be. An example is $g = x^2$ over $\mathbb{F}_2$. The formal derivative (@def:sepn-formal-derivative) is $2x = 0$, and the second derivative is 0 too. But $g^{[2]} = 1$, and this shows that the root 0 has multiplicity 2 and not more.

::: definition def:ldec-multiplicity (Multiplicity at a point)
Let $Q \in F[x, y]$ with $Q \ne 0$. The **multiplicity at a point** $(a, b) \in F^2$ of $Q$ is the least total degree $u + v$ of a monomial $x^u y^v$ in $Q(x + a, y + b)$.
:::

::: lean def:ldec-multiplicity
:::

A monomial is in a polynomial if its coefficient is not 0. The multiplicity is positive exactly when $Q(a, b) = 0$. For example, $xy$ has multiplicity 2 at $(0, 0)$, multiplicity 1 at $(1, 0)$ and multiplicity 0 at $(1, 1)$. In @fig:ldec-multiplicity we see the conditions for multiplicity 3.

::: figure fig:ldec-multiplicity {fig=d5-ldec-multiplicity width=0.55}
Multiplicity at least 3 at a point. The six Hasse derivatives $Q^{[u,v]}$ with $u + v \le 2$, drawn as filled points, must vanish there. The others are free.
:::

::: proposition prop:ldec-hasse-conditions (The conditions for multiplicity r) {lean="none: needs the Hasse derivatives of polynomials in two variables, which Mathlib does not have"}
Let $Q \ne 0$ and $r \ge 1$. The multiplicity of $Q$ at $(a, b)$ is the least $u + v$ with $Q^{[u,v]}(a, b) \ne 0$. It is at least $r$ if and only if $Q^{[u,v]}(a, b) = 0$ for all $u, v \ge 0$ with $u + v < r$. These are $r(r + 1)/2$ linear conditions on the coefficients of $Q$.
:::

::: proof
By @eq:ldec-shift the coefficient of $x^u y^v$ in $Q(x + a, y + b)$ is $Q^{[u,v]}(a, b)$. This gives the first two claims. For fixed $a$ and $b$ this number is a linear function of the $q_{ij}$. For each $m$ with $0 \le m < r$ there are $m + 1$ pairs with $u + v = m$, and $1 + 2 + \dots + r = r(r + 1)/2$.
:::

::: proposition prop:ldec-composition (Multiplicity along a curve)
Let $Q \ne 0$ have multiplicity at least $r$ at $(a, b)$, and let $f \in F[x]$ with $f(a) = b$. Then $(x - a)^r$ divides $Q(x, f(x))$.
:::

::: proof
Let $c_{uv} = Q^{[u,v]}(a, b)$. In @eq:ldec-shift replace $x$ by $x - a$ and $y$ by $y - b$. This gives
$$ Q(x, y) = \sum_{u + v \ge r} c_{uv} (x - a)^u (y - b)^v . $$
Put $y = f(x)$. Since $f(a) = b$, the factor theorem (@prop:pring-factor-theorem) gives $f(x) - b = (x - a) h(x)$ for some $h \in F[x]$. So the term for $(u, v)$ is $c_{uv} h^v (x - a)^{u + v}$, and $u + v \ge r$.
:::

::: lean prop:ldec-composition
:::

So if $Q(x, f(x)) \ne 0$, then $a$ is a root of multiplicity at least $r$ (@def:pgr-multiplicity). The next theorem is the form of @prop:ldec-divides for multiplicities.

::: theorem thm:ldec-multiplicity (Many zeros give a factor)
Let $k \ge 2$ and $r \ge 1$. Let $Q \in \mathbb{F}_q[x, y]$, $Q \ne 0$, have weighted degree at most $D$ and multiplicity at least $r$ at each point $(\alpha_i, y_i)$. If $\deg f < k$ and $f(\alpha_i) = y_i$ for $t$ indices $i$ with $rt > D$, then $y - f(x)$ divides $Q(x, y)$.
:::

::: proof
Let $g(x) = Q(x, f(x))$. It has degree at most $D$, or it is 0. By @prop:ldec-composition, $(x - \alpha_i)^r$ divides $g$ for each of the $t$ indices. The points are distinct, so these $t$ powers have no common factor in pairs, and their product divides $g$. The product has degree $rt > D$. So $g = 0$, and $y - f$ divides $Q$ as in the proof of @prop:ldec-divides.
:::

::: lean thm:ldec-multiplicity
:::

What do we gain? With $r = 1$ we need about $\sqrt{2n(k - 1)}$ agreements. Multiplicity $r$ costs $nr(r + 1)/2$ conditions. So $D$ is about $\sqrt{nr(r + 1)(k - 1)}$, and $t > D/r$ agreements are enough. Their number is about $\sqrt{(1 + 1/r) \, n(k - 1)}$. For large $r$ this is near $\sqrt{n(k - 1)}$, and we save a factor $\sqrt{2}$.

::: check chk:ldec-multiplicity
1. Let $Q = y^2 - x^3$ over $\mathbb{F}_5$. Find its multiplicity at $(0, 0)$, at $(1, 1)$ and at $(1, 2)$.
2. Find $g^{[1]}$, $g^{[2]}$ and $g^{[3]}$ for $g = x^3$ over $\mathbb{F}_3$. Compare with the usual derivatives.
3. How many linear conditions does multiplicity 3 at each of 32 points give? Which row of the table in Section 13.1 has this number?
:::
