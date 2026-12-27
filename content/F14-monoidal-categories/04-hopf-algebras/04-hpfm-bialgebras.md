---
title: Bialgebras
---

The group algebra $K[G]$ is an algebra and a coalgebra. The two structures fit, since $\Delta(gh) = gh \otimes gh = \Delta(g) \Delta(h)$. What should "fit" mean in general?

## Two conditions that are one

Let $A$ be an algebra. Then $A \otimes A$ is an algebra with $(a \otimes b)(a' \otimes b') = aa' \otimes bb'$ (@thm:tnsm-algebra). Let $C$ be a coalgebra. Then $C \otimes C$ is a coalgebra with
$$ \Delta(c \otimes d) = \sum (c_1 \otimes d_1) \otimes (c_2 \otimes d_2) , \qquad \varepsilon(c \otimes d) = \varepsilon(c) \varepsilon(d) , $$ {#eq:hpfm-tensor-coalgebra}
and the laws hold in each factor. So we can ask that the coproduct is a map of algebras, or that the product is a map of coalgebras.

::: proposition prop:hpfm-bialgebra (Algebra maps and coalgebra maps)
Let the vector space $H$ be an algebra $(H, \mu, \eta)$ and a coalgebra $(H, \Delta, \varepsilon)$. Then $\Delta$ and $\varepsilon$ are homomorphisms of algebras exactly if $\mu$ and $\eta$ are morphisms of coalgebras.
:::

::: proof
Write out the first condition. The map $\Delta$ respects products and units, and so does $\varepsilon$, exactly if for all $x, y \in H$
$$ \sum (xy)_1 \otimes (xy)_2 = \sum x_1 y_1 \otimes x_2 y_2 , \qquad \Delta(1) = 1 \otimes 1 , $$ {#eq:hpfm-bialgebra-product}
$$ \varepsilon(xy) = \varepsilon(x) \varepsilon(y) , \qquad \varepsilon(1) = 1 . $$ {#eq:hpfm-bialgebra-counit}
Now write out the second condition. By @eq:hpfm-tensor-coalgebra the map $\mu \colon H \otimes H \to H$ respects the coproducts exactly if the first equation of @eq:hpfm-bialgebra-product holds, and it respects the counits exactly if the first equation of @eq:hpfm-bialgebra-counit holds. The field $K$ is a coalgebra with $\Delta(1) = 1 \otimes 1$ and $\varepsilon(1) = 1$. So $\eta$ is a morphism of coalgebras exactly if the two other equations hold. Both conditions are the same four equations.
:::

::: definition def:hpfm-bialgebra (Bialgebra)
A **bialgebra** over $K$ is a vector space with an algebra structure and a coalgebra structure that satisfy the four equations @eq:hpfm-bialgebra-product and @eq:hpfm-bialgebra-counit. A map of bialgebras is a linear map that is a homomorphism of algebras and a morphism of coalgebras.
:::

In @fig:hpfm-bialgebra the first axiom has a crossing, the symmetry $\sigma$. So the pictures have a meaning in each symmetric monoidal category, and @sec:hpfm-hopf-monoids uses this.

::: figure fig:hpfm-bialgebra {fig=f14-hpfm-bialgebra width=0.95}
The four axioms of a bialgebra. Left: first multiply and then split is the same as first split both factors, exchange the two middle strands, and then multiply twice. Right: the units and counits pass through $\Delta$ and $\mu$, and a unit followed by a counit is the empty picture.
:::

::: example ex:hpfm-bialgebras (Four bialgebras)
1. *Monoid algebras.* For a monoid $M$ the algebra $K[M]$ with $\Delta(m) = m \otimes m$ and $\varepsilon(m) = 1$ is a bialgebra. The four equations hold on the basis $M$.
2. *Functions.* For a finite monoid $M$ the algebra $K^M$ of all functions $f \colon M \to K$ is a bialgebra with $\Delta(f)(m, n) = f(mn)$ and $\varepsilon(f) = f(1)$ (@exr:hpfm-functions). Here we read $K^M \otimes K^M$ as the functions on $M \times M$.
3. *The tensor algebra.* A linear map from a vector space $V$ to an algebra extends to exactly one homomorphism on $T(V)$ (@thm:talg-universal). So there are homomorphisms $\Delta \colon T(V) \to T(V) \otimes T(V)$ and $\varepsilon \colon T(V) \to K$ with
$$ \Delta(v) = v \otimes 1 + 1 \otimes v , \qquad \varepsilon(v) = 0 \qquad \text{for } v \in V . $$
Both sides of each law in @eq:hpfm-comonoid are homomorphisms, so it is enough to compare them on $V$. For the coassociative law both give $v \otimes 1 \otimes 1 + 1 \otimes v \otimes 1 + 1 \otimes 1 \otimes v$.
4. *Polynomials.* The same formulas make the symmetric algebra $S(V)$ a bialgebra, since the elements $\Delta(v)$ commute with each other. For $V = K$ this is $K[x]$ with $\Delta(x) = x \otimes 1 + 1 \otimes x$.
:::

In $K[x] \otimes K[x] \cong K[x, y]$ the coproduct sends $f(x)$ to $f(x + y)$. Since $x \otimes 1$ and $1 \otimes x$ commute, the binomial theorem gives
$$ \Delta(x^n) = \sum_{i = 0}^n \binom{n}{i} \, x^i \otimes x^{n - i} . $$ {#eq:hpfm-binomial-coproduct}
In characteristic 0 divide by $n!$. The elements $d_n = x^n / n!$ satisfy the rule of the divided powers in @ex:hpfm-coalgebras.

::: example ex:hpfm-cube (The coproduct of a cube)
By @eq:hpfm-binomial-coproduct, $\Delta(x^3) = x^3 \otimes 1 + 3 x^2 \otimes x + 3 x \otimes x^2 + 1 \otimes x^3$ over $\mathbb{Q}$. Over a field with 3 elements the two middle terms are 0, and $\Delta(x^3) = x^3 \otimes 1 + 1 \otimes x^3$. So there $x^3$ satisfies the same rule as $x$.
:::

## Primitive elements

The elements $g$ of a group and the elements $v$ of $V$ have the two simplest coproducts, $g \otimes g$ and $v \otimes 1 + 1 \otimes v$.

::: definition def:hpfm-primitive (Primitive element)
Let $C$ be a coalgebra with a chosen group-like element 1, for example a bialgebra with its unit. A **primitive element of a coalgebra** $C$ is an element $x$ with $\Delta(x) = x \otimes 1 + 1 \otimes x$. The set of these elements is $P(C)$.
:::

::: proposition prop:hpfm-primitive (Group-like and primitive elements)
Let $H$ be a bialgebra.

1. The set $G(H)$ contains 1 and is closed under products, so it is a monoid.
2. The set $P(H)$ is a subspace. If $x, y \in P(H)$, then $xy - yx \in P(H)$. Each $x \in P(H)$ has $\varepsilon(x) = 0$.
:::

::: proof
1. We have $\Delta(1) = 1 \otimes 1$ and $\varepsilon(1) = 1$. For $g, h \in G(H)$ we get $\Delta(gh) = (g \otimes g)(h \otimes h) = gh \otimes gh$ and $\varepsilon(gh) = 1$.
2. The condition is linear in $x$, so $P(H)$ is a subspace. For primitive $x$ and $y$,
$$ \Delta(xy) = (x \otimes 1 + 1 \otimes x)(y \otimes 1 + 1 \otimes y) = xy \otimes 1 + x \otimes y + y \otimes x + 1 \otimes xy . $$
The two middle terms are symmetric in $x$ and $y$, so they cancel in $\Delta(xy) - \Delta(yx)$. For the last claim apply $\varepsilon \otimes 1$ to $\Delta(x)$. The counit law gives $x = \varepsilon(x) 1 + x$.
:::

The operation $xy - yx$ is the bracket of a Lie algebra, and $P(H)$ is a Lie algebra. How large is $P(H)$ for polynomials? A polynomial $f \in K[x]$ is primitive exactly if $f(x + y) = f(x) + f(y)$.

::: proposition prop:hpfm-primitive-polynomials (Primitive polynomials)
If $K$ has characteristic 0, then $P(K[x])$ is the line $K x$. If $K$ has characteristic $p > 0$, then $P(K[x])$ has the basis $x, x^p, x^{p^2}, \dots$
:::

::: proof
Let $f = \sum_n a_n x^n$ be primitive. By @eq:hpfm-binomial-coproduct the coefficient of $x^i \otimes x^{n - i}$ in $\Delta(f)$ is $\binom{n}{i} a_n$. In $f \otimes 1 + 1 \otimes f$ it is 0 for $0 < i < n$. For $1 \otimes 1$ the two coefficients are $a_0$ and $2 a_0$. So $f$ is primitive exactly if
$$ a_0 = 0 \quad \text{and} \quad \binom{n}{i} a_n = 0 \text{ in } K \text{ for } 0 < i < n . $$
In characteristic 0 this gives $a_n = 0$ for $n \ge 2$, and $a_1$ is free.

In characteristic $p$ we must find the $n \ge 1$ for which $p$ divides $\binom{n}{i}$ for all $0 < i < n$. For $n = p$ this holds, since $p$ divides $p! = \binom{p}{i} \, i! \, (p - i)!$ and not the two last factors. So $(x + y)^p = x^p + y^p$ in $K[x, y]$, and by repeating this $(x + y)^{p^k} = x^{p^k} + y^{p^k}$. So all $n = p^k$ are allowed. Now let $n = p^k m$ with $m > 1$ and $p \nmid m$. Then $(x + 1)^n = (x^{p^k} + 1)^m$ has the coefficient $m \neq 0$ at $x^{p^k}$, and $0 < p^k < n$. So $n$ is not allowed.
:::

::: pitfall pit:hpfm-bialgebra (Not each algebra has a coproduct that fits)
In a bialgebra $\varepsilon$ is a homomorphism of algebras to $K$. The matrix algebra $M_n(K)$ with $n \ge 2$ has none, so it is not a bialgebra for any $\Delta$ (@exr:hpfm-matrices). The coproduct of @ex:hpfm-coalgebras on matrices does not fit the product.
:::

::: check chk:hpfm-bialgebras
1. Which axioms of a bialgebra say that 1 is group-like?
2. Compute $\Delta(xy)$ in $K[x, y]$, where $x$ and $y$ are primitive.
3. Find all group-like elements that are also primitive.
:::
