---
title: The Weyl character formula
---

The character of a Verma module is known from Chapter 11. We write $\operatorname{ch} L(\lambda)$ as a combination of such characters. The Casimir element and the symmetry under $W$ then leave no choice for the coefficients.

## Characters with infinitely many terms

A Verma module has infinitely many weights, so its character is not in $\mathbb{Z}[\Lambda]$. We need a larger ring.

Let $\mathcal{E}$ be the set of the formal sums $f = \sum_{\mu \in H^*} f_\mu e^\mu$ with $f_\mu \in \mathbb{Z}$ that satisfy the following condition. There are finitely many $\nu_1, \dots, \nu_r \in H^*$ such that every $\mu$ with $f_\mu \neq 0$ satisfies $\mu \leq \nu_i$ for some $i$. We add such sums term by term, and we multiply them by
$$ fg = \sum_{\sigma} \Bigl(\sum_{\mu + \nu = \sigma} f_\mu g_\nu\Bigr)e^\sigma . $$

The product is defined, because the inner sum is finite. Suppose that $\mu \leq \nu_i$ and $\nu \leq \nu'_j$ with $\mu + \nu = \sigma$. Then $\nu_i - \mu$ and $\nu'_j - \nu$ are elements of $Q^+$ with the sum $\nu_i + \nu'_j - \sigma$. An element of $Q^+$ is a sum of two elements of $Q^+$ in finitely many ways. Moreover $\sigma \leq \nu_i + \nu'_j$, so $fg \in \mathcal{E}$. So $\mathcal{E}$ is a commutative ring, and it contains $\mathbb{Z}[\Lambda]$ as a subring. The group $W$ acts on $\mathbb{Z}[\Lambda]$ but not on $\mathcal{E}$, because $w$ can turn a sum that is bounded above into one that is not.

Let $V$ be a highest weight module of highest weight $\lambda \in H^*$. Its weight spaces have finite dimension, and its weights are $\leq \lambda$ (@thm:hwm-structure). So $\operatorname{ch} V = \sum_\mu (\dim V_\mu)e^\mu$ is in $\mathcal{E}$, and we define $\operatorname{ch}$ in the same way for the submodules and the quotients of $V$. The rule $\operatorname{ch} V = \operatorname{ch} U + \operatorname{ch}(V/U)$ for a submodule $U$ holds with the proof of @prop:wchf-character-ring.

::: lemma lem:wchf-verma-character (The character of a Verma module) {lean="none: Mathlib has no Verma modules and no formal characters of modules of infinite dimension"}
In $\mathcal{E}$ the Weyl denominator is invertible, and for every $\lambda \in H^*$
$$ \operatorname{ch} M(\lambda) = e^\lambda\prod_{\alpha \in \Phi^+} (1 - e^{-\alpha})^{-1}, \qquad D \cdot \operatorname{ch} M(\lambda) = e^{\lambda + \rho} . $$
:::

::: proof
For $\alpha \in \Phi^+$ the geometric sum $\sum_{a \geq 0} e^{-a\alpha}$ is in $\mathcal{E}$, and its product with $1 - e^{-\alpha}$ is $1$. So $1 - e^{-\alpha}$ is invertible. The product of these inverses over all $\alpha \in \Phi^+$ is the sum of $e^{-\sum a_\alpha\alpha}$ over all families $(a_\alpha)$ of integers $\geq 0$. By @def:hwm-partition-function this is
$$ \prod_{\alpha \in \Phi^+} (1 - e^{-\alpha})^{-1} = \sum_{\gamma \in Q^+} p(\gamma)\, e^{-\gamma} . $$ {#eq:wchf-partition}
By @cor:hwm-verma-dims, $\operatorname{ch} M(\lambda) = \sum_\gamma p(\gamma)e^{\lambda - \gamma}$. This is the first equation. Multiply it by $D = e^\rho\prod (1 - e^{-\alpha})$ to get the second.
:::

## A combination of Verma characters

Let $\lambda \in \Lambda^+$. Which characters $\operatorname{ch} M(\mu)$ can occur in $\operatorname{ch} L(\lambda)$? Put
$$ S = \{\mu \in H^* : \mu \leq \lambda \text{ and } \lvert\mu + \rho\rvert = \lvert\lambda + \rho\rvert\} . $$
These $\mu$ are in $\lambda - Q^+ \subseteq \Lambda \subseteq E$, and $\mu + \rho$ is on a sphere of $E$. A lattice has finitely many points on a sphere, so $S$ is finite. By @prop:wchf-casimir-value the Casimir element $c$ acts on a highest weight module as one and the same number when the highest weight is in $S$.

::: lemma lem:wchf-verma-expansion (Expansion in Verma characters) {lean="none: needs Verma modules and composition series, which Mathlib does not have for Lie modules"}
Let $\lambda \in \Lambda^+$, with the finite set $S$ above. There are integers $a_\mu$ for $\mu \in S$, with $a_\lambda = 1$, such that
$$ \operatorname{ch} L(\lambda) = \sum_{\mu \in S} a_\mu \operatorname{ch} M(\mu) . $$
:::

::: proof
The plan is to write each $\operatorname{ch} M(\mu)$ as a sum of characters $\operatorname{ch} L(\nu)$ with $\nu \in S$, and then to invert a triangular matrix.

*From $M$ to $L$.* Let $V$ be a highest weight module of highest weight $\mu \in S$. We show that $\operatorname{ch} V$ is a sum of characters $\operatorname{ch} L(\nu)$ with $\nu \in S$ and $\nu \leq \mu$. Use induction on $d(V) = \sum_{\nu \in S} \dim V_\nu$, which is finite and $\geq 1$. If $V$ is irreducible, then $V \cong L(\mu)$. Otherwise let $V'$ be the maximal submodule of $V$. All its weights are $\leq \mu$, and only finitely many elements of $\mu - Q^+$ are higher than a given one. So $V'$ has a maximal weight $\nu$. A nonzero $u \in V'_\nu$ is killed by $\mathfrak{n}^+$, so it is a highest weight vector.

The element $c$ acts on $V$ as $\lvert\mu + \rho\rvert^2 - \lvert\rho\rvert^2$ and on $u$ as $\lvert\nu + \rho\rvert^2 - \lvert\rho\rvert^2$. The two numbers are equal, and $\nu \leq \mu \leq \lambda$. So $\nu \in S$. Let $U = U(\mathfrak{g})u$. Then $U$ and $V/U$ are highest weight modules with the highest weights $\nu$ and $\mu$ in $S$. So $d(U) \geq 1$ and $d(V/U) \geq 1$, and $d(U) + d(V/U) = d(V)$. By induction both characters are sums of the claimed form, and so is $\operatorname{ch} V$.

*From $L$ to $M$.* Apply this to $V = M(\mu)$. The weight $\mu$ has multiplicity $1$ in $M(\mu)$, so $\operatorname{ch} L(\mu)$ occurs exactly once. So for $\mu \in S$
$$ \operatorname{ch} M(\mu) = \operatorname{ch} L(\mu) + \sum_{\nu \in S,\; \nu < \mu} b_{\mu\nu} \operatorname{ch} L(\nu) $$
with integers $b_{\mu\nu} \geq 0$. Number the elements of $S$ so that smaller weights come first. Then these equations have a triangular matrix with integer entries and with $1$ on the diagonal. Its inverse is of the same kind. The row of $\lambda$ in the inverse gives the claim.
:::

## The formula

::: theorem thm:wchf-character-formula (Weyl character formula) {lean="none: Mathlib has no Weyl character formula in v4.36.0"}
Let $\lambda \in \Lambda^+$. Then
$$ \operatorname{ch} L(\lambda) = \frac{\displaystyle\sum_{w \in W} \varepsilon(w)\, e^{w(\lambda + \rho)}}{\displaystyle\sum_{w \in W} \varepsilon(w)\, e^{w\rho}} . $$ {#eq:wchf-character-formula}
:::

This is the **Weyl character formula**. It means that $A_\rho \cdot \operatorname{ch} L(\lambda) = A_{\lambda + \rho}$ in $\mathbb{Z}[\Lambda]$. The ring is an integral domain and $A_\rho \neq 0$, so this equation determines $\operatorname{ch} L(\lambda)$.

::: proof
The plan is to compute $D \cdot \operatorname{ch} L(\lambda)$ in $\mathcal{E}$. The Casimir element limits the weights that occur, and the symmetry under $W$ reduces the question to dominant weights. Only one of them is left.

*Few weights.* By @lem:wchf-verma-expansion and @lem:wchf-verma-character,
$$ D \cdot \operatorname{ch} L(\lambda) = \sum_{\mu \in S} a_\mu\, D \cdot \operatorname{ch} M(\mu) = \sum_{\mu \in S} a_\mu e^{\mu + \rho}, \qquad a_\lambda = 1 . $$ {#eq:wchf-surviving}
Every $\mu$ here satisfies $\mu \leq \lambda$ and $\lvert\mu + \rho\rvert = \lvert\lambda + \rho\rvert$.

*Symmetry.* The left side is a product of two elements of $\mathbb{Z}[\Lambda]$, and there $W$ acts. We have $w(D) = \varepsilon(w)D$ by the proof of @prop:wchf-denominator, and $w(\operatorname{ch} L(\lambda)) = \operatorname{ch} L(\lambda)$. So the product is alternating. By @lem:wchf-alternating it is the sum of $a_\mu A_{\mu + \rho}$ over those $\mu \in S$ for which $\mu + \rho$ is strictly dominant.

*One dominant weight.* Let $\mu \in S$ with $\mu + \rho$ strictly dominant. Then $\mu \in \Lambda^+$, and $\lambda - \mu = \sum k_i\alpha_i$ with $k_i \geq 0$. So
$$ 0 = \lvert\lambda + \rho\rvert^2 - \lvert\mu + \rho\rvert^2 = (\lambda + \mu + 2\rho, \lambda - \mu) = \sum_{i=1}^{\ell} k_i\,(\lambda + \mu + 2\rho, \alpha_i) . $$
Each $(\lambda + \mu + 2\rho, \alpha_i)$ is positive, because $\lambda$ and $\mu$ are dominant and $(\rho, \alpha_i) > 0$. So all $k_i$ are $0$, and $\mu = \lambda$. Therefore $D \cdot \operatorname{ch} L(\lambda) = a_\lambda A_{\lambda + \rho} = A_{\lambda + \rho}$. By @prop:wchf-denominator, $D = A_\rho$.
:::

Of the center $Z(\mathfrak{g})$ the proof used only the Casimir element, and not @thm:wchf-harish-chandra. @exr:wchf-laplacian gives a second proof, without Verma modules.

By @eq:wchf-surviving we also know all $a_\mu$. The elements of $S$ with $a_\mu \neq 0$ are the $w(\lambda + \rho) - \rho$, with $a_\mu = \varepsilon(w)$, so
$$ \operatorname{ch} L(\lambda) = \sum_{w \in W} \varepsilon(w) \operatorname{ch} M(w(\lambda + \rho) - \rho) . $$ {#eq:wchf-verma-sum}
For $\mathfrak{sl}_2$ this is $\operatorname{ch} V(m) = \operatorname{ch} M(m) - \operatorname{ch} M(-m - 2)$.

## Examples

::: example ex:wchf-lambda-rho (The module $L(\rho)$)
Let $\lambda = \rho$. The numerator is $A_{2\rho}$. The ring homomorphism $\mathbb{Z}[\tfrac12\Lambda] \to \mathbb{Z}[\Lambda]$ with $e^\mu \mapsto e^{2\mu}$ sends $A_\rho$ to $A_{2\rho}$. So by the denominator identity $A_{2\rho} = \prod (e^\alpha - e^{-\alpha})$. Each factor is $(e^{\alpha/2} - e^{-\alpha/2})(e^{\alpha/2} + e^{-\alpha/2})$, and
$$ \operatorname{ch} L(\rho) = \prod_{\alpha \in \Phi^+} (e^{\alpha/2} + e^{-\alpha/2}) = e^\rho\prod_{\alpha \in \Phi^+} (1 + e^{-\alpha}) . $$ {#eq:wchf-rho-module}
So $\dim L(\rho) = 2^N$ with $N = \lvert\Phi^+\rvert$. For $\mathfrak{sl}_3$, $L(\rho) = L(1, 1)$ is the adjoint module of dimension $2^3 = 8$. Its multiplicity at $0$ is the number of the ways to write $\rho = \alpha_1 + \alpha_2$ as a sum of different positive roots, which is $2$. @fig:wchf-alternating-sum shows the numerator. For $B_2$ and $G_2$ the dimensions are $16$ and $64$.
:::

::: figure fig:wchf-alternating-sum {fig=a9-wchf-alternating-sum width=0.72}
The six terms of the numerator for the module $L(1, 1)$ of $\mathfrak{sl}_3$. They stand at the points $w(\lambda + \rho)$, which are the doubled roots, with the signs $\varepsilon(w)$. The signs alternate around the hexagon. The small dots are the weights of $L(1, 1)$.
:::

In rank two the package `examples/A9/characters` computes the quotient in @eq:wchf-character-formula by division. It takes the term of the numerator with the largest $(\mu, \rho)$ and divides it by $e^\rho$, the largest term of the denominator. Then it subtracts and repeats. For $A_2$, $B_2$ and $G_2$ and all $\lambda = (a, b)$ with $a, b \leq 3$ the result agrees with Freudenthal's formula.

::: check chk:wchf-character-formula
1. Why is $D^{-1}$ not an element of $\mathbb{Z}[\Lambda]$?
2. What does the theorem say for $\lambda = 0$?
3. For $\mathfrak{sl}_3$ and $\lambda = 0$ list the set $S$.
:::
