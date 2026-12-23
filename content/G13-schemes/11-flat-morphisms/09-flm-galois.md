---
title: Galois descent
---

## Semilinear actions

Let $L/K$ be a finite Galois extension of fields with the [[galois-group|Galois group]] $G$. The map $K \to L$ is faithfully flat, so @thm:flm-descent applies. In this case a descent datum is an action of the group $G$.

A *semilinear action* of $G$ on an $L$-vector space $V$ is an action of $G$ on the additive group of $V$ with
$$ s(cv) = s(c)s(v) \qquad (s \in G,\ c \in L,\ v \in V) . $$ {#eq:flm-semilinear}
For example $G$ acts on $L \otimes_K W$ for a $K$-vector space $W$, by $s(c \otimes w) = s(c) \otimes w$. The set $V^G$ of the vectors that are fixed by all $s \in G$ is a $K$-subspace of $V$.

The dictionary is this. The map $L \otimes_K L \to \prod_{s \in G} L$, $a \otimes b \mapsto (s(a)b)_s$, is an isomorphism by @thm:ftgt-dedekind. So an $L \otimes_K L$-linear map $\varphi : V \otimes_K L \to L \otimes_K V$ is a family of additive maps $\varphi_s : V \to V$ with $\varphi_s(cv) = s(c)\varphi_s(v)$, and the cocycle condition becomes $\varphi_{st} = \varphi_s\varphi_t$. This is a semilinear action. We give a direct proof.

::: theorem thm:flm-galois (Galois descent for vector spaces) {lean="none: Mathlib has no Galois descent for vector spaces"}
Let $V$ be an $L$-vector space of any dimension with a semilinear action of $G$. Then
$$ \lambda : L \otimes_K V^G \to V, \qquad c \otimes v \mapsto cv $$ {#eq:flm-galois}
is an isomorphism of $L$-vector spaces, and it is compatible with the actions of $G$. In particular $\dim_K V^G = \dim_L V$.
:::

::: proof
*Injective.* We show that vectors of $V^G$ that are independent over $K$ are independent over $L$. Suppose not. Take a relation $c_1v_1 + \dots + c_rv_r = 0$ with $v_i \in V^G$ independent over $K$, $c_i \in L$ not all $0$, and $r$ as small as possible. Then all $c_i \neq 0$, and we can take $c_1 = 1$. For $s \in G$ we apply $s$ and subtract. This gives $\sum_{i \ge 2} (s(c_i) - c_i)v_i = 0$. This relation is shorter, so $s(c_i) = c_i$ for all $i$ and $s$. Hence $c_i \in K$, against the independence over $K$.

*Surjective.* Let $G = \{s_1, \dots, s_n\}$, and let $c_1, \dots, c_n$ be a basis of $L$ over $K$. For $v \in V$ the vectors
$$ w_i = \sum_{j = 1}^{n} s_j(c_iv) = \sum_{j = 1}^{n} s_j(c_i)s_j(v) $$
are in $V^G$. The matrix $(s_j(c_i))_{i,j}$ is invertible: a relation $\sum_j a_js_j(c_i) = 0$ for all $i$ would give $\sum_j a_js_j = 0$ on $L$, and by the [[independence-of-characters|independence of characters]] all $a_j$ are $0$ (@thm:ftgt-dedekind). So each $s_j(v)$ is a linear combination of the $w_i$ with coefficients in $L$. One of the $s_j$ is the identity, so $v$ is in the image of $\lambda$.

The compatibility is @eq:flm-semilinear for $v \in V^G$.
:::

So $W \mapsto L \otimes_K W$ and $V \mapsto V^G$ are inverse to each other up to isomorphism. This is **Galois descent**.

::: example ex:flm-real-structure (Two semilinear maps on the complex plane)
Let $K = \mathbb{R}$, $L = \mathbb{C}$ and $V = \mathbb{C}^2$. An action of $G$ is given by one map $\sigma$ with $\sigma(cv) = \bar{c}\sigma(v)$ and $\sigma^2 = \operatorname{id}$.

For $\sigma(z, w) = (\bar{w}, \bar{z})$ the fixed vectors are $(z, \bar{z})$ with $z \in \mathbb{C}$. They form a real plane with the basis $(1, 1)$, $(i, -i)$, and this is also a complex basis of $\mathbb{C}^2$. This is a real structure on $\mathbb{C}^2$ that is not the standard one $\mathbb{R}^2$.

The map $j(z, w) = (-\bar{w}, \bar{z})$ is semilinear too, but $j^2 = -\operatorname{id}$. So it is not an action of $G$, and its only fixed vector is $0$. But on the *lines* in $\mathbb{C}^2$ the square of $j$ is the identity. This will give a curve without real points.
:::

## Forms

A **form of a scheme** $X$ over $K$, for the extension $L/K$, is a scheme $Y$ over $K$ such that $Y_L$ and $X_L$ are isomorphic over $L$. Two different schemes over $K$ can become equal over $L$, and the group $G$ sees the difference. It acts on $Y_L = Y \times_{\operatorname{Spec} K} \operatorname{Spec} L$ through the second factor. For $s \in G$ let $\rho_s$ be the automorphism of $Y_L$ that comes from $s^{-1} : L \to L$. Then $\rho_{st} = \rho_s\rho_t$.

::: proposition prop:flm-galois-morphisms (Morphisms descend) {lean="none: the proof needs Galois descent for vector spaces, which Mathlib does not have"}
Let $X$ and $Y$ be schemes over $K$. The base change $f \mapsto f_L$ is a bijection from the morphisms $X \to Y$ over $K$ to the morphisms $g : X_L \to Y_L$ over $L$ with $g\rho_s = \rho_sg$ for all $s \in G$.
:::

::: proof
Let $q : X_L \to X$ be the projection. By @eq:fpr-base-change a morphism $g : X_L \to Y_L$ over $L$ is the same as a morphism $g' : X_L \to Y$ over $K$. The condition on $g$ means that $g'\rho_s = g'$ for all $s$. We must show that such a $g'$ is $f \circ q$ for exactly one $f : X \to Y$.

Let $\operatorname{Spec} R \subseteq X$ be open and $R' = R \otimes_K L$. Then $R = (R')^G$, because we can write the elements of $R'$ in a basis of $R$ over $K$. The morphism $q$ is finite and surjective, so it is closed (@prop:mph-finite-closed). Its fibres are the orbits of $G$. Indeed, let $\mathfrak{P}, \mathfrak{P}'$ be primes of $R'$ over the same prime of $R$. For $a \in \mathfrak{P}'$ the product $\prod_s s(a)$ is in $\mathfrak{P}' \cap R \subseteq \mathfrak{P}$, so $a$ is in one of the primes $s(\mathfrak{P})$. By prime avoidance (@prop:kpit-avoidance) $\mathfrak{P}' \subseteq s(\mathfrak{P})$ for one $s$, and these primes are equal by @prop:intx-incomparability.

So $g'$ is constant on the fibres of $q$. There is a unique map of sets $f$ with $g' = fq$, and it is continuous because $q$ is closed and surjective. If $h$ is a function on an open set $W \subseteq Y$, then its pullback to $q^{-1}(f^{-1}(W))$ is fixed by $G$, so it is a function on $f^{-1}(W)$. The maps on stalks are local, because their composites with the local homomorphisms of $q$ are those of $g'$. This makes $f$ a morphism of schemes, the only one with $g' = fq$.
:::

If $g$ is an isomorphism, then $g^{-1}$ commutes with the $\rho_s$ too, so $f$ is an isomorphism. Hence a form of $X$ is determined, up to isomorphism, by the action of $G$ on $X_L$ that it gives.

## A conic without real points

::: example ex:flm-conic (Two forms of the projective line)
Let $Q \subseteq \mathbb{P}^2_{\mathbb{R}}$ be the conic $x^2 + y^2 + z^2 = 0$. It has no real point, so it is not isomorphic to $\mathbb{P}^1_{\mathbb{R}}$. Over $\mathbb{C}$ we have the morphism
$$ \mathbb{P}^1_{\mathbb{C}} \to Q_{\mathbb{C}}, \qquad (u : v) \mapsto \bigl(u^2 - v^2 : 2uv : i(u^2 + v^2)\bigr) , $$ {#eq:flm-conic}
because $(u^2 - v^2)^2 + (2uv)^2 = (u^2 + v^2)^2$. The three forms are a basis of the forms of degree $2$. So this is a closed immersion into the plane, as in @ex:lbd-twisted-cubic, and its image is the integral curve $Q_{\mathbb{C}}$. Hence $Q$ is a form of $\mathbb{P}^1_{\mathbb{R}}$.

What is complex conjugation on $Q_{\mathbb{C}}$ in the coordinates $u, v$? If we put $(-\bar{v}, \bar{u})$ for $(u, v)$ in @eq:flm-conic, then we get
$$ (\bar{v}^2 - \bar{u}^2 : -2\bar{u}\bar{v} : i(\bar{u}^2 + \bar{v}^2)) = (\bar{u}^2 - \bar{v}^2 : 2\bar{u}\bar{v} : -i(\bar{u}^2 + \bar{v}^2)) , $$
the conjugate point. So conjugation is $(u : v) \mapsto (-\bar{v} : \bar{u})$. This is the map $j$ of @ex:flm-real-structure on lines. In the coordinate $c = u/v$ it is $c \mapsto -1/\bar{c}$.
:::

On the sphere of complex numbers, $c \mapsto -1/\bar{c}$ is the antipodal map (@fig:flm-conic). It has no fixed point, and this is again the fact that $Q$ has no real point. For $\mathbb{P}^1_{\mathbb{R}}$ the conjugation is $c \mapsto \bar{c}$, a reflection of the sphere with a circle of fixed points. In both cases a closed point of the curve is an orbit of the conjugation: a fixed point, or a pair of points with the residue field $\mathbb{C}$. There is no third form of $\mathbb{P}^1_{\mathbb{R}}$ over $\mathbb{C}$ (@exr:flm-real-forms).

::: figure fig:flm-conic {fig=g13-flm-conic width=0.9}
Complex conjugation on the sphere of complex points. Left: for the conic $x^2 + y^2 + z^2 = 0$ it is the antipodal map, and each point is moved. Right: for $\mathbb{P}^1_{\mathbb{R}}$ it is a reflection, and the points of a circle are fixed. The open dots are on the back of the sphere.
:::

::: check chk:flm-galois
1. Show that $\sigma(z) = i\bar{z}$ is a semilinear action of the Galois group on $\mathbb{C}$. Find the fixed vectors.
2. Let $X$ be two copies of $\operatorname{Spec} \mathbb{R}$. Find a form of $X$ over $\mathbb{C}$ that is not isomorphic to $X$. What is the action on the two points?
3. Is the conic $x^2 + y^2 = z^2$ over $\mathbb{R}$ isomorphic to $Q$ or to $\mathbb{P}^1_{\mathbb{R}}$?
4. In @eq:flm-galois let $G$ act on $V = L^n$ by $s(c_1, \dots, c_n) = (c_1, \dots, c_n)$. Why does the theorem not apply for $L \neq K$?
:::
