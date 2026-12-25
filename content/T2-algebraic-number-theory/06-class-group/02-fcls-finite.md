---
title: The class group is finite
---

Chapter 5 found a small element in each ideal: every nonzero ideal $\mathfrak{a}$ of $\mathcal{O}_K$ contains $\alpha \neq 0$ with $\lvert\operatorname{N}(\alpha)\rvert \leq M_K\operatorname{N}\mathfrak{a}$ (@thm:geon-small-element). Here $K$ is a number field of degree $n$ with $r_2$ pairs of complex embeddings, and
$$ M_K = \Bigl( \frac4\pi \Bigr)^{r_2}\frac{n!}{n^n}\sqrt{\lvert d_K \rvert} $$
is its Minkowski bound (@eq:geon-mk). In this section we turn the small element into a small ideal in each class.

## Small ideals in each class

The element $\alpha$ of $\mathfrak{a}$ gives a second ideal. Since $(\alpha) \subseteq \mathfrak{a}$, the ideal $\mathfrak{a}$ divides $(\alpha)$ (@prop:idfn-divides), so $(\alpha) = \mathfrak{a}\mathfrak{c}$ with an ideal $\mathfrak{c}$ of $\mathcal{O}_K$. The norm is multiplicative (@thm:idfn-norm-multiplicative), and the norm of $(\alpha)$ is $\lvert\operatorname{N}(\alpha)\rvert$ (@prop:idfn-norm-principal). So
$$ \operatorname{N}\mathfrak{c} = \frac{\lvert\operatorname{N}(\alpha)\rvert}{\operatorname{N}\mathfrak{a}} \leq M_K . $$
The new ideal $\mathfrak{c}$ is small, but it is in the class $[\mathfrak{c}] = [\mathfrak{a}]^{-1}$, and not in the class of $\mathfrak{a}$. So to find a small ideal in a given class $c$, we apply the theorem to an ideal of the inverse class $c^{-1}$.

::: theorem thm:fcls-finite (The class group is finite)
Let $K$ be a number field. Every class of $\operatorname{Cl}(K)$ contains an ideal $\mathfrak{c}$ of $\mathcal{O}_K$ with $\operatorname{N}\mathfrak{c} \leq M_K$. So $\operatorname{Cl}(K)$ is a finite group.
:::

::: proof
Let $c$ be a class. Every class contains an ideal of $\mathcal{O}_K$, because $m\mathfrak{b} \subseteq \mathcal{O}_K$ for a fractional ideal $\mathfrak{b}$ and a suitable positive integer $m$. Choose such an ideal $\mathfrak{a}$ in the class $c^{-1}$. By @thm:geon-small-element there is an $\alpha \neq 0$ in $\mathfrak{a}$ with $\lvert\operatorname{N}(\alpha)\rvert \leq M_K\operatorname{N}\mathfrak{a}$. As above, $(\alpha) = \mathfrak{a}\mathfrak{c}$ with an ideal $\mathfrak{c}$ of $\mathcal{O}_K$ and $\operatorname{N}\mathfrak{c} \leq M_K$. In $\operatorname{Cl}(K)$ the class of $(\alpha)$ is $1$, so $[\mathfrak{c}] = [\mathfrak{a}]^{-1} = c$.

So every class contains one of the ideals of norm at most $M_K$. There are only finitely many such ideals (@prop:idfn-finite), and each of them lies in one class. So there are only finitely many classes.
:::

::: lean thm:fcls-finite
:::

This result is the **finiteness of the class group**. It keeps the promise of Chapter 3, which proved it for imaginary quadratic fields only (@prop:idfn-class-bound). The proof also gives a way to compute. The ideals of norm at most $M_K$ form a finite list, and every class has a member in the list. What the theorem does not say is which ideals of the list lie in the same class. That is the work of the next two sections.

::: definition def:fcls-class-number (Class number)
The order of $\operatorname{Cl}(K)$ is the **class number** of $K$, written $h_K$.
:::

::: lean def:fcls-class-number
:::

So $h_K = 1$ exactly when every ideal of $\mathcal{O}_K$ is principal, and then $\mathcal{O}_K$ has unique factorization (@prop:dede-class-trivial). For a real quadratic field, $h_K$ is the order of the class group of Chapter 3, and not the order of the narrow class group of Chapter 8.

## First consequences

The order of an element of a finite group divides the order of the group. So $\mathfrak{a}^{h_K}$ is principal for every nonzero fractional ideal $\mathfrak{a}$. With @lem:idfn-power-principal we get the rule that Chapter 3 used for single fields: if $\mathfrak{a}^m$ is principal and $m$ is prime to $h_K$, then $\mathfrak{a}$ is principal. @sec:fcls-equations applies it with $m = 3$.

A field with $M_K < 2$ has $h_K = 1$. Indeed, the only ideal of norm $1$ is $\mathcal{O}_K$, so every class contains $\mathcal{O}_K$, and there is only one class. This settles eight quadratic fields. Six of them follow here, and $\mathbb{Q}(\sqrt{-7})$ and $\mathbb{Q}(\sqrt{13})$ are left to the reader, in an exercise and in the check. The real fields $\mathbb{Q}(\sqrt2)$, $\mathbb{Q}(\sqrt3)$ and $\mathbb{Q}(\sqrt5)$ have $r_2 = 0$ and the bounds $\frac12\sqrt{d_K}$:
$$ \tfrac12\sqrt8 = 1.414\ldots, \qquad \tfrac12\sqrt{12} = 1.732\ldots, \qquad \tfrac12\sqrt5 = 1.118\ldots . $$
The imaginary fields $\mathbb{Q}(i)$, $\mathbb{Q}(\sqrt{-2})$ and $\mathbb{Q}(\sqrt{-3})$ have $r_2 = 1$ and the bounds $\frac2\pi\sqrt{\lvert d_K\rvert}$, which are $1.273\ldots$, $1.800\ldots$ and $1.102\ldots$. So all six rings of integers are principal ideal domains, and they have unique factorization. For $\mathbb{Z}[i]$ and $\mathbb{Z}[\sqrt{-2}]$ the theory of T1 proved this with a division with remainder.

::: example ex:fcls-minus-5 (The field $\mathbb{Q}(\sqrt{-5})$ once more)
Here $d_K = -20$ and $M_K = \frac2\pi\sqrt{20} = 2.847\ldots$. The ideals of norm at most $2$ are $\mathcal{O}_K$ and the ideals of norm $2$. Since $2$ is ramified, $(2) = \mathfrak{p}_2^2$ with $\mathfrak{p}_2 = (2, 1 + \sqrt{-5})$, and $\mathfrak{p}_2$ is the only ideal of norm $2$. So $h_K \leq 2$. An element $a + b\sqrt{-5}$ of norm $2$ would solve $a^2 + 5b^2 = 2$, which has no integer solution. So $\mathfrak{p}_2$ is not principal, and $h_K = 2$. This agrees with A7 (@prop:dede-class-z-sqrt-5), which proved it with more work.
:::

The bound of @prop:idfn-class-bound for imaginary quadratic fields is $\sqrt{\lvert d_K\rvert/3} = 0.577\ldots\sqrt{\lvert d_K\rvert}$. This is smaller than $M_K = 0.636\ldots\sqrt{\lvert d_K\rvert}$, because the shortest vector of a plane lattice is a sharper tool than a convex body. For a computation the smaller bound is better. The point of @thm:fcls-finite is that it holds in every degree.

## How large is the bound?

For a fixed degree $n$ and signature, $M_K$ is a constant times $\sqrt{\lvert d_K\rvert}$. The constant $\frac{n!}{n^n}(\frac4\pi)^{r_2}$ decreases fast: for $n = 2, 3, 4, 6$ and a totally complex field (or $r_2 = 1$ for $n = 3$) it is $0.637$, $0.283$, $0.152$ and $0.032$. But the discriminant grows faster. For the cyclotomic field $\mathbb{Q}(\zeta_7)$ of degree $6$, $\lvert d_K \rvert = 7^5$ and $M_K = 4.13$. For $\mathbb{Q}(\zeta_{11})$ of degree $10$, $\lvert d_K \rvert = 11^9$ and $M_K = 58.96$. For $\mathbb{Q}(\zeta_{23})$ of degree $22$ the bound is about $9.3 \cdot 10^6$, and Chapter 9 finds a class of order $3$ there by other means. So the bound is a tool for small fields. The number of ideals below it is only an upper bound for $h_K$, and usually a weak one.

::: check chk:fcls-finite
1. Compute $M_K$ for $\mathbb{Q}(\sqrt{-11})$ and for $\mathbb{Q}(\sqrt{13})$, and conclude that both class numbers are $1$.
2. In the proof, which class contains the small ideal $\mathfrak{c}$ if we apply @thm:geon-small-element to an ideal of the class $c$ itself? Why does the argument still show that every class has a small ideal?
3. Let $h_K = 4$, and let $\mathfrak{a}^6$ be principal. What are the possible orders of $[\mathfrak{a}]$?
:::
