---
title: Absolute values on any field
---

## Valued fields

We use the absolute values of @def:padl-absolute-value: $\lvert x \rvert \geq 0$ is $0$ only for $x = 0$, sizes multiply, and $\lvert x + y \rvert \leq \lvert x \rvert + \lvert y \rvert$. The absolute value is nonarchimedean if even $\lvert x + y \rvert \leq \max(\lvert x \rvert, \lvert y \rvert)$. The *trivial* absolute value has $\lvert x \rvert = 1$ for all $x \neq 0$. It is allowed, and many statements need a word about it.

::: definition def:labs-valued-field (Valued field)
A **valued field** is a field $K$ together with an absolute value $\lvert x \rvert$ on $K$. It is called nonarchimedean, archimedean, trivial or complete if its absolute value has this property. Here *complete* means that $K$ is complete for the distance $\lvert x - y \rvert$.
:::

A subfield of a valued field is a valued field with the same absolute value. Conversely, let $\sigma \colon F \to K$ be a homomorphism of fields. Then $\lvert \sigma(x) \rvert$ is an absolute value on $F$, because $\sigma$ is injective. This is the cheapest way to make new absolute values.

::: example ex:labs-first-list (Some valued fields)
- $\mathbb{Q}$ with $\lvert x \rvert_\infty$ or with $\lvert x \rvert_p$ is not complete. The completions are $\mathbb{R}$ and $\mathbb{Q}_p$.
- $\mathbb{Q}(\sqrt 2)$ has two embeddings in $\mathbb{R}$, with $\sqrt 2 \mapsto \sqrt 2$ and with $\sqrt 2 \mapsto -\sqrt 2$. They give two absolute values. The number $1 + \sqrt 2$ has the size $2.41\dots$ for the first and $0.41\dots$ for the second.
- For a field $k$ the field $k((t))$ consists of the Laurent series $f = \sum_{n \geq m} a_nt^n$ with $m \in \mathbb{Z}$ and $a_n \in k$. For $f \neq 0$ let $\operatorname{ord}_0(f)$ be the smallest $n$ with $a_n \neq 0$. Then $\lvert f \rvert = c^{-\operatorname{ord}_0(f)}$ with a fixed $c > 1$ is a nonarchimedean absolute value. The field is complete: in a Cauchy sequence each coefficient becomes constant.
- Let $e = 2.718\dots$, which is transcendental. The map $\mathbb{Q}(t) \to \mathbb{R}$ with $t \mapsto e$ is an embedding, and $\lvert f(e) \rvert_\infty$ is an archimedean absolute value on $\mathbb{Q}(t)$. Each transcendental real number gives one.
:::

Two of these fields will come back in the whole book, $\mathbb{Q}_p$ and $\mathbb{F}_q((t))$. The first has the characteristic $0$, the second the characteristic $p$. The characteristic already decides something.

::: proposition prop:labs-characteristic-p (Absolute values and the characteristic)
1. Every absolute value on a field of characteristic $p > 0$ is nonarchimedean.
2. Let $K$ be an algebraic extension of a finite field. Then $K$ has only the trivial absolute value.
3. Let $K$ be an archimedean valued field. Then $K$ has the characteristic $0$, and there is exactly one $s$ with $0 < s \leq 1$ and $\lvert x \rvert = \lvert x \rvert_\infty^s$ for all $x \in \mathbb{Q}$.
:::

::: proof
1. The elements $n \cdot 1$ with $n \in \mathbb{Z}$ form the field $\mathbb{F}_p$. A nonzero one satisfies $n^{p - 1} = 1$, so $\lvert n \rvert^{p - 1} = 1$ and $\lvert n \rvert = 1$. Hence $\lvert n \rvert \leq 1$ for all integers $n$, and we use the test @prop:padl-nonarchimedean.

2. Let $x \in K$ be nonzero. It is algebraic over a finite field, so it lies in a finite field with $q$ elements for some $q$. Then $x^{q - 1} = 1$, and $\lvert x \rvert = 1$ since $\lvert x \rvert$ is a positive real number.

3. By part 1 the characteristic is $0$, so $\mathbb{Q} \subseteq K$. The test on the integers sees only $\mathbb{Q}$, so the restriction to $\mathbb{Q}$ is archimedean too, and in particular not trivial. By @thm:padl-ostrowski it is $\lvert x \rvert_\infty^s$ with $0 < s \leq 1$. The number $s$ is determined by $\lvert 2 \rvert = 2^s$.
:::

So an archimedean absolute value can live only in characteristic $0$. The converse is false: $\mathbb{Q}_p$ has the characteristic $0$ and is nonarchimedean.

## Places

Two absolute values on $K$ are equivalent if one is a power of the other, $\lvert x \rvert_1 = \lvert x \rvert_2^s$ with a number $s > 0$ (@def:padl-place). T2 used the classes for a number field. Nothing in the definition needs a number field.

::: definition def:labs-place (Place)
A **place of a field** $K$ is a class of equivalent nontrivial absolute values on $K$. For a place $v$ we write $\lvert x \rvert_v$ for an absolute value in the class. If one of the infinitely many choices matters, the text says which one it takes.
:::

For a number field these are the [[place-of-number-field|places of a number field]]. The class of the trivial absolute value has one member and is not a place. The test on the integers gives the same answer for $\lvert x \rvert$ and for $\lvert x \rvert^s$, so it makes sense to say that a place is nonarchimedean or archimedean.

A place is the same thing as a way to say what "near" means. We make this precise.

::: proposition prop:labs-topology (A place is a topology)
Two absolute values on $K$ are equivalent exactly when their distances have the same open sets.
:::

::: proof
Let $\lvert x \rvert_1 = \lvert x \rvert_2^s$. The open ball of radius $r$ for the second is the open ball of radius $r^s$ for the first. So the open sets are the same.

Conversely let the open sets be the same. Then both distances have the same convergent sequences. If the first absolute value is trivial, then $\{0\}$ is an open set. For a nontrivial one there is $x \neq 0$ with $\lvert x \rvert < 1$, since we can take $x$ or $x^{-1}$. The sequence $x, x^2, x^3, \dots$ converges to $0$, and $\{0\}$ is not open. So either both are trivial, and equal, or both are nontrivial. In the second case part 2 of @prop:padl-equivalent holds, and it says that they are equivalent.
:::

::: pitfall pit:labs-powers (Which powers are allowed)
If $\lvert x \rvert$ is an absolute value, then $\lvert x \rvert^s$ is one for $0 < s \leq 1$. For $s > 1$ this is guaranteed only in the nonarchimedean case. So the class of a nonarchimedean place contains all powers. The class of an archimedean place has a largest exponent. For $\mathbb{Q}$ it is the usual absolute value itself.
:::

How many places can a field have? A finite field has none, and neither has an algebraic extension of it. The field $\mathbb{Q}$ has countably many. For $\mathbb{Q}(t)$ there are uncountably many. Two different transcendental real numbers $a$ and $b$ give inequivalent absolute values $\lvert f(a) \rvert_\infty$ and $\lvert f(b) \rvert_\infty$. Suppose that the first is the $s$-th power of the second. The constant $f = 2$ shows $s = 1$, and then $\lvert a - q \rvert_\infty = \lvert b - q \rvert_\infty$ for all $q \in \mathbb{Q}$. For $q$ near $a$ this is impossible.

::: check chk:labs-definition
1. Give a nontrivial absolute value on $\mathbb{F}_2(t)$. Why does part 2 of @prop:labs-characteristic-p not forbid it?
2. An absolute value on a field $K$ has $\lvert 2 \rvert = \frac32$. Is it archimedean? What is $\lvert 3 \rvert$?
3. An absolute value on $K$ has $\lvert 3 \rvert = \frac12$. Find $\lvert 2 \rvert$, $\lvert 6 \rvert$ and $\lvert \frac{5}{9} \rvert$.
:::
