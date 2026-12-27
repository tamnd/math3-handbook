---
title: Injective, surjective and bijective functions
---

In a class of 30 students, each student has a seat. Do two students share a seat? Is each seat taken? The first question asks whether the function "student to seat" is injective, and the second asks whether it is surjective. This section defines the two properties, shows how to prove them, and proves that composition keeps them.

## Injective functions

::: definition def:injective (Injective function)
A function $f \colon A \to B$ is **injective** if different elements of $A$ have different values: for all $a, a' \in A$,
$$ f(a) = f(a') \implies a = a' . $$
An injective function is also called an injection, or a one-to-one function.
:::

::: lean def:injective
:::

The definition uses the contrapositive of "if $a \neq a'$ then $f(a) \neq f(a')$". The two forms say the same thing, by Chapter 3, but the form with equations is easier to use. It gives a template for a proof.

- To prove that $f$ is injective: let $a, a' \in A$ with $f(a) = f(a')$, and deduce $a = a'$.
- To prove that $f$ is not injective: find two elements $a \neq a'$ with $f(a) = f(a')$.

In an arrow diagram, $f$ is injective when no element of $B$ receives two arrows.

::: example ex:fun-injective-linear (A linear function is injective)
Let $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = 3x + 2$. Let $x, x' \in \mathbb{R}$ with $f(x) = f(x')$. Then $3x + 2 = 3x' + 2$, so $3x = 3x'$, so $x = x'$. Hence $f$ is injective.
:::

::: example ex:fun-square-not-injective (Squaring is not injective on the reals)
Let $g \colon \mathbb{R} \to \mathbb{R}$, $g(x) = x^2$. Then $g(-1) = g(1) = 1$ and $-1 \neq 1$, so $g$ is not injective. But the function $h \colon [0, \infty) \to \mathbb{R}$, $h(x) = x^2$, is injective. If $x, x' \geq 0$ and $x^2 = x'^2$, then $0 = x^2 - x'^2 = (x - x')(x + x')$. So $x = x'$ or $x + x' = 0$, and in the second case $x = x' = 0$, since both numbers are at least 0.
:::

The second example shows that the domain matters. The same formula gives an injective function on a smaller domain.

## Surjective functions

::: definition def:surjective (Surjective function)
A function $f \colon A \to B$ is **surjective** if each element of $B$ is a value of $f$: for each $b \in B$ there is an $a \in A$ with $f(a) = b$. In other words, the range $f(A)$ is all of $B$. A surjective function is also called a surjection, or a function onto $B$.
:::

::: lean def:surjective
:::

The statement has the form "for all $b$ there exists $a$", and Chapter 2 tells you how to prove such a statement.

- To prove that $f$ is surjective: take an arbitrary $b \in B$, and find an $a \in A$ with $f(a) = b$. Often you find $a$ by solving the equation $f(a) = b$ for $a$, and then you check that this $a$ lies in $A$ and works.
- To prove that $f$ is not surjective: find one $b \in B$ such that $f(a) \neq b$ for all $a \in A$.

In an arrow diagram, $f$ is surjective when each element of $B$ receives at least one arrow.

::: example ex:fun-surjective-linear (Solving for the input)
Let $f(x) = 3x + 2$ on $\mathbb{R}$ again, and let $y \in \mathbb{R}$. We want $x$ with $3x + 2 = y$. Solving gives $x = \tfrac{y - 2}{3}$. This is a real number, and $f(\tfrac{y - 2}{3}) = (y - 2) + 2 = y$. So $f$ is surjective.
:::

::: example ex:fun-integers-maps (Two maps of the integers)
1. $d \colon \mathbb{Z} \to \mathbb{Z}$, $d(n) = 2n$, is injective, since $2n = 2n'$ gives $n = n'$. It is not surjective, since its range is the set of even integers and misses $1$.
2. $q \colon \mathbb{Z} \to \mathbb{Z}$, $q(n) = \lfloor n / 2 \rfloor$, where $\lfloor x \rfloor$ is the largest integer at most $x$. It is surjective, since $q(2m) = m$ for each $m \in \mathbb{Z}$. It is not injective, since $q(0) = q(1) = 0$.
:::

## Bijective functions

::: definition def:bijective (Bijective function)
A function is **bijective** if it is both injective and surjective. A bijective function is also called a bijection, or a one-to-one correspondence.
:::

::: lean def:bijective
:::

A bijection $f \colon A \to B$ pairs the elements of $A$ with the elements of $B$: each element of $B$ receives exactly one arrow. The function $f(x) = 3x + 2$ on $\mathbb{R}$ is a bijection, by @ex:fun-injective-linear and @ex:fun-surjective-linear. @fig:injective-surjective shows the four cases that can occur.

::: figure fig:injective-surjective {fig=f1-injective-surjective width=1.0}
Four functions. (a) Injective: no element on the right receives two arrows, but $b$ receives none. (b) Surjective: each element on the right receives an arrow, and $b$ receives two. (c) Bijective: each element on the right receives exactly one arrow. (d) Neither injective nor surjective.
:::

::: pitfall pit:fun-domain-codomain-matter
The question "is $x \mapsto x^2$ injective?" has no answer until you fix the domain and the codomain. From $\mathbb{R}$ to $\mathbb{R}$ the rule is neither injective nor surjective. From $[0, \infty)$ to $\mathbb{R}$ it is injective but not surjective. From $\mathbb{R}$ to $[0, \infty)$ it is surjective but not injective. From $[0, \infty)$ to $[0, \infty)$ it is bijective.
:::

For finite sets the two properties say something about sizes. If $f \colon A \to B$ is injective, then the values of the elements of $A$ are all different, so $B$ has at least $\lvert A \rvert$ elements. If $f$ is surjective, then each element of $B$ is the value of some element of $A$, so $A$ has at least $\lvert B \rvert$ elements. Hence a bijection between finite sets exists only when they have the same number of elements. Turned around, this is the pigeonhole principle: if $\lvert A \rvert > \lvert B \rvert$, then no function from $A$ to $B$ is injective. Chapter 10 extends the comparison of sizes to infinite sets, with bijections as the tool.

## Composition keeps the properties

::: proposition prop:comp-injective (A composite of injections is injective)
If $f \colon A \to B$ and $g \colon B \to C$ are injective, then $g \circ f$ is injective.
:::

::: proof
Let $a, a' \in A$ with $(g \circ f)(a) = (g \circ f)(a')$, that is, $g(f(a)) = g(f(a'))$. Since $g$ is injective, $f(a) = f(a')$. Since $f$ is injective, $a = a'$.
:::

::: lean prop:comp-injective
:::

::: proposition prop:comp-surjective (A composite of surjections is surjective)
If $f \colon A \to B$ and $g \colon B \to C$ are surjective, then $g \circ f$ is surjective.
:::

::: proof
Let $c \in C$. Since $g$ is surjective, there is a $b \in B$ with $g(b) = c$. Since $f$ is surjective, there is an $a \in A$ with $f(a) = b$. Then $(g \circ f)(a) = g(f(a)) = g(b) = c$.
:::

::: lean prop:comp-surjective
:::

The two proofs move in opposite directions. The proof for injections starts at $C$ and moves back to $A$, using $g$ first. The proof for surjections also starts at $C$, and it picks an element of $B$ and then of $A$. Together the two propositions give the result for bijections.

::: corollary cor:fun-comp-bijective (A composite of bijections is bijective)
If $f \colon A \to B$ and $g \colon B \to C$ are bijective, then $g \circ f$ is bijective.
:::

::: proof
By @prop:comp-injective the composite is injective, and by @prop:comp-surjective it is surjective.
:::

::: lean cor:fun-comp-bijective
:::

::: check chk:fun-inj-surj
1. Decide whether $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = x^3$, is injective and whether it is surjective. Use the fact that each real number has a real cube root.
2. Decide the same for $g \colon \mathbb{N} \to \mathbb{N}$, $g(n) = n + 1$.
3. Is there an injective function from $\{1, 2, 3\}$ to $\{a, b\}$? Is there a surjective one?
:::
