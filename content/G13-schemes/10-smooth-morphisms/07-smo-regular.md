---
title: Smooth and regular
---

## Regular schemes

A variety over an algebraically closed field is smooth at a point if its tangent space has the right dimension (@def:tspc-smooth). There are two ways to say this for a scheme. One of them does not mention a base.

::: definition def:smo-regular (Regular scheme)
A locally Noetherian scheme $X$ is *regular* at a point $x$ if $\mathcal{O}_{X,x}$ is a regular local ring (@def:rlr-regular-local). It is a **regular scheme** if it is regular at each point.
:::

::: lean def:smo-regular
:::

So $\operatorname{Spec} A$ is regular exactly when $A$ is a regular ring (@def:rlr-regular-ring). By a theorem of Serre the closed points are enough on a Noetherian scheme. A7 states this theorem without proof (@sec:rlr-regular-rings), and we do not use it.

The schemes $\operatorname{Spec}\mathbb{Z}$, $\mathbb{A}^n_{\mathbb{Z}}$ and $\mathbb{A}^n_k$ are regular (@prop:rlr-polynomial). Regular is a property of the scheme $X$. Smooth is a property of a morphism $X \to S$. Over a field we can compare them, with the number $\operatorname{rk}_x\Omega_{X/k} = \dim_{\kappa(x)}\Omega_{X/k} \otimes \kappa(x)$.

::: theorem thm:smo-regular (Smooth and regular over a field) {lean="none: the proof is long and is left to a later pass"}
Let $X$ be a scheme that is locally of finite type over a field $k$, and let $x \in X$.

1. We have
$$ \dim\mathcal{O}_{X,x} + \operatorname{trdeg}_k\kappa(x) \le \operatorname{rk}_x\Omega_{X/k} . $$ {#eq:smo-jacobian-criterion}
Equality holds exactly when $X$ is smooth over $k$ at $x$. Then both sides are the relative dimension at $x$.
2. If $X$ is smooth over $k$ at $x$, then $X$ is regular at $x$.
3. If $k$ is perfect and $X$ is regular at $x$, then $X$ is smooth over $k$ at $x$.
:::

::: proof
We may take $X = \operatorname{Spec} P/J$ with $P = k[x_1, \dots, x_n]$. Let $\mathfrak{q} \supseteq J$ be the prime of $x$ in $P$, and let $R = P_{\mathfrak{q}}$ with the maximal ideal $\mathfrak{m}$ and $\kappa = \kappa(x)$. The ring $R$ is regular (@prop:rlr-polynomial). Its dimension is $n - \operatorname{trdeg}_k\kappa$ (@prop:mph-dimension). For $f \in \mathfrak{m}$ let $D(f) \in \kappa^n$ be the vector of the values of $\partial f/\partial x_i$ at $x$. The product rule shows that $D$ is $0$ on $\mathfrak{m}^2$, and that $D : \mathfrak{m}/\mathfrak{m}^2 \to \kappa^n$ is $\kappa$-linear.

*Part 1.* Let $\rho$ be the dimension of the span of all $D(f)$ with $f \in J$. By @prop:smo-jacobian, $\operatorname{rk}_x\Omega_{X/k} = n - \rho$. Choose $f_1, \dots, f_\rho \in J$ such that the vectors $D(f_i)$ are linearly independent. Then the classes of the $f_i$ in $\mathfrak{m}/\mathfrak{m}^2$ are linearly independent too. By @prop:rlr-quotient the ring $R' = R/(f_1, \dots, f_\rho)$ is regular of dimension $n - \operatorname{trdeg}_k\kappa - \rho$. The ring $\mathcal{O}_{X,x} = R/JR$ is a quotient of $R'$. This proves the inequality.

Suppose that equality holds. The ring $R'$ is a domain (@thm:rlr-domain), and a proper quotient of a local domain of finite dimension has a smaller dimension. So $\mathcal{O}_{X,x} = R'$, that is, $JR = (f_1, \dots, f_\rho)R$. As $J$ is finitely generated, $J$ and $(f_1, \dots, f_\rho)$ agree after we invert some $h \in P \setminus \mathfrak{q}$. Near $x$ the scheme $X$ is therefore an open piece of $\operatorname{Spec} P/(f_1, \dots, f_\rho)$, and some $\rho \times \rho$ minor is not $0$ at $x$. By @lem:smo-minor, $X$ is smooth at $x$ of relative dimension $n - \rho$.

Conversely, let $X$ be smooth at $x$. Then we may take a standard presentation, $J = (f_1, \dots, f_r)$, with an $r \times r$ minor that is not $0$ at $x$. So $\rho = r$, the elements $f_1, \dots, f_r$ satisfy the choice above, and $\mathcal{O}_{X,x} = R'$. Hence equality holds.

*Part 2.* In the last step $\mathcal{O}_{X,x} = R'$ is regular.

*Part 3.* We apply @eq:smo-second to $k \to \mathcal{O}_{X,x} \to \kappa$, and write $\mathfrak{m}_x$ for the maximal ideal of $\mathcal{O}_{X,x}$. The sequence $\mathfrak{m}_x/\mathfrak{m}_x^2 \to \kappa \otimes \Omega_{X/k} \to \Omega_{\kappa/k} \to 0$ is exact. The first space has the dimension $\dim\mathcal{O}_{X,x}$, since $X$ is regular at $x$. The last one has the dimension $\operatorname{trdeg}_k\kappa$ by @prop:smo-fields, since $k$ is perfect. So $\operatorname{rk}_x\Omega_{X/k} \le \dim\mathcal{O}_{X,x} + \operatorname{trdeg}_k\kappa$. With part 1 we have equality, and $X$ is smooth at $x$.
:::

Part 1 is the Jacobian criterion over any field, at any point. Let $k$ be algebraically closed and $X$ a variety with a closed point $p$. Then $\kappa(p) = k$, and $\Omega_{X/k} \otimes \kappa(p)$ is the dual of $T_pX$, by @eq:smo-universal with $M = \kappa(p)$ and @thm:tspc-cotangent. So $X$ is smooth at $p$ in the sense of this chapter exactly when $\dim T_pX = \dim\mathcal{O}_{X,p}$. This is @def:tspc-smooth.

## Regular and not smooth

::: example ex:smo-regular-not-smooth (Two schemes over $\mathbb{F}_p(t)$)
Let $k = \mathbb{F}_p(t)$. The polynomial $x^p - t$ is irreducible over $k$ (A5, @ex:sepn-xp-t).

1. Let $X = \operatorname{Spec} k[x]/(x^p - t)$. This is the spectrum of the field $K = k(t^{1/p})$, so $X$ is regular of dimension $0$. But $\Omega_{X/k} = K\,dx$ has the rank $1$. So $X$ is not smooth over $k$.
2. Let $p$ be odd and $X = \operatorname{Spec} k[x, y]/(f)$ with $f = y^2 - x^p + t$. This polynomial in $y$ is irreducible by Eisenstein's criterion with the prime element $x^p - t$ of $k[x]$, so $X$ is integral. The derivatives of $f$ are $0$ and $2y$. So $X$ is smooth at each point with $y \neq 0$, also at its generic point, and it is regular there. For $y = 0$ we have $x^p = t$. This is one closed point $z$ with $\kappa(z) = k(t^{1/p})$. There $\operatorname{rk}_z\Omega_{X/k} = 2$, and $X$ has dimension $1$. So $X$ is not smooth at $z$.

    Let $R$ be the local ring of the plane at $z$. Its maximal ideal $\mathfrak{m}$ is generated by $y$ and $x^p - t$, and $\dim R = 2$. So these two elements are a basis of $\mathfrak{m}/\mathfrak{m}^2$. We have $f = y^2 - (x^p - t) \notin \mathfrak{m}^2$. By @cor:rlr-hypersurface the ring $\mathcal{O}_{X,z} = R/(f)$ is regular. So $X$ is regular at each point.
:::

The base field is the reason. Over $k' = k(s)$ with $s^p = t$ the first scheme becomes $(x - s)^p = 0$, and the second one becomes $y^2 = (x - s)^p$. The first one is not reduced, and the second one has a singular point at $(s, 0)$. Smooth survives each base change (@prop:smo-permanence), and regular does not. @fig:smo-regular compares four cases.

::: figure fig:smo-regular {fig=g13-smo-regular width=0.95}
Four schemes over a perfect field and over $\mathbb{F}_p(t)$, with $p$ odd. The columns say whether the scheme is regular, whether it is smooth, and what it becomes over the algebraic closure of the base field.
:::

In both examples take $t$ as a coordinate over $\mathbb{F}_p$ instead. The first one gives the line with the coordinate $x$, and $t = x^p$. In the second one the equation $t = x^p - y^2$ describes the affine plane with the coordinates $x$ and $y$, which is smooth over $\mathbb{F}_p$. But the projection to the $t$-line is smooth at no point of the curve $y = 0$, and this curve is mapped onto the $t$-line. In characteristic $0$ this cannot happen for a map from a smooth variety (G7, @thm:tspc-generic-smooth).

::: check chk:smo-regular
1. Is $\operatorname{Spec}\mathbb{Z}[x]/(x^2 - 5)$ regular at the point over $2$? Is it smooth over $\mathbb{Z}$ there?
2. Let $X$ be smooth over $k$. Show that $X$ is reduced, and that $X$ is integral if it is also connected and Noetherian. Use @thm:rlr-domain.
3. Let $k = \mathbb{F}_2(t)$. At which point is the curve $y^2 = x^3 + tx$ not smooth over $k$? Show that it is regular there.
4. Where does the proof of part 3 of @thm:smo-regular fail for $x^p = t$?
:::
