---
title: Galois extensions
---

In a quadratic field all primes over $p$ have the same $e$ and the same $f$. In $\mathbb{Q}(\sqrt[3]{2})$ this fails for $p = 5$. The difference is that a quadratic field is Galois over $\mathbb{Q}$. In a Galois extension the group moves the primes over $p$ to each other, and the subgroup that keeps one of them in its place contains the numbers $e$ and $f$.

## The group permutes the primes

Let $L/K$ be a Galois extension of number fields with the group $G$. For $\sigma \in G$ we have $\sigma(\mathcal{O}_L) = \mathcal{O}_L$, because $\sigma$ keeps the monic polynomials over $\mathbb{Z}$. If $\mathfrak{P}$ is a prime of $L$ over $\mathfrak{p}$, then so is $\sigma\mathfrak{P}$, because $\sigma$ fixes the elements of $\mathfrak{p}$.

::: theorem thm:ramk-transitive (The primes over a prime are conjugate)
Let $L/K$ be a Galois extension with the group $G$, and let $\mathfrak{p}$ be a prime of $K$. For any two primes $\mathfrak{P}$ and $\mathfrak{P}'$ of $L$ over $\mathfrak{p}$ there is $\sigma \in G$ with $\sigma\mathfrak{P} = \mathfrak{P}'$. All primes over $\mathfrak{p}$ have the same ramification index $e$ and the same residue degree $f$. If their number is $g$, then
$$ efg = [L : K] . $$ {#eq:ramk-efg}
:::

::: proof
Suppose that $\mathfrak{P}'$ is none of the primes $\sigma\mathfrak{P}$. By the Chinese remainder theorem there is $x \in \mathcal{O}_L$ with $x \equiv 0$ modulo $\mathfrak{P}'$ and $x \equiv 1$ modulo each $\sigma\mathfrak{P}$. The norm $y = \prod_{\sigma \in G}\sigma(x)$ is in $\mathcal{O}_K$, and it is a multiple of $x$. So $y \in \mathfrak{P}' \cap \mathcal{O}_K = \mathfrak{p} \subseteq \mathfrak{P}$. Since $\mathfrak{P}$ is a prime ideal, some $\sigma(x)$ is in $\mathfrak{P}$. Then $x \in \sigma^{-1}\mathfrak{P}$, which contradicts $x \equiv 1$.

Now let $\sigma\mathfrak{P} = \mathfrak{P}'$. We apply $\sigma$ to the factorization of $\mathfrak{p}\mathcal{O}_L$. The ideal $\mathfrak{p}\mathcal{O}_L$ does not change, so $\mathfrak{P}$ and $\mathfrak{P}'$ have the same exponent. Also $\sigma$ induces an isomorphism $\mathcal{O}_L/\mathfrak{P} \cong \mathcal{O}_L/\mathfrak{P}'$ that fixes $\mathcal{O}_K/\mathfrak{p}$. So the residue degrees are equal. Then @eq:ramk-fundamental is $gef = [L : K]$.
:::

::: lean thm:ramk-transitive
:::

So a prime over $5$ with $f = 1$ beside one with $f = 2$ proves that $\mathbb{Q}(\sqrt[3]{2})$ is not Galois over $\mathbb{Q}$.

## Decomposition and inertia

::: definition def:ramk-decomposition (Decomposition group and inertia group)
Let $L/K$ be Galois with the group $G$, and let $\mathfrak{P}$ be a prime of $L$ over $\mathfrak{p}$. The **decomposition group** of $\mathfrak{P}$ is
$$ D(\mathfrak{P}) = \{\sigma \in G : \sigma\mathfrak{P} = \mathfrak{P}\} . $$
The **inertia group of a prime** $\mathfrak{P}$ is
$$ I(\mathfrak{P}) = \{\sigma \in G : \sigma(x) \equiv x \pmod{\mathfrak{P}} \text{ for all } x \in \mathcal{O}_L\} . $$
:::

::: lean def:ramk-decomposition
:::

An element of $I(\mathfrak{P})$ sends $\mathfrak{P}$ to $\mathfrak{P}$, so $I(\mathfrak{P}) \subseteq D(\mathfrak{P})$. By @thm:ramk-transitive the orbit of $\mathfrak{P}$ has $g$ elements, so $\lvert D(\mathfrak{P}) \rvert = \lvert G \rvert/g = ef$. For $\tau \in G$ the definitions give
$$ D(\tau\mathfrak{P}) = \tau D(\mathfrak{P})\tau^{-1} , \qquad I(\tau\mathfrak{P}) = \tau I(\mathfrak{P})\tau^{-1} . $$ {#eq:ramk-conjugate-groups}
So the prime $\mathfrak{p}$ determines these groups only up to conjugation. In an abelian extension they depend only on $\mathfrak{p}$.

Let $k = \mathcal{O}_K/\mathfrak{p}$ and $\ell = \mathcal{O}_L/\mathfrak{P}$. An element of $D(\mathfrak{P})$ acts on $\ell$ and fixes $k$. This is a homomorphism $D(\mathfrak{P}) \to \operatorname{Gal}(\ell/k)$, and its kernel is $I(\mathfrak{P})$. In particular $I(\mathfrak{P})$ is normal in $D(\mathfrak{P})$. We write $L^D$ and $L^I$ for the fixed fields of the two groups.

::: proposition prop:ramk-decomposition (What the two groups do)
Let $D = D(\mathfrak{P})$ and $I = I(\mathfrak{P})$, and let $e$ and $f$ belong to $\mathfrak{P}$ over $\mathfrak{p}$.

1. The homomorphism $D \to \operatorname{Gal}(\ell/k)$ is surjective. So $\lvert D \rvert = ef$, $\lvert I \rvert = e$, and $D/I$ is cyclic of order $f$.
2. The prime $\mathfrak{P} \cap L^D$ has the ramification index $1$ and the residue degree $1$ over $\mathfrak{p}$, and $\mathfrak{P}$ is the only prime of $L$ over it.
3. The prime $\mathfrak{P} \cap L^D$ is inert in $L^I$, with the residue degree $f$, and $\mathfrak{P} \cap L^I$ is totally ramified in $L$, with the ramification index $e$.
:::

::: lean prop:ramk-decomposition
:::

The proof is @exr:ramk-decomposition, with the solution in full. @fig:ramk-tower shows the result. On the way up from $K$ to $L$ the prime $\mathfrak{P}$ takes its three numbers one after the other. First comes the number of primes, then the residue degree, then the ramification.

::: figure fig:ramk-tower {fig=t2-ramk-tower width=0.95}
On the left, the tower of the decomposition field and the inertia field of $\mathfrak{P}$, with $e$ and $f$ of each step. On the right, the prime over $2$ in the splitting field of $x^3 - 2$. Here $g = 1$, $f = 2$ and $e = 3$.
:::

::: pitfall pit:ramk-decomposition-field
Part 2 is about one prime of $L^D$ and not about all. In general $\mathfrak{p}$ does not split completely in $L^D$. For $p = 5$ in the next example $L^D$ is a cubic field, and in it $5$ is a product of a prime of norm $5$ and a prime of norm $25$. The prime $\mathfrak{P} \cap L^D$ is the first one.
:::

::: example ex:ramk-s3 (The splitting field of x³ − 2)
Let $\theta = \sqrt[3]{2}$, $\omega = \zeta_3$ and $L = \mathbb{Q}(\theta, \omega)$. The group $G$ is $S_3$, and A5, @prop:ftgt-s3 lists the fields between $\mathbb{Q}$ and $L$. We find $e$, $f$ and $g$ from the shapes in $\mathbb{Q}(\theta)$ and in $\mathbb{Q}(\omega) = \mathbb{Q}(\sqrt{-3})$, because $e$ and $f$ are multiplicative in towers.

| $p$ | $e$ | $f$ | $g$ | $D$ | $I$ |
| --- | --- | --- | --- | --- | --- |
| 5 | 1 | 2 | 3 | order $2$ | $1$ |
| 7 | 1 | 3 | 2 | $A_3$ | $1$ |
| 31 | 1 | 1 | 6 | $1$ | $1$ |
| 2 | 3 | 2 | 1 | $S_3$ | $A_3$ |
| 3 | 6 | 1 | 1 | $S_3$ | $S_3$ |

- For $p = 5$ there is a prime with $f = 2$ in $\mathbb{Q}(\theta)$, and one with $e = f = 1$. So $f$ is even, and $\lvert D \rvert = ef$ is even. If $D$ were $S_3$, there would be only one prime over $5$, but $\mathbb{Q}(\theta)$ has two. So $\lvert D \rvert = 2$. The three primes of $L$ have the three subgroups of order $2$ as decomposition groups.
- For $p = 7$ we have $f = 3$ in $\mathbb{Q}(\theta)$, and $7$ splits in $\mathbb{Q}(\omega)$, so $3 \mid f$ and $2 \mid g$.
- The prime $31$ splits completely in both fields, and $L$ is their composite. So it splits completely in $L$ (@exr:ramk-composite).
- For $p = 2$ we have $e = 3$ in $\mathbb{Q}(\theta)$ and $f = 2$ in $\mathbb{Q}(\omega)$. For $p = 3$ we have $e = 3$ in the first field and $e = 2$ in the second. So $6 \mid ef$ in both cases.
:::

## Subfields

The decomposition groups also tell the shape in fields that are not Galois. This is useful for a field $E$ inside its Galois closure.

::: proposition prop:ramk-split-subfield (Complete splitting in a subfield) {lean="none: the criterion for a subfield needs a count of primes by double cosets of the Galois group, which Mathlib does not have"}
Let $L/K$ be Galois with the group $G$, let $K \subseteq E \subseteq L$, and let $H = \operatorname{Gal}(L/E)$. A prime $\mathfrak{p}$ of $K$ splits completely in $E$ exactly when $D(\mathfrak{P}) \subseteq H$ for every prime $\mathfrak{P}$ of $L$ over $\mathfrak{p}$. If $L$ is the Galois closure of $E$ over $K$, then $\mathfrak{p}$ splits completely in $E$ exactly when it splits completely in $L$.
:::

::: proof
Let $\mathfrak{P}$ be a prime of $L$ over $\mathfrak{p}$, and $\mathfrak{q} = \mathfrak{P} \cap E$. The decomposition group of $\mathfrak{P}$ in $L/E$ is $D(\mathfrak{P}) \cap H$, so its order is $e(\mathfrak{P}/\mathfrak{q})f(\mathfrak{P}/\mathfrak{q})$. With @eq:ramk-tower-ef we get
$$ e(\mathfrak{q}/\mathfrak{p})f(\mathfrak{q}/\mathfrak{p}) = [D(\mathfrak{P}) : D(\mathfrak{P}) \cap H] . $$ {#eq:ramk-subfield}
This is $1$ exactly when $D(\mathfrak{P}) \subseteq H$. Every prime of $E$ over $\mathfrak{p}$ has the form $\mathfrak{P} \cap E$. This proves the first claim.

By @eq:ramk-conjugate-groups the condition for all $\mathfrak{P}$ says that one group $D(\mathfrak{P})$ is contained in $\tau H\tau^{-1}$ for every $\tau \in G$. The intersection of these groups is normal in $G$, and its fixed field is the smallest Galois extension of $K$ that contains $E$. If this is $L$, then the intersection is $1$. So $D(\mathfrak{P}) = 1$, that is, $e = f = 1$ in $L$.
:::

::: check chk:ramk-galois
1. A Galois extension of $\mathbb{Q}$ has degree $6$, and $p$ is ramified in it. List the triples $(e, f, g)$ that @eq:ramk-efg allows.
2. Let $L = \mathbb{Q}(i, \sqrt5)$. Find $D$ and $I$ for the primes over $2$ and over $5$.
3. For $p = 7$ in @ex:ramk-s3, what is $L^D$, and how does $7$ factor in it?
:::
