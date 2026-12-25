---
title: Galois extensions
---

Let $K$ and $v$ be as in the last section, and let $L/K$ be a finite Galois extension with the group $G$. Then $G$ acts on the places of $L$ over $v$. For $\sigma \in G$ and a place $w$ let $\sigma w$ be the place with
$$ \lvert x \rvert_{\sigma w} = \lvert \sigma^{-1}(x) \rvert_w . $$ {#eq:lext-action}
So $\lvert \sigma(x) \rvert_{\sigma w} = \lvert x \rvert_w$, and $\sigma$ extends to an isomorphism $L_w \to L_{\sigma w}$ over $K_v$. The [[decomposition-group]] of $w$ is $D_w = \{\sigma \in G : \sigma w = w\}$. For a prime ideal of a number field this is the group of T2 (@def:ramk-decomposition).

::: theorem thm:lext-decomposition (The Galois group and the places) {lean="none: Mathlib has the transitive action on the primes over a prime, but not the action on places and the decomposition groups of completions"}
Let $L/K$ be a finite Galois extension with the group $G$, and let $v$ be a nontrivial place of $K$.

1. The group $G$ permutes the places over $v$ transitively.
2. For each $w \mid v$ the extension $L_w/K_v$ is Galois. Each $\sigma \in D_w$ extends to an automorphism of $L_w$, and this gives an isomorphism $D_w \cong \operatorname{Gal}(L_w/K_v)$.
3. If $v$ is discrete, then all places over $v$ have the same $e$ and the same $f$. With the number $g$ of places over $v$ we have $[L : K] = gef$ and $\lvert D_w \rvert = ef$.
:::

::: proof
1. Suppose that $w$ and $w'$ are in different orbits. Let $c \in K$ with $\lvert c \rvert_v > 1$. Different places over $v$ are not equivalent, so by @thm:labs-weak-approximation there is $x \in L$ which is near $0$ at all places $\sigma w$ and near $c$ at all places $\sigma w'$. We choose it so near that $\lvert x \rvert_{\sigma w} < 1$ and $\lvert x \rvert_{\sigma w'} > 1$ for all $\sigma \in G$. Let $y = \prod_{\sigma \in G} \sigma(x) = N_{L/K}(x)$. Then
$$ \lvert y \rvert_w = \prod_{\sigma \in G} \lvert \sigma(x) \rvert_w = \prod_{\sigma \in G} \lvert x \rvert_{\sigma^{-1}w} < 1 , $$
and in the same way $\lvert y \rvert_{w'} > 1$. But $y \in K$, so both numbers are $\lvert y \rvert_v$. This is a contradiction.
2. Let $n = [L : K]$ and $g$ the number of places over $v$. By part 1 all completions $L_w$ are isomorphic over $K_v$, so $[L_w : K_v] = n/g$ by @thm:lext-tensor. The group $D_w$ is the stabilizer of a point in an orbit of length $g$, so $\lvert D_w \rvert = n/g$. An element $\sigma \in D_w$ keeps the absolute value of $L$, so it extends to exactly one continuous automorphism of $L_w$, which is the identity on $K_v$. The map $D_w \to \operatorname{Aut}(L_w/K_v)$ is injective, because $L \subseteq L_w$. Hence $L_w$ has at least $[L_w : K_v]$ automorphisms over $K_v$. So $L_w/K_v$ is Galois, and the map is an isomorphism (@thm:ftgt-galois-equiv).
3. The isomorphisms $L_w \to L_{\sigma w}$ over $K_v$ keep $e$ and $f$. The rest follows from part 3 of @cor:lext-local-norm.
:::

So a Galois extension of number fields gives, for each place, a Galois extension of local fields. Its group is a subgroup of the global group, up to conjugation: $D_{\sigma w} = \sigma D_w\sigma^{-1}$. For primes of number fields we also know the structure of $D_w$ from @prop:ramk-decomposition. In Chapter 6 we find it for all local fields.

The group also gives the factors of a polynomial. Let $L$ be the splitting field of a separable polynomial $h \in K[x]$. The irreducible factors of $h(x)$ over $K_v$ belong to the orbits of $D_w$ on the roots of $h(x)$, because $D_w$ is the Galois group of $h(x)$ over $K_v$.

::: example ex:lext-cubic-group (The splitting field of $x^3 - 10$)
Let $L = \mathbb{Q}(\sqrt[3]{10}, \zeta)$ with $\zeta$ of order $3$. The group $G$ is the symmetric group of the three roots. From @ex:lext-cube-root-ten we get the groups $D_w$, up to conjugation.

| $v$ | factors of $x^3 - 10$ over $K_v$ | $D_w$ | $e$ | $f$ | places of $L$ |
|---|---|---|---|---|---|
| $2$, $5$ | degree $3$ | $G$, order $6$ | $3$ | $2$ | $1$ |
| $3$ | degrees $1$, $2$ | order $2$ | $2$ | $1$ | $3$ |
| $7$ | degree $3$ | order $3$ | $1$ | $3$ | $2$ |
| $11$ | degrees $1$, $2$ | order $2$ | $1$ | $2$ | $3$ |
| $37$ | degrees $1$, $1$, $1$ | order $1$ | $1$ | $1$ | $6$ |
| $\infty$ | degrees $1$, $2$ | order $2$ | | | $3$ |

For $p = 2$ and $p = 5$ the field $\mathbb{Q}_p$ does not contain $\zeta$, because $p \equiv 2 \pmod 3$. So the residue degree is $2$, and the local degree is $6$. For $p = 7$ we have $\zeta \in \mathbb{Q}_7$, and the local degree is $3$.
:::

::: example ex:lext-zeta-eight (A polynomial that is reducible modulo every prime)
The polynomial $x^4 + 1$ is the minimal polynomial over $\mathbb{Q}$ of a root of unity $\zeta$ of order $8$. The field $L = \mathbb{Q}(\zeta)$ has the group $G \cong (\mathbb{Z}/8)^\times$, in which each element has the order $1$ or $2$.

Let $p$ be odd. Then $x^4 + 1$ is separable modulo $p$. So the polygon has one side of slope $0$, and all $e = 1$. An automorphism of $L_w$ over $\mathbb{Q}_p$ that is trivial on the residue field fixes $\zeta$, because the roots of $x^4 + 1$ have different classes. So $D_w$ is isomorphic to a group of automorphisms of a finite field, and it is cyclic. Hence $D_w$ has order $1$ or $2$, and $x^4 + 1$ has at least two factors over $\mathbb{Q}_p$. So it is reducible modulo $p$ too. For $p = 2$ it is $(x + 1)^4$ modulo $2$.

Over $\mathbb{Q}_2$ the polynomial is irreducible: $(z + 1)^4 + 1 = z^4 + 4z^3 + 6z^2 + 4z + 2$ has one side of slope $-\frac14$. So $D_w = G$ at $2$, with $e = 4$.
:::

::: check chk:lext-galois
1. Let $L/K$ be Galois of degree $n$, and let $v$ have exactly $n$ places over it. What are $D_w$ and $L_w$?
2. Let $L = \mathbb{Q}(\sqrt2, \sqrt3)$. Find $D_w$ for the places over $2$, $3$, $5$ and $23$.
3. The extension $\mathbb{Q}(\sqrt[3]{10})$ of $\mathbb{Q}$ has places with different $e$ over $3$. What does this say about the extension?
:::
