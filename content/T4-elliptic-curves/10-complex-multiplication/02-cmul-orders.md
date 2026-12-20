---
title: Orders in imaginary quadratic fields
---

For a CM curve, @eq:cmul-end-lattice puts $\operatorname{End}(E)$ inside the field $\mathbb{Q}(\tau)$. The rings that occur extend the [[quadratic-integer-ring|quadratic integer rings]] $\mathbb{Z}[\sqrt d]$ of A4, Chapter 3 (@def:idom-quadratic-ring), which @rem:idom-other-rings found too small for $d \equiv 1 \pmod 4$.

Let $d > 0$ be a squarefree integer and $K = \mathbb{Q}(\sqrt{-d}) \subseteq \mathbb{C}$, an *imaginary quadratic field*. Each $\alpha \in K$ is $r + s\sqrt{-d}$ with $r, s \in \mathbb{Q}$. Its conjugate $\bar\alpha = r - s\sqrt{-d}$ is its complex conjugate. The trace and the norm are
$$ \operatorname{Tr} \alpha = \alpha + \bar\alpha = 2r , \qquad N(\alpha) = \alpha\bar\alpha = r^2 + ds^2 = |\alpha|^2 , $$
and $\alpha$ is a root of $x^2 - \operatorname{Tr}(\alpha)x + N(\alpha)$. The norm is multiplicative.

::: definition def:cmul-order (Order)
Let $K$ be an imaginary quadratic field. An **order in an imaginary quadratic field** $K$ is a subring $\mathcal{O}$ of $K$, with the same 1, that is a free $\mathbb{Z}$-module of rank 2.
:::

This is the meaning of "order" in @thm:isog-endomorphism-classification for a field of dimension 2. Examples are $\mathbb{Z}[i]$ and $\mathbb{Z}[2i]$ in $\mathbb{Q}(i)$, and $\mathbb{Z}[\omega]$ and $\mathbb{Z}[\sqrt{-3}]$ in $\mathbb{Q}(\sqrt{-3})$.

::: lemma lem:cmul-integral (Elements of an order)
Every element $\alpha$ of an order $\mathcal{O}$ has $\operatorname{Tr} \alpha \in \mathbb{Z}$ and $N(\alpha) \in \mathbb{Z}$. Moreover $\mathcal{O} \cap \mathbb{Q} = \mathbb{Z}$, and $\mathcal{O} = \mathbb{Z} + \mathbb{Z}\beta$ for some $\beta \in \mathcal{O}$.
:::

::: proof
Let $e_1, e_2$ be a $\mathbb{Z}$-basis of $\mathcal{O}$, and write $\alpha e_1 = m_{11}e_1 + m_{21}e_2$ and $\alpha e_2 = m_{12}e_1 + m_{22}e_2$ with integers $m_{kl}$. The matrix $M^T - \alpha I$ kills the nonzero vector $(e_1, e_2)$, so $\det(M - \alpha I) = 0$. So $\alpha$ is a root of $x^2 - (m_{11} + m_{22})x + \det M$, with integer coefficients. If $\alpha \notin \mathbb{Q}$, this is the minimal polynomial $x^2 - \operatorname{Tr}(\alpha)x + N(\alpha)$ of $\alpha$. If $\alpha \in \mathbb{Q}$, it is a rational root of a monic integer polynomial, so $\alpha \in \mathbb{Z}$, and $2\alpha$ and $\alpha^2$ are integers. This also gives $\mathcal{O} \cap \mathbb{Q} = \mathbb{Z}$.

Write $1 = ae_1 + be_2$. A common divisor $g$ of $a$ and $b$ gives $1/g \in \mathcal{O} \cap \mathbb{Q} = \mathbb{Z}$, so $\gcd(a, b) = 1$. Choose integers $c, e$ with $ae - bc = 1$. The matrix with rows $(a, b)$ and $(c, e)$ has determinant 1, so $1$ and $\beta = ce_1 + ee_2$ form a basis of $\mathcal{O}$.
:::

So $\beta \notin \mathbb{Q}$ satisfies $\beta^2 = t\beta - n$ with $t = \operatorname{Tr}\beta$ and $n = N(\beta)$ integers. The *discriminant* of $\mathcal{O} = \mathbb{Z} + \mathbb{Z}\beta$ is
$$ \operatorname{disc}(\mathcal{O}) = (\beta - \bar\beta)^2 = t^2 - 4n . $$ {#eq:cmul-disc}
Any other generator is $\pm\beta + m$ with $m \in \mathbb{Z}$, which does not change $\beta - \bar\beta$ up to sign. The discriminant is a negative integer, since $\beta - \bar\beta = 2i\operatorname{Im}\beta$, and it is $\equiv t^2 \equiv 0$ or $1 \pmod 4$.

Conversely, let $D < 0$ be an integer with $D \equiv 0$ or $1 \pmod 4$, and put
$$ \mathcal{O}_D = \mathbb{Z} + \mathbb{Z}\beta_D , \qquad \beta_D = \frac{D + \sqrt{D}}{2} . $$ {#eq:cmul-order-d}
Then $\beta_D$ has trace $D$ and norm $(D^2 - D)/4 = D(D - 1)/4$, an integer since $D \equiv 0, 1 \pmod 4$. So $\beta_D^2 = D\beta_D - D(D - 1)/4$ lies in $\mathcal{O}_D$, and $\mathcal{O}_D$ is a ring. Its discriminant is $D^2 - D(D - 1) = D$.

::: theorem thm:cmul-orders (Orders of an imaginary quadratic field)
Let $d > 0$ be squarefree and $K = \mathbb{Q}(\sqrt{-d})$.

1. The set $\mathcal{O}_K$ of $\alpha \in K$ with $\operatorname{Tr}\alpha \in \mathbb{Z}$ and $N(\alpha) \in \mathbb{Z}$ is an order, the *ring of integers* of $K$. It is $\mathbb{Z}[\sqrt{-d}]$, of discriminant $d_K = -4d$, if $-d \equiv 2, 3 \pmod 4$. It is $\mathbb{Z}[(1 + \sqrt{-d})/2]$, of discriminant $d_K = -d$, if $-d \equiv 1 \pmod 4$.
2. Every order in $K$ is $\mathcal{O} = \mathbb{Z} + f\mathcal{O}_K$ for a unique integer $f \geq 1$, and $\operatorname{disc}(\mathcal{O}) = f^2 d_K$.
3. For each integer $D < 0$ with $D \equiv 0, 1 \pmod 4$, the ring $\mathcal{O}_D$ is the only order of discriminant $D$ in $\mathbb{C}$.
:::

The integer $f$ is the *conductor* of $\mathcal{O}$. We prove parts 2 and 3. Part 1 is @exr:cmul-orders-proof.

::: proof
2. Let $\mathcal{O}$ be an order in $K$. By @lem:cmul-integral, $\mathcal{O} \subseteq \mathcal{O}_K$ and $\mathcal{O} = \mathbb{Z} + \mathbb{Z}\beta$. By part 1, $\mathcal{O}_K = \mathbb{Z} + \mathbb{Z}w$ with $w = \sqrt{-d}$ or $w = (1 + \sqrt{-d})/2$, and $(w - \bar w)^2 = d_K$. Write $\beta = m + fw$ with integers $m$ and $f$. Then $f \neq 0$, since $\beta \notin \mathbb{Q}$. Replacing $\beta$ by $\pm\beta - m$ we may take $\beta = fw$ with $f \geq 1$. So $\mathcal{O} = \mathbb{Z} + \mathbb{Z}fw = \mathbb{Z} + f\mathcal{O}_K$, and $\operatorname{disc}(\mathcal{O}) = f^2(w - \bar w)^2 = f^2 d_K$. This also determines $f$.

3. Let $\mathcal{O} = \mathbb{Z} + \mathbb{Z}\beta$ be an order with discriminant $D = t^2 - 4n$. Then $t \equiv D \pmod 2$, and $\beta' = \beta + (D - t)/2$ generates $\mathcal{O}$ too, with trace $D$ and the same discriminant. Its minimal polynomial $x^2 - Dx + n'$ has $D^2 - 4n' = D$, so $\beta' = (D \pm \sqrt{D})/2$. Since $(D - \sqrt{D})/2 = D - \beta_D$, both signs give $\mathcal{O} = \mathcal{O}_D$.
:::

So the orders are listed by their discriminants, and $\mathcal{O}_D$ has conductor $f$ when $D = f^2 d_K$. A few of them:

| Order | $D$ | $f$ | $d_K$ |
| --- | --- | --- | --- |
| $\mathbb{Z}[\omega]$ | $-3$ | 1 | $-3$ |
| $\mathbb{Z}[i]$ | $-4$ | 1 | $-4$ |
| $\mathbb{Z}[(1 + \sqrt{-7})/2]$ | $-7$ | 1 | $-7$ |
| $\mathbb{Z}[\sqrt{-2}]$ | $-8$ | 1 | $-8$ |
| $\mathbb{Z}[\sqrt{-3}]$ | $-12$ | 2 | $-3$ |
| $\mathbb{Z}[2i]$ | $-16$ | 2 | $-4$ |
| $\mathbb{Z}[\sqrt{-7}]$ | $-28$ | 2 | $-7$ |

For example $\beta_{-3} = (-3 + \sqrt{-3})/2 = \omega - 1$, so $\mathcal{O}_{-3} = \mathbb{Z}[\omega]$. And $\beta_{-4} = -2 + i$, so $\mathcal{O}_{-4} = \mathbb{Z}[i]$. A fundamental parallelogram of $\mathcal{O}_D$ has area $\operatorname{Im}\beta_D = \sqrt{|D|}/2$ (@fig:cmul-orders). So $\mathbb{Z} + f\mathcal{O}_K$ has index $f$ in $\mathcal{O}_K$.

::: figure fig:cmul-orders {fig=t4-cmul-orders width=0.95}
Three orders as lattices in $\mathbb{C}$, in the window $|\operatorname{Re} z| \le 2$, $|\operatorname{Im} z| \le 2.7$: $\mathbb{Z}[i]$ (left, 25 points), $\mathbb{Z}[2i]$ (middle, 15 points) and $\mathbb{Z}[(1 + \sqrt{-7})/2]$ (right, 23 points). In each panel the shaded parallelogram is spanned by 1 and the second generator. Its areas are 1, 2 and $\sqrt7/2 \approx 1.32$, which are $\sqrt{|D|}/2$ for $D = -4$, $-16$ and $-7$.
:::

An element $\alpha$ of an order is a unit exactly when $N(\alpha) = 1$, since the norm is multiplicative with values in $\mathbb{Z}_{\geq 0}$. So the units of $\mathbb{Z}[i]$ are $\pm1$ and $\pm i$, and the units of $\mathbb{Z}[\omega]$ are $\pm1$, $\pm\omega$ and $\pm\omega^2$.

## Lattices as ideals

::: proposition prop:cmul-lattice-ideal (Lattices of CM curves are ideals)
Let $\tau \in \mathbb{H}$ satisfy $a\tau^2 + b\tau + c = 0$ with integers $a \geq 1$, $b$ and $c$. Then $\mathcal{O} = R(\Lambda_\tau)$ is an order in $K = \mathbb{Q}(\tau)$, and $a\Lambda_\tau$ is a nonzero [[ideal|ideal]] of $\mathcal{O}$. So the lattice of a curve with complex multiplication is homothetic to an ideal of its endomorphism ring.
:::

::: proof
The set $R(\Lambda_\tau)$ is a subring of $\mathbb{C}$. It lies in $\Lambda_\tau \subseteq K$, since $\alpha = \alpha \cdot 1 \in \Lambda_\tau$. So it is a subgroup of a free group of rank 2. It contains $1$ and $a\tau$ by @lem:cmul-quadratic-tau, so its rank is 2, and it is an order. Next, $a\Lambda_\tau = \mathbb{Z}a + \mathbb{Z}a\tau$ lies in $\mathcal{O}$. It is closed under multiplication by $\mathcal{O}$, since $R(a\Lambda_\tau) = R(\Lambda_\tau)$. So it is an ideal. The last claim follows from @eq:cmul-end-lattice.
:::

Conversely, a nonzero ideal $I$ of $\mathcal{O}$ is a lattice with $R(I) \supseteq \mathcal{O}$. The inclusion can be strict, as $I = 2\mathbb{Z}[i]$ in $\mathbb{Z}[2i]$ shows.

::: check chk:cmul-orders
1. Find the discriminant and the conductor of $\mathbb{Z}[3i]$.
2. Does $(1 + \sqrt{-5})/2$ lie in an order of $\mathbb{Q}(\sqrt{-5})$?
3. Show that $\operatorname{End}(E) = \mathbb{Z}[i]$ for $y^2 = x^3 - x$ over $\mathbb{C}$.
:::
