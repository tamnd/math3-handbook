---
title: A category enriched in itself
---

The linear maps from $V$ to $W$ form a vector space, so $\mathsf{Vect}_K$ is enriched over $\mathsf{Vect}_K$. The sets are enriched over the sets. On $[0, \infty]$ the number $(v - u)^+$ is a distance from $u$ to $v$. What do these three bases have in common? Each of them is closed.

## The base as an enriched category

Let $\mathcal{V}$ be a closed monoidal category (@def:mcc-closed). A morphism $f \colon X \to [Y, Z]$ has a transpose $X \otimes Y \to Z$ by @eq:mcc-closed. We write
$$ f^\flat = \operatorname{ev} \circ (f \otimes 1_Y) \colon X \otimes Y \to Z . $$ {#eq:enrc-flat}
Then $f \mapsto f^\flat$ is a bijection $\mathcal{V}(X, [Y, Z]) \cong \mathcal{V}(X \otimes Y, Z)$, and $(f \circ u)^\flat = f^\flat \circ (u \otimes 1_Y)$.

::: theorem thm:enrc-self (A closed category is enriched in itself)
Let $\mathcal{V}$ be a closed monoidal category. The objects of $\mathcal{V}$ with the hom objects $\mathcal{V}(Y, Z) = [Y, Z]$ form a $\mathcal{V}$-category. Its composition $M \colon [Z, W] \otimes [Y, Z] \to [Y, W]$ and its units $j_Y \colon I \to [Y, Y]$ are given by
$$ M^\flat = \operatorname{ev} \circ (1 \otimes \operatorname{ev}) \colon [Z, W] \otimes [Y, Z] \otimes Y \to [Z, W] \otimes Z \to W , \qquad j_Y^\flat = \lambda_Y . $$
Its underlying category is isomorphic to $\mathcal{V}$, by $f \mapsto f^\flat$ for $f \colon I \to [Y, Z]$.
:::

::: proof
Let $f \colon X \to [Z, W]$ and $g \colon X' \to [Y, Z]$. By @eq:enrc-flat for $M \circ (f \otimes g)$ and the interchange law,
$$ (f \cdot g)^\flat = \operatorname{ev} \circ (1 \otimes \operatorname{ev}) \circ (f \otimes g \otimes 1_Y) = \operatorname{ev} \circ \bigl( f \otimes g^\flat \bigr) = f^\flat \circ (1_X \otimes g^\flat) . $$ {#eq:enrc-flat-dot}
Use it twice for $h \colon X'' \to [U, Y]$. Then $((f \cdot g) \cdot h)^\flat$ and $(f \cdot (g \cdot h))^\flat$ are both $f^\flat \circ (1_X \otimes g^\flat) \circ (1_X \otimes 1_{X'} \otimes h^\flat)$. Since $\flat$ is a bijection, the dot is associative. With units left out, $j_Y^\flat = 1_Y$, so $(j_Z \cdot g)^\flat = g^\flat$ and $(f \cdot j_Z)^\flat = f^\flat$. These are the laws @eq:enrc-dot-laws. For $X = X' = I$, @eq:enrc-flat-dot says $(f \cdot g)^\flat = f^\flat \circ g^\flat$, so $\flat$ is a functor from the underlying category to $\mathcal{V}$, and it is bijective on objects and morphisms.
:::

The proof needs no braiding. For $\mathcal{V} = [0, \infty]$ the theorem says that $d(u, v) = (v - u)^+$ is a Lawvere metric.

We can now speak of $\mathcal{V}$-functors $F \colon \mathcal{A} \to \mathcal{V}$. For $f \colon X \to \mathcal{A}(a, b)$ and $x \colon Y \to F(a)$ put
$$ f \cdot x = F(f)^\flat \circ (1_X \otimes x) \colon X \otimes Y \to F(b) , \quad \text{so} \quad (f \cdot g) \cdot x = f \cdot (g \cdot x) , \quad j_a \cdot x = x . $$ {#eq:enrc-action}
The two laws are $F(f \cdot g) = F(f) \cdot F(g)$ and $F(j_a) = j_{F(a)}$, by @eq:enrc-flat-dot. So a $\mathcal{V}$-functor to $\mathcal{V}$ is a family of morphisms $\mathcal{A}(a, b) \otimes F(a) \to F(b)$ with these laws. For the category $\mathsf{B}A$ of an algebra it is a left $A$-module. For a Lawvere metric space it is a function $g$ with $g(y) \le g(x) + d(x, y)$. The composition of $\mathcal{A}$ is such a family for $F(b) = \mathcal{A}(a, b)$. So $\mathcal{A}(a, -)$ is a $\mathcal{V}$-functor $\mathcal{A} \to \mathcal{V}$, and $f \cdot x$ is the dot of @eq:enrc-dot.

## Tensors and cotensors

*From here to the end of the chapter $\mathcal{V}$ is a closed symmetric monoidal category.* A set $S$ and a vector space $V$ give the space $V^S$ of all functions $S \to V$. A linear map $W \to V^S$ is a map $S \to \operatorname{Hom}(W, V)$. This is a cotensor.

::: definition def:enrc-tensored (Tensors and cotensors)
Let $\mathcal{B}$ be a $\mathcal{V}$-category, $b$ an object of $\mathcal{B}$ and $X$ an object of $\mathcal{V}$.

A *cotensor* of $b$ with $X$ is an object $X \pitchfork b$ with a morphism $\varepsilon \colon X \to \mathcal{B}(X \pitchfork b, b)$ such that for each object $c$ the transpose of $(\varepsilon \cdot 1) \circ \sigma$ is an isomorphism
$$ \mathcal{B}(c, X \pitchfork b) \cong [X, \mathcal{B}(c, b)] . $$ {#eq:enrc-cotensor}
A *tensor* of $b$ with $X$ is an object $X \odot b$ with a morphism $\eta \colon X \to \mathcal{B}(b, X \odot b)$ such that for each $c$ the transpose of $1 \cdot \eta$ is an isomorphism $\mathcal{B}(X \odot b, c) \cong [X, \mathcal{B}(b, c)]$.

A $\mathcal{V}$-category is a **tensored category** if all tensors exist, and a **cotensored category** if all cotensors exist.
:::

In terms of morphisms, $Y \to \mathcal{B}(c, X \pitchfork b)$ is the same as $Y \otimes X \to \mathcal{B}(c, b)$.

::: example ex:enrc-cotensors (Cotensors)
1. *Sets and spaces.* For $\mathcal{V} = \mathsf{Set}$ and $\mathcal{B} = \mathsf{Vect}_K$ we have $S \pitchfork V = V^S$ and $S \odot V = \bigoplus_{s \in S} V$. For $\mathsf{Vect}_K$ over itself, $U \pitchfork V = [U, V]$ and $U \odot V = U \otimes V$.
2. *The base.* In the same way $X \pitchfork Y = [X, Y]$ and $X \odot Y = X \otimes Y$ in each $\mathcal{V}$, with $\varepsilon^\flat = \operatorname{ev} \circ \sigma$ and $\eta^\flat = 1$. For the tensor, the morphisms from $U$ to both sides are the morphisms $U \otimes X \otimes Y \to c$. For the cotensor they are the morphisms $U \otimes c \otimes X \to Y$ and $U \otimes X \otimes c \to Y$, and the symmetry matches them.
3. *The one-way line.* On $\mathbb{R}$ with $d(x, y) = (y - x)^+$ let $0 \le r < \infty$. Then $r \pitchfork b = b - r$, since $((b - x)^+ - r)^+ = (b - r - x)^+$ is the distance from $x$ to $b - r$. In the same way $r \odot b = b + r$. For $r = \infty$ a cotensor would have distance $0$ from each $x$, and there is no such real number.
:::

## The object of transformations

The natural transformations between two linear functors form a vector space. In general we want an object of $\mathcal{V}$ for them. What should a morphism from $X$ into it be?

::: definition def:enrc-family (Transformations of shape $X$)
Let $F, G \colon \mathcal{A} \to \mathcal{B}$ be $\mathcal{V}$-functors and $X$ an object of $\mathcal{V}$. A *transformation of shape* $X$ from $F$ to $G$ is a family $\theta_a \colon X \to \mathcal{B}(F(a), G(a))$ with
$$ \theta_b \cdot F_{a, b} = (G_{a, b} \cdot \theta_a) \circ \sigma_{X, \mathcal{A}(a, b)} \colon X \otimes \mathcal{A}(a, b) \to \mathcal{B}(F(a), G(b)) . $$ {#eq:enrc-family}
:::

For $X = I$ this is a $\mathcal{V}$-natural transformation, since $\sigma_{I, Y} = 1_Y$.

::: proposition prop:enrc-functor-category (The enriched functor category)
Let $\mathcal{V}$ be a closed symmetric monoidal category with all small limits, $\mathcal{A}$ a small $\mathcal{V}$-category and $\mathcal{B}$ a $\mathcal{V}$-category.

1. For $\mathcal{V}$-functors $F, G \colon \mathcal{A} \to \mathcal{B}$ there are an object $[\mathcal{A}, \mathcal{B}](F, G)$ of $\mathcal{V}$ and a transformation $\omega$ of this shape from $F$ to $G$, such that each transformation of shape $X$ is $(\omega_a \circ u)_a$ for exactly one $u \colon X \to [\mathcal{A}, \mathcal{B}](F, G)$. The object is an equalizer
$$ [\mathcal{A}, \mathcal{B}](F, G) \to \prod_a \mathcal{B}(F(a), G(a)) \rightrightarrows \prod_{a, b} \, [\mathcal{A}(a, b), \mathcal{B}(F(a), G(b))] . $$ {#eq:enrc-equalizer}
2. The $\mathcal{V}$-functors $\mathcal{A} \to \mathcal{B}$ with these hom objects form a $\mathcal{V}$-category $[\mathcal{A}, \mathcal{B}]$. Its underlying category is the category of $\mathcal{V}$-functors and $\mathcal{V}$-natural transformations.
:::

::: proof
Let the two arrows have as components at $(a, b)$ the transposes of $1 \cdot F_{a, b}$ and $(G_{a, b} \cdot 1) \circ \sigma$, after the projections to $\mathcal{B}(F(b), G(b))$ and $\mathcal{B}(F(a), G(a))$. A morphism $\theta$ from $X$ to the first product is a family $\theta_a$. The transposes of its two composites are the two sides of @eq:enrc-family. So the morphisms into the equalizer are the transformations of shape $X$, and this is part 1.

For part 2 let $\theta$ have shape $X$ from $F$ to $G$, and $\kappa$ shape $Y$ from $G$ to $H$. We write $A$ for $\mathcal{A}(a, b)$. Then
$$ \begin{aligned} (\kappa_b \cdot \theta_b) \cdot F_{a, b} &= (\kappa_b \cdot G_{a, b} \cdot \theta_a) \circ (1_Y \otimes \sigma_{X, A}) \\ &= (H_{a, b} \cdot \kappa_a \cdot \theta_a) \circ (\sigma_{Y, A} \otimes 1_X) \circ (1_Y \otimes \sigma_{X, A}) = (H_{a, b} \cdot (\kappa_a \cdot \theta_a)) \circ \sigma_{Y \otimes X, A} , \end{aligned} $$
where the last step is the second hexagon. So $\kappa_a \cdot \theta_a$ is a transformation of shape $Y \otimes X$. For the two universal families this gives by part 1 one morphism $M \colon [\mathcal{A}, \mathcal{B}](G, H) \otimes [\mathcal{A}, \mathcal{B}](F, G) \to [\mathcal{A}, \mathcal{B}](F, H)$ with $\omega_a \circ M = \omega_a \cdot \omega_a$. The family $j_{F(a)}$ gives the unit. The axioms hold after composition with each $\omega_a$, because they hold in $\mathcal{B}$, and so they hold by the uniqueness in part 1. For $X = I$, part 1 gives the last statement.
:::

The products run over the objects and the pairs of objects, so we need $\mathcal{A}$ small. Chapter 8 writes this object as an end $\int_a \mathcal{B}(F(a), G(a))$. For Lawvere metric spaces the equalizer is no condition, and the distance of two non-expanding maps $h, k \colon X \to Y$ is
$$ [X, Y](h, k) = \sup_{x \in X} d(h(x), k(x)) . $$ {#eq:enrc-sup}
For bounded real functions this is the uniform distance of N3 (@thm:ms-uniform-distance).

::: check chk:enrc-self
1. Find the space $[X, Y]$ for $X = \{\ast\}$ and any Lawvere metric space $Y$.
2. Find the cotensor and the tensor of a truth value $u$ with a truth value $v$.
:::
