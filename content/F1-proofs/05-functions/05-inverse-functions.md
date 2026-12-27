---
title: Inverse functions
---

The function $f(x) = 3x + 2$ multiplies by 3 and then adds 2. To undo it, you subtract 2 and then divide by 3. The function $g(y) = \tfrac{y - 2}{3}$ that does this is the inverse of $f$. This section asks which functions can be undone, and the answer is: exactly the bijections.

## The inverse of a function

::: definition def:inverse-function (Inverse function)
Let $f \colon A \to B$. A function $g \colon B \to A$ is an **inverse function** of $f$ if
$$ g \circ f = \operatorname{id}_A \qquad\text{and}\qquad f \circ g = \operatorname{id}_B , $$
that is, $g(f(a)) = a$ for each $a \in A$ and $f(g(b)) = b$ for each $b \in B$. A function that has an inverse is called invertible.
:::

::: lean def:inverse-function
:::

Both equations are needed. The first says that $g$ undoes $f$. The second says that $f$ undoes $g$. For $f(x) = 3x + 2$ and $g(y) = \tfrac{y - 2}{3}$ we check both:
$$ g(f(x)) = \frac{(3x + 2) - 2}{3} = x, \qquad f(g(y)) = 3 \cdot \frac{y - 2}{3} + 2 = y . $$

A function has at most one inverse. Suppose that $g$ and $h$ are inverses of $f$. Then, with @prop:fun-comp-assoc,
$$ g = g \circ \operatorname{id}_B = g \circ (f \circ h) = (g \circ f) \circ h = \operatorname{id}_A \circ h = h . $$
So we can speak of the inverse, and we write it $f^{-1}$. The functions $f$ and $f^{-1}$ undo each other, so $f$ is the inverse of $f^{-1}$, and $(f^{-1})^{-1} = f$.

## Inverses and bijections

::: theorem thm:bijective-iff-inverse (A function is invertible exactly when it is bijective)
A function $f \colon A \to B$ has an inverse function if and only if $f$ is bijective.
:::

::: proof
Suppose first that $f$ has an inverse $g$. To show that $f$ is injective, let $f(a) = f(a')$. Apply $g$ to both sides: $g(f(a)) = g(f(a'))$, so $a = a'$. To show that $f$ is surjective, let $b \in B$. Then $a = g(b)$ is an element of $A$ with $f(a) = f(g(b)) = b$. So $f$ is bijective.

Now suppose that $f$ is bijective. Let $b \in B$. Since $f$ is surjective, there is an $a \in A$ with $f(a) = b$. Since $f$ is injective, there is only one such $a$: if $f(a) = b = f(a')$, then $a = a'$. So the rule that sends $b$ to the one element $a \in A$ with $f(a) = b$ assigns to each $b \in B$ exactly one element of $A$. It defines a function $g \colon B \to A$. By its definition, $f(g(b)) = b$ for each $b \in B$. For each $a \in A$, the element $g(f(a))$ is the one element that $f$ maps to $f(a)$. Since $a$ itself is such an element, $g(f(a)) = a$. So $g$ is an inverse of $f$.
:::

::: lean thm:bijective-iff-inverse
:::

The proof also tells you how to find the inverse: solve $f(a) = b$ for $a$. When the equation has exactly one solution for each $b$, the solution is $f^{-1}(b)$. This explains the notation of @def:preimage. When $f$ is a bijection, the preimage $f^{-1}(\{b\})$ is the set $\{f^{-1}(b)\}$ with one element. So the two meanings of $f^{-1}$ agree.

::: example ex:fun-inverse-root (The square root as an inverse)
The function $h \colon [0, \infty) \to [0, \infty)$, $h(x) = x^2$, is bijective by @pit:fun-domain-codomain-matter. Its inverse is $h^{-1}(y) = \sqrt{y}$. Indeed, $\sqrt{x^2} = x$ for $x \geq 0$ and $(\sqrt{y})^2 = y$ for $y \geq 0$. On all of $\mathbb{R}$ the first equation fails: $\sqrt{(-3)^2} = 3$.
:::

If $f \colon \mathbb{R} \to \mathbb{R}$ or a part of it has an inverse, the graph of $f^{-1}$ is the graph of $f$ reflected in the line $y = x$. A point $(a, b)$ lies on the graph of $f$ when $b = f(a)$, that is when $a = f^{-1}(b)$, that is when $(b, a)$ lies on the graph of $f^{-1}$. Reflection in $y = x$ swaps the two coordinates. @fig:inverse-mirror shows this for the square and the square root.

::: figure fig:inverse-mirror {fig=f1-inverse-mirror width=0.5}
The graph of $y = x^2$ for $0 \leq x \leq 2$ and the graph of its inverse $y = \sqrt{x}$. The point $(1.5, 2.25)$ of the first graph and the point $(2.25, 1.5)$ of the second are mirror images in the dashed line $y = x$.
:::

::: proposition prop:fun-inverse-composite (The inverse of a composite)
If $f \colon A \to B$ and $g \colon B \to C$ are bijective, then $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$.
:::

::: proof
The composite $g \circ f$ is bijective by @cor:fun-comp-bijective, so it has an inverse. We check that $f^{-1} \circ g^{-1}$ satisfies both equations of @def:inverse-function. With associativity,
$$ (f^{-1} \circ g^{-1}) \circ (g \circ f) = f^{-1} \circ (g^{-1} \circ g) \circ f = f^{-1} \circ \operatorname{id}_B \circ f = f^{-1} \circ f = \operatorname{id}_A , $$
and in the same way $(g \circ f) \circ (f^{-1} \circ g^{-1}) = \operatorname{id}_C$. Since the inverse is unique, it is $f^{-1} \circ g^{-1}$.
:::

::: lean prop:fun-inverse-composite
:::

You put on socks and then shoes. To undo this, you take off the shoes first and then the socks. The order reverses, as in the proposition.

## Left and right inverses

A function that is not bijective has no inverse. But it can have a function that undoes it on one side.

::: definition def:left-inverse (Left and right inverses)
Let $f \colon A \to B$. A function $g \colon B \to A$ is a **left inverse** of $f$ if $g \circ f = \operatorname{id}_A$. A function $h \colon B \to A$ is a **right inverse** of $f$ if $f \circ h = \operatorname{id}_B$.
:::

::: lean def:left-inverse
:::

The word "left" refers to the place of $g$ in $g \circ f$. An inverse function is a left inverse and a right inverse at the same time.

::: proposition prop:left-inverse-injective (One-sided inverses)
Let $f \colon A \to B$.

1. If $f$ has a left inverse, then $f$ is injective.
2. If $f$ has a right inverse, then $f$ is surjective.
:::

::: proof
1. Let $g$ be a left inverse, and let $f(a) = f(a')$. Then $a = g(f(a)) = g(f(a')) = a'$.
2. Let $h$ be a right inverse, and let $b \in B$. Then $a = h(b)$ satisfies $f(a) = f(h(b)) = b$.
:::

::: lean prop:left-inverse-injective
:::

These are the two halves of the first part of the proof of @thm:bijective-iff-inverse. The converses also hold, with one condition and one new idea. @fig:left-right-inverse shows both.

::: figure fig:left-right-inverse {fig=f1-left-right-inverse width=0.95}
(a) An injection $f$ (black) and a left inverse $g$ (colour). The function $g$ sends $f(1) = a$ back to 1 and $f(2) = b$ back to 2, and it sends the element $c$, which is not a value of $f$, to 1. (b) A surjection $f$ (black) and a right inverse $h$ (colour). For each element of $B$, the function $h$ picks one element that $f$ maps to it: $h(b) = 3$, although $h(b) = 2$ would also work.
:::

Let $f \colon A \to B$ be injective, and let $A$ have at least one element $a_0$. We build a left inverse $g$. For $b$ in the range of $f$, there is exactly one $a$ with $f(a) = b$, and we let $g(b) = a$. For $b$ outside the range, we let $g(b) = a_0$. Then $g(f(a)) = a$ for each $a \in A$. The element $a_0$ is needed for the elements outside the range, and the condition $A \neq \varnothing$ guarantees it. (The empty function from $\varnothing$ to $B$ is injective, but for $B \neq \varnothing$ no function from $B$ to $\varnothing$ exists.)

Let $f \colon A \to B$ be surjective. For a right inverse $h$, we must choose for each $b \in B$ one element $h(b)$ of the nonempty set $f^{-1}(\{b\})$. When $B$ is finite, we make the choices one at a time. When $B$ is infinite, we need to make infinitely many choices at once, and the usual axioms of sets do not prove that this is possible without a further axiom. This further axiom is the axiom of choice: for each family of nonempty sets, there is a function that picks one element from each set. @exr:fun-right-inverse-choice asks you to build the right inverse with it.

::: check chk:fun-inverses
1. Find the inverse of $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = 5 - 2x$, and check both equations of @def:inverse-function.
2. Let $f \colon \{1, 2\} \to \{a, b, c\}$ with $f(1) = c$ and $f(2) = a$. Find two different left inverses of $f$. Why does $f$ have no right inverse?
3. Let $f \colon \mathbb{R} \to \mathbb{R}$ be a bijection. What is $(f^{-1} \circ f)(7)$? What is $f^{-1}(f^{-1}(f(f(7))))$?
:::
