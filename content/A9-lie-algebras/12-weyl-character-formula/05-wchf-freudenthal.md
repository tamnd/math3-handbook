---
title: Freudenthal's formula
---

The Casimir element acts on $L(\lambda)$ as a number. We compute its trace on one weight space in two ways. This gives a rule that finds each multiplicity from those of higher weights.

## The value of the Casimir element

Let $c$ be the Casimir element of the Killing form $\kappa$ of $\mathfrak{g}$. We choose the basis that fits the roots. By @prop:rtsp-orthogonality, $\kappa$ pairs $L_\alpha$ with $L_{-\alpha}$, and $H$ is orthogonal to all root spaces. For $\alpha \in \Phi^+$ choose $x_\alpha \in L_\alpha$ and $y_\alpha \in L_{-\alpha}$ with $\kappa(x_\alpha, y_\alpha) = 1$. Then $[x_\alpha, y_\alpha] = t_\alpha$ by @lem:rtsp-root-facts, where $t_\alpha \in H$ satisfies $\mu(t_\alpha) = (\mu, \alpha)$ for all $\mu \in H^*$. Choose dual bases $h_1, \dots, h_\ell$ and $h'_1, \dots, h'_\ell$ of $H$. Then
$$ c = \sum_{i=1}^{\ell} h_ih'_i + \sum_{\alpha \in \Phi^+} (x_\alpha y_\alpha + y_\alpha x_\alpha) . $$ {#eq:wchf-casimir}

The first sum acts on a vector of weight $\mu$ as $\sum_i \mu(h_i)\mu(h'_i)$. This number is $(\mu, \mu)$. For $\mu(h) = \kappa(t_\mu, h)$, and $t_\mu = \sum_i \kappa(t_\mu, h'_i)h_i$, so $\kappa(t_\mu, t_\mu) = \sum_i \kappa(t_\mu, h'_i)\kappa(h_i, t_\mu)$.

::: proposition prop:wchf-casimir-value (Value on a highest weight module) {lean="none: Mathlib has no Casimir element of a semisimple Lie algebra"}
Let $\lambda \in H^*$. The Casimir element $c$ of the Killing form acts on every highest weight module of highest weight $\lambda$ as the number
$$ \chi_\lambda(c) = (\lambda, \lambda + 2\rho) = (\lambda + \rho, \lambda + \rho) - (\rho, \rho) . $$
:::

::: proof
By @prop:wchf-center-scalar it is enough to look at a highest weight vector $v$. We have $x_\alpha v = 0$, so
$$ (x_\alpha y_\alpha + y_\alpha x_\alpha)v = [x_\alpha, y_\alpha]v = \lambda(t_\alpha)v = (\lambda, \alpha)v . $$
The sum over $\alpha \in \Phi^+$ is $(\lambda, 2\rho)v$. With the part from $H$ we get $(\lambda, \lambda) + (\lambda, 2\rho)$. The second form of the number follows from the bilinearity.
:::

For another multiple $t\kappa$ of the Killing form, both the Casimir element and the form on $H^*$ are multiplied by $t^{-1}$. So the formula stays true when both belong to the same form.

::: example ex:wchf-casimir-two-forms (Two forms)
For $\mathfrak{sl}_2$ the form $\operatorname{tr}(xy)$ gives $(\alpha, \alpha) = 2$. With $\lambda = \lambda(h)\rho$ and $\rho = \tfrac12\alpha$ the value is $\tfrac12\lambda(h)(\lambda(h) + 2)$, as in @eq:wchf-sl2-scalar. The Killing form gives a quarter of this.

For $\mathfrak{sl}_3$ the form $\operatorname{tr}(xy)$ gives $(\alpha, \alpha) = 2$ for all roots. Then $(a\omega_1 + b\omega_2, a\omega_1 + b\omega_2) = \tfrac23(a^2 + ab + b^2)$, and the value on $L(a, b)$ is
$$ \tfrac23(a^2 + ab + b^2) + 2(a + b) . $$ {#eq:wchf-casimir-sl3}
On $L(1, 0)$, $L(1, 1)$ and $L(2, 0)$ this is $\tfrac83$, $6$ and $\tfrac{20}{3}$. These are the numbers of @ex:ssla-casimir-sl3 and @ex:ssla-casimir-tensor. The Casimir element of the Killing form has a sixth of these values.
:::

## The norm decreases

::: lemma lem:wchf-norm (The highest weight is the farthest from the point $-\rho$) {lean="none: needs the theorem of the highest weight and the Weyl group action on weights; Mathlib has neither"}
Let $\lambda \in \Lambda^+$, and let $\mu \neq \lambda$ be a weight of $L(\lambda)$. Then $\lvert\mu + \rho\rvert < \lvert\lambda + \rho\rvert$.
:::

::: proof
Let $\mu'$ be the dominant weight in the orbit of $\mu$. It is a weight of $L(\lambda)$, so @eq:hwm-norm gives $(\mu, \mu) = (\mu', \mu') \leq (\lambda, \lambda)$. Also $\lambda - \mu = \sum k_i\alpha_i$ with integers $k_i \geq 0$ that are not all $0$. By @prop:wchf-rho, $(\rho, \alpha_i) = \tfrac12(\alpha_i, \alpha_i) > 0$. So $(\lambda, \rho) - (\mu, \rho) > 0$. Now $\lvert\mu + \rho\rvert^2 = (\mu, \mu) + 2(\mu, \rho) + (\rho, \rho)$, and the claim follows.
:::

## The formula

::: theorem thm:wchf-freudenthal (Freudenthal's formula) {lean="none: needs the Casimir element and the theorem of the highest weight, which Mathlib does not have"}
Let $\lambda \in \Lambda^+$ and $\mu \in \Lambda$, and write $m(\mu) = \dim L(\lambda)_\mu$. Then
$$ \bigl(\lvert\lambda + \rho\rvert^2 - \lvert\mu + \rho\rvert^2\bigr)\, m(\mu) = 2\sum_{\alpha \in \Phi^+}\sum_{k \geq 1} (\mu + k\alpha, \alpha)\, m(\mu + k\alpha) . $$ {#eq:wchf-freudenthal}
:::

This is **Freudenthal's formula**. The sum is finite, because $L(\lambda)$ has finitely many weights. If $\mu$ is a weight and $\mu \neq \lambda$, then the factor on the left is positive by @lem:wchf-norm. So the formula determines $m(\mu)$ from the multiplicities of the weights $\mu + k\alpha$, which are all higher than $\mu$. The formula does not change when the form is multiplied by a positive number.

::: proof
The plan is to compute the trace of $c$ on $V_\mu$, where $V = L(\lambda)$. For each positive root the trace of $x_\alpha y_\alpha$ on $V_\mu$ is a sum along the line $\mu, \mu + \alpha, \mu + 2\alpha, \dots$

*One root.* Let $\alpha \in \Phi^+$. The operator $y_\alpha$ maps $V_\nu$ to $V_{\nu - \alpha}$, and $x_\alpha$ maps back. Let $g_\alpha(\nu)$ be the trace of $x_\alpha y_\alpha$ on $V_\nu$, with $g_\alpha(\nu) = 0$ if $V_\nu = 0$. For linear maps $A : X \to Y$ and $B : Y \to X$ between spaces of finite dimension, $\operatorname{tr}(BA) = \operatorname{tr}(AB)$. With $X = V_\nu$, $Y = V_{\nu + \alpha}$, $A = x_\alpha$ and $B = y_\alpha$ we see that the trace of $y_\alpha x_\alpha$ on $V_\nu$ is $g_\alpha(\nu + \alpha)$. The difference $x_\alpha y_\alpha - y_\alpha x_\alpha = t_\alpha$ acts on $V_\nu$ as the number $(\nu, \alpha)$. So
$$ g_\alpha(\nu) - g_\alpha(\nu + \alpha) = (\nu, \alpha)\, m(\nu) . $$ {#eq:wchf-trace-step}
Add these equations for $\nu = \mu, \mu + \alpha, \mu + 2\alpha, \dots$ From some point on all terms are $0$, so
$$ g_\alpha(\mu) = \sum_{k \geq 0} (\mu + k\alpha, \alpha)\, m(\mu + k\alpha) . $$ {#eq:wchf-trace-sum}

*All roots.* By @prop:wchf-casimir-value the trace of $c$ on $V_\mu$ is $(\lambda, \lambda + 2\rho)\,m(\mu)$. By @eq:wchf-casimir it is also
$$ (\mu, \mu)\, m(\mu) + \sum_{\alpha \in \Phi^+} \bigl(g_\alpha(\mu) + g_\alpha(\mu + \alpha)\bigr) . $$
By @eq:wchf-trace-step and @eq:wchf-trace-sum the bracket is $(\mu, \alpha)m(\mu) + 2\sum_{k \geq 1} (\mu + k\alpha, \alpha)m(\mu + k\alpha)$. The sum of the numbers $(\mu, \alpha)$ is $(\mu, 2\rho)$. So
$$ \bigl((\lambda, \lambda + 2\rho) - (\mu, \mu + 2\rho)\bigr)m(\mu) = 2\sum_{\alpha \in \Phi^+}\sum_{k \geq 1} (\mu + k\alpha, \alpha)\, m(\mu + k\alpha) . $$
The factor on the left is $\lvert\lambda + \rho\rvert^2 - \lvert\mu + \rho\rvert^2$.
:::

The proof does not assume that $\mu$ is a weight or that $\mu \neq 0$. For $\mu = 0$ the sum on the right is $2\sum_\alpha\sum_{k \geq 1} k(\alpha, \alpha)m(k\alpha)$.

::: example ex:wchf-freudenthal-22 (The module $L(2, 2)$ of $\mathfrak{sl}_3$)
We take $(\alpha, \alpha) = 2$. Then $\lvert(a, b)\rvert^2 = \tfrac23(a^2 + ab + b^2)$, and $(\nu, \alpha_1)$, $(\nu, \alpha_2)$ are the coordinates of $\nu$. Put $\theta = \alpha_1 + \alpha_2 = (1, 1)$. Here $\lambda + \rho = (3, 3)$ has the norm $18$, and $m(2, 2) = 1$. It is enough to treat the dominant weights, since $W$ keeps multiplicities.

- $\mu = (3, 0) = \lambda - \alpha_2$. The factor is $18 - 14 = 4$. The only higher weight on the three lines is $\mu + \alpha_2 = (2, 2)$, with $((2, 2), \alpha_2) = 2$. So $4m = 2 \cdot 2$ and $m(3, 0) = 1$. By symmetry $m(0, 3) = 1$.
- $\mu = (1, 1)$. The factor is $18 - 8 = 10$. The higher weights are $\mu + \alpha_1 = (3, 0)$, $\mu + \alpha_2 = (0, 3)$ and $\mu + \theta = (2, 2)$. So $10m = 2(3 + 3 + 4) = 20$ and $m(1, 1) = 2$.
- $\mu = 0$. The factor is $18 - 2 = 16$. For each of the three positive roots, $\alpha$ is in the orbit of $(1, 1)$ and $2\alpha$ in the orbit of $(2, 2)$. So $16m = 2 \cdot 3 \cdot (2 \cdot 2 + 4 \cdot 1) = 48$ and $m(0) = 3$.

@fig:wchf-freudenthal-steps shows the steps. The same method gives @fig:wchf-64.
:::

::: figure fig:wchf-freudenthal-steps {fig=a9-wchf-freudenthal-steps width=0.98}
The multiplicities of $L(2, 2)$ in the order of the computation. The first panel has the orbit of $(2, 2)$. The second adds the orbits of $(3, 0)$ and $(0, 3)$, the third adds the orbit of $(1, 1)$, and the last adds $0$. New weights are marked by a thick ring. The lines show the weights that enter the sum for one new dominant weight.
:::

::: figure fig:wchf-64 {fig=a9-wchf-64 width=0.72}
The $37$ weights of the module $L(3, 3)$ of $\mathfrak{sl}_3$ with their multiplicities $1, 2, 3, 4$. The four shells have $18$, $12$, $6$ and $1$ weights. So the dimension is $18 \cdot 1 + 12 \cdot 2 + 6 \cdot 3 + 1 \cdot 4 = 64$.
:::

## The algorithm

::: algorithm alg:wchf-freudenthal (Multiplicities from the top down)
Input: the integers $\langle\alpha_i, \alpha_j\rangle$ and a dominant weight $\lambda$. Output: $m(\mu)$ for all dominant $\mu \leq \lambda$.

1. List the dominant weights $\mu \leq \lambda$ with @alg:hwm-dominant, so that the sum of the coefficients of $\lambda - \mu$ does not decrease. Put $m(\lambda) = 1$.
2. For each $\mu \neq \lambda$ of the list, in order, and each $\alpha \in \Phi^+$, go through $\nu = \mu + \alpha, \mu + 2\alpha, \dots$ while $\nu$ is a weight. Find $m(\nu)$ as $m(\nu')$ for the dominant weight $\nu'$ in the orbit of $\nu$. Add $2(\nu, \alpha)m(\nu)$ to a sum.
3. Divide the sum by $(\lambda + \mu + 2\rho, \lambda - \mu)$ to get $m(\mu)$.
:::

The divisor is the factor of @eq:wchf-freudenthal. We may stop at the first $\nu$ that is not a weight. For the sum of the spaces $V_{\mu + k\alpha}$ is a module of the copy of $\mathfrak{sl}_2$ that belongs to $\alpha$, and its weights are $\langle\mu, \alpha\rangle + 2k$. By @prop:sltw-symmetric the multiplicities rise up to the middle and then fall, so the weights have no gap. The dominant weight $\nu'$ comes earlier in the list than $\mu$: by @prop:hwm-weight-set all weights in its orbit are $\leq \nu'$, so $\mu < \nu \leq \nu'$.

```go file=examples/A9/characters/characters.go region=freudenthal
m := map[string]int{fmt.Sprint(lambda): 1}
for _, x := range dominant[1:] { // from the top down
    sum := 0
    for k, alpha := range s.positive {
        nu := plus(x.mu, s.asWeight[k])
        for m[fmt.Sprint(top(c, nu))] > 0 { // nu is a weight
            sum += 2 * s.form(nu, alpha) * m[fmt.Sprint(top(c, nu))]
            nu = plus(nu, s.asWeight[k])
        }
    }
    factor := 0 // (lambda + mu + 2 rho, lambda - mu)
    for j, g := range x.gamma {
        factor += (lambda[j] + x.mu[j] + 2) * g * s.lengths[j]
    }
    m[fmt.Sprint(x.mu)] = sum / factor
}
return m
```

For $E_8$, the dominant weights of $L(\omega_1)$ are $\omega_1$, $\omega_8$ and $0$. The orbits have $2160$, $240$ and $1$ elements, and the program finds the multiplicities $1$, $7$ and $35$. So $\dim L(\omega_1) = 2160 + 7 \cdot 240 + 35 = 3875$.

::: check chk:wchf-freudenthal
1. The Killing form has the Casimir value $1$ on the adjoint module of a simple algebra. Which equation for the highest root $\theta$ follows?
2. Use @eq:wchf-freudenthal for $\mathfrak{sl}_2$ to show that all weights of $V(m)$ have multiplicity $1$.
3. In step 2 of @alg:wchf-freudenthal, which $\nu$ occur for $\mathfrak{sl}_3$, $\lambda = (1, 1)$ and $\mu = 0$?
:::
