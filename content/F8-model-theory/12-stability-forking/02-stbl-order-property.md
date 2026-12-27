---
title: The order property
---

For a fixed $n$ the statement "$\varphi$ has a staircase of length $n$" is one sentence of $\mathcal{L}$. It says that there are tuples $x_1, \dots, x_n, y_1, \dots, y_n$ with a finite list of conditions. The theory $T$ is complete, so this sentence is true in all models of $T$ or in none. So the next definition does not depend on the model.

::: definition def:stbl-order-property (Order property and stable formulas)
The formula $\varphi(x, y)$ has the **order property** in $T$ if for each $n$ it has a staircase of length $n$ in a model of $T$. A formula without the order property is a **stable formula**.
:::

So a formula is stable if and only if its staircases have a bound. The bound can be different for different formulas. The examples of Section 12.1 say that equality, an equivalence relation, and each polynomial equation over a field are stable, and that $x < y$ in $(\mathbb{Z}, <)$ has the order property.

::: example ex:stbl-random-graph-order (The random graph is not stable)
Let $E(x, y)$ be the edge relation of the random graph. Choose $n$ different vertices $b_1, \dots, b_n$. By the extension property (@def:frai-extension-property) there is for each $i$ a vertex $a_i$ that is joined to $b_{i+1}, \dots, b_n$ and to none of $b_1, \dots, b_i$. This is a staircase of length $n$. So the edge relation has the order property. No formula of the random graph defines a linear order on an infinite set of vertices, as an exercise of Section 12.8 implies. The name "order property" speaks about the table of the formula, and not about a definable order.
:::

By compactness we can go from finite staircases to infinite ones, along each order that we like.

::: lemma lem:stbl-staircases (Infinite staircases)
Let $\varphi(x, y)$ have the order property in $T$, let $\mathfrak{M} \models T$, and let $(I, <)$ be a linear order. Then there are an elementary extension $\mathfrak{N}$ of $\mathfrak{M}$ and tuples $a_i, b_i$ in $\mathfrak{N}$ for $i \in I$ such that for all $i, j \in I$
$$ \mathfrak{N} \models \varphi(a_i, b_j) \quad \text{if and only if} \quad i < j . $$
We can choose them such that the sequence of the tuples $a_i b_i$ is indiscernible over $\emptyset$. Conversely, if some model has such tuples for $I = \mathbb{N}$, then $\varphi$ has the order property.
:::

::: proof
The converse is direct, since the first $n$ pairs form a staircase of length $n$. For the first claim we go through the four steps of compactness.

*Step 1, the new symbols.* Take the names of the elements of $M$ and new constants for the entries of tuples $c_i$ and $d_i$ with $i \in I$.

*Step 2, the sentences.* Let $\Sigma$ consist of the elementary diagram of $\mathfrak{M}$, of the sentences $\varphi(c_i, d_j)$ for $i < j$, and of the sentences $\neg \varphi(c_i, d_j)$ for $i \geq j$.

*Step 3, a finite part.* A finite part of $\Sigma$ uses the new constants for finitely many indices, say $i_1 < \dots < i_n$.

*Step 4, a model of the finite part.* The formula $\varphi$ has a staircase of length $n$ in $\mathfrak{M}$ itself, since $T$ is complete. Interpret $c_{i_k}$ and $d_{i_k}$ by its tuples with the number $k$, and the other new constants as you like. So the finite part has a model.

By compactness $\Sigma$ has a model, and it is an elementary extension $\mathfrak{N}$ of $\mathfrak{M}$ up to the names (@prop:mstr-diagram).

For the indiscernible sequence, first take $I = \mathbb{N}$ and tuples $a_n b_n$ in an elementary extension $\mathfrak{N}$. For all $m < n$ the formulas $\varphi(a_m, b_n)$, $\neg \varphi(a_n, b_m)$ and $\neg \varphi(a_m, b_m)$ are true. Now apply @thm:cpct-indiscernibles to $\mathfrak{N}$, the sequence $(a_n b_n)$ and the order $I$. Its proof works for tuples of one fixed length. It gives an indiscernible sequence of tuples $a'_i b'_i$ for $i \in I$, for which the same three formulas are true for all $i < j$. This is the claim if $I$ has at least two elements, or no greatest element. If $I$ has one element, take the first term for $I = \{0, 1\}$.
:::

The next proposition collects the rules for stable formulas. For $\varphi(x, y)$ let $\varphi^*(y, x)$ be the *opposite* formula. It is the same formula, but now $y$ stands for the object and $x$ for the parameter.

::: proposition prop:stbl-boolean (Rules for stable formulas)
Let $\varphi(x, y)$ and $\psi(x, z)$ be formulas.

1. $\varphi^*(y, x)$ has a staircase of length $n$ if and only if $\varphi(x, y)$ has one. So $\varphi^*$ is stable if and only if $\varphi$ is stable.
2. If $\neg \varphi$ has a staircase of length $n + 1$, then $\varphi$ has one of length $n$. So $\neg \varphi$ is stable if and only if $\varphi$ is stable.
3. If $\varphi(x, y)$ and $\psi(x, z)$ are stable, then so are $\varphi(x, y) \vee \psi(x, z)$ and $\varphi(x, y) \wedge \psi(x, z)$, with the object $x$ and the parameter $(y, z)$.
:::

::: proof
1. Let $a_1, \dots, a_n$ and $b_1, \dots, b_n$ be a staircase for $\varphi$. Read both rows from the end: put $c_i = b_{n+1-i}$ and $d_j = a_{n+1-j}$. Then $\varphi^*(c_i, d_j)$ says $\varphi(a_{n+1-j}, b_{n+1-i})$. This is true if and only if $n + 1 - j < n + 1 - i$, so if and only if $i < j$. The opposite of $\varphi^*$ is $\varphi$, so the converse follows.

2. Let $a_1, \dots, a_{n+1}$ and $b_1, \dots, b_{n+1}$ be a staircase for $\neg \varphi$. So $\varphi(a_i, b_j)$ is true if and only if $j \leq i$. For $i, j \leq n$ put $c_i = a_{n+1-i}$ and $d_j = b_{n+2-j}$. Then $\varphi(c_i, d_j)$ is true if and only if $n + 2 - j \leq n + 1 - i$, so if and only if $i < j$. If $\neg \varphi$ has the order property, then so has $\varphi$. The converse is the same statement for $\neg \varphi$ in place of $\varphi$.

3. Suppose that $\varphi(x, y) \vee \psi(x, z)$ has the order property. By @lem:stbl-staircases there are tuples $a_i$ and $b_i c_i$ for $i \in \mathbb{N}$ such that $\varphi(a_i, b_j) \vee \psi(a_i, c_j)$ is true if and only if $i < j$. Color the set $\{i, j\}$ with $i < j$ red if $\varphi(a_i, b_j)$ is true, and blue otherwise. If it is blue, then $\psi(a_i, c_j)$ is true. By @thm:cpct-infinite-ramsey there is an infinite set $H \subseteq \mathbb{N}$ whose pairs all have one color. Let it be red. For $i, j \in H$ with $i \geq j$ the formula $\varphi(a_i, b_j) \vee \psi(a_i, c_j)$ is false, and so is $\varphi(a_i, b_j)$. So for $i, j \in H$ the formula $\varphi(a_i, b_j)$ is true if and only if $i < j$, and $\varphi$ has the order property. If the color is blue, then $\psi$ has the order property in the same way. This is a contradiction in both cases.

The formula $\varphi \wedge \psi$ is equivalent to $\neg (\neg \varphi \vee \neg \psi)$. So it is stable by part 2 and by the case of "or".
:::

The bound in part 3 comes from Ramsey's theorem, so it can be much larger than the bounds for $\varphi$ and $\psi$.

Two small moves are used all the time. First, add variables that do not occur: if $\varphi(x, y)$ is stable, it is also stable with the parameter $(y, z)$. Second, fix some parameters. If $\varphi(x, (y, z))$ is stable and $c$ is a tuple in a model $\mathfrak{M}$, then $\varphi(x, y, c)$ has no long staircases in $\mathfrak{M}$ either. For if $a_i, b_j$ is a staircase for it, then $a_i, b_j c$ is one for $\varphi(x, (y, z))$.

::: definition def:stbl-stable-theory (Stable theory)
The complete theory $T$ is a **stable theory** if each formula $\varphi(x, y)$ is stable in $T$, for all splittings of its free variables into two tuples $x$ and $y$.
:::

::: corollary cor:stbl-first-stable (First stable theories)
The theory of infinite sets in the empty language, the theory of infinite vector spaces over a field $K$, and the theory of algebraically closed fields of a given characteristic are stable.
:::

::: proof
These theories are complete and eliminate quantifiers (@thm:qelm-examples, @thm:acfm-elimination, @cor:acfm-complete). So each formula $\varphi(x, y)$ is equivalent to a Boolean combination of atomic formulas in the variables of $x$ and $y$. By @prop:stbl-boolean it is enough that each atomic formula is stable.

For infinite sets an atomic formula is an equation between two variables. For vector spaces it is a linear equation, and we can collect the terms so that it says $g(x) = h(y)$, with $g(x)$ a combination of the entries of $x$ and $h(y)$ one of the entries of $y$. Both have the form $g(x) = h(y)$ or are a condition on $x$ or on $y$ only. As in @ex:stbl-first-staircases an equation $g(x) = h(y)$ has no staircase of length $3$: from $g(a_1) = h(b_2)$, $g(a_1) = h(b_3)$ and $g(a_2) = h(b_3)$ follows $g(a_2) = h(b_2)$. A condition on $x$ only has no staircase of length $2$, since $a_1$ would have to satisfy it for $b_2$ and not for $b_1$. The same holds for $y$ with $a_1$ and $a_2$ and the tuple $b_2$. For fields an atomic formula is a polynomial equation over the prime ring, and @prop:stbl-polynomial gives the bound.
:::

So no formula orders an infinite set in the field $\mathbb{C}$. Elimination was needed. Stability of the formulas without quantifiers says nothing about those with quantifiers, as $\exists z \, (z \neq 0 \wedge x + z^2 = y)$ in $\mathbb{R}$ shows.

The splitting into object and parameter matters.

::: example ex:stbl-splitting (The same formula with another splitting)
In $(\mathbb{Z}, <)$ let $\varphi$ be the formula $x < z$ and add a variable $y$ that does not occur. With the object $(x, z)$ and the parameter $y$ it is stable, since it is a condition on the object only. With the object $x$ and the parameter $(z, y)$ it has the order property. For this reason the definition of a stable theory speaks of all splittings.
:::

::: check chk:stbl-order-property

1. Let $\varphi(x, y)$ be true for all pairs. How long are its staircases, and how long are those of $\neg \varphi$?
2. The longest staircase of $x = y$ in an infinite set has length $2$. What does part 2 of @prop:stbl-boolean say about $x \neq y$, and what is true?
3. Let $\varphi(x, y)$ be a formula, and let $f$ be a definable function on the tuples $z$ with values in the tuples $y$. Show that $\varphi(x, f(z))$ is stable if $\varphi(x, y)$ is.
:::
