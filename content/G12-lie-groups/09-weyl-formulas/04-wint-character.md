---
title: The Weyl character formula
---

The character of $V_m$ on the torus of $SU(2)$ is $\frac{\sin(m+1)t}{\sin t}$. Both the numerator and the denominator are odd functions of $t$: the element $w \ne e$ of $W$ changes their sign. This is the pattern for all groups.

## Alternating sums

For $\nu \in \rho + X^*(T)$ let
$$ A_\nu = \sum_{w \in W} \det(w)\, e^{w\nu} . $$ {#eq:wint-alternating}
If $\rho$ is not in $X^*(T)$, then $e^\nu$ is not a function on $T$. We regard $e^\nu$ and $A_\nu$ as functions on $\mathfrak{t}$, $e^\nu(H) = e^{\nu(H)}$. But for $\nu = \mu + \rho$ and $\nu' = \mu' + \rho$ with $\mu, \mu' \in X^*(T)$ the functions
$$ e^{-\rho}A_\nu = \sum_{w \in W} \det(w)\, e^{w\mu + (w\rho - \rho)} , \qquad A_\nu\overline{A_{\nu'}} = \sum_{w, w' \in W} \det(ww')\, e^{w\nu - w'\nu'} $$ {#eq:wint-descend}
contain only weights in $X^*(T)$, because $w\rho - \rho \in \mathbb{Z}\Phi$. So they are functions on $T$. By @lem:wint-denominator
$$ e^{-\rho}A_\rho = \prod_{\alpha \in \Phi^+} (1 - e^{-\alpha}) , \qquad |A_\rho|^2 = J . $$ {#eq:wint-a-rho}
So $A_\rho$ is not $0$ at the regular elements. For $H \in \mathfrak{t}$ and $w \in W$ we have $A_\nu(wH) = \det(w)A_\nu(H)$. We call a function with this property alternating.

::: lemma lem:wint-alternating (Orthogonal alternating sums) {lean="none: the statement uses the alternating sums over the Weyl group, which this library has not defined yet"}
Let $\nu, \nu' \in \rho + X^*(T)$ have positive values on all $\alpha_i^\vee$.

1. The mean of $A_\nu\overline{A_{\nu'}}$ over $T$ is $|W|$ if $\nu = \nu'$, and $0$ otherwise.
2. Let $f = \sum_\kappa c_\kappa e^\kappa$ be a finite sum over $\kappa \in \rho + X^*(T)$, and suppose that $f$ is alternating. Then $f = \sum_\nu c_\nu A_\nu$, where $\nu$ runs through the elements of $\rho + X^*(T)$ with positive values on all $\alpha_i^\vee$.
:::

::: proof
*Part 1.* In @eq:wint-descend the mean of $e^{w\nu - w'\nu'}$ is $1$ if $w\nu = w'\nu'$ and $0$ otherwise. By @lem:wint-dominant $w\nu = w'\nu'$ holds only for $\nu = \nu'$ and $w = w'$. (The proofs there hold for the points of $\rho + X^*(T)$ too.) So for $\nu = \nu'$ the mean is $\sum_w \det(w)^2 = |W|$.

*Part 2.* The coefficients $c_\kappa$ are determined by $f$: multiply by $e^{-\rho}$ and use that different weights are orthogonal functions on $T$. From $f(w^{-1}H) = \det(w)f(H)$ we get $c_{w^{-1}\kappa} = \det(w)c_\kappa$. If $\kappa(\alpha^\vee) = 0$ for a root $\alpha$, then $s_\alpha\kappa = \kappa$, so $c_\kappa = -c_\kappa = 0$. Every other $\kappa$ is $w\nu$ for one $w$ and one $\nu$ as in the lemma, and then $c_\kappa = \det(w)c_\nu$. The sum of these terms over $w$ is $c_\nu A_\nu$.
:::

## The formula

::: theorem thm:wint-character-formula (Weyl character formula) {lean="none: the proof needs the Weyl integration formula, which this library has not stated yet"}
Let $V$ be an irreducible representation of a compact connected Lie group $G$. There is exactly one weight $\lambda$ of $V$ such that $\mu \le \lambda$ for all weights $\mu$ of $V$. It is dominant and has the multiplicity $1$. On the regular elements of $T$
$$ \chi_V = \frac{A_{\lambda + \rho}}{A_\rho} = \frac{\sum_{w \in W} \det(w)\, e^{w(\lambda + \rho)}}{\sum_{w \in W} \det(w)\, e^{w\rho}} . $$ {#eq:wint-character-formula}
:::

We call $\lambda$ the [[highest-weight-module|highest weight]] of $V$.

::: proof
*One term.* Put $f = \chi_VA_\rho$. By @eq:wint-character-sum this is a finite sum of $e^\kappa$ with $\kappa \in \rho + X^*(T)$ and with whole coefficients. As $W$ keeps $\chi_V$, the function $f$ is alternating. So $f = \sum_\nu c_\nu A_\nu$ with integers $c_\nu$, as in @lem:wint-alternating. Now we integrate. The mean of $|\chi_V|^2$ over $G$ is $1$ (@cor:pewe-characters), so by @eq:wint-class and @eq:wint-a-rho
$$ 1 = \frac{1}{|W|}\int_T |\chi_V|^2|A_\rho|^2 \, dt = \frac{1}{|W|}\int_T |f|^2 \, dt = \sum_\nu c_\nu^2 . $$ {#eq:wint-one-term}
A sum of squares of integers is $1$ only if one of them is $\pm1$ and all others are $0$. So $f = \pm A_{\lambda + \rho}$ for one $\lambda \in X^*(T)$, and $\lambda$ is dominant by @lem:wint-dominant.

*The highest term.* Let $\mu$ be a weight of $V$ that is maximal in the order. Such a weight is dominant: if $\mu(\alpha_i^\vee)$ were negative, then the weight $s_i\mu = \mu - \mu(\alpha_i^\vee)\alpha_i$ of $V$ would be larger. We look for the coefficient of $e^{\mu + \rho}$ in $f$. A product $e^\kappa e^{w\rho}$ gives this term if $\kappa = \mu + (\rho - w\rho)$. By the proof of @lem:wint-dominant, for $\rho$ in the place of $\lambda$, we have $\rho - w\rho \ge 0$. So $\kappa \ge \mu$, hence $\kappa = \mu$ and $w\rho = \rho$, which means $w = e$. The coefficient is $\dim V_\mu > 0$. In $\pm A_{\lambda + \rho}$ the only term $e^\nu$ with positive values $\nu(\alpha_i^\vee)$ is $\pm e^{\lambda + \rho}$. So $\mu = \lambda$, the sign is $+$, and $\dim V_\lambda = 1$.

So $V$ has only one maximal weight, namely $\lambda$. Each weight of $V$ lies below a maximal one, so it is $\le \lambda$.
:::

Where $A_\rho = 0$, the quotient has no meaning. There $\chi_V$ is the limit of the quotient, or the value of the finite sum @eq:wint-character-sum.

::: example ex:wint-characters (Three characters)
*Torus.* Here $A_\nu = e^\nu$, so $\chi_V = e^\lambda$.

*$SO(3)$.* The dominant weights are $\lambda = l\alpha$ with $l \ge 0$, and $\rho = \frac\alpha2$. With $e^\alpha = e^{i\theta}$ and after the multiplication with $e^{-\rho}$
$$ \chi_V(R(\theta)) = \frac{e^{il\theta} - e^{-i(l+1)\theta}}{1 - e^{-i\theta}} = e^{il\theta} + e^{i(l-1)\theta} + \dots + e^{-il\theta} . $$
This is the character of dimension $2l + 1$ in @eq:sutw-character-so3.

*$SU(3)$.* Let $V$ be the complexified Lie algebra with $\operatorname{Ad}$. It has the dimension $8$. The six roots have the multiplicity $1$, and $0$ has the multiplicity $2$. The largest weight is $\lambda = \alpha_1 + \alpha_2 = \rho$, so the numerator is $A_{2\rho}$. The product of the eight-term sum with the six terms of $A_\rho$ has $48$ terms, and $42$ of them cancel. @fig:wint-alternating shows what is left.
:::

::: figure fig:wint-alternating {fig=g12-wint-alternating width=0.95}
The two alternating sums for the representation of dimension $8$ of $SU(3)$. Left: the six points $w\rho$ of $A_\rho$ with the signs $\det(w)$. Right: the six points $w(\lambda + \rho)$ of $A_{\lambda + \rho}$ with $\lambda = \rho$. The lines are the mirrors, and the small dots are the weights in $P$.
:::

By @ex:mtor-su3-triangle the classes of $SU(3)$ correspond to the points of a triangle. @fig:wint-character shows the values of the same character there.

::: figure fig:wint-character {fig=g12-wint-character width=0.62}
The character of the representation of dimension $8$ on the triangle $T/W$ of $SU(3)$, with curves on which it is constant. It is $|\operatorname{tr} g|^2 - 1$. So it is $8$ at the corners, which are the elements of the center, and $-1$ at the point in the middle, where the trace is $0$.
:::

::: check chk:wint-character
1. Write $\chi_V$ for $SU(2)$ and $\lambda = m\frac\alpha2$ as a quotient and as a sum.
2. Let $V$ be any representation of $G$, and let $\chi_VA_\rho = \sum_\nu c_\nu A_\nu$ as in @lem:wint-alternating. What are the numbers $c_\nu$?
3. The function $e^{\theta_1} + e^{\theta_2} - 1$ on the torus of $U(2)$ is invariant under $W$. Is it the character of a representation?
:::
