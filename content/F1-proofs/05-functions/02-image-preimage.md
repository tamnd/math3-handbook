---
title: Image and preimage
---

A function sends elements to elements. It also sends sets to sets: we can apply $f$ to each element of a subset of the domain, and collect the values. And we can go backwards, from a subset of the codomain to the elements of the domain that land in it. This section defines the two operations and finds which laws of sets they keep.

## The image of a set

::: definition def:fun-image (Image)
Let $f \colon A \to B$ and let $S \subseteq A$. The **image** of $S$ under $f$ is the set
$$ f(S) = \{f(s) \mid s \in S\} = \{b \in B \mid b = f(s) \text{ for some } s \in S\} . $$
:::

::: lean def:fun-image
:::

So the range of @def:fun-range is the image $f(A)$ of the whole domain. In words, $b \in f(S)$ means that some element of $S$ maps to $b$. To prove $b \in f(S)$, you name such an element.

::: example ex:fun-image-square (Images under squaring)
Let $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = x^2$.

1. $f(\{-1, 1, 2\}) = \{1, 4\}$. The two elements $-1$ and $1$ give the same value, and the image lists it once.
2. $f([-1, 2]) = [0, 4]$. Each value $x^2$ with $-1 \leq x \leq 2$ lies in $[0, 4]$. Conversely, each $y \in [0, 4]$ is $f(\sqrt{y})$, and $\sqrt{y} \in [0, 2] \subseteq [-1, 2]$.
3. $f([1, 3]) = [1, 9]$, but $f([-3, -1] \cup [1, 3])$ is also $[1, 9]$.
:::

Part 2 is the left panel of @fig:image-preimage. The image of an interval need not have the ends that you might guess: the ends of $[-1, 2]$ go to $1$ and $4$, but the image starts at 0, the value at $x = 0$.

## The preimage of a set

::: definition def:preimage (Preimage)
Let $f \colon A \to B$ and let $T \subseteq B$. The **preimage** of $T$ under $f$ is the set
$$ f^{-1}(T) = \{a \in A \mid f(a) \in T\} . $$
:::

::: lean def:preimage
:::

In words, $a \in f^{-1}(T)$ means $f(a) \in T$. This line is all you need to work with preimages. It turns a statement about $a$ and $f^{-1}(T)$ into a statement about $f(a)$ and $T$.

::: example ex:fun-preimage-square (Preimages under squaring)
Let $f(x) = x^2$ on $\mathbb{R}$ again.

1. $f^{-1}(\{4\}) = \{-2, 2\}$ and $f^{-1}(\{0\}) = \{0\}$.
2. $f^{-1}(\{-1\}) = \varnothing$, since no real square is negative.
3. $f^{-1}([1, 4]) = [-2, -1] \cup [1, 2]$, because $1 \leq x^2 \leq 4$ holds exactly when $1 \leq \lvert x \rvert \leq 2$.
:::

@fig:image-preimage shows the two operations side by side. The image goes from the horizontal axis up to the curve and across to the vertical axis. The preimage goes the other way.

::: figure fig:image-preimage {fig=f1-image-preimage width=0.95}
The function $f(x) = x^2$. (a) The image of $[-1, 2]$ on the $x$-axis is $[0, 4]$ on the $y$-axis. (b) The preimage of $[1, 4]$ on the $y$-axis consists of two intervals of the $x$-axis.
:::

::: pitfall pit:fun-preimage-notation
The symbol $f^{-1}(T)$ does not say that $f$ has an inverse function. The squaring function has no inverse on $\mathbb{R}$, since $-2$ and $2$ have the same square, but each subset of $\mathbb{R}$ has a preimage. Read $f^{-1}(T)$ as one symbol: "the set of the elements that $f$ sends into $T$". The argument in brackets is a set, not an element. When $f$ has an inverse, @sec:inverse-functions shows that the two readings give the same set.
:::

## Preimages keep the operations of sets

Preimages behave better than images. The reason is the line "$a \in f^{-1}(T)$ means $f(a) \in T$": it carries each "and", "or" and "not" of a statement about $f(a)$ to the same word in a statement about $a$.

::: proposition prop:preimage-laws (Laws of preimages)
Let $f \colon A \to B$ and let $T$ and $U$ be subsets of $B$. Then

1. $f^{-1}(T \cup U) = f^{-1}(T) \cup f^{-1}(U)$;
2. $f^{-1}(T \cap U) = f^{-1}(T) \cap f^{-1}(U)$;
3. $f^{-1}(B \setminus T) = A \setminus f^{-1}(T)$;
4. if $T \subseteq U$, then $f^{-1}(T) \subseteq f^{-1}(U)$.
:::

::: proof
We prove part 1 by a chain of biconditionals, as in @sec:set-algebra. For each $a \in A$,
$$ \begin{aligned} a \in f^{-1}(T \cup U) &\iff f(a) \in T \cup U \iff f(a) \in T \text{ or } f(a) \in U \\ &\iff a \in f^{-1}(T) \text{ or } a \in f^{-1}(U) . \end{aligned} $$
The last statement says $a \in f^{-1}(T) \cup f^{-1}(U)$. So the two sets have the same elements. Part 2 is the same with "and" in place of "or". For part 3, $a \in f^{-1}(B \setminus T)$ means $f(a) \notin T$, which means $a \notin f^{-1}(T)$. For part 4, let $a \in f^{-1}(T)$. Then $f(a) \in T \subseteq U$, so $a \in f^{-1}(U)$.
:::

::: lean prop:preimage-laws
:::

The same proof works for a whole family of sets: the preimage of $\bigcup_{i} T_i$ is $\bigcup_{i} f^{-1}(T_i)$, and the same holds for intersections (@exr:fun-preimage-operations).

## Images do not keep intersections

Images keep unions, by the same argument: $f(S \cup S') = f(S) \cup f(S')$. But they do not keep intersections.

::: example ex:fun-image-intersection (An image of an intersection)
Let $f(x) = x^2$ on $\mathbb{R}$, $S = \{-1\}$ and $S' = \{1\}$. Then $S \cap S' = \varnothing$, so $f(S \cap S') = \varnothing$. But $f(S) = f(S') = \{1\}$, so $f(S) \cap f(S') = \{1\}$.
:::

The trouble comes from two elements with the same value. In general only one inclusion holds, $f(S \cap S') \subseteq f(S) \cap f(S')$, and @exr:fun-image-intersection shows that equality for all sets holds exactly for the injective functions of @sec:injective-surjective.

## Going there and back

What happens if we take a preimage and then an image, or the other way round?

::: proposition prop:fun-image-preimage (Image of a preimage, preimage of an image)
Let $f \colon A \to B$, $S \subseteq A$ and $T \subseteq B$. Then
$$ f(f^{-1}(T)) \subseteq T \qquad\text{and}\qquad S \subseteq f^{-1}(f(S)) . $$
:::

::: proof
Let $b \in f(f^{-1}(T))$. Then $b = f(a)$ for some $a \in f^{-1}(T)$. This means $f(a) \in T$, so $b \in T$. For the second inclusion, let $s \in S$. Then $f(s) \in f(S)$, which means $s \in f^{-1}(f(S))$.
:::

::: lean prop:fun-image-preimage
:::

Both inclusions can be proper. For $f(x) = x^2$ on $\mathbb{R}$, take $T = [-1, 1]$. Then $f^{-1}(T) = [-1, 1]$, and $f(f^{-1}(T)) = [0, 1] \neq T$: the negative part of $T$ is not in the range. Take $S = [0, 1]$. Then $f(S) = [0, 1]$, and $f^{-1}(f(S)) = [-1, 1] \neq S$: the preimage brings back the negative numbers with the same squares.

::: check chk:fun-images
1. Let $f \colon \{1, 2, 3, 4\} \to \{a, b, c\}$ with $f(1) = a$, $f(2) = b$, $f(3) = a$ and $f(4) = a$. Find $f(\{1, 2\})$, $f^{-1}(\{a\})$, $f^{-1}(\{c\})$ and $f^{-1}(\{b, c\})$.
2. For $g(x) = 2x + 1$ on $\mathbb{R}$, find $g([0, 1])$ and $g^{-1}([0, 1])$.
3. Prove that $f^{-1}(B) = A$ for each function $f \colon A \to B$.
:::
