---
title: The Weyl vector and the denominator
---

For $\mathfrak{sl}_2$ the denominator is $x - x^{-1}$ with $x = e^{\alpha/2}$, where $\alpha$ is the positive root. In general we take the product of such factors over all positive roots.

## The Weyl vector

::: definition def:wchf-weyl-vector (Weyl vector)
The **Weyl vector** of $\Phi$ and $\Delta$ is half the sum of the positive roots:
$$ \rho = \tfrac12\sum_{\alpha \in \Phi^+} \alpha . $$
:::

::: lean def:wchf-weyl-vector
:::

We met it in @eq:hwm-rho. A half of a sum of roots need not be a weight, so the next statement is not automatic.

::: proposition prop:wchf-rho (The Weyl vector in the fundamental weights) {lean="none: needs the existence of the fundamental weights, which Mathlib does not give"}
$\rho = \omega_1 + \dots + \omega_\ell$. In particular, $\rho \in \Lambda$, and $\langle\rho, \alpha_i\rangle = 1$ for every $i$.
:::

::: proof
Let $1 \leq i \leq \ell$. By @lem:wgrp-simple-permutes, $s_i$ permutes the positive roots other than $\alpha_i$, and it sends $\alpha_i$ to $-\alpha_i$. So the sum $2\rho$ changes by $-2\alpha_i$, and $s_i\rho = \rho - \alpha_i$. But $s_i\rho = \rho - \langle\rho, \alpha_i\rangle\alpha_i$. So $\langle\rho, \alpha_i\rangle = 1$. The vector $\omega_1 + \dots + \omega_\ell$ has the same values, and a vector of $E$ is determined by them.
:::

So $\rho$ is dominant, and all its coordinates are $1$. We call $\nu \in \Lambda$ strictly dominant if $\langle\nu, \alpha_i\rangle \geq 1$ for all $i$. By the proposition the strictly dominant weights are the $\lambda + \rho$ with $\lambda \in \Lambda^+$.

::: example ex:wchf-rho-rank-two (Rank two)
For $A_2$ we get $\rho = \alpha_1 + \alpha_2$. For $B_2$ the positive roots are $\alpha_1$, $\alpha_2$, $\alpha_1 + \alpha_2$ and $\alpha_1 + 2\alpha_2$, so $\rho = \tfrac32\alpha_1 + 2\alpha_2$. This is in $\Lambda$ but not in $Q$. For $G_2$ we get $\rho = 5\alpha_1 + 3\alpha_2$ (@exr:wchf-rho-g2). @fig:wchf-rho shows the three cases.
:::

::: figure fig:wchf-rho {fig=a9-wchf-rho width=0.98}
The positive roots of $A_2$, $B_2$ and $G_2$ as thin arrows, and the Weyl vector $\rho$ as a thick arrow. The shaded part is the fundamental chamber. In each case $\rho$ is the sum of the two fundamental weights, which are the ends of the dashed lines on the walls of the chamber. For $A_2$ the arrow of $\rho$ covers the third root $\alpha_1 + \alpha_2$.
:::

## Alternating sums

For $w \in W$ let $\varepsilon(w) = \det w = \pm 1$, the determinant on $E$. By @def:wgrp-length it is $(-1)^{\ell(w)}$, where $\ell(w)$ is the length of $w$. The map $\varepsilon : W \to \{1, -1\}$ is a homomorphism with $\varepsilon(s_\alpha) = -1$ for every root $\alpha$. This sign is not one of the functions $\varepsilon_i$ on diagonal matrices.

We call $f \in \mathbb{Z}[\Lambda]$ alternating if $w(f) = \varepsilon(w)f$ for all $w \in W$. For $\nu \in \Lambda$ put
$$ A_\nu = \sum_{w \in W} \varepsilon(w)\, e^{w\nu} . $$ {#eq:wchf-alternating}
This is alternating: $u(A_\nu) = \sum_w \varepsilon(w)e^{uw\nu} = \varepsilon(u)A_\nu$, when we replace $w$ by $u^{-1}w$.

::: lemma lem:wchf-alternating (Alternating elements) {lean="none: needs the action of the Weyl group on the group ring and the sign of its elements; Mathlib has neither"}
Every alternating $f = \sum_\nu f_\nu e^\nu$ in $\mathbb{Z}[\Lambda]$ is
$$ f = \sum_{\nu} f_\nu A_\nu , $$
where the sum is over the strictly dominant $\nu \in \Lambda$.
:::

::: proof
Compare the coefficients of $e^{w\nu}$ in $w(f) = \varepsilon(w)f$. This gives $f_\nu = \varepsilon(w)f_{w\nu}$, so $f_{w\nu} = \varepsilon(w)f_\nu$ for all $w$ and $\nu$.

Suppose that $(\nu, \alpha) = 0$ for some root $\alpha$. Then $s_\alpha\nu = \nu$, and $f_\nu = -f_\nu$. So $f_\nu = 0$. The other $\nu \in \Lambda$ lie in chambers. By @thm:wgrp-regular, $W$ permutes the chambers, and only $w = 1$ maps a chamber to itself. So each such weight is $w\nu$ for exactly one $w \in W$ and exactly one $\nu \in \Lambda$ in the fundamental chamber. These $\nu$ have $\langle\nu, \alpha_i\rangle > 0$ for all $i$, so they are strictly dominant. Now $f = \sum_\nu\sum_w f_{w\nu}e^{w\nu} = \sum_\nu f_\nu A_\nu$.
:::

## The denominator identity

::: definition def:wchf-denominator (Weyl denominator)
The **Weyl denominator** of $\Phi$ and $\Delta$ is
$$ D = e^\rho\prod_{\alpha \in \Phi^+} (1 - e^{-\alpha}) \in \mathbb{Z}[\Lambda] . $$ {#eq:wchf-denominator}
:::

::: lean def:wchf-denominator
:::

We can write it in a more symmetric form. The vectors $\tfrac12\alpha$ need not be in $\Lambda$: for $\mathfrak{sl}_3$, $\langle\tfrac12\alpha_1, \alpha_2\rangle = -\tfrac12$. But they are in the lattice $\tfrac12\Lambda$. The ring $\mathbb{Z}[\tfrac12\Lambda]$, defined in the same way, contains $\mathbb{Z}[\Lambda]$, and $W$ acts on it. There
$$ D = \prod_{\alpha \in \Phi^+} (e^{\alpha/2} - e^{-\alpha/2}) , $$ {#eq:wchf-denominator-half}
since $e^{\alpha/2}(1 - e^{-\alpha}) = e^{\alpha/2} - e^{-\alpha/2}$ and the product of the $e^{\alpha/2}$ is $e^\rho$. The single factors need the larger lattice. The product does not, because $\rho \in \Lambda$.

::: proposition prop:wchf-denominator (Denominator identity) {lean="none: needs alternating elements and the longest element, which Mathlib does not have"}
$$ \prod_{\alpha \in \Phi^+} (e^{\alpha/2} - e^{-\alpha/2}) = \sum_{w \in W} \varepsilon(w)\, e^{w\rho} . $$ {#eq:wchf-identity}
:::

::: proof
The plan is to show that $D$ is alternating, and then that only one strictly dominant weight can occur in it.

*$D$ is alternating.* Apply $s_i$ to @eq:wchf-denominator-half. By @lem:wgrp-simple-permutes it permutes the factors with $\alpha \neq \alpha_i$. The factor of $\alpha_i$ becomes $e^{-\alpha_i/2} - e^{\alpha_i/2}$, so it changes its sign. So $s_i(D) = -D$. The $s_i$ generate $W$ (@thm:wgrp-generated), so $w(D) = \varepsilon(w)D$ for all $w$.

*One weight remains.* Multiply out @eq:wchf-denominator. The terms are $\pm e^{\rho - \gamma}$, where $\gamma$ is a sum of different positive roots. So every weight in $D$ is $\leq \rho$. The coefficient of $e^\rho$ is $1$, because only the empty sum gives $\gamma = 0$. Let $\nu$ be a strictly dominant weight with a coefficient $\neq 0$ in $D$. Then $\nu = \rho + \tau$ with $\tau \in \Lambda^+$, and $-\tau = \rho - \nu$ is a sum $\sum k_i\alpha_i$ with $k_i \geq 0$. So
$$ (\tau, \tau) = -\sum_i k_i(\tau, \alpha_i) \leq 0 , $$
and $\tau = 0$. By @lem:wchf-alternating, $D = A_\rho$.
:::

The identity says that all but $\lvert W\rvert$ of the $2^N$ terms of the product cancel, where $N$ is the number of positive roots. For $A_2$, $B_2$ and $G_2$ there are $8$, $16$ and $64$ terms, and $6$, $8$ and $12$ of them remain.

::: example ex:wchf-vandermonde (The denominator of $\mathfrak{sl}_n$)
Let $x_i = e^{\varepsilon_i}$, so $x_1 \cdots x_n = 1$. The positive roots are $\varepsilon_i - \varepsilon_j$ with $i < j$. Since $\varepsilon_1 + \dots + \varepsilon_n = 0$, we have $\rho = \sum_i (n - i)\varepsilon_i$. So $e^\rho = \prod_{i<j} x_i$, and
$$ D = \prod_{i < j} x_i(1 - x_jx_i^{-1}) = \prod_{i < j} (x_i - x_j), \qquad A_\rho = \sum_{\sigma \in S_n} \operatorname{sgn}(\sigma) \prod_{i=1}^{n} x_{\sigma(i)}^{n-i} . $$
The sum is the determinant of the matrix $(x_i^{n-j})$. So for $\mathfrak{sl}_n$ the denominator identity is the product formula for the Vandermonde determinant.
:::

::: algorithm alg:wchf-alternating (Alternating sum)
Input: the integers $\langle\alpha_i, \alpha_j\rangle$ and a strictly dominant weight $\nu$. Output: the coefficients of $A_\nu$.

1. Give $\nu$ the coefficient $1$ and put it in a list.
2. For each $\mu$ of the list, in order, and each $i$, compute $s_i\mu$. If it is new, give it the coefficient of $\mu$ with the opposite sign, and append it to the list.
3. Return the weights with their coefficients.
:::

The algorithm lists the orbit of $\nu$ as @alg:hwm-orbit does. By @thm:wgrp-regular the weights $w\nu$ are different, so the list ends with $\lvert W\rvert$ entries, and the coefficient of $w\nu$ is $\varepsilon(w)$.

```go file=examples/A9/characters/laurent.go region=alternating
sum := Laurent{p: 1}
for list := []Weight{p}; len(list) > 0; list = list[1:] {
    for i := range c {
        q := weyl.Reflect(c, list[0][:], i)
        if image := (Weight{q[0], q[1]}); sum[image] == 0 {
            sum[image] = -sum[list[0]] // one more reflection
            list = append(list, image)
        }
    }
}
return sum
```

::: check chk:wchf-denominator
1. Compute $\rho$ for $\mathfrak{sl}_4$ in terms of $\alpha_1, \alpha_2, \alpha_3$.
2. What is $A_\nu$ for $\nu = \omega_1$ in $A_2$?
3. Put every $e^\mu$ equal to $1$ in the denominator identity. What do the two sides give?
:::
