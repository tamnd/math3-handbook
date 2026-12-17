---
title: Where counting degrees stops
---

@thm:rcc-wantzel gives a necessary condition: a constructible number has degree a power of 2. Every number of degree 1 or 2 is constructible, by the quadratic formula. Degree 4 is the first case where the condition is not enough.

## A quartic with no quadratic steps

::: example ex:rcc-quartic (An irreducible quartic)
Let $f = x^4 - x - 1$. It has a real root $\alpha \approx 1.2207$, since $f(1) = -1 < 0 < 13 = f(2)$. We show that $f$ is irreducible over $\mathbb{Q}$.

A rational root would be $\pm 1$, and $f(1) = -1$, $f(-1) = 1$. So $f$ has no factor of degree 1. A factor of degree 2 would give, by Gauss's lemma (@thm:pring-gauss-lemma), a factorization $f = (x^2 + ax + b)(x^2 - ax + c)$ with $a, b, c \in \mathbb{Z}$; the two $x$ coefficients add to 0, since $f$ has no $x^3$ term. Comparing the other coefficients,
$$ bc = -1, \qquad a(c - b) = -1, \qquad b + c - a^2 = 0 . $$
From $bc = -1$, $\{b, c\} = \{1, -1\}$ and $b + c = 0$. Then $a^2 = 0$, and $a(c - b) = 0 \neq -1$. So there is no such factorization, and $f$ is irreducible. The root $\alpha$ has degree 4 over $\mathbb{Q}$, a power of 2.
:::

Yet $\alpha$ is not constructible. The reason lies in the symmetries of the four roots of $f$. Chapter 6 attaches to $f$ its Galois group, a group of permutations of the roots. It proves that a number is constructible exactly when the Galois group of its minimal polynomial has order a power of 2. Chapter 10 computes that the Galois group of $x^4 - x - 1$ is all of $S_4$, of order 24, from its discriminant $-283$ and a cubic resolvent. Since 24 is not a power of 2, $\alpha$ is not constructible.

::: remark rem:rcc-why-degree-fails (Why the degree cannot see this)
Suppose $\alpha$ lies in a tower $\mathbb{Q} = K_0 \subset \dots \subset K_n$. The tower law gives $[\mathbb{Q}(\alpha) : \mathbb{Q}] \mid 2^n$, and nothing more. The tower need not pass through $\mathbb{Q}(\alpha)$, and $\mathbb{Q}(\alpha)$ need not contain $K_1$. A proof that no tower exists must look at all the fields that a tower could pass through. These are the subfields of the splitting field of $f$, and the fundamental theorem of Chapter 6 lists them by the subgroups of the Galois group.
:::

## The full criterion

For reference, here is where the theory ends. It needs Chapters 6 and 7.

1. A number $z$ algebraic over $\mathbb{Q}$ is constructible exactly when the splitting field of its minimal polynomial has degree a power of 2 over $\mathbb{Q}$.
2. The regular $n$-gon is constructible exactly when $n = 2^k p_1 \cdots p_r$ with distinct Fermat primes $p_i$, exactly when $\varphi(n)$ is a power of 2.

Part 1 implies @thm:rcc-wantzel, since the degree of $z$ divides the degree of the splitting field. For $\sqrt 2 + \sqrt 3$, the splitting field is $\mathbb{Q}(\sqrt 2, \sqrt 3)$ of degree 4, and part 1 agrees with @prop:rcc-field. For $x^4 - x - 1$ the splitting field has degree 24.

::: pitfall pit:rcc-degree-four (Degree 4 is not a free pass)
"The degree is 4, so the number is constructible" is a common error. The degree must be a power of 2, and so must the degree of the splitting field. For a quartic the splitting field can have degree 4, 8, 12 or 24. Only the degrees 4 and 8 allow a construction.
:::

::: check chk:rcc-converse
1. Show that $x^4 - x - 1$ has exactly two real roots.
2. Is a real root of $x^4 - 4x^2 + 2$ constructible? (Solve it as a quadratic in $x^2$.)
3. Is every number of degree 2 over $\mathbb{Q}$ constructible? Of degree 8?
:::
