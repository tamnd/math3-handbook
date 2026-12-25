---
title: Values of a function
---

## Where a function is invertible

In this section $f$ and $g$ are functions on a locally ringed space $X$, and $\varphi$ is a morphism of spaces. The fields $\kappa(x)$ can differ from point to point, so $f$ is not a map to one field. But the question whether $f(x) = 0$ makes sense at every point.

::: proposition prop:lrs-invertible (The set where a function is invertible)
Let $X$ be a locally ringed space and $f \in \Gamma(X, \mathcal{O}_X)$. Put $X_f = \{ x \in X : f(x) \ne 0 \}$.

1. $x \in X_f$ exactly when the germ $f_x$ is a unit of $\mathcal{O}_{X,x}$.
2. $X_f$ is open, and $f|_{X_f}$ is a unit of $\mathcal{O}_X(X_f)$. An open set $U$ is contained in $X_f$ exactly when $f|_U$ is a unit of $\mathcal{O}_X(U)$.
3. $X_{fg} = X_f \cap X_g$ for $f, g \in \Gamma(X, \mathcal{O}_X)$.
4. For a morphism $\varphi : Y \to X$ of locally ringed spaces, $\varphi^{-1}(X_f) = Y_{\varphi^\flat(f)}$.
:::

::: proof
1. In a local ring the elements outside the maximal ideal are the units.
2. Let $x \in X_f$. There are an open set $W$ around $x$ and $g \in \mathcal{O}_X(W)$ with $f_x g_x = 1$, and after making $W$ smaller $f|_W \, g = 1$ on $W$. Then $f_y$ is a unit for all $y \in W$, so $W \subseteq X_f$, and $X_f$ is open. An inverse of $f$ on an open set is unique. So the inverses on these sets $W$ glue to an inverse of $f$ on $X_f$. If $U \subseteq X_f$, the restriction to $U$ is a unit. If $f|_U$ is a unit, then all its germs are units, and $U \subseteq X_f$.
3. A product in $\kappa(x)$ is nonzero exactly when both factors are nonzero.
4. By @prop:lrs-vanish, $f(\varphi(y)) \ne 0$ exactly when $\varphi^\flat(f)(y) \ne 0$.
:::

::: lean prop:lrs-invertible
:::

So a function without zeros is invertible.

If $f(x) \ne 0$ then $f_x \ne 0$, so $X_f \subseteq \operatorname{supp} f$. The two sets can differ. For the function $\max(0, x)$ on $\mathbb{R}$ the set $X_f$ is the open half-line $x > 0$, and the support is the closed half-line $x \ge 0$. Compare the two functions in @fig:lrs-value.

::: figure fig:lrs-value {fig=g13-lrs-value width=0.95}
Left: a continuous function $f$ on a line with three zeros, its value at two points, and the open set $X_f$ on which $1/f$ exists. The hollow points are not in $X_f$. Right: the function $\varepsilon$ on the double point. Its value is $0$, so $X_\varepsilon$ is empty, but its support is the point. The arrow stands for the derivative, which the value does not see.
:::

::: example ex:lrs-values (Values in different fields)
1. *Two points with different fields.* Take $X = \{s, \eta\}$ with $R = \mathbb{Z}_{(3)}$ and $K = \mathbb{Q}$. The function $5/2$ has the value $5/2 \in \mathbb{Q}$ at $\eta$ and the value $1 \in \mathbb{F}_3$ at $s$, since $5 = 2$ in $\mathbb{F}_3$. The function $f = 6$ has the value $6 \ne 0$ at $\eta$ and $0$ at $s$. So $X_f = \{\eta\}$, and the inverse $1/6$ is a function on $\{\eta\}$.
2. *Nilpotent functions.* If $f^n = 0$ for some $n$, then $f(x)^n = 0$ in each field $\kappa(x)$, so all values of $f$ are $0$ and $X_f = \varnothing$.
3. *A function with all values $0$ that is not nilpotent.* On the space with one point and the ring $\mathbb{Z}_{(3)}$, the function $3$ has the value $0$, and no power of it is $0$. For affine schemes, Chapter 2 shows that the functions with all values $0$ are the nilpotent ones.
:::

## Idempotents and connected spaces

The finite set with two points has the ring $k \times k$ with the [[idempotent-element|idempotent]] $e = (1, 0)$, which has $e^2 = e$. It is $1$ on one open piece and $0$ on the other one. On a locally ringed space every idempotent has this form.

::: proposition prop:lrs-idempotents (Idempotents are open and closed sets) {lean="none: the proof is long and is left to a later pass"}
Let $X$ be a locally ringed space. The map $e \mapsto X_e$ is a bijection from the idempotents of $\Gamma(X, \mathcal{O}_X)$ to the subsets of $X$ that are both open and closed. The inverse map sends $U$ to the function that is $1$ on $U$ and $0$ on $X \setminus U$.

So $X$ is connected and not empty exactly when $\Gamma(X, \mathcal{O}_X)$ has exactly two idempotents, $0$ and $1$, with $0 \ne 1$.
:::

::: proof
*Idempotents of a local ring.* Let $A$ be a local ring and $e \in A$ with $e^2 = e$. Then $e(1 - e) = 0$. The sum $e + (1 - e) = 1$ is a unit, so $e$ and $1 - e$ are not both in $\mathfrak{m}_A$. If $e$ is a unit, then $1 - e = 0$. If $1 - e$ is a unit, then $e = 0$. So $0$ and $1$ are the only idempotents of $A$, and they are different.

*From $e$ to an open and closed set.* Let $e \in \Gamma(X, \mathcal{O}_X)$ be idempotent. Each germ $e_x$ is an idempotent of a local ring, so it is $0$ or $1$. Hence $X_e = \{ x : e_x = 1 \}$ and $X_{1 - e} = \{ x : e_x = 0 \}$. These sets are disjoint, their union is $X$, and both are open by @prop:lrs-invertible. So $X_e$ is open and closed. All germs of $e$ on $X_e$ are $1$, so $e = 1$ there, and in the same way $e = 0$ on the complement. So $X_e$ determines $e$.

*From an open and closed set to $e$.* If $U$ is open and closed, then $U$ and $X \setminus U$ are an open cover of $X$ with empty intersection. So there is exactly one function $e$ that is $1$ on $U$ and $0$ on $X \setminus U$. It is idempotent, and $X_e = U$, since $1 \ne 0$ in each stalk.

*Connected spaces.* The idempotents $0$ and $1$ correspond to $\varnothing$ and $X$. A space is connected exactly when these are its only open and closed subsets (@prop:tcon-clopen), and they are different exactly when $X$ is not empty.
:::

::: example ex:lrs-idempotents (The parabola again)
We look at the rings of @ex:lrs-parabola.

1. In $k[x]/(x^2 - 1)$ with $1 + 1 \ne 0$, the class of $(1 + x)/2$ is an idempotent, since its square is $(1 + 2x + x^2)/4 = (2 + 2x)/4$. It has the value $1$ at $x = 1$ and $0$ at $x = -1$.
2. The ring $k[\varepsilon]$ is local, so it has only the idempotents $0$ and $1$.
3. The ring $\mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$ is a field, so it is the ring of one point, with $\kappa(x) = \mathbb{C}$. A field has the two idempotents $0$ and $1$.
:::

The local rings are needed in @prop:lrs-idempotents: the ringed space with one point and the ring $k \times k$ is connected, and its ring has four idempotents.

::: check chk:lrs-values
1. On $X = \{s, \eta\}$ with $R = \mathbb{Z}_{(5)}$ and $K = \mathbb{Q}$, find the values of $f = 7/4$ and $g = 10$ at both points, and the sets $X_f$ and $X_g$.
2. Let $X$ be a locally ringed space with one point. Which subsets $X_f$ can occur, and for which $f$?
3. How many idempotents does $\Gamma(X, \mathcal{C}_X)$ have for $X = \mathbb{R} \setminus \{0, 1\}$?
4. Why is $\operatorname{supp} e = X_e$ for an idempotent $e$?
:::
