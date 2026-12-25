---
title: Counting ideals
---

In @sec:dzet-opening each ideal of $\mathbb{Z}[i]$ was a point of a lattice, up to four units. In a general field two things change. An ideal need not be principal, and there can be infinitely many units. An ideal of the inverse class solves the first problem. For the second we need a body that contains one generator out of each family, and Dirichlet's unit theorem gives it.

Let $K$ be a number field of degree $n$ and signature $(r_1, r_2)$, and let $r = r_1 + r_2 - 1$. As in Chapter 7 let $e_i = 1$ for $i \leq r_1$ and $e_i = 2$ for $r_1 < i \leq r_1 + r_2$. We write a point of $\mathbb{R}^n = \mathbb{R}^{r_1} \times \mathbb{C}^{r_2}$ as $x = (x_1, \dots, x_{r_1+r_2})$, with $x_i$ real for $i \leq r_1$ and complex for $i > r_1$. Put
$$ \mathcal{N}(x) = \prod_{i=1}^{r_1+r_2} \lvert x_i \rvert^{e_i} . $$
For $\alpha \in K$ we have $\mathcal{N}(j_K(\alpha)) = \lvert\operatorname{N}(\alpha)\rvert$ by @eq:geon-norm. An element $\alpha \in K$ acts on $\mathbb{R}^n$ by $\alpha x = (\sigma_1(\alpha)x_1, \dots, \sigma_{r_1+r_2}(\alpha)x_{r_1+r_2})$. Then $j_K(\alpha\beta) = \alpha\,j_K(\beta)$.

## A cone for the units

We choose fundamental units $\varepsilon_1, \dots, \varepsilon_r$ (@cor:unth-fundamental) and put $v_k = \operatorname{Log}_K(\varepsilon_k)$. These vectors are a basis of the hyperplane $H$ of vectors with coordinate sum $0$. The vector $e = (e_1, \dots, e_{r_1+r_2})$ has the coordinate sum $n \neq 0$. So $e, v_1, \dots, v_r$ is a basis of $\mathbb{R}^{r+1}$. If $\mathcal{N}(x) \neq 0$, then no $x_i$ is $0$, and there is one way to write
$$ (e_1\log\lvert x_1\rvert, \dots, e_{r+1}\log\lvert x_{r+1}\rvert) = \frac{\log\mathcal{N}(x)}{n}\,e + c_1(x)v_1 + \dots + c_r(x)v_r . $$ {#eq:dzet-log-coordinates}
The coefficient of $e$ is right, because the coordinates on the left have the sum $\log\mathcal{N}(x)$. Now let
$$ F = \{ x \in \mathbb{R}^n : \mathcal{N}(x) \neq 0 \text{ and } 0 \leq c_k(x) < 1 \text{ for } k = 1, \dots, r \} . $$

::: lemma lem:dzet-cone (A cone for the units)
1. If $\mathcal{N}(x) \neq 0$, then $ux \in F$ for exactly $w_K$ units $u \in \mathcal{O}_K^{\times}$.
2. For $t > 0$ we have $tF = F$.
3. The set $F_1 = \{ x \in F : \mathcal{N}(x) \leq 1 \}$ is bounded and has a Lipschitz boundary, and its volume is
$$ v(F_1) = 2^{r_1}\pi^{r_2}R_K . $$
:::

::: proof
*Part 1.* Each unit is $u = \zeta\varepsilon_1^{k_1}\cdots\varepsilon_r^{k_r}$ with $\zeta \in \mu_K$ and integers $k_i$ in one way. Multiplication by $u$ does not change $\mathcal{N}(x)$, and it adds $\operatorname{Log}_K(u) = k_1v_1 + \dots + k_rv_r$ to the left side of @eq:dzet-log-coordinates. So $c_i(ux) = c_i(x) + k_i$. There is one choice of $k_1, \dots, k_r$ with $0 \leq c_i(ux) < 1$ for all $i$, and $\zeta$ is free. This gives $w_K$ units.

*Part 2.* Multiplication by $t$ adds $(\log t)e$ to the left side of @eq:dzet-log-coordinates. So $c_i(tx) = c_i(x)$.

*Part 3, coordinates.* For $c \in \mathbb{R}^r$ let $E_i(c) = \prod_{k=1}^{r} \lvert\sigma_i(\varepsilon_k)\rvert^{c_k} > 0$. The $i$-th coordinate of $\sum c_kv_k$ is $e_i\log E_i(c)$. So $x \in F_1$ means that $\lvert x_i\rvert = \rho E_i(c)$ for all $i$, with $0 < \rho \leq 1$, $c \in [0,1)^r$ and $\rho^n = \mathcal{N}(x)$. What is left is a sign for each real coordinate and an angle for each complex one. For a choice of signs $\eta = (\eta_1, \dots, \eta_{r_1})$ let
$$ \Phi_\eta(\rho, c, \theta) = \bigl(\eta_1\rho E_1(c), \dots, \eta_{r_1}\rho E_{r_1}(c), \ \rho E_{r_1+1}(c)e^{2\pi i\theta_1}, \dots, \rho E_{r_1+r_2}(c)e^{2\pi i\theta_{r_2}}\bigr) . $$
This depends on $1 + r + r_2 = n$ real variables. The map $\Phi_\eta$ is defined and smooth on all of $\mathbb{R}^n$. The set $F_1$ is the disjoint union of the $2^{r_1}$ sets
$$ F_\eta = \{ \Phi_\eta(\rho, c, \theta) : 0 < \rho \leq 1, \ c \in [0,1)^r, \ \theta \in [0,1)^{r_2} \} . $$

*Part 3, the Jacobian.* Let $y_i = \rho E_i(c)$ and $l_i = e_i\log y_i$. The vector $l$ is $(\log\rho)e + \sum c_kv_k$. So its derivative with respect to $\log\rho, c_1, \dots, c_r$ is the matrix with the columns $e, v_1, \dots, v_r$. Add all rows to the last row. It becomes $(n, 0, \dots, 0)$, and the determinant is $n$ times an $r \times r$ determinant whose absolute value is $R_K$ (@def:unth-regulator). Since $dl_i = e_i\,dy_i/y_i$ and $d(\log\rho) = d\rho/\rho$, we get
$$ \left\lvert\det\frac{\partial(y_1, \dots, y_{r+1})}{\partial(\rho, c_1, \dots, c_r)}\right\rvert = \frac{y_1 \cdots y_{r+1}}{2^{r_2}} \cdot \frac{nR_K}{\rho} . $$
In polar coordinates with the angle $2\pi\theta_j$, each complex coordinate has the area element $2\pi y_i\,dy_i\,d\theta_j$. So the Jacobian of $\Phi_\eta$ has the absolute value
$$ (2\pi)^{r_2} \cdot \frac{\prod_i y_i^{e_i}}{2^{r_2}} \cdot \frac{nR_K}{\rho} = \pi^{r_2}nR_K\rho^{n-1} , $$ {#eq:dzet-jacobian}
because $\prod_i y_i^{e_i} = \rho^n$. It is not $0$ for $\rho > 0$.

*Part 3, the boundary.* Let $W = [0,1]^n$. The map $\Phi_\eta$ is one to one on the interior $W^\circ$: the point $x$ determines $\rho$, then the $c_k$, then the $\theta_j$. By the inverse function theorem (N2, @thm:inverse-function) the set $\Phi_\eta(W^\circ)$ is open, and it lies in $F_\eta$. The set $\Phi_\eta(W)$ is compact and contains $F_\eta$. So $F_\eta$ is bounded, and its boundary lies in $\Phi_\eta(W \setminus W^\circ)$. This is the union of the images of the $2n$ faces of $W$. Each face is a cube of dimension $n - 1$. On $W$ the derivative of $\Phi_\eta$ is bounded, and $W$ is convex, so $\Phi_\eta$ is a Lipschitz map there. Hence $F_\eta$ has a Lipschitz boundary. The boundary of $F_1$ lies in the union of the boundaries of the $F_\eta$, so $F_1$ has a Lipschitz boundary too.

*Part 3, the volume.* The sets $F_\eta$ and $\Phi_\eta(W)$ differ by a set of content zero. By the change of variables (N2, @cor:cov-boundary) and @eq:dzet-jacobian
$$ v(F_\eta) = v(\Phi_\eta(W)) = \int_W \pi^{r_2}nR_K\rho^{n-1} = \pi^{r_2}R_K . $$
There are $2^{r_1}$ choices of the signs.
:::

::: lean lem:dzet-cone
:::

The set $F_1$ comes close to $0$, where the logarithm is not a Lipschitz map. The coordinate $\rho$ avoids it, since $\Phi_\eta$ is smooth also at $\rho = 0$.

::: example ex:dzet-cones (Three cones)
1. For $K = \mathbb{Q}$ we have $r = 0$, and $F_1$ is $[-1, 1]$ without $0$. Its volume is $2 = 2^1\pi^0 \cdot 1$.
2. For an imaginary quadratic field $r = 0$ again, and $F_1$ is the unit disc without its center, with area $\pi$.
3. For $K = \mathbb{Q}(\sqrt2)$ and $\varepsilon = 1 + \sqrt2$ the set $F$ consists of two pairs of opposite sectors (@fig:dzet-cone). We have $v_1 = (\log\varepsilon, -\log\varepsilon)$, so $x \in F$ means that $\log\lvert x_1/x_2\rvert = 2c\log\varepsilon$ with $0 \leq c < 1$. That is $1 \leq \lvert x_1/x_2\rvert < \varepsilon^2$. The part with $\lvert x_1x_2\rvert \leq 1$ has the area $4\log\varepsilon = 3.52\ldots$.
:::

::: figure fig:dzet-cone {fig=t2-dzet-cone width=0.7}
The cone $F$ for $\mathbb{Q}(\sqrt2)$ and the lattice $j_K(\mathbb{Z}[\sqrt2])$. The darker part is $F_1$, between the hyperbolas $x_1x_2 = \pm1$. The marked points are $\pm\alpha$ and other elements with the same ideal $(\alpha)$, for $\alpha = 3 + \sqrt2$. Exactly two of them, $\alpha$ and $-\alpha$, lie in $F$.
:::

## The number of ideals of a class

::: definition def:dzet-counting-function (Ideal counting function)
For a number field $K$ and a real number $X > 0$ let $I_K(X)$ be the number of nonzero ideals $\mathfrak{a}$ of $\mathcal{O}_K$ with $\operatorname{N}\mathfrak{a} \leq X$. The function $I_K$ is the **ideal counting function** of $K$. For an ideal class $C$ let $I_C(X)$ be the number of those that lie in $C$.
:::

::: lean def:dzet-counting-function
:::

These numbers are finite by @prop:idfn-finite. We put
$$ \kappa_K = \frac{2^{r_1}(2\pi)^{r_2}R_K}{w_K\sqrt{\lvert d_K\rvert}} . $$ {#eq:dzet-kappa}

::: theorem thm:dzet-ideal-count (The number of ideals) {lean="none: Mathlib has the limit, but not the error term"}
Let $K$ be a number field of degree $n$. There is a constant $A$ such that for each ideal class $C$ of $K$ and all $X \geq 1$
$$ \lvert I_C(X) - \kappa_KX \rvert \leq A\,X^{1 - 1/n} . $$
So $\lvert I_K(X) - h_K\kappa_KX \rvert \leq h_KA\,X^{1-1/n}$.
:::

::: proof
Choose an ideal $\mathfrak{b} \neq 0$ of $\mathcal{O}_K$ in the class $C^{-1}$. If $\mathfrak{a}$ is an ideal in $C$ with $\operatorname{N}\mathfrak{a} \leq X$, then $\mathfrak{a}\mathfrak{b} = (\alpha)$ is principal, with $\alpha \in \mathfrak{b}$ and $\lvert\operatorname{N}(\alpha)\rvert \leq X\operatorname{N}\mathfrak{b}$. Conversely, if $\alpha \neq 0$ is in $\mathfrak{b}$ and has such a norm, then $\mathfrak{b}$ divides $(\alpha)$, and $\mathfrak{a} = (\alpha)\mathfrak{b}^{-1}$ is an ideal of this kind. So $I_C(X)$ is the number of nonzero principal ideals $(\alpha) \subseteq \mathfrak{b}$ with $\lvert\operatorname{N}(\alpha)\rvert \leq X\operatorname{N}\mathfrak{b}$.

The generators of $(\alpha)$ are the elements $u\alpha$ with $u \in \mathcal{O}_K^{\times}$. By part 1 of @lem:dzet-cone exactly $w_K$ of them have $j_K(u\alpha) \in F$. Therefore
$$ w_K\,I_C(X) = \#\{ \alpha \in \mathfrak{b} : j_K(\alpha) \in F \text{ and } \mathcal{N}(j_K(\alpha)) \leq X\operatorname{N}\mathfrak{b} \} . $$
Let $t = (X\operatorname{N}\mathfrak{b})^{1/n}$. Then $t \geq 1$. Since $\mathcal{N}(tx) = t^n\mathcal{N}(x)$ and $tF = F$, the set on the right is $j_K(\mathfrak{b}) \cap tF_1$. Now @thm:dzet-lattice-count applies to $F_1$ and to the lattice $j_K(\mathfrak{b})$, whose covolume is $2^{-r_2}\sqrt{\lvert d_K\rvert}\operatorname{N}\mathfrak{b}$ (@thm:geon-covolume). The main term is
$$ \frac{2^{r_1}\pi^{r_2}R_K}{2^{-r_2}\sqrt{\lvert d_K\rvert}\operatorname{N}\mathfrak{b}} \cdot X\operatorname{N}\mathfrak{b} = w_K\kappa_KX . $$
The error is at most a constant times $t^{n-1} = (X\operatorname{N}\mathfrak{b})^{1-1/n}$. We divide by $w_K$. There are finitely many classes (@thm:fcls-finite), so one constant $A$ is enough for all of them. The last statement is the sum over the $h_K$ classes.
:::

The main term does not depend on the class. So in the limit each of the $h_K$ classes contains the same share of the ideals.

::: example ex:dzet-cbrt2-count (The ideals of $\mathbb{Z}[\sqrt[3]2]$)
Let $K = \mathbb{Q}(\sqrt[3]2)$. Here $r_1 = r_2 = 1$, $w_K = 2$, $d_K = -108$ and $R_K = 1.347\ldots$ (@ex:unth-pure-cubics), and $h_K = 1$. So $\kappa_K = 2\pi \cdot 1.347\ldots/\sqrt{108} = 0.8146\ldots$. A computer finds the number of ideals of norm at most $X$:

| $X$ | $10$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ |
| --- | --- | --- | --- | --- | --- |
| $I_K(X)$ | $9$ | $82$ | $820$ | $8144$ | $81471$ |
| $0.8146\ldots \cdot X$ | $8.1\ldots$ | $81.4\ldots$ | $814.6\ldots$ | $8146.2\ldots$ | $81462.4\ldots$ |

The theorem allows an error of the size $X^{2/3}$. For all $X \leq 10^5$ the difference is at most $89$, and $(10^5)^{2/3} = 2154.4\ldots$. @fig:dzet-ideals shows the beginning.
:::

::: figure fig:dzet-ideals {fig=t2-dzet-ideals width=0.85}
The number of ideals of $\mathbb{Z}[\sqrt[3]2]$ with norm at most $X$, for $X \leq 60$, and the line $0.8146X$. The step at $X$ is the number of ideals of norm $X$.
:::

The count needs no list of ideals. A sieve that puts in one prime ideal after the other finds the number $a_m$ of ideals of norm $m$ for all $m \leq X$ at once.

::: algorithm alg:dzet-ideal-count (The number of ideals of each norm) {lean="none: the specification of the algorithm is the count of the ideals of bounded norm with its error term, and the Lean statement leaves the error term out"}
Input: a monic irreducible polynomial $f \in \mathbb{Z}[x]$ with a root $a$ such that $\mathbb{Z}[a]$ is the ring of integers of $K = \mathbb{Q}(a)$, and an integer $X \geq 1$. Output: the numbers $a_1, \dots, a_X$ of ideals of norm $1, \dots, X$.

```go file=examples/T2/zeta/zeta.go region=ideals
// Ideals returns a list a in which a[m] is the number of ideals of norm m
// for 1 <= m <= x, in the ring Z[a] = O_K given by the root a of f.
func Ideals(f splitting.Poly, x int64) []int64 {
    a := make([]int64, x+1)
    a[1] = 1 // the ideal (1)
    for p := int64(2); p <= x; p++ {
        if !Prime(p) {
            continue
        }
        for _, q := range norms(f, p, x) {
            for m := int64(1); q*m <= x; m++ {
                a[q*m] += a[m]
            }
        }
    }
    return a
}
```
:::

The list `norms` contains $\operatorname{N}\mathfrak{p}$ for each prime ideal $\mathfrak{p}$ over $p$ with $\operatorname{N}\mathfrak{p} \leq X$, by @thm:ramk-kummer-dedekind. Before the step for $\mathfrak{p}$ of norm $q$ let $a_m$ be the number of ideals of norm $m$ that are products of the earlier prime ideals. An ideal that may also contain $\mathfrak{p}$ either does not contain it or is $\mathfrak{p}$ times such an ideal. So the new number at $qm$ is the old one plus the new number at $m$. The loop runs through $m$ in increasing order, so the entry at $m$ is new when it is used.

::: check chk:dzet-ideals
1. Compute $\kappa_K$ for $\mathbb{Q}(\sqrt{-5})$. About how many ideals of norm at most $1000$ does $\mathbb{Z}[\sqrt{-5}]$ have, and how many of them are principal?
2. Describe the set $F$ for $\mathbb{Q}(\sqrt5)$ by a condition on $\lvert x_1/x_2\rvert$.
3. Why does the proof of @thm:dzet-ideal-count divide by $w_K$?
:::
