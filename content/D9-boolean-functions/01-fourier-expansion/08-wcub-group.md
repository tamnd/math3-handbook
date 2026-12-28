---
title: The cube as a group
---

The product $xy$ of two points has been in use since @sec:wcub-cube. This section looks at the cube as a group under this product, and at the same group written with bits and addition. The characters are then the maps that respect the product. Subspaces and their annihilators give a formula for the mean of $f$ on a subspace.

## Words with addition modulo 2

::: definition def:wcub-binary-space (The space of bit words) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Let $\mathbb{F}_2 = \{0, 1\}$ with addition and multiplication modulo 2. The set $\mathbb{F}_2^n$ is the set of words $a = (a_1, \dots, a_n)$ with each $a_i \in \mathbb{F}_2$, with the addition $(a + b)_i = a_i + b_i$ modulo 2. For $a, b \in \mathbb{F}_2^n$ the dot product is $a \cdot b = a_1 b_1 + \dots + a_n b_n$ modulo 2.
:::

With this addition, $\mathbb{F}_2^n$ is a vector space over the field $\mathbb{F}_2$, and each word is its own negative: $a + a = 0$. The map $a \mapsto x$ with $x_i = (-1)^{a_i}$ is the dictionary of @sec:wcub-cube, with the bit 1 for the sign $-1$. It takes the sum to the product, since $(-1)^{a_i + b_i} = (-1)^{a_i} (-1)^{b_i}$. So the cube with the product of points and $\mathbb{F}_2^n$ with addition are the same group in two codes. The point $\boldsymbol{1} = (1, \dots, 1)$ is the word $0$.

A set $S \subseteq [n]$ is also a word $s \in \mathbb{F}_2^n$, with $s_i = 1$ exactly when $i \in S$. For the point $x$ with the word $a$, the character is

$$ \chi_S(x) = \prod_{i \in S} (-1)^{a_i} = (-1)^{s \cdot a} . $$

In the code of @sec:wcub-restrictions this is the rule that $\chi_S(x)$ is $-1$ to the power of the number of common bits. In this section we write a coefficient as $\hat{f}(s)$ or $\hat{f}(S)$, and a value as $f(a)$ or $f(x)$, as the code suits.

## Characters are the homomorphisms

::: proposition prop:wcub-homomorphisms (Characters as homomorphisms) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
A map $\varphi \colon \{-1, 1\}^n \to \{-1, 1\}$ satisfies $\varphi(xy) = \varphi(x) \varphi(y)$ for all points $x$ and $y$ if and only if $\varphi = \chi_S$ for some $S \subseteq [n]$.
:::

::: proof
Each $\chi_S$ is a product of coordinates, and $(xy)_i = x_i y_i$, so $\chi_S(xy) = \chi_S(x) \chi_S(y)$.

Conversely, let $\varphi$ respect the product. First, $\varphi(\boldsymbol{1}) = \varphi(\boldsymbol{1})^2$, and $\varphi(\boldsymbol{1}) \in \{-1, 1\}$, so $\varphi(\boldsymbol{1}) = 1$. For $i \in [n]$ let $e^{(i)}$ be the point with $-1$ at $i$ and $1$ elsewhere. Each point $x$ is the product of the points $e^{(i)}$ over the $i$ with $x_i = -1$, and $\boldsymbol{1}$ is the empty product. Let $S = \{i : \varphi(e^{(i)}) = -1\}$. Then

$$ \varphi(x) = \prod_{i \,:\, x_i = -1} \varphi(e^{(i)}) = (-1)^{|\{i \in S \,:\, x_i = -1\}|} = \chi_S(x) . $$
:::

So the $2^n$ characters are all the homomorphisms from the group to $\{-1, 1\}$. This is the reason for their name. The same idea gives a Fourier expansion on each finite group whose product does not depend on the order. The values of the characters are then complex numbers of absolute value 1.

## Subspaces and annihilators

A *subspace* of $\mathbb{F}_2^n$ is a set $H$ that contains $0$ and contains $a + b$ for all $a, b \in H$. Its *annihilator* is the set

$$ H^{\perp} = \{ s \in \mathbb{F}_2^n : s \cdot h = 0 \text{ for all } h \in H \} . $$

The dot product is linear in $s$, so $H^{\perp}$ is a subspace too. In the language of sets, $S$ is in $H^{\perp}$ when $\chi_S$ is $1$ at each point of $H$.

::: lemma lem:wcub-subspace-sum (Sums of characters over a subspace) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Let $H$ be a subspace of $\mathbb{F}_2^n$, and let $s \in \mathbb{F}_2^n$. Then

$$ \frac{1}{|H|} \sum_{h \in H} (-1)^{s \cdot h} = \begin{cases} 1 & \text{if } s \in H^{\perp} , \\ 0 & \text{if } s \notin H^{\perp} . \end{cases} $$

Also $|H| \cdot |H^{\perp}| = 2^n$, and $(H^{\perp})^{\perp} = H$.
:::

::: proof
If $s \in H^{\perp}$, each term is $1$. If not, there is an $h_0 \in H$ with $s \cdot h_0 = 1$. The map $h \mapsto h + h_0$ is a bijection of $H$ onto itself, with itself as inverse. So the sum $\Sigma = \sum_{h \in H} (-1)^{s \cdot h}$ is also $\sum_{h \in H} (-1)^{s \cdot (h + h_0)} = -\Sigma$, and $\Sigma = 0$.

For the size, count the sum $\sum_{s \in \mathbb{F}_2^n} \sum_{h \in H} (-1)^{s \cdot h}$ in two orders. By the first part, the inner sum over $h$ is $|H|$ for $s \in H^{\perp}$ and $0$ otherwise, so the total is $|H| \cdot |H^{\perp}|$. In the other order, the inner sum $\sum_s (-1)^{s \cdot h}$ is $2^n \mathbb{E}[\chi_T]$, where $T$ is the set with the word $h$. By @lem:wcub-characters it is $2^n$ for $h = 0$ and $0$ for $h \ne 0$. So the total is $2^n$, and $|H| \cdot |H^{\perp}| = 2^n$.

Each $h \in H$ has $s \cdot h = 0$ for all $s \in H^{\perp}$, so $H \subseteq (H^{\perp})^{\perp}$. Apply the size formula to the subspace $H^{\perp}$: $|(H^{\perp})^{\perp}| = 2^n / |H^{\perp}| = |H|$. A subset of a finite set with the same size is the whole set, so $(H^{\perp})^{\perp} = H$.
:::

## The formula of Poisson

::: proposition prop:wcub-poisson (The formula of Poisson) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Let $H$ be a subspace of $\mathbb{F}_2^n$, and let $f$ be a real function on the cube. Then

$$ \frac{1}{|H|} \sum_{h \in H} f(h) = \sum_{s \in H^{\perp}} \hat{f}(s) . $$ {#eq:wcub-poisson}

The indicator of $H$ has the coefficients $\widehat{1_H}(s) = \frac{|H|}{2^n}$ for $s \in H^{\perp}$ and $\widehat{1_H}(s) = 0$ otherwise.
:::

::: proof
Insert the expansion $f(h) = \sum_s \hat{f}(s) (-1)^{s \cdot h}$ and change the order of the two sums:

$$ \frac{1}{|H|} \sum_{h \in H} f(h) = \sum_{s} \hat{f}(s) \, \frac{1}{|H|} \sum_{h \in H} (-1)^{s \cdot h} = \sum_{s \in H^{\perp}} \hat{f}(s) , $$

by @lem:wcub-subspace-sum. For the indicator, $\widehat{1_H}(s) = \mathbb{E}[1_H \chi_S] = 2^{-n} \sum_{h \in H} (-1)^{s \cdot h}$, and the lemma gives $2^{-n} |H|$ or $0$.
:::

The left side of @eq:wcub-poisson needs the values of $f$ on $H$, and the right side needs the coefficients on $H^{\perp}$. A small subspace has a large annihilator, and the other way round. For $H = \{0\}$ the formula says $f(\boldsymbol{1}) = \sum_S \hat{f}(S)$, the expansion at the point $\boldsymbol{1}$. For $H = \mathbb{F}_2^n$ it says $\mathbb{E}[f] = \hat{f}(\emptyset)$.

The coefficients of $1_H$ are $\frac{|H|}{2^n}$ times the indicator of $H^{\perp}$, so $|\operatorname{supp} 1_H| \cdot |\operatorname{supp} \widehat{1_H}| = |H| \cdot |H^{\perp}| = 2^n$. Each subspace reaches equality in @thm:wcub-uncertainty, as @sec:wcub-transform said.

For a word $a$, the function $g(x) = f(a + x)$ has the coefficients $\hat{g}(s) = (-1)^{s \cdot a} \hat{f}(s)$, since $(-1)^{s \cdot (a + x)} = (-1)^{s \cdot a} (-1)^{s \cdot x}$. Apply @eq:wcub-poisson to $g$. This gives the mean of $f$ on the set $a + H$:

$$ \frac{1}{|H|} \sum_{h \in H} f(a + h) = \sum_{s \in H^{\perp}} (-1)^{s \cdot a} \, \hat{f}(s) . $$

::: example ex:wcub-poisson-majority (A subspace of two points)
Let $H = \{000, 110\}$ in $\mathbb{F}_2^3$. It contains $0$, and $110 + 110 = 000$, so it is a subspace. A word $s$ is in $H^{\perp}$ when $s_1 + s_2 = 0$ modulo 2. So

$$ H^{\perp} = \{000, 001, 110, 111\} , $$

the sets $\emptyset$, $\{3\}$, $\{1, 2\}$ and $\{1, 2, 3\}$. The sizes agree with @lem:wcub-subspace-sum: $2 \cdot 4 = 8$. @fig:wcub-annihilator shows the two subspaces.

In signs, $H$ is the two points $(1, 1, 1)$ and $(-1, -1, 1)$. The majority has the values $1$ and $-1$ there, so its mean on $H$ is $0$. By @eq:wcub-maj3 the coefficients on $H^{\perp}$ are $0$, $\frac{1}{2}$, $0$ and $-\frac{1}{2}$, with the sum $0$. For $\mathrm{AND}_3$ both values are $1$, so the mean is $1$. The coefficients from @sec:wcub-catalogue are $\frac{3}{4}$, $\frac{1}{4}$, $-\frac{1}{4}$ and $\frac{1}{4}$, with the sum $1$.
:::

::: figure fig:wcub-annihilator {fig=d9-wcub-annihilator width=0.85}
Two copies of the cube $\mathbb{F}_2^3$, with the corners labelled by words. On the left, the subspace $H = \{000, 110\}$ is filled. On the right, its annihilator $H^{\perp} = \{000, 001, 110, 111\}$ is filled. It is a plane through $000$, and $|H| \cdot |H^{\perp}| = 8$.
:::

## What comes next

The expansion does not yet say how much each bit counts. Chapter 2 answers this with the influence of a coordinate, and the notes list the other uses.

::: check chk:wcub-group

1. Let $H = \{000, 011, 101, 110\}$ in $\mathbb{F}_2^3$. Check that $H$ is a subspace, and find $H^{\perp}$.
2. Use @eq:wcub-poisson to find the mean of $\mathrm{Maj}_3$ on this $H$. Check it with the values.
3. Which map $\varphi \colon \{-1, 1\}^3 \to \{-1, 1\}$ respects the product and has $\varphi(e^{(1)}) = \varphi(e^{(3)}) = -1$ and $\varphi(e^{(2)}) = 1$?
:::
