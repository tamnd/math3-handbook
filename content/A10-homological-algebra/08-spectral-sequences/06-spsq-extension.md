---
title: The extension problem
---

## One page and two groups

A limit page gives the layers of $H^n$. It does not say how the layers are put together. To find $H^n$ from its layers is the **extension problem**.

::: example ex:spsq-extension (One page and two groups)
Let $A$ be an abelian group with a subgroup $F^1A$, and let $C$ be the complex with $A$ in degree $1$ and $0$ in all other degrees. Put $F^0C = C$, let $F^1C$ be the complex with $F^1A$ in degree $1$, and $F^2C = 0$. Then $E_1^{0,1} = A/F^1A$ and $E_1^{1,0} = F^1A$, and all differentials are $0$. The limit is $H^1 = A$.

For $A = \mathbb{Z}/4$ with $F^1A = \{0, 2\}$, and for $A = \mathbb{Z}/2 \oplus \mathbb{Z}/2$ with $F^1A = 0 \oplus \mathbb{Z}/2$, the pages are the same. All of them have $\mathbb{Z}/2$ at $(0, 1)$ and at $(1, 0)$, and the differentials are $0$. The limits are different, as @fig:spsq-extension shows.
:::

::: figure fig:spsq-extension {fig=a10-spsq-extension width=0.95}
One limit page and two groups. In both groups the filled dots form the subgroup $F^1$. The colored arrows show how often one has to add an element outside $F^1$ to reach $0$: four times in $\mathbb{Z}/4$, and twice in $\mathbb{Z}/2 \oplus \mathbb{Z}/2$.
:::

Sometimes the layers are enough.

::: proposition prop:spsq-no-extension (When the layers are enough)
Let $E_2^{p,q} \Rightarrow H^{p+q}$ be a spectral sequence of modules over a ring $R$, and fix $n$.

1. If one layer $E_\infty^{p,n-p}$ is nonzero and all others are $0$, then $H^n$ is isomorphic to it.
2. If the layers are finite, then $\lvert H^n \rvert$ is the product of their orders.
3. If all layers are projective modules, or if they are finite and their orders are coprime in pairs, then $H^n$ is isomorphic to their direct sum.
:::

::: proof
In part 1 the filtration has one step, from $0$ to $H^n$. Part 2 is $\lvert F^pH^n \rvert = \lvert F^{p+1}H^n \rvert \cdot \lvert E_\infty^{p,n-p} \rvert$, applied to each step. For part 3 look at $0 \to F^{p+1}H^n \to F^pH^n \to E_\infty^{p,n-p} \to 0$. If the quotient is projective, the sequence splits. Now let the orders $u$ of the subgroup and $v$ of the quotient be coprime, with $1 = au + bv$. Multiplication by $bv$ on $F^pH^n$ is $R$-linear. It maps into $F^{p+1}H^n$, since $v$ kills the quotient. On $F^{p+1}H^n$ it is the identity, since $bv = 1 - au$. So the sequence splits. By induction from large $p$ downward, $F^pH^n$ is the direct sum of its layers.
:::

So over a field the dimensions of the limit page determine $H^n$ up to isomorphism.

More structure can settle a case. Suppose that the spectral sequence is one of modules over the Gaussian integers $\mathbb{Z}[i]$, and that $H^1$ has two layers $\mathbb{Z}[i]/(1 + i)$. As abelian groups the layers are $\mathbb{Z}/2$. The group $\mathbb{Z}/4$ is not possible, since a multiplication by $i$ would be an endomorphism $x \mapsto cx$ of $\mathbb{Z}/4$ with $c^2 = -1 = 3$, and the squares in $\mathbb{Z}/4$ are $0$ and $1$. So $H^1 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/2$ as a group. As a module it can be $\mathbb{Z}[i]/(2)$ or $(\mathbb{Z}[i]/(1 + i))^2$, and the page does not decide.

## Products

Many limits are rings, such as the cohomology of a group with the cup product. A graded ring $H$ has a *multiplicative filtration* if $F^pH^m \cdot F^{p'}H^n \subseteq F^{p+p'}H^{m+n}$. Then the product of $H$ induces a product of its layers.

::: definition def:spsq-multiplicative (Spectral sequence with products)
A **multiplicative spectral sequence** is a spectral sequence of modules over a commutative ring with associative bilinear products
$$ E_r^{p,q} \times E_r^{p',q'} \to E_r^{p+p',\,q+q'} $$
on each page, such that
$$ d_r(xy) = d_r(x)\,y + (-1)^{p+q}\,x\,d_r(y) \quad \text{for } x \in E_r^{p,q} , $$ {#eq:spsq-leibniz}
and such that the product on $E_{r+1}$ is the one that the product on $E_r$ induces. It *converges* to a graded ring $H$ with a multiplicative filtration if the isomorphisms @eq:spsq-convergence respect the products of the layers.
:::

By @eq:spsq-leibniz a product of two cocycles is a cocycle, and its product with a coboundary is a coboundary. So $E_{r+1}$ inherits a product. For a set of generators of the ring $E_r$ the rule gives $d_r$ on all of $E_r$.

::: example ex:spsq-leibniz (One value and all differentials)
Let $K$ be a field of characteristic $0$. A first quadrant multiplicative spectral sequence has
$$ E_2 = K[u] \otimes_K (K \oplus Kz) , \qquad z^2 = 0 , \quad uz = zu , $$
with $u$ at the place $(0, 2)$ and $z$ at $(3, 0)$. Its limit is $K$ in degree $0$. The page has the basis $u^m$ at $(0, 2m)$ and $u^mz$ at $(3, 2m)$. Only two columns are nonzero, and their distance is $3$. So only $d_3$ can be nonzero, and $d_3u = cz$ for some $c \in K$.

The place $(3, 0)$ has to become $0$, so $c \neq 0$. We replace $z$ by $cz$ and get $d_3u = z$. The total degree of $u$ is even, so @eq:spsq-leibniz gives by induction
$$ d_3(u^m) = m\,u^{m-1}z , \qquad d_3(u^mz) = m\,u^{m-1}z^2 = 0 . $$ {#eq:spsq-power-rule}
In characteristic $0$ this is an isomorphism from $Ku^m$ to $Ku^{m-1}z$ for all $m \geq 1$. So $E_4 = K$ at $(0, 0)$, in agreement with the limit. One value of the differential determines all others.

In characteristic $\ell > 0$ the same page with $d_3u = z$ has $d_3(u^\ell) = 0$, and the classes $u^{\ell m}$ and $u^{\ell m - 1}z$ for $m \geq 1$ survive. So its limit is larger.
:::

The rule @eq:spsq-power-rule is the derivative of a power, as in the first complex of Chapter 1. This page is a filtered complex. Take the ring $K[u] \oplus K[u]z$ with $du = z$, and let $F^p$ consist of the elements of the columns $p$ and higher.

The product of the limit page is not the full product of the limit. If a product $xy$ in $H$ lies in a smaller step of the filtration than expected, then its image in the layer is $0$.

::: example ex:spsq-two-rings (One page and two rings)
Let $H = K[t]/(t^4)$ with $t$ in degree $2$, and put $F^0H = H$, $F^1H = F^2H = (t^2)$ and $F^3H = 0$. This filtration is multiplicative, since $t^4 = 0$. The layers have the basis $1$, $t$, $t^2$, $t^3$ at the places $(0, 0)$, $(0, 2)$, $(2, 2)$, $(2, 4)$. The square of the class of $t$ lies in the layer at $(0, 4)$, and this is $0$.

Let $H' = K[x, y]/(x^2, y^2)$ with $x$ in degree $2$ and $y$ in degree $4$. Put $F^1H' = F^2H' = (y)$ and $F^3H' = 0$. The layers have the basis $1$, $x$, $y$, $xy$ at the same places. In both cases the limit page is the ring $K[x, y]/(x^2, y^2)$. But every element of degree $2$ in $H'$ has the square $0$, and in $H$ we have $t^2 \neq 0$.
:::

So a relation $x^2 = 0$ on the limit page says only that $x^2$ lies in a later step of the filtration. One has to find the products that the page hides in another way.

::: check chk:spsq-extension
1. On a limit page the diagonal of $H^2$ has $\mathbb{Z}/2$ at $(0, 2)$, $\mathbb{Z}/3$ at $(1, 1)$ and $\mathbb{Z}$ at $(2, 0)$. Which groups $H^2$ are possible?
2. The same with $\mathbb{Z}$ at $(0, 2)$ and $\mathbb{Z}/2$ at $(2, 0)$, and $0$ at $(1, 1)$.
3. In a multiplicative spectral sequence let $x$ have odd total degree. Find $d_r(x^2)$ if $x$ commutes with $d_rx$.
:::
