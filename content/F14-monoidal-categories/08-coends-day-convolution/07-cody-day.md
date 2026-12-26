---
title: Day convolution
---

Two sequences of numbers have a Cauchy product, with the term $\sum_{i + j = n} a_i b_j$. Two sequences of sets have one too. Put
$$ (F * G)_n = \coprod_{i + j = n} F_i \times G_j . $$ {#eq:cody-cauchy-product}
If all $F_i$ and $G_j$ have one element, then the elements of $(F * G)_n$ are the $n + 1$ pairs $(i, j)$ with $i + j = n$. In numbers, $(1, 1, 1, \ldots) * (1, 1, 1, \ldots) = (1, 2, 3, \ldots)$. We used only the addition of $\mathbb{N}$. Can a monoidal category take its place?

## The definition

::: definition def:cody-day (Day convolution)
Let $\mathcal{A}$ be a small monoidal category, and let $F, G \colon \mathcal{A} \to \mathsf{Set}$ be functors. Their **Day convolution** is the functor
$$ (F * G)(c) = \int^{a, b} \mathcal{A}(a \otimes b, c) \times F(a) \times G(b) . $$ {#eq:cody-day}
The unit is the functor $J = \mathcal{A}(I, -)$.
:::

An element of $(F * G)(c)$ is a class $[h; x, y]$ with $x \in F(a)$, $y \in G(b)$ and a morphism $h \colon a \otimes b \to c$ (@fig:cody-day). A map takes the place of the equation $i + j = n$. We write $x * y = [1_{a \otimes b}; x, y] \in (F * G)(a \otimes b)$. Then $[h; x, y] = h (x * y)$, so the elements $x * y$ generate $F * G$. The gluing rule of the coend becomes
$$ (f x) * (g y) = (f \otimes g)(x * y) . $$ {#eq:cody-day-rule}

::: figure fig:cody-day {fig=f14-cody-day width=0.9}
An element of a Day convolution, for finite sets and bijections. The trees $x$ and $y$ have the labels $a = \{1, 2, 3\}$ and $b = \{1, 2\}$. The bijection $h$ from the disjoint union to $c = \{p, q, r, s, t\}$ gives new labels.
:::

::: lemma lem:cody-day-maps (Maps out of a Day convolution)
Let $H \colon \mathcal{A} \to \mathsf{Set}$ be a functor. The rule $\psi(x, y) = t(x * y)$ is a bijection from the natural transformations $t \colon F * G \to H$ to the families of maps
$$ \psi_{a, b} \colon F(a) \times G(b) \to H(a \otimes b) , \quad \text{natural in } a \text{ and } b . $$ {#eq:cody-day-maps}
:::

::: proof
By @eq:cody-day-rule, $\psi$ is natural. It determines $t$, since $t(h (x * y)) = h \, \psi(x, y)$. Conversely, let $\psi$ be given, and define $t$ by this formula. It respects the gluing: $h (f \otimes g) \psi(x, y) = h \, \psi(f x, g y)$. It is natural in $c$, since $k$ sends $h (x * y)$ to $(k h)(x * y)$.
:::

## The monoidal structure

::: theorem thm:cody-day (Day)
Let $\mathcal{A}$ be a small monoidal category.

1. The category $[\mathcal{A}, \mathsf{Set}]$ is monoidal with the product $*$ and the unit $J$. Its structure is determined by the formulas
$$ \alpha((x * y) * z) = \alpha^{-1}_{a, b, c} (x * (y * z)) , \quad \lambda(1_I * x) = \lambda_a^{-1} x , \quad \rho(x * 1_I) = \rho_a^{-1} x $$ {#eq:cody-day-structure}
for $x \in F(a)$, $y \in G(b)$ and $z \in H(c)$.
2. It is closed on both sides. We have $\operatorname{Nat}(F * G, H) \cong \operatorname{Nat}(F, [G, H])$ with $[G, H](a) = \operatorname{Nat}(G, H(a \otimes -))$, and the functor $F * -$ has the right adjoint $H \mapsto \operatorname{Nat}(F, H(- \otimes b))$, a functor of $b$.
3. If $\mathcal{A}$ is braided, then $[\mathcal{A}, \mathsf{Set}]$ is braided by $\sigma(x * y) = \sigma_{b, a}(y * x)$. If $\mathcal{A}$ is symmetric, so is $[\mathcal{A}, \mathsf{Set}]$.
4. The functor $\mathsf{y} \colon \mathcal{A}^{\mathrm{op}} \to [\mathcal{A}, \mathsf{Set}]$, $a \mapsto \mathcal{A}(a, -)$, is a monoidal functor. Its structure map $\mathcal{A}(a, -) * \mathcal{A}(b, -) \to \mathcal{A}(a \otimes b, -)$ sends $u * v$ to $u \otimes v$.
:::

::: proof
*The associator.* Use @lem:cody-day-maps twice. For each $z \in H(c)$, a map out of $(F * G) * H$ to $K$ gives a map $F * G \to K(- \otimes c)$. So the maps $(F * G) * H \to K$ are the natural families $F(a) \times G(b) \times H(c) \to K((a \otimes b) \otimes c)$. In the same way the maps $F * (G * H) \to K$ are the natural families with values in $K(a \otimes (b \otimes c))$. The bijection $K(\alpha_{a, b, c}^{-1})$ connects the two, naturally in $K$. By the Yoneda lemma (@cor:yon-iso) the two functors are isomorphic. For $K = F * (G * H)$, the identity corresponds to the family $x * (y * z)$, and so to $\alpha^{-1}_{a, b, c}(x * (y * z))$. This is the first formula.

*The unit maps.* A family $\mathcal{A}(I, a) \times F(b) \to K(a \otimes b)$, natural in $a$ and $b$, is by the Yoneda lemma in the variable $a$ the same as a natural family $F(b) \to K(I \otimes b)$, its value at $1_I$. With $\lambda_b$ this is a map $F \to K$. So $J * F \cong F$, and for $K = F$ the identity gives $1_I * x \mapsto \lambda_b^{-1} x$. The map $\rho$ is found in the same way. The formulas show that $\alpha$, $\lambda$ and $\rho$ are natural in $F$, $G$ and $H$, since a transformation $t * t'$ sends $x * y$ to $t(x) * t'(y)$.

*Pentagon and triangle.* Natural transformations commute with the action of morphisms, so we can check both on generators. Each element of $((F * G) * H) * L$ is $h (((x * y) * z) * w)$ for some morphism $h$. The two ways around the pentagon send $((x * y) * z) * w$ to $k (x * (y * (z * w)))$. Here $k$ is one of the two composites of inverse associators from $a \otimes (b \otimes (c \otimes d))$ to $((a \otimes b) \otimes c) \otimes d$. For the step $\alpha * 1$ this uses @eq:cody-day-rule in the form $\alpha^{-1}(u) * w = (\alpha^{-1} \otimes 1)(u * w)$. The two composites are equal by the pentagon of $\mathcal{A}$.

For the triangle let $u \in J(a')$. Then $x * u = (1 \otimes u)(x * 1_I)$, so the elements $(x * 1_I) * y$ generate $(F * J) * G$. The map $\rho * 1$ sends such an element to $(\rho_a^{-1} \otimes 1)(x * y)$. The map $\alpha$, followed by $1 * \lambda$, gives $\alpha^{-1}_{a, I, b} (1 \otimes \lambda_b^{-1})(x * y)$. The two are equal by the triangle of $\mathcal{A}$.

*Closed.* A family as in @eq:cody-day-maps gives for $x \in F(a)$ the transformation $\psi(x, -) \colon G \to H(a \otimes -)$, natural in $a$. This is a map $F \to [G, H]$, and each such map comes from one family. For the other side, fix $y$ instead of $x$.

*Braiding.* The family $(x, y) \mapsto \sigma_{b, a}(y * x) \in (G * F)(a \otimes b)$ is natural, so it defines $\sigma \colon F * G \to G * F$. The inverse sends $y * x$ to $\sigma_{b, a}^{-1}(x * y)$. For the hexagon @eq:mcc-hexagon take $(x * y) * z$. The two sides are
$$ \alpha^{-1}_{a, b, c} \, \sigma_{b \otimes c, a} \, \alpha^{-1}_{b, c, a} (y * (z * x)) \quad \text{and} \quad (\sigma_{b, a} \otimes 1) \, \alpha^{-1}_{b, a, c} \, (1 \otimes \sigma_{c, a}) (y * (z * x)) . $$
They are equal by the other hexagon of @def:mcc-braided, for the objects $b, c, a$. So each hexagon for $*$ follows from the other one in $\mathcal{A}$. In the symmetric case $\sigma \sigma (x * y) = \sigma_{b, a} \sigma_{a, b} (x * y) = x * y$.

*Yoneda.* By the Yoneda lemma in two variables, the natural families $\mathcal{A}(a, a') \times \mathcal{A}(b, b') \to K(a' \otimes b')$ are the elements of $K(a \otimes b)$, that is, the maps $\mathcal{A}(a \otimes b, -) \to K$. So the map $u * v \mapsto u \otimes v$ is an isomorphism. The unit $J$ is $\mathsf{y}(I)$. In $\mathcal{A}^{\mathrm{op}}$ the associator is the morphism $\alpha^{-1}$ of $\mathcal{A}$. Both ways around the square @eq:mnct-lax-assoc send $(1_a * 1_b) * 1_c$ to $\alpha^{-1}_{a, b, c}$. Both ways around the unit squares send the generators to $\lambda^{-1}_a$ and $\rho^{-1}_a$.
:::

## Monoids for the convolution

::: theorem thm:cody-day-monoids (Monoids are lax monoidal functors)
Let $\mathcal{A}$ be a small monoidal category. The category of monoids in $([\mathcal{A}, \mathsf{Set}], *, J)$ is isomorphic to the category of lax monoidal functors $\mathcal{A} \to \mathsf{Set}$ and monoidal transformations. A monoid $(M, \mu, \eta)$ corresponds to the functor $M$ with $\varphi(x, y) = \mu(x * y)$ and $\varphi_0 = \eta(1_I) \in M(I)$.
:::

::: proof
By @lem:cody-day-maps the maps $\mu \colon M * M \to M$ are the natural families $\varphi \colon M(a) \times M(b) \to M(a \otimes b)$. By the Yoneda lemma the maps $\eta \colon J \to M$ are the elements $\varphi_0$ of $M(I)$. We compare the axioms on generators.

On $(x * y) * z$ the two sides of $\mu (\mu * 1) = \mu (1 * \mu) \alpha$ are $\varphi(\varphi(x, y), z)$ and $\alpha^{-1}_{a, b, c} \, \varphi(x, \varphi(y, z))$. Apply $\alpha_{a, b, c}$: this is @eq:mnct-lax-assoc. On $1_I * x$ the two sides of $\mu (\eta * 1) = \lambda$ are $\varphi(\varphi_0, x)$ and $\lambda_a^{-1} x$. This is one half of @eq:mnct-lax-unit, and $\rho$ gives the other half. A transformation $t \colon M \to M'$ is a morphism of monoids if and only if $t(\varphi(x, y)) = \varphi'(t x, t y)$ and $t(\varphi_0) = \varphi'_0$. This is @eq:mnct-transformation.
:::

::: example ex:cody-graded (Graded monoids, algebras and spaces)
Let $\mathcal{A} = \mathbb{N}$ with addition and identity morphisms only. A monoid for @eq:cody-cauchy-product is a *graded monoid*: sets $M_n$ with an associative product $M_i \times M_j \to M_{i + j}$ and a unit in $M_0$. An example is the set $M_n$ of the words of length $n$. The spaces $K[M_n]$ with the bases $M_n$ then form a graded algebra (@prop:mnct-compose).

If we use vector spaces, $\otimes_K$ and $\oplus$ in @eq:cody-day, and a group $G$ with identity morphisms only for $\mathcal{A}$, we get $(V * W)_c = \bigoplus_{a b = c} V_a \otimes W_b$. This is the tensor product of $G$-graded spaces from @def:mnct-graded.
:::

## Species

Let $\mathsf{Bij}$ be the category of finite sets and bijections, with the disjoint union as product. A functor $F \colon \mathsf{Bij} \to \mathsf{Set}$ is a *species* [@joyal1981]. Think of $F(U)$ as a set of structures on $U$, such as the trees with the labels $U$. A bijection changes the labels. The category $\mathsf{Bij}$ is not small, but each object is isomorphic to one of the sets $\{1, \ldots, n\}$, so the coends exist.

::: proposition prop:cody-species (The product of species)
For species $F$ and $G$ and a finite set $U$ there is a natural bijection
$$ (F * G)(U) \cong \coprod_{S \subseteq U} F(S) \times G(U \setminus S) . $$ {#eq:cody-species}
Let $E(U) = \{\ast\}$, let $\operatorname{Per}(U)$ be the set of permutations of $U$, and $\operatorname{Der}(U)$ the set of permutations with no fixed point. Then $\operatorname{Per} \cong E * \operatorname{Der}$.
:::

::: proof
Let $h \colon A \amalg B \to U$ be a bijection. Send $[h; x, y]$ to the subset $S = h(A)$ with the structures $h|_A x$ and $h|_B y$. For bijections $f$ and $g$, the triples $(h (f \amalg g); x, y)$ and $(h; f x, g y)$ have the same image, so the map is well defined. The inverse sends $(S, x, y)$ to $[\mathrm{id}; x, y]$, where $\mathrm{id}$ is the map $S \amalg (U \setminus S) \to U$. Indeed, @eq:cody-day-rule gives $[h; x, y] = [\mathrm{id}; h|_A x, h|_B y]$.

A permutation of $U$ is given by the set $S$ of its fixed points and a permutation of $U \setminus S$ with no fixed point. A change of labels respects this.
:::

Let $d_k$ be the number of permutations of $k$ elements with no fixed point. For $n$ elements we count $n! = \sum_{k} \binom{n}{k} d_{n - k}$. With $d_0, \ldots, d_4 = 1, 0, 1, 2, 9$ this is $24 = 1 \cdot 9 + 4 \cdot 2 + 6 \cdot 1 + 4 \cdot 0 + 1 \cdot 1$, the five rows of @fig:cody-species. The product $*$ becomes the product of the power series $\sum_n |F(\{1, \ldots, n\})| \, t^n / n!$.

The program follows @eq:cody-species.

```go file=examples/F14/species/species.go region=product
// Species lists the structures of one kind on a list of labels.
type Species func(labels []int) []string

// Product is the Day convolution: a structure of f on a part of the labels
// and a structure of g on the rest.
func Product(f, g Species) Species {
    return func(labels []int) (out []string) {
        for mask := range 1 << len(labels) {
            part, rest := split(labels, mask)
            for _, x := range f(part) {
                for _, y := range g(rest) {
                    out = append(out, x+" * "+y)
                }
            }
        }
        return out
    }
}
```

::: check chk:cody-day
1. Compute $(1, 0, 2) * (0, 3, 1)$ for sequences of sizes, with zeros after the last entry.
2. Let $\mathcal{A} = \mathbb{N}$. What are $J$ and $\mathsf{y}(n)$, and what does part 4 of @thm:cody-day say?
3. Count $(E * E)(U)$ for a set $U$ with $n$ elements. What does an element describe?
:::
