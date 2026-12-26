---
title: The axioms
---

In Chapter 1 we added vectors of $\mathbb{R}^n$ and multiplied them by numbers, and we proved eight rules for these two operations (@prop:vector-arithmetic). Each later proof about sums and multiples in $\mathbb{R}^n$ used these rules and nothing else about lists of numbers. So the proofs work for any objects that we can add and multiply by numbers, as long as the eight rules hold. This section turns the rules into a definition.

::: definition def:vector-space (Vector space)
A **vector space** is a set $V$ with two operations and two choices:

- an addition, which gives for any $\mathbf{u}$ and $\mathbf{v}$ in $V$ a vector $\mathbf{u} + \mathbf{v}$ in $V$;
- a scalar multiplication, which gives for any real number $c$ and any $\mathbf{v}$ in $V$ a vector $c\mathbf{v}$ in $V$;
- a vector $\mathbf{0}$ in $V$, the zero vector;
- for each $\mathbf{v}$ in $V$ a vector $-\mathbf{v}$ in $V$, the negative of $\mathbf{v}$;

such that for all $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$ in $V$ and all real numbers $c$, $d$:

1. $\mathbf{u} + \mathbf{v} = \mathbf{v} + \mathbf{u}$;
2. $(\mathbf{u} + \mathbf{v}) + \mathbf{w} = \mathbf{u} + (\mathbf{v} + \mathbf{w})$;
3. $\mathbf{v} + \mathbf{0} = \mathbf{v}$;
4. $\mathbf{v} + (-\mathbf{v}) = \mathbf{0}$;
5. $1\mathbf{v} = \mathbf{v}$;
6. $(cd)\mathbf{v} = c(d\mathbf{v})$;
7. $c(\mathbf{u} + \mathbf{v}) = c\mathbf{u} + c\mathbf{v}$;
8. $(c + d)\mathbf{v} = c\mathbf{v} + d\mathbf{v}$.

The elements of $V$ are called vectors, and the real numbers are called scalars. To be exact, $V$ is a real vector space; @sec:other-fields takes the scalars from other number systems.
:::

The eight rules are the axioms of a vector space. They are the rules of @prop:vector-arithmetic, in the same order, so $\mathbb{R}^n$ with the operations of Chapter 1 is a vector space. That proposition is now an example of the definition. The next section gives many more examples, and in each of them the work is to check the eight rules.

The first two lines of the definition hide two more conditions. The sum of two vectors of $V$ must be in $V$, and so must each multiple. We say that $V$ is closed under addition and under scalar multiplication. These conditions fail more often than the eight rules. Look at three sets that are not vector spaces with the usual operations of $\mathbb{R}^2$ or $\mathbb{R}^3$.

::: example ex:not-spaces (Three sets that are not vector spaces)
1. The plane $z = 1$ in $\mathbb{R}^3$. The sum $(0, 0, 1) + (0, 0, 1) = (0, 0, 2)$ is not in the plane, so the plane is not closed under addition.
2. The vectors of $\mathbb{R}^2$ with integer entries. The sum of two of them has integer entries, but $\tfrac12 (1, 0)$ does not. The set is not closed under scalar multiplication.
3. The set $\mathbb{R}^2$ with the usual addition and a new multiplication $c \odot (x, y) = (cx, 0)$. Both operations stay in $\mathbb{R}^2$, and you can check that rules 1 to 4 and 6 to 8 hold. Rule 5 fails: $1 \odot (1, 1) = (1, 0)$, which is not $(1, 1)$.
:::

The third set shows that rule 5 is needed. It is the only rule that stops the multiplication from throwing information away.

## First consequences

In $\mathbb{R}^n$ the facts $0\mathbf{v} = \mathbf{0}$ and $(-1)\mathbf{v} = -\mathbf{v}$ are clear, because we can compute them entry by entry. In a general vector space we know nothing about the vectors except the eight rules, so we must prove such facts from the rules. Each step of the proofs below names the rule that it uses.

::: proposition prop:zero-unique (One zero and one negative)
Let $V$ be a vector space.

1. If a vector $\mathbf{z}$ of $V$ has $\mathbf{v} + \mathbf{z} = \mathbf{v}$ for every $\mathbf{v}$ in $V$, then $\mathbf{z} = \mathbf{0}$.
2. If $\mathbf{v} + \mathbf{w} = \mathbf{0}$, then $\mathbf{w} = -\mathbf{v}$.
:::

::: proof
For part 1, take $\mathbf{v} = \mathbf{0}$ in the condition on $\mathbf{z}$: it gives $\mathbf{0} + \mathbf{z} = \mathbf{0}$. Then
$$ \mathbf{z} \overset{3}{=} \mathbf{z} + \mathbf{0} \overset{1}{=} \mathbf{0} + \mathbf{z} = \mathbf{0} , $$
where the number over each sign is the rule that we use. For part 2,
$$ \mathbf{w} \overset{3}{=} \mathbf{w} + \mathbf{0} \overset{4}{=} \mathbf{w} + (\mathbf{v} + (-\mathbf{v})) \overset{2}{=} (\mathbf{w} + \mathbf{v}) + (-\mathbf{v}) \overset{1}{=} (\mathbf{v} + \mathbf{w}) + (-\mathbf{v}) = \mathbf{0} + (-\mathbf{v}) \overset{1}{=} -\mathbf{v} + \mathbf{0} \overset{3}{=} -\mathbf{v} . $$
:::

::: lean prop:zero-unique
:::

So the zero vector and the negatives are fixed by the addition. A vector space cannot have two zeros, and a vector cannot have two negatives. Part 2 gives a way to recognize the negative: any vector that adds to $\mathbf{v}$ to give $\mathbf{0}$ is $-\mathbf{v}$. We write $\mathbf{u} - \mathbf{v}$ for $\mathbf{u} + (-\mathbf{v})$.

One more fact helps with the scalars. If a vector $\mathbf{u}$ has $\mathbf{u} + \mathbf{u} = \mathbf{u}$, then $\mathbf{u} = \mathbf{0}$. Indeed, add $-\mathbf{u}$ on the right of both sides and use rules 2, 4 and 3:
$$ \mathbf{u} \overset{3}{=} \mathbf{u} + \mathbf{0} \overset{4}{=} \mathbf{u} + (\mathbf{u} + (-\mathbf{u})) \overset{2}{=} (\mathbf{u} + \mathbf{u}) + (-\mathbf{u}) = \mathbf{u} + (-\mathbf{u}) \overset{4}{=} \mathbf{0} . $$ {#eq:self-sum}

::: proposition prop:scalar-rules (Zero and minus one)
Let $V$ be a vector space, $\mathbf{v}$ a vector of $V$ and $c$ a real number. Then
$$ 0\mathbf{v} = \mathbf{0}, \qquad c\mathbf{0} = \mathbf{0}, \qquad (-1)\mathbf{v} = -\mathbf{v} . $$
:::

::: proof
By rule 8, $0\mathbf{v} = (0 + 0)\mathbf{v} = 0\mathbf{v} + 0\mathbf{v}$, so $0\mathbf{v} = \mathbf{0}$ by @eq:self-sum. By rules 3 and 7, $c\mathbf{0} = c(\mathbf{0} + \mathbf{0}) = c\mathbf{0} + c\mathbf{0}$, so $c\mathbf{0} = \mathbf{0}$ by @eq:self-sum again. Last,
$$ \mathbf{v} + (-1)\mathbf{v} \overset{5}{=} 1\mathbf{v} + (-1)\mathbf{v} \overset{8}{=} (1 + (-1))\mathbf{v} = 0\mathbf{v} = \mathbf{0} , $$
so $(-1)\mathbf{v} = -\mathbf{v}$ by part 2 of @prop:zero-unique.
:::

::: lean prop:scalar-rules
:::

The proof of $(-1)\mathbf{v} = -\mathbf{v}$ is the first place where rule 5 is used. In the third set of @ex:not-spaces, where rule 5 fails, $(-1) \odot (1, 1) = (-1, 0)$, and this is not the negative $(-1, -1)$.

The Lean library of this book states the definition as a structure with the two operations, the two choices and the eight rules, in the order of the text. It proves the two propositions from the eight rules and nothing else. Then it shows that the eight rules give a module over $\mathbb{R}$ in the sense of Mathlib, and that every such module obeys the eight rules. After this chapter the library uses the Mathlib form, which has the same content and a large library of results.

::: lean def:vector-space
:::

::: pitfall pit:zero-of-space
The zero vector of a vector space is the vector $\mathbf{0}$ of rule 3, and it need not look like the number 0. In the space of functions of @sec:examples the zero vector is the function whose value is 0 at every point. In @exr:axioms-check there is a vector space whose zero vector is the number 1. Find the zero vector from rule 3, not from its name.
:::

::: pitfall pit:exact-degree
The polynomials of degree exactly 2 do not form a vector space with the usual operations. The sum $(x^2 + x) + (-x^2) = x$ has degree 1, so the set is not closed under addition, and it does not contain the zero polynomial either. The polynomials of degree at most 2 do form a vector space, as @sec:examples shows.
:::

::: check chk:axioms
1. Is the line $y = 2x$ in $\mathbb{R}^2$ closed under addition and scalar multiplication? Is the line $y = 2x + 1$?
2. Prove from the eight rules that $-(-\mathbf{v}) = \mathbf{v}$. Which part of @prop:zero-unique do you use?
3. In $\mathbb{R}^2$ keep the usual scalar multiplication and define a new addition $(x, y) \oplus (x', y') = (x + x', 0)$. Which of the eight rules fail?
:::
