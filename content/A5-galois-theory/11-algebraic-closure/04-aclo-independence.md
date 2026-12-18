---
title: Algebraic independence
---

The number $e$ is transcendental, and so is $e^2$. But the two are tied by the equation $y = x^2$, so together they are no more transcendental than $e$ is. This section defines the right notion of "several independent transcendentals". It copies linear independence from A1, with polynomial equations in place of linear ones.

## Independent elements

::: definition def:aclo-independent (Algebraically independent elements)
Let $L/K$ be an extension. Elements $t_1, \dots, t_n \in L$ are **algebraically independent** over $K$ when the only polynomial $f \in K[x_1, \dots, x_n]$ with $f(t_1, \dots, t_n) = 0$ is $f = 0$. Otherwise they are algebraically dependent. A subset $S \subseteq L$ is algebraically independent when every finite list of distinct elements of $S$ is.
:::

Equivalently, the homomorphism $K[x_1, \dots, x_n] \to L$ with $x_i \mapsto t_i$ is injective. Then it is an isomorphism onto $K[t_1, \dots, t_n]$, and it extends to an isomorphism of the fields of fractions
$$ K(x_1, \dots, x_n) \cong K(t_1, \dots, t_n) . $$
So algebraically independent elements behave exactly like variables. For one element, algebraically independent means transcendental, and the isomorphism is @prop:fext-transcendental.

::: example ex:aclo-independent (Independent and dependent elements)
1. In $K(x_1, \dots, x_n)$ the variables $x_1, \dots, x_n$ are algebraically independent over $K$, by the definition of the polynomial ring.
2. In $\mathbb{Q}(x)$ the elements $x$ and $x^2$ are algebraically dependent, since $f = x_1^2 - x_2$ is a nonzero polynomial with $f(x, x^2) = 0$. In the same way $e$ and $e^2$ are dependent over $\mathbb{Q}$.
3. Let $z = \sqrt{x^2 + y^2}$ in an extension of $\mathbb{Q}(x, y)$. Then $x$, $y$ and $z$ are dependent, since $z^2 - x^2 - y^2 = 0$. But $x$ and $z$ are independent, by the test that follows @lem:aclo-adjoin.
4. The elements $x + y$ and $xy$ of $\mathbb{Q}(x, y)$ are independent. They are the coefficients of $(T - x)(T - y)$, and @exr:aclo-symmetric-independent proves their independence by comparing transcendence degrees.
5. Over $\mathbb{Q}$, any list that contains an algebraic number is dependent: if $\alpha$ is a root of $m$, then $f = m(x_i)$, with $x_i$ the variable of $\alpha$, is a nonzero polynomial that vanishes. So $\sqrt 2$ and $\pi$ are dependent.
:::

It is not known whether $e$ and $\pi$ are algebraically independent over $\mathbb{Q}$. It is not even known whether $e + \pi$ is irrational. Nesterenko proved in 1996 that $\pi$ and $e^\pi$ are independent, but such results are rare.

## Adjoining one element

The linear algebra of A1 rests on one fact: a list stays independent when we add a vector outside its span. The same holds here, with the span replaced by the elements algebraic over $K(S)$.

::: lemma lem:aclo-adjoin (Adjoining a transcendental element)
Let $S \subseteq L$ be algebraically independent over $K$, and let $t \in L \setminus S$. Then $S \cup \{t\}$ is algebraically independent over $K$ exactly when $t$ is transcendental over $K(S)$.
:::

::: proof
Suppose that $t$ is algebraic over $K(S)$, with $h(t) = 0$ for some nonzero $h \in K(S)[x]$. Multiply $h$ by a common denominator of its coefficients. The coefficients become elements of $K[S]$, polynomials in finitely many $s_1, \dots, s_m \in S$, and $h$ stays nonzero. This gives a nonzero polynomial $f(x_1, \dots, x_m, x)$ with $f(s_1, \dots, s_m, t) = 0$. So $S \cup \{t\}$ is dependent.

Conversely, suppose that $f(s_1, \dots, s_m, t) = 0$ for a nonzero $f$ and distinct $s_i \in S$. Write $f = \sum_j g_j(x_1, \dots, x_m)\,x^j$ with some $g_j \neq 0$. Since $S$ is independent, $g_j(s_1, \dots, s_m) \neq 0$. So $h = \sum_j g_j(s_1, \dots, s_m)\,x^j$ is a nonzero polynomial in $K(S)[x]$ with $h(t) = 0$. So $t$ is algebraic over $K(S)$.
:::

The lemma gives a test that works one element at a time. The list $x$, $x^2$ fails at the second step, since $x^2$ is algebraic over $\mathbb{Q}(x)$. The list $x$, $\sqrt{x^2 + y^2}$ of @ex:aclo-independent passes: $\sqrt{x^2 + y^2}$ is transcendental over $\mathbb{Q}(x)$, since otherwise $y$ would be algebraic over $\mathbb{Q}(x)$.

## The exchange lemma

In A1, Steinitz's exchange (see the discussion after @thm:exchange) swaps a vector of a spanning list for a new vector. Its algebraic form swaps an element of $S$ for a new element $t$.

::: proposition prop:aclo-exchange (Exchange lemma)
Let $S \subseteq L$, let $s \in S$, and let $S' = S \setminus \{s\}$. Suppose that $t \in L$ is algebraic over $K(S)$ and transcendental over $K(S')$. Then $s$ is algebraic over $K(S' \cup \{t\})$.
:::

::: proof
Since $t$ is algebraic over $K(S') (s)$, there is a nonzero polynomial $F(y, x)$ with coefficients in $K(S')$, such that $F(s, t) = 0$. Clear the denominators of the coefficients that are rational functions of $s$, so that $F$ is a polynomial in $y$ and $x$ over $K(S')$. Write
$$ F(y, x) = \sum_i h_i(x)\,y^i , \qquad h_i \in K(S')[x] . $$
If $F$ did not involve $y$, then $F = h_0(x)$ would be a nonzero polynomial over $K(S')$ with $h_0(t) = 0$, and $t$ would be algebraic over $K(S')$. So some $h_i$ with $i \geq 1$ is nonzero. Then $h_i(t) \neq 0$, since $t$ is transcendental over $K(S')$. So $F(y, t)$ is a nonzero polynomial in $y$ over $K(S' \cup \{t\})$, and it vanishes at $y = s$.
:::

@fig:aclo-exchange shows one exchange that works and one that fails.

::: figure fig:aclo-exchange {fig=a5-aclo-exchange width=0.95}
The exchange lemma in $\mathbb{Q}(x, y)$ with $S = \{x, y\}$ and $t = x^2 + y^2$. The element $t$ is transcendental over $\mathbb{Q}(y)$, so $x$ can be exchanged for $t$: $x$ is a root of $X^2 - (t - y^2)$ over $\mathbb{Q}(y, t)$, and $\mathbb{Q}(x, y)$ is algebraic over $\mathbb{Q}(t, y)$. The element $y$ cannot be exchanged for $x + 1$, since $x + 1$ is algebraic over $\mathbb{Q}(x)$.
:::

The two results say that "algebraic over $K(S)$" behaves like "in the span of $S$". Write $\operatorname{cl}(S)$ for the set of elements of $L$ that are algebraic over $K(S)$. Then the following hold.

1. $S \subseteq \operatorname{cl}(S)$, and $S \subseteq T$ implies $\operatorname{cl}(S) \subseteq \operatorname{cl}(T)$.
2. $\operatorname{cl}(\operatorname{cl}(S)) = \operatorname{cl}(S)$, by @thm:fext-algebraic-tower.
3. If $t \in \operatorname{cl}(S)$, then $t \in \operatorname{cl}(S_0)$ for a finite $S_0 \subseteq S$, since a polynomial has finitely many coefficients.
4. The exchange property of @prop:aclo-exchange.

The span in a vector space has the same four properties, and the proofs in the next section use only them. So the next section can follow the proof that all bases of a vector space have the same size (@thm:dimension-well-defined) with the same strategy.

::: check chk:aclo-independence
1. Show that $x^2$ and $y^3$ are algebraically independent in $\mathbb{Q}(x, y)$, and that $x^2$, $y^3$ and $xy$ are not.
2. Use @lem:aclo-adjoin to show that $x$, $y$, $x + y$ is a dependent list in $\mathbb{Q}(x, y)$, and find a nonzero polynomial that vanishes on it.
3. In @prop:aclo-exchange take $L = \mathbb{Q}(x, y)$, $S = \{x, y\}$, $s = y$ and $t = xy$. Check the hypotheses, and find a polynomial over $\mathbb{Q}(x, t)$ that has $y$ as a root.
:::
