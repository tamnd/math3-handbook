---
title: Abel's theorem
---

This section proves that a divisor of degree $0$ is principal exactly when its image in the Jacobian is $0$. One direction moves the divisor of $f - t$ with $t$. The other direction builds the function from paths.

## A sum over a fibre

Let $f$ be a nonconstant meromorphic function on $X$ of degree $d$, that is, a holomorphic map $f \colon X \to \mathbb{P}^1$ of degree $d$ (@prop:rsurf-meromorphic-maps, @thm:brc-degree). For $t \in \mathbb{P}^1$ let $f^*[t]$ be the divisor of the points over $t$, each with its multiplicity. It is effective of degree $d$, and $\operatorname{div} f = f^*[0] - f^*[\infty]$. When $t$ runs over $\mathbb{P}^1$, the $d$ points move on $X$ and meet at ramification points, as in @fig:ajac-trace.

::: figure fig:ajac-trace {fig=g6-ajac-trace width=0.95}
The divisors $f^*[t]$ for the function $f = \wp'$ of degree $3$ on a square torus. (a) The values $t$ run on a path in the plane, from the dot to the arrow. (b) The three points of $f^*[t]$ move on the torus, along one curve each. The dashed curve leaves the square on the right and comes back on the left. Their sum in the group of the torus is $0$ at each time.
:::

::: proposition prop:ajac-trace (The sum over a fibre is constant)
For a nonconstant meromorphic function $f$ on $X$ the point $A(f^*[t]) \in \operatorname{Jac} X$ is the same for all $t \in \mathbb{P}^1$.
:::

::: proof
Let $\Phi(t) = A(f^*[t])$.

*Continuity.* Let $t_0 \in \mathbb{P}^1$, and let $p_1, \dots, p_r$ be the points over $t_0$, with multiplicities $m_1, \dots, m_r$. By @thm:rsurf-local-normal-form there are disjoint small discs $U_i$ around $p_i$ on which $f$ is $w \mapsto w^{m_i}$ in charts around $p_i$ and $t_0$. For $t \neq t_0$ near $t_0$, the disc $U_i$ contains exactly $m_i$ points over $t$, each with multiplicity $1$. These are $\sum_i m_i = d$ points, so there are no others. As $t \to t_0$, the $m_i$ points in $U_i$ tend to $p_i$. Since $A$ is continuous, $\Phi(t) \to \sum_i m_i A(p_i) = \Phi(t_0)$.

*Holomorphy.* If $t_0$ is not a branch point, all $m_i$ are $1$, and near $t_0$ the points over $t$ are $g_1(t), \dots, g_d(t)$ with holomorphic inverses $g_i$ of $f$. So $\Phi = \sum_i A \circ g_i$ is holomorphic near $t_0$. There are finitely many branch points. Near a branch point $t_0$, the continuous map $\Phi$ has values in a small ball of $\operatorname{Jac} X$, which is a chart. In this chart $\Phi$ is a vector of $g$ continuous functions that are holomorphic for $t \neq t_0$. By @thm:laur-riemann-removable they are holomorphic at $t_0$ too.

*Lifting.* $\mathbb{P}^1$ is simply connected, and $\mathbb{C}^g \to \operatorname{Jac} X$ is a covering map. By @cor:covr-simply-connected-lift the map $\Phi$ lifts to a continuous map $\tilde\Phi \colon \mathbb{P}^1 \to \mathbb{C}^g$, which is holomorphic, since the covering map is locally biholomorphic. By @thm:rsurf-compact-constant its $g$ components are constant.
:::

So $A(\operatorname{div} f) = A(f^*[0]) - A(f^*[\infty]) = 0$. In the language of integrals, let $\gamma_1, \dots, \gamma_d$ be paths from the poles of $f$ to the zeros. Then $\sum_k \int_{\gamma_k} \omega$ is a period of $\omega$, for each $\omega \in \Omega(X)$. Abel found sums of this kind before there were Riemann surfaces.

## Functions that are almost holomorphic

For the other direction we need a function with a given divisor $D$. We first build a smooth function with the right zeros and poles, and then we correct it. This is the way of Forster [@forster1981].

::: lemma lem:ajac-weak-solution (A smooth function for a path)
Let $\gamma$ be a path on $X$ from $q$ to $p$. There is a smooth function $\psi \colon X \setminus \{p, q\} \to \mathbb{C} \setminus \{0\}$ with these properties.

1. If $p \neq q$ and $z$ is a chart at $p$ or at $q$ with the value $0$ there, then $\psi = z u$ near $p$ and $\psi = z^{-1} u$ near $q$, where $u$ is smooth and not $0$. If $p = q$, then $\psi$ extends to a smooth function without zeros on $X$.
2. The form $\bar\partial \psi / \psi$ extends to a smooth form of type $(0, 1)$ on $X$, and for each $\omega \in \Omega(X)$
$$ \int_X \frac{\bar\partial \psi}{\psi} \wedge \omega = 2 \pi i \int_\gamma \omega . $$ {#eq:ajac-weak-integral}
:::

::: proof
*A path in a disc.* Suppose that $\gamma$ lies in a chart disc $U$, which the chart maps onto $|z| < 1$. Write $p$ and $q$ also for the values of $z$, and choose $r < 1$ with $|p|, |q| < r$. For $|z| > r$ the function $\ell(z) = \operatorname{Log}(1 - p/z) - \operatorname{Log}(1 - q/z)$ is holomorphic, and $e^{\ell(z)} = (z - p)/(z - q)$. Let $\chi$ be a smooth function on $U$ with $\chi = 1$ for $|z| \leq r'$ and $\chi = 0$ for $|z| \geq r''$, where $r < r' < r'' < 1$. Put
$$ \psi = \frac{z - p}{z - q} \ \text{ for } |z| \leq r' , \qquad \psi = e^{\chi \ell} \ \text{ for } r < |z| < 1 , \qquad \psi = 1 \ \text{ outside } U . $$ {#eq:ajac-weak-psi}
The parts agree where they overlap. Property 1 is clear from the first part, where $\psi$ is meromorphic. So $\bar\partial \psi = 0$ there, and $\bar\partial\psi/\psi$ is smooth after extension by $0$ at $p$ and $q$.

Let $\omega = dF$ on $U$, with $F$ holomorphic. The form $\partial\psi/\psi \wedge \omega$ is $0$, since both factors have type $(1, 0)$. So
$$ \frac{\bar\partial \psi}{\psi} \wedge \omega = \frac{d\psi}{\psi} \wedge dF = - d\Big( F \, \frac{d\psi}{\psi} \Big) $$
on $U \setminus \{p, q\}$, since $d\psi/\psi$ is closed. Integrate over $U$ without two small discs around $p$ and $q$. The form is $0$ near the boundary of $U$, and the circles around $p$ and $q$ have the clockwise orientation as parts of the boundary. If $p \neq q$, the result is the limit of the integrals of $F \, d\psi/\psi$ over the two small counterclockwise circles. Since $d\psi/\psi = \frac{dz}{z - p} - \frac{dz}{z - q}$ there, the limit is $2 \pi i (F(p) - F(q)) = 2 \pi i \int_\gamma \omega$. If $p = q$, then $\psi = 1$, and both sides are $0$.

*A general path.* Divide $\gamma$ into paths $\gamma_1, \dots, \gamma_m$, each in a chart disc, and let $\psi$ be the product of their functions $\psi_1, \dots, \psi_m$. The points between two consecutive parts give one factor $z u$ and one factor $z^{-1} u'$ with smooth $u, u'$ that are not $0$. There $\psi$ extends to a smooth function that is not $0$. If $\gamma$ is closed, the same holds at $p = q$. The forms $\bar\partial\psi_k/\psi_k$ and the integrals add up, so property 2 holds.
:::

## The theorem

::: theorem thm:ajac-abel (Abel's theorem)
Let $D$ be a divisor of degree $0$ on a compact Riemann surface $X$. There is a meromorphic function $f$ on $X$ with $\operatorname{div} f = D$ if and only if $A(D) = 0$ in $\operatorname{Jac} X$.
:::

This is **Abel's theorem for compact Riemann surfaces**.

::: proof
*Necessity.* If $f$ is constant, then $D = 0$ and $A(D) = 0$. If not, use @prop:ajac-trace for $t = 0$ and $t = \infty$.

*Sufficiency.* Let $A(D) = 0$.

*Step 1. Paths without integrals.* Write $D = \sum_{k=1}^n (p_k - q_k)$ and choose paths $\gamma_k$ from $q_k$ to $p_k$. By @eq:ajac-chain, $\sum_k \Pi(\gamma_k) \in \Lambda$. So there is a class $c \in H_1(X, \mathbb{Z})$ with $\sum_k \Pi(\gamma_k) = \Pi(c)$. Since $X$ is connected, $- c$ is the class of a closed path $\gamma_0$. Then
$$ \sum_{k=0}^n \int_{\gamma_k} \omega = 0 \qquad \text{for all } \omega \in \Omega(X) , $$ {#eq:ajac-zero-integrals}
first for the basis $\omega_1, \dots, \omega_g$ and then for all $\omega$ by linearity.

*Step 2. A smooth solution.* Let $\psi$ be the product of the functions of @lem:ajac-weak-solution for $\gamma_0, \dots, \gamma_n$. Near a point $p$ with a chart $z$, $z(p) = 0$, it is $z^{D(p)} u$ with $u$ smooth and not $0$. The form $\eta = \bar\partial\psi/\psi$ is smooth on $X$, and by @eq:ajac-weak-integral and @eq:ajac-zero-integrals, $\int_X \eta \wedge \omega = 0$ for all $\omega \in \Omega(X)$.

*Step 3. The correction.* By @cor:hodg-dbar there is a smooth function $G$ on $X$ with $\bar\partial G = \eta$. Put $f = e^{-G} \psi$. Outside the support of $D$ this function is smooth and not $0$, and
$$ \bar\partial f = e^{-G} (\bar\partial\psi - \psi \, \bar\partial G) = 0 . $$
So $f$ is holomorphic there. Near a point $p$ of the support, $z^{-D(p)} f = e^{-G} u$ is bounded and holomorphic for $z \neq 0$, so it is holomorphic at $p$ by @thm:laur-riemann-removable. It is not $0$ at $p$. So $f$ has the order $D(p)$ at $p$, and $\operatorname{div} f = D$.
:::

Step 1 is the place where the lattice enters. The integers in $A(D) = 0$ are the coefficients of the closed path $\gamma_0$, and this path changes $\psi$ without a change of the divisor. The differential $df/f$ has simple poles with the residues $D(p)$ (@eq:sdf-residue-log), and all its periods along closed paths that avoid the poles are in $2 \pi i \mathbb{Z}$. An older proof of sufficiency starts from here: it takes a differential of the third kind with these residues (@thm:hodg-singularities) and corrects its periods with holomorphic differentials. @exr:ajac-reciprocity gives the formula that this proof needs.

::: example ex:ajac-abel-torus (Two cases)
1. On $\mathbb{P}^1$ the Jacobian is a point, and the theorem says that each divisor of degree $0$ is principal. On $\mathbb{C}/\Lambda$ it is @prop:divl-torus-classes.
2. On $y^2 = x^5 - 1$ with $w_k = (\zeta^k, 0)$ the function $y$ gives $A(w_0) + \dots + A(w_4) = 0$, as @ex:ajac-two-torsion expected. No sum over a nonempty proper subset $S$ of the five points is $0$. For if $\sum_{k \in S} A(w_k) = 0$ and $m = |S|$, then a function $f$ has the divisor $\sum_{k \in S} w_k - m \infty$. For $m \leq 2$ it lies in $L(2\infty)$. The differential $dx/y$ has the divisor $2\infty$, so $l(2\infty) = l(K) = 2$, and $1, x$ is a basis. So $f$ is a multiple of $x - c$ for some $c$. This function has a pole of order $2$, and its zeros are one ramification point twice or two points that are not ramification points. Neither is the divisor of $S$. For $m = 3, 4$ use the complement of $S$, since the sum over all five points is $0$.
:::

## The embedding

::: theorem thm:ajac-embedding (The Abel-Jacobi embedding)
Let $X$ be a compact Riemann surface of genus $g \geq 1$. The Abel-Jacobi map $A \colon X \to \operatorname{Jac} X$ is an injective holomorphic immersion, and it is a homeomorphism onto its image.
:::

::: proof
Suppose that $A(p) = A(q)$ with $p \neq q$. Then $A(p - q) = 0$, and by @thm:ajac-abel there is a function $f$ with $\operatorname{div} f = p - q$. It has one pole, of order $1$, so $X$ is biholomorphic to $\mathbb{P}^1$ by @cor:brc-simple-pole. This contradicts $g \geq 1$. So $A$ is injective. It is an immersion by @eq:ajac-derivative. An injective continuous map from a compact space to a Hausdorff space is a homeomorphism onto its image (@thm:tcpt-homeomorphism).
:::

For $g = 0$ the map $A$ is constant. For $g = 1$ both sides have the dimension $1$, and the next section draws the conclusion. For $g \geq 2$ the image is a surface inside a torus of a larger dimension.

::: check chk:ajac-abel
1. Let $X = \mathbb{C}/\Lambda$ and $f = \wp$. Verify @prop:ajac-trace for $f$ by a direct argument.
2. In Step 2 of the proof of @thm:ajac-abel, which property of $\psi$ fails if we leave out the path $\gamma_0$?
3. Let $D = 2p - 2q$ on a surface of genus $g \geq 1$ with $p \neq q$ and $A(D) = 0$. What can you say about the degree of the function $f$ of the theorem, and about $X$ if $g \geq 2$?
:::
