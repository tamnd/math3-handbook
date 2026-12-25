---
title: Norm and trace by embeddings
---

A5 defines the norm and the trace of $\alpha$ by the linear map $x \mapsto \alpha x$ (A5, @def:fext-norm-trace). For a number field there is a second description, by the embeddings into $\mathbb{C}$. It shows at once how norm and trace behave in a tower of fields, and it is the form that we use in the rest of the volume.

We write $\operatorname{N}_{L/K}$ and $\operatorname{Tr}_{L/K}$ for an extension $L/K$, and $\operatorname{N}$ and $\operatorname{Tr}$ when the lower field is $\mathbb{Q}$.

## The formula

::: proposition prop:nrmd-embeddings (Norm and trace by embeddings)
Let $K \subseteq L$ be number fields with $r = [L : K]$, and let $\tau \colon K \to \mathbb{C}$ be an embedding.

1. Exactly $r$ embeddings $\sigma_1, \dots, \sigma_r$ of $L$ into $\mathbb{C}$ extend $\tau$. For $\alpha \in L$,
$$ \tau\bigl(\operatorname{N}_{L/K}(\alpha)\bigr) = \sigma_1(\alpha) \cdots \sigma_r(\alpha) , \qquad \tau\bigl(\operatorname{Tr}_{L/K}(\alpha)\bigr) = \sigma_1(\alpha) + \dots + \sigma_r(\alpha) . $$ {#eq:nrmd-embeddings}
2. If $F \subseteq K$ is a third number field, then $\operatorname{N}_{L/F}(\alpha) = \operatorname{N}_{K/F}\bigl(\operatorname{N}_{L/K}(\alpha)\bigr)$ and $\operatorname{Tr}_{L/F}(\alpha) = \operatorname{Tr}_{K/F}\bigl(\operatorname{Tr}_{L/K}(\alpha)\bigr)$.
3. If $\alpha \in \mathcal{O}_L$, then $\operatorname{N}_{L/K}(\alpha)$ and $\operatorname{Tr}_{L/K}(\alpha)$ are in $\mathcal{O}_K$.
:::

::: proof
*Part 1.* Write $L = K(\beta)$ (A5, @thm:sepn-primitive-element), and let $g(x)$ be the minimal polynomial of $\beta$ over $K$, of degree $r$. The embeddings of $L$ that extend $\tau$ correspond to the roots in $\mathbb{C}$ of the polynomial $\tau g$, which has the coefficients $\tau(c)$ for the coefficients $c$ of $g$ (A5, @thm:splf-extension). This polynomial is irreducible over $\tau(K)$, and the characteristic is $0$. So it has $r$ distinct roots.

Let $m(x)$ be the minimal polynomial of $\alpha$ over $K$, of degree $d$, and let $s = r/d$, the degree of $L$ over $K(\alpha)$. As a vector space with multiplication by $\alpha$, $L$ is a sum of $s$ copies of $K(\alpha)$. So the characteristic polynomial of this multiplication is $m(x)^s$, by A5, @prop:fext-operator-minpoly. Hence $\tau(\operatorname{N}_{L/K}(\alpha))$ is the product of the roots of $\tau m$, each taken $s$ times, and the trace is the sum. Each root of $\tau m$ is the image of $\alpha$ under exactly one embedding of $K(\alpha)$ that extends $\tau$. By the count above, this embedding extends to $s$ embeddings of $L$. So the list $\sigma_1(\alpha), \dots, \sigma_r(\alpha)$ holds each root exactly $s$ times.

*Part 2.* Let $\rho$ be an embedding of $F$. We apply part 1 to $K/F$ and then to $L/K$. The image of $\operatorname{N}_{K/F}(\operatorname{N}_{L/K}(\alpha))$ under $\rho$ is a product of numbers $\sigma(\alpha)$. The product is over all $\tau$ that extend $\rho$, and for each $\tau$ over all $\sigma$ that extend $\tau$. These $\sigma$ are all the embeddings of $L$ that extend $\rho$, each one once. So the product is $\rho(\operatorname{N}_{L/F}(\alpha))$, and $\rho$ is injective. The trace is the same with sums.

*Part 3.* Each $\sigma_i(\alpha)$ is a root of the same monic integer polynomial as $\alpha$. Sums and products of such numbers are integral over $\mathbb{Z}$ (A7, @prop:intx-tower). So $\tau(\operatorname{N}_{L/K}(\alpha))$ is integral over $\mathbb{Z}$, and since $\tau$ is injective, so is $\operatorname{N}_{L/K}(\alpha)$, an element of $K$. The same holds for the trace.
:::

::: lean prop:nrmd-embeddings
:::

For $K$ of degree $n$ over $\mathbb{Q}$ with embeddings $\sigma_1, \dots, \sigma_n$ this says
$$ \operatorname{N}(\alpha) = \prod_{i=1}^n \sigma_i(\alpha) , \qquad \operatorname{Tr}(\alpha) = \sum_{i=1}^n \sigma_i(\alpha) , $$ {#eq:nrmd-absolute}
and *integers of $K$ have norm and trace in $\mathbb{Z}$*, because $\mathcal{O}_K \cap \mathbb{Q} = \mathbb{Z}$.

::: example ex:nrmd-tower (A norm in two steps)
Let $L = \mathbb{Q}(\sqrt 2, \sqrt 3)$, $K = \mathbb{Q}(\sqrt 2)$ and $\alpha = 1 + \sqrt 2 + \sqrt 3$. The embeddings of $L$ that fix $\sqrt 2$ send $\sqrt 3$ to $\sqrt 3$ or $-\sqrt 3$. So
$$ \operatorname{N}_{L/K}(\alpha) = (1 + \sqrt 2)^2 - 3 = 2\sqrt 2 , \qquad \operatorname{N}(\alpha) = \operatorname{N}_{K/\mathbb{Q}}(2\sqrt 2) = -8 , $$
in agreement with A5, @ex:fext-norms. For the trace, $\operatorname{Tr}_{L/K}(\alpha) = 2 + 2\sqrt 2$ and $\operatorname{Tr}(\alpha) = 4$.

The norm depends on the field. For $\sqrt 2$ it is $-2$ in $K$, and $4$ in $L$.
:::

## Integers with a given norm

For $K = \mathbb{Q}(\sqrt 2)$ and $\alpha = x + y\sqrt 2$ in $\mathcal{O}_K = \mathbb{Z}[\sqrt 2]$, the norm is $x^2 - 2y^2$. So the integers with $\lvert\operatorname{N}(\alpha)\rvert = m$ are the lattice points on two hyperbolas, $x^2 - 2y^2 = m$ and $x^2 - 2y^2 = -m$. In @fig:nrmd-norm-form the curves for $m = 1$, $2$ and $7$ carry points, and between them there are curves without points. For example, $x^2 - 2y^2$ is never $3$ or $-3$ for integers $x$ and $y$. Modulo 3, $x^2 + y^2 = 0$ would give $x = y = 0$, and then 9 would divide the norm.

::: figure fig:nrmd-norm-form {fig=t2-nrmd-norm-form width=0.8}
The curves $\lvert x^2 - 2y^2\rvert = 1$, $2$ and $7$ with their lattice points $(x, y)$. The point $(x, y)$ stands for the integer $x + y\sqrt 2$ of $\mathbb{Q}(\sqrt 2)$. The points on the curves for $m = 1$ are the units.
:::

The points for $m = 1$ are $1$, $1 + \sqrt 2$, $3 + 2\sqrt 2$ and others, all of them units. This is a general fact, and it is the reason why the norm finds units.

::: proposition prop:nrmd-units (Units have norm 1 or -1)
Let $\alpha$ be a nonzero element of $\mathcal{O}_K$.

1. The number $\operatorname{N}(\alpha)/\alpha$ is in $\mathcal{O}_K$. So $\alpha$ divides $\operatorname{N}(\alpha)$ in $\mathcal{O}_K$.
2. $\alpha$ is a unit of $\mathcal{O}_K$ exactly when $\operatorname{N}(\alpha)$ is $1$ or $-1$.
:::

::: lean prop:nrmd-units
:::

The proof is @exr:nrmd-units. For $\alpha = 1 + \sqrt 2$ the norm is $-1$, and the inverse is $-(1 - \sqrt 2) = \sqrt 2 - 1$. In $\mathbb{Q}(\sqrt[3]{2})$ with $\theta = \sqrt[3]{2}$, A5, @exr:fext-norm-cubic, gives the norm
$$ \operatorname{N}(a + b\theta + c\theta^2) = a^3 + 2b^3 + 4c^3 - 6abc . $$ {#eq:nrmd-cubic-form}
So $\theta - 1$ is a unit, since its norm is $-1 + 2 = 1$. Its inverse is $1 + \theta + \theta^2$, by $(\theta - 1)(1 + \theta + \theta^2) = \theta^3 - 1 = 1$.

::: pitfall pit:nrmd-norm-one (Norm 1 does not make a unit)
The proposition is for elements of $\mathcal{O}_K$. The number $(3 + 4i)/5$ of $\mathbb{Q}(i)$ has norm $1$, but its trace is $\tfrac65$, so it is not an integer.

In degree 3 even an integer norm and an integer trace are not enough. Let $\beta$ be a root of $x^3 + \tfrac12 x - 1$. This polynomial is irreducible, since $2x^3 + x - 2$ has no rational root. The norm of $\beta$ is $1$ and its trace is $0$, but the coefficient $\tfrac12$ shows that $\beta$ is not an integer. All coefficients of the characteristic polynomial must be in $\mathbb{Z}$.
:::

::: check chk:nrmd-norm
1. Find $\operatorname{N}(2 - \sqrt 7)$ and $\operatorname{Tr}(2 - \sqrt 7)$ in $\mathbb{Q}(\sqrt 7)$, and also in $\mathbb{Q}(\sqrt 7, i)$.
2. Is $5 + 2\sqrt 6$ a unit of $\mathbb{Z}[\sqrt 6]$? Give its inverse if it is.
3. Let $\alpha \in \mathcal{O}_K$ have norm $6$ in a field of degree $3$. Which integer is the norm of $6/\alpha$?
4. Which of the numbers $1 + \theta$, $1 + \theta + \theta^2$ and $1 - \theta^2$, with $\theta = \sqrt[3]{2}$, are units?
:::
