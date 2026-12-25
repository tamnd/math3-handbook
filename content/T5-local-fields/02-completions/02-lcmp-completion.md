---
title: What the completion keeps
---

## Values and residue classes

Let $K$ be a field with an absolute value, and let $\hat K$ be its [[completion]]. By @lem:padl-completion the operations and the absolute value extend to $\hat K$ by limits, and $\hat K$ is a field in which $K$ is dense. We write $\lvert x \rvert$ for the extended absolute value too.

A completion can change much. The value group of $\mathbb{Q}$ with the usual absolute value is the countable group of positive rational numbers, and the one of its completion $\mathbb{R}$ is the group of all positive numbers. In the nonarchimedean case no new value appears, and no new residue class.

::: proposition prop:lcmp-invariants (Value group and residue field of the completion) {lean="none: Mathlib has the completion of a valued field, but not its value group and its residue field"}
Let the absolute value of $K$ be nonarchimedean.

1. $\hat K$ has the same value group as $K$: for each $x \in \hat K$ with $x \neq 0$ and each $a \in K$ with $\lvert x - a \rvert < \lvert x \rvert$ we have $\lvert a \rvert = \lvert x \rvert$.
2. $\mathcal{O}_{\hat K}$ is the closure of $\mathcal{O}_K$ in $\hat K$, and $\mathfrak{m}_{\hat K}$ is the closure of $\mathfrak{m}_K$.
3. The inclusion $\mathcal{O}_K \to \mathcal{O}_{\hat K}$ gives an isomorphism of the residue fields. For each $c \in \mathcal{O}_K$ with $c \neq 0$ it gives an isomorphism $\mathcal{O}_K/c\mathcal{O}_K \cong \mathcal{O}_{\hat K}/c\mathcal{O}_{\hat K}$.
:::

::: proof
1. Since $K$ is dense, there is $a \in K$ with $\lvert x - a \rvert < \lvert x \rvert$. Then $a = x - (x - a)$ is a sum whose terms have different absolute values, so $\lvert a \rvert = \lvert x \rvert$ by @eq:padl-isosceles.

2. The set of the $x \in \hat K$ with $\lvert x \rvert \leq 1$ is closed, and so is the set with $\lvert x \rvert < 1$ (@prop:labs-discs). Conversely let $x \in \hat K$ and let $a_n \in K$ with $a_n \to x$. For $x \neq 0$ part 1 gives $\lvert a_n \rvert = \lvert x \rvert$ for all large $n$. For $x = 0$ we have $\lvert a_n \rvert < 1$ for all large $n$. So an element of $\mathcal{O}_{\hat K}$ is a limit of elements of $\mathcal{O}_K$, and the same holds for $\mathfrak{m}_{\hat K}$ and $\mathfrak{m}_K$.

3. An element $a \in \mathcal{O}_K$ goes to 0 in $\mathcal{O}_{\hat K}/c\mathcal{O}_{\hat K}$ exactly when $\lvert a \rvert \leq \lvert c \rvert$, and then $\frac ac \in \mathcal{O}_K$. So the map from $\mathcal{O}_K/c\mathcal{O}_K$ is injective. Let $x \in \mathcal{O}_{\hat K}$ and choose $a \in K$ with $\lvert x - a \rvert \leq \lvert c \rvert$. Then $\lvert a \rvert \leq 1$, and $x - a \in c\mathcal{O}_{\hat K}$. So the map is surjective. For the residue fields use $<1$ in place of $\leq \lvert c \rvert$.
:::

In particular, if $K$ has a discrete valuation with the uniformizer $\pi$, then $\hat K$ has a discrete valuation, and $\pi$ is a uniformizer of $\hat K$ too. The number 5 is a uniformizer for $\mathbb{Q}$ with the 5-adic absolute value and for $\mathbb{Q}_5$. @fig:lcmp-completion compares the two fields. The completion fills the gaps on each level of $v$, and it adds no level.

::: figure fig:lcmp-completion {fig=t5-lcmp-completion width=0.95}
(a) $\mathbb{Q}$ with the 5-adic valuation and (b) its completion $\mathbb{Q}_5$. Each row is a level of $v$, and each box is one of the four classes of units, multiplied by $5^v$. In $\mathbb{Q}$ a box holds a countable dense set, of which four elements are drawn. The completion has the same rows and the same boxes, and the boxes are full.
:::

::: example ex:lcmp-same-level (An element and its approximations)
Let $x \in \mathbb{Q}_7$ be the root of $x^2 = 2$ with the digits @eq:lcmp-root-two. Then $x - 3$ has the digits $0, 1, 2, 6, \ldots$, so $\lvert x - 3 \rvert = \frac17$. The integers 10, 108, 2166 are nearer to $x$. All of them differ from 3 by $7u$ with a unit $u$, so $\lvert 10 - 3 \rvert = \lvert 108 - 3 \rvert = \lvert 2166 - 3 \rvert = \frac17$. The distance from 3 does not approach its limit $\frac17$. It is equal to it from the first step on.
:::

## Maps into a complete field

A completion is a set of classes of Cauchy sequences. The next proposition lets us recognize it inside a field that we know.

::: proposition prop:lcmp-extension (Extension of an embedding)
Let $K$ and $L$ be fields with absolute values, and let $L$ be complete. Let $\sigma \colon K \to L$ be a homomorphism of fields with $\lvert \sigma(x) \rvert = \lvert x \rvert$ for all $x \in K$. Then there is exactly one continuous map $\hat\sigma \colon \hat K \to L$ that extends $\sigma$. It is a homomorphism of fields with $\lvert \hat\sigma(x) \rvert = \lvert x \rvert$, and its image is the closure of $\sigma(K)$ in $L$.
:::

::: proof
The map $\sigma$ keeps distances, since $\lvert \sigma(x) - \sigma(y) \rvert = \lvert \sigma(x - y) \rvert = \lvert x - y \rvert$. So it is uniformly continuous, and @thm:cmpl-extension gives exactly one uniformly continuous extension $\hat\sigma$, with $\hat\sigma(x) = \lim \sigma(a_n)$ for each sequence $a_n \to x$ in $K$. Two continuous extensions agree on the dense set $K$, hence everywhere.

Let $a_n \to x$ and $b_n \to y$. Then $a_n + b_n \to x + y$ and $a_nb_n \to xy$, and the operations of $L$ are continuous. So $\hat\sigma(x + y) = \hat\sigma(x) + \hat\sigma(y)$ and $\hat\sigma(xy) = \hat\sigma(x)\hat\sigma(y)$. Also $\hat\sigma(1) = 1$, and $\lvert \hat\sigma(x) \rvert = \lim \lvert a_n \rvert = \lvert x \rvert$.

The image lies in the closure of $\sigma(K)$ by construction. Since $\hat\sigma$ keeps distances, the image is a complete space, so it is closed in $L$. It contains $\sigma(K)$, so it is the whole closure.
:::

::: lean prop:lcmp-extension
:::

::: corollary cor:lcmp-recognize (How to recognize a completion) {lean="none: the proof is long and is left to a later pass"}
Let $L$ be a complete field and $K$ a dense subfield, with the absolute value of $L$. Then the inclusion extends to an isomorphism $\hat K \cong L$ that keeps the absolute value.
:::

::: proof
By @prop:lcmp-extension the inclusion extends to $\hat K \to L$, and the image is the closure of $K$, which is $L$. The map is injective, as each homomorphism of fields.
:::

Replace the absolute value $\lvert x \rvert$ of $K$ by $\lvert x \rvert^s$ with $s > 0$, where this is an absolute value. The Cauchy sequences and their limits stay the same. So the completion belongs to the place, as a field with a topology. For a place $v$ of $K$ we write $K_v$ for it.

::: example ex:lcmp-gaussian (Two embeddings of $\mathbb{Q}(i)$ in $\mathbb{Q}_5$)
The polynomial $x^2 + 1$ has two roots in $\mathbb{Q}_5$, by Hensel's lemma. One is $\iota \equiv 2 \pmod 5$ and the other is $-\iota \equiv 3$. They give two homomorphisms $\sigma, \tau \colon \mathbb{Q}(i) \to \mathbb{Q}_5$ with $\sigma(i) = \iota$ and $\tau(i) = -\iota$, and so two absolute values $\lvert \sigma(x) \rvert_5$ and $\lvert \tau(x) \rvert_5$ on $\mathbb{Q}(i)$. They are not equivalent. For $x = 2 - i$ we have $\sigma(x) = 2 - \iota \equiv 0$ and $\tau(x) = 2 + \iota \equiv 4 \pmod 5$. So the first value is less than 1 and the second is 1.

For both of them the image contains the dense set $\mathbb{Q}$. By @cor:lcmp-recognize the completion of $\mathbb{Q}(i)$ is $\mathbb{Q}_5$ both times. The two places have isomorphic completions, but they come from two different maps into the same field.
:::

::: pitfall pit:lcmp-abstract (An embedding of fields is not enough)
@prop:lcmp-extension needs $\lvert \sigma(x) \rvert = \lvert x \rvert$, or at least that $\sigma$ is continuous. The inclusion $\mathbb{Q} \to \mathbb{R}$ is a homomorphism of fields, and $\mathbb{R}$ is complete. With the 5-adic absolute value on $\mathbb{Q}$ it does not extend to a continuous map $\mathbb{Q}_5 \to \mathbb{R}$. The numbers $5^n$ go to 0 in $\mathbb{Q}_5$, and their images do not.
:::

::: check chk:lcmp-completion
1. Let $x \in \mathbb{Q}_5$ with $\lvert x - 50 \rvert \leq \frac{1}{125}$. Find $\lvert x \rvert$.
2. How many elements does $\mathcal{O}_K/9\mathcal{O}_K$ have for $K = \mathbb{Q}$ with the 3-adic absolute value?
3. Is the completion of $\mathbb{Q}(\sqrt 2)$ at an absolute value that extends the 7-adic one equal to $\mathbb{Q}_7$? Use @sec:lcmp-opening.
:::
