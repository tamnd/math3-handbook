---
title: Change of base
---

If you forget how long the trips take, the town still tells you where you can go. So a space over $[0, \infty]$ becomes a category over truth values. Which maps between two bases turn enriched categories into enriched categories?

Let $F \colon \mathcal{V} \to \mathcal{W}$ be a functor. We can apply $F$ to each hom object of a $\mathcal{V}$-category $\mathcal{A}$. Then $F(M)$ starts at $F(\mathcal{A}(b, c) \otimes \mathcal{A}(a, b))$, but to compose in $\mathcal{W}$ we must start at $F(\mathcal{A}(b, c)) \otimes F(\mathcal{A}(a, b))$. A lax monoidal functor (@def:mcc-monoidal-functor) has the missing arrow $\varphi$, and it points in the right direction.

::: definition def:enrc-change (Change of enrichment)
Let $(F, \varphi, \varphi_0) \colon \mathcal{V} \to \mathcal{W}$ be a lax monoidal functor and $\mathcal{A}$ a $\mathcal{V}$-category. The **change of enrichment** of $\mathcal{A}$ along $F$ is the $\mathcal{W}$-category $F_* \mathcal{A}$ with the objects of $\mathcal{A}$, the hom objects $F(\mathcal{A}(a, b))$, the composition $F(M) \circ \varphi$ and the units $F(j_a) \circ \varphi_0$.
:::

::: figure fig:enrc-base {fig=f14-enrc-base width=0.95}
Change of base. The functor $F$ carries the composition of $\mathcal{A}$ in the top row to the lower right arrow. The composite of the lower row is the new composition. At the right the same for the square root on $[0, \infty]$, with the distances $9$, $16$ and $25$.
:::

::: theorem thm:enrc-change (Change of base)
Let $(F, \varphi, \varphi_0) \colon \mathcal{V} \to \mathcal{W}$ be a lax monoidal functor between monoidal categories. Then $F_* \mathcal{A}$ is a $\mathcal{W}$-category for each $\mathcal{V}$-category $\mathcal{A}$. A $\mathcal{V}$-functor $H$ gives the $\mathcal{W}$-functor $F_* H$ with the morphisms $F(H_{a, b})$, and a $\mathcal{V}$-natural transformation $\theta$ gives the $\mathcal{W}$-natural transformation with the components $F(\theta_a) \circ \varphi_0$. All composites and identities of @prop:enrc-two-category are kept, so $F_*$ is a 2-functor from $\mathcal{V}$-categories to $\mathcal{W}$-categories.
:::

::: proof
For $f \colon X \to \mathcal{A}(b, c)$ and $g \colon Y \to \mathcal{A}(a, b)$ in $\mathcal{V}$, the dot of $F_* \mathcal{A}$ is
$$ F(f) \cdot F(g) = F(M) \circ \varphi \circ (F(f) \otimes F(g)) = F(f \cdot g) \circ \varphi_{X, Y} , $$ {#eq:enrc-change-dot}
by the naturality of $\varphi$. Let $f$, $g$, $h$ be the identities of three hom objects $A_3$, $A_2$, $A_1$. Then
$$ \begin{aligned} (F(f) \cdot F(g)) \cdot F(h) &= F((f \cdot g) \cdot h) \circ \varphi_{A_3 \otimes A_2, A_1} \circ (\varphi_{A_3, A_2} \otimes 1) , \\ F(f) \cdot (F(g) \cdot F(h)) &= F(f \cdot (g \cdot h)) \circ \varphi_{A_3, A_2 \otimes A_1} \circ (1 \otimes \varphi_{A_2, A_1}) . \end{aligned} $$
By @eq:enrc-dot-laws and the associative law @eq:mnct-lax-assoc of $\varphi$ these are equal. For the unit, @eq:enrc-change-dot and the first equation of @eq:mnct-lax-unit give
$$ (F(j_b) \circ \varphi_0) \cdot F(g) = F(j_b \cdot g) \circ \varphi_{I, Y} \circ (\varphi_0 \otimes 1) = F(g) , $$
and the other side is the same with the second equation. So $F_* \mathcal{A}$ is a $\mathcal{W}$-category.

For $H$ we have $F(H(f)) \cdot F(H(g)) = F(H(f \cdot g)) \circ \varphi$ by @eq:enrc-change-dot, so $F_* H$ keeps the composition, and $F(H(j_a)) \circ \varphi_0$ is the new unit. For $\theta \colon H \Rightarrow K$ put $\bar\theta_a = F(\theta_a) \circ \varphi_0$. Then
$$ \bar\theta_b \cdot F(H_{a, b}) = F(\theta_b \cdot H_{a, b}) \circ \varphi_{I, \mathcal{A}(a, b)} \circ (\varphi_0 \otimes 1) = F(\theta_b \cdot H_{a, b}) , $$
again by @eq:mnct-lax-unit, and $F(K_{a, b}) \cdot \bar\theta_a = F(K_{a, b} \cdot \theta_a)$ in the same way. By @eq:enrc-natural for $\theta$ they agree. The same computation with $\kappa_a$ in the place of $K_{a, b}$ gives $\bar\kappa_a \cdot \bar\theta_a = F(\kappa_a \cdot \theta_a) \circ \varphi_0$, so vertical composites are kept. A horizontal composite is a dot of two such families, so it is kept too.
:::

No braiding occurs in the proof, and $\varphi$ need not be invertible. For lax monoidal functors $F$ and $G$ we have $(G \circ F)_* = G_* \circ F_*$, by the formulas of @prop:mnct-compose.

::: example ex:enrc-changes (Two changes of a distance)
1. *Reach.* Let $R(u) = 1$ for $u < \infty$ and $R(\infty) = 0$. From $u \ge v$ follows $R(u) \le R(v)$, and $u + v$ is finite exactly if $u$ and $v$ are. So $R$ is a strong monoidal functor to the truth values. In $R_* X$ we have $x \le y$ if one can get from $x$ to $y$.
2. *Square roots.* The function $u \mapsto \sqrt{u}$ is monotone with $\sqrt{0} = 0$, and $\varphi_{u, v}$ is the inequality $\sqrt{u} + \sqrt{v} \ge \sqrt{u + v}$. It holds since the square of the left side is $u + v + 2 \sqrt{u v}$. So with $d$ also $\sqrt{d}$ is a Lawvere metric. The square $u \mapsto u^2$ is not lax: for $u = v = 1$ we would need $2 \ge 4$.
:::

## The underlying category

::: definition def:enrc-underlying (Underlying category)
Let $\mathcal{V}$ be locally small. The *underlying category* $\mathcal{A}_0$ of a $\mathcal{V}$-category $\mathcal{A}$ is its change of enrichment along the lax monoidal functor $\operatorname{Hom}(I, -) \colon \mathcal{V} \to \mathsf{Set}$ of @prop:mnct-points. So $\mathcal{A}_0(a, b)$ is the set of morphisms $I \to \mathcal{A}(a, b)$, with the composition $f \cdot g$ and the identities $j_a$.
:::

By @thm:enrc-change a $\mathcal{V}$-functor $F$ has an underlying functor $F_0$. A $\mathcal{V}$-natural transformation is a natural transformation $F_0 \Rightarrow G_0$ with more conditions, because @eq:enrc-natural speaks of all of $\mathcal{A}(a, b)$.

For $\mathcal{V} = \mathsf{Vect}_K$ a linear map $K \to \mathcal{A}(a, b)$ is a vector. So $\mathcal{A}_0$ has all vectors as morphisms, but not their sums and scalar multiples. How much is lost?

::: proposition prop:enrc-underlying (The underlying category forgets structure)
Let $s$ be an automorphism of the field $K$, and let $\mathcal{A}$ be a $K$-linear category. Let $\mathcal{A}^s$ have the same objects, morphisms, sums and composition, with the new scalar multiplication $c \bullet f = s(c) f$. Then $\mathcal{A}^s$ is a $K$-linear category with the same underlying category as $\mathcal{A}$. There are $K$ and $s$ and a category $\mathcal{A}$ with one object such that $\mathcal{A}$ and $\mathcal{A}^s$ are not isomorphic as $K$-linear categories.
:::

::: proof
Since $s$ is a ring homomorphism, $\bullet$ makes each hom set a vector space. Composition stays bilinear, because $(c \bullet f) \circ g = s(c) (f \circ g) = c \bullet (f \circ g)$, and the same for $g$.

For the example take $K = \mathbb{Q}(\sqrt 2)$ with $s(\sqrt 2) = - \sqrt 2$, the algebra $A = K[x] / (x^2 - \sqrt 2)$ and $\mathcal{A} = \mathsf{B}A$. In $A^s$ we have $x^2 = \sqrt 2 = (- \sqrt 2) \bullet 1$. An isomorphism $\mathcal{A} \to \mathcal{A}^s$ is an isomorphism of algebras $A \to A^s$. It would send $x$ to an element $y$ with $y^2 = \sqrt 2 \bullet 1 = - \sqrt 2$, computed in $A$. Write $y = p + q x$ with $p, q \in K$. Then $y^2 = p^2 + \sqrt 2 \, q^2 + 2 p q x$, so $p q = 0$. If $p = 0$, then $q^2 = -1$. If $q = 0$, then $p^2 = - \sqrt 2$. Both are impossible, because $K$ lies in $\mathbb{R}$.
:::

So the hom objects are data that $\mathcal{A}_0$ does not determine. For a metric space almost all is lost: only the points remain.

::: check chk:enrc-base
1. Is $u \mapsto \min(u, 1)$ a lax monoidal functor from $[0, \infty]$ to itself? Which distance does it make from $d$?
2. The forgetful functor $\mathsf{Vect}_K \to \mathsf{Ab}$ is lax monoidal. What is $\varphi_{V, W}$, and is it invertible?
:::
