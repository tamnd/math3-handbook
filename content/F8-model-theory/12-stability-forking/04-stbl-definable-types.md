---
title: Definable types and stable theories
---

We now let all formulas be stable at once. Then a complete type is known by a list of formulas in its parameters.

::: definition def:stbl-definable-type (Definable type)
Let $\mathfrak{M} \models T$, $A \subseteq M$ and $p \in S_n(A)$. The type $p$ is a **definable type** if for each $\mathcal{L}$-formula $\varphi(x, y)$ there is an $\mathcal{L}(A)$-formula $d_p \varphi(y)$ such that for all tuples $b$ in $A$
$$ \varphi(x, b) \in p \quad \text{if and only if} \quad \mathfrak{M} \models d_p \varphi(b) . $$
:::

The formula $d_p \varphi$ has no $x$ in it. It is a question about the parameter only. If $A = M$ is a model, then $d_p \varphi$ is unique up to equivalence: two such formulas define the same subset of $\mathfrak{M}$, so they are equivalent in $\mathfrak{M}$ and in each elementary extension. Over a smaller set $A$ this can fail, since the condition speaks only about tuples in $A$.

::: example ex:stbl-classes (Three kinds of types and their definitions)
Let $E$ be an equivalence relation with infinitely many classes, all of them infinite, on a countable set $M$. By @ex:morr-stable-examples there are three kinds of types in $S_1(M)$. Here are their definitions for the two formulas $x = y$ and $x \mathrel{E} y$.

| The type $p$ | $d_p(x = y)$ | $d_p(x \mathrel{E} y)$ |
|---|---|---|
| the type of an element $m \in M$ | $y = m$ | $y \mathrel{E} m$ |
| a new element in the class of $m$ | $y \neq y$ | $y \mathrel{E} m$ |
| an element of a new class | $y \neq y$ | $y \neq y$ |

There are countably many types: one for each element of $M$, one for each class, and one more. @fig:stbl-definable shows the second kind.
:::

::: figure fig:stbl-definable {fig=f8-stbl-definable width=0.72}
The type $p$ of a new element $a$ in the class of $m$. The classes are rows. The shaded set is the definition: it consists of the $b \in M$ with $(x \mathrel{E} b) \in p$. The picture shows four classes with a few points each. There are infinitely many of both.
:::

## The count of all types

Recall from Section 10.4 that $T$ is $\kappa$-stable if $\lvert S_1(A) \rvert \leq \kappa$ for each subset $A$ of a model with $\lvert A \rvert \leq \kappa$.

::: theorem thm:stbl-stable-theories (Stable theories)
Let $T$ be a complete theory with infinite models. The following are equivalent.

1. $T$ is stable.
2. Each type $p \in S_n(A)$ is definable, for each subset $A$ of a model of $T$ and each $n \geq 1$.
3. $\lvert S_n(A) \rvert \leq (\lvert A \rvert + \lvert \mathcal{L} \rvert)^{\lvert \mathcal{L} \rvert}$ for each subset $A$ of a model of $T$ and each $n \geq 1$.
4. $T$ is $\kappa$-stable for some infinite cardinal $\kappa$.
:::

::: proof
*From 1 to 2.* Let $p \in S_n(A)$ and let $\varphi(x, y)$ be a formula. The formulas $\varphi(x, b)$ and $\neg \varphi(x, b)$ in $p$ with $b$ in $A$ form a φ-type over $A$. By part 5 of @thm:stbl-equivalents it has a definition by an $\mathcal{L}(A)$-formula. This is $d_p \varphi$.

*From 2 to 3.* A type $p \in S_n(A)$ is determined by the function that sends each formula $\varphi(x, y)$ to $d_p \varphi$. There are at most $\lvert \mathcal{L} \rvert$ formulas $\varphi$, and at most $\lvert A \rvert + \lvert \mathcal{L} \rvert$ formulas over $A$. So there are at most $(\lvert A \rvert + \lvert \mathcal{L} \rvert)^{\lvert \mathcal{L} \rvert}$ such functions.

*From 3 to 4.* Let $\kappa = 2^{\lvert \mathcal{L} \rvert}$. If $\lvert A \rvert \leq \kappa$, then $\lvert S_1(A) \rvert \leq \kappa^{\lvert \mathcal{L} \rvert} = 2^{\lvert \mathcal{L} \rvert \cdot \lvert \mathcal{L} \rvert} = \kappa$, by @prop:crd-power-laws and @thm:crd-hessenberg.

*From 4 to 1.* Let $\varphi(x, y)$ have the order property, and let $\kappa$ be any infinite cardinal. We find a set $A$ with $\lvert A \rvert \leq \kappa$ and more than $\kappa$ types over it.

Let $\mu$ be the least cardinal with $2^\mu > \kappa$. Then $\mu$ is infinite, $\mu \leq \kappa$, and $2^{\lvert \alpha \rvert} \leq \kappa$ for each $\alpha < \mu$. Let $I$ be the set of all functions $f \colon \mu \to \{0, 1\}$. We order it like words in a dictionary: $f < g$ if $f(\alpha) = 0$ and $g(\alpha) = 1$ at the first place $\alpha$ where they differ. Let $D$ be the set of the functions in $I$ that are $0$ from some place $\alpha < \mu$ on. For each $\alpha$ there are at most $2^{\lvert \alpha \rvert} \leq \kappa$ of them, so $\lvert D \rvert \leq \mu \cdot \kappa = \kappa$.

If $f < g$, then there is some $d \in D$ with $f < d \leq g$. For let $\alpha$ be the first place where $f$ and $g$ differ. Let $d$ agree with $g$ up to $\alpha$ and at $\alpha$, and let it be $0$ after $\alpha$. Then $d \in D$, and $f < d$ since $d(\alpha) = 1$. If $d \neq g$, then at the first place where they differ $d$ has the value $0$, so $d < g$.

By @lem:stbl-staircases there are tuples $a_f, b_f$ for $f \in I$ in some model such that $\varphi(a_f, b_g)$ is true if and only if $f < g$. Let $A$ be the set of the entries of all $b_d$ with $d \in D$. Then $\lvert A \rvert \leq \kappa$. For $f < g$ choose $d \in D$ with $f < d \leq g$. Then $\varphi(a_f, b_d)$ is true and $\varphi(a_g, b_d)$ is false. So the tuples $a_f$ have different types over $A$, and there are $2^\mu > \kappa$ of them. By @lem:morr-stable-tuples, $T$ is not $\kappa$-stable.
:::

The order in this proof has more than $\kappa$ points, and the small set $D$ separates them. For $\kappa = \aleph_0$ we have $\mu = \aleph_0$, and the picture is the one of the real numbers and the rational numbers.

By part 3 a stable theory is $\kappa$-stable for each $\kappa$ with $\kappa^{\lvert \mathcal{L} \rvert} = \kappa$. A totally transcendental theory is $\kappa$-stable for $\kappa = \lvert \mathcal{L} \rvert$ (@thm:morr-totally-transcendental), so it is stable by part 4. So all examples of Chapter 10 with a rank are stable: infinite sets, vector spaces, algebraically closed fields, and equivalence relations with infinitely many infinite classes. The converse is false. @exr:stbl-integers shows that $(\mathbb{Z}, +)$ is stable and not ω-stable. Two large classes of stable theories need more algebra than this chapter has. They are the separably closed fields and the modules over any ring. The lecture notes of Chernikov name both, with sources [@chernikov2015, Example 2.48].

## Traces of outside sets

Let $\mathfrak{N}$ be an elementary extension of $\mathfrak{M}$ and let $e$ be a tuple in $\mathfrak{N}$. The formula $\varphi(x, e)$ defines a set in $\mathfrak{N}$. Which subset of $\mathfrak{M}$ does it cut out? In general this subset is new. In a stable theory it is not.

::: corollary cor:stbl-external (Sets that are defined from outside)
Let $\varphi(x, y)$ be a stable formula of $T$, let $\mathfrak{M} \preccurlyeq \mathfrak{N}$ be models of $T$, and let $e$ be a tuple in $\mathfrak{N}$. Then the set $\{a : a \text{ a tuple in } M \text{ with } \mathfrak{N} \models \varphi(a, e)\}$ is definable in $\mathfrak{M}$ with parameters in $M$.
:::

::: proof
By part 1 of @prop:stbl-boolean the opposite formula $\varphi^*(y, x)$ is stable. The tuple $e$ realizes one $\varphi^*$-type $p$ over $M$. It contains $\varphi^*(y, a)$ if and only if $\mathfrak{N} \models \varphi(a, e)$. By part 5 of @thm:stbl-equivalents there is an $\mathcal{L}(M)$-formula $\delta(x)$ with $\varphi^*(y, a) \in p$ if and only if $\mathfrak{M} \models \delta(a)$. So $\delta$ defines the set.
:::

In $(\mathbb{Q}, <) \preccurlyeq (\mathbb{R}, <)$ the formula $x < \sqrt{2}$ cuts out the rational numbers below $\sqrt{2}$. This set is not definable in $\mathbb{Q}$. By elimination (@thm:dfn-dlo-qe) a definable subset of $\mathbb{Q}$ is a finite union of points and of intervals with ends in $\mathbb{Q} \cup \{-\infty, \infty\}$. So the corollary fails for formulas with the order property.

::: example ex:stbl-curve-type (A definition by dimension)
Work in the field $\mathbb{C}$ with $x = (x_1, x_2)$ and let $\varphi(x, z)$ be $x_1 x_2 = z$. Let $C \subseteq \mathbb{C}^2$ be a definable set of degree $1$, and let $p$ be the type over $\mathbb{C}$ that contains $C$ and has the rank of $C$. By part 1 of @prop:morr-type-formula there is exactly one such type. It contains $\varphi(x, c)$ if and only if the part of $C$ with $x_1 x_2 = c$ has the same rank as $C$. This gives the definition in each case.

1. For the point $C = \{(a_1, a_2)\}$ it is $z = a_1 a_2$.
2. The hyperbola $C$ with the equation $x_1 x_2 = 1$ has rank $1$. The part with $x_1 x_2 = c$ is $C$ or empty, so the definition is $z = 1$.
3. For the diagonal $x_1 = x_2$ the part is given by $x_1^2 = c$. It has at most two points, so no $c$ is possible, and the definition is $z \neq z$.
4. For $C = \mathbb{C}^2$ of rank $2$ each part $x_1 x_2 = c$ has rank $1$. So the definition is $z \neq z$ again.

The hyperbola is in definable bijection with $\mathbb{C} \setminus \{0\}$, and the diagonal with $\mathbb{C}$. So both have degree $1$. The plane has degree $1$ too. By @cor:morr-transcendence-degree the only type over $\mathbb{C}$ of rank $2$ is that of two algebraically independent elements.
:::

::: check chk:stbl-definable-types

1. Let $\mathfrak{M}$ be an infinite set in the empty language. Give $d_p(x = y)$ for each $p \in S_1(M)$.
2. Let $T$ be stable in a countable language. How many types can $S_1(A)$ have for a countable set $A$, at most? And for a set $A$ of size $2^{\aleph_0}$?
3. In @ex:stbl-curve-type let $C$ be the line $x_1 = 0$. Find the definition of $p$ for $\varphi$.
:::
