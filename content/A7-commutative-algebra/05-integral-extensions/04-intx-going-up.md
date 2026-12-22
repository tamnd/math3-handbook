---
title: Lying over and going up
---

Let $A \subseteq B$. Every prime $\mathfrak{q}$ of $B$ contracts to the prime $\mathfrak{q} \cap A$ of $A$, the image of $\mathfrak{q}$ under the map $\operatorname{Spec} B \to \operatorname{Spec} A$ of @prop:prsp-functorial. This section asks which primes of $A$ are hit, and how the chains of primes of the two rings compare.

::: definition def:intx-lying-over (Lying over, going up, going down and incomparability)
Let $A \subseteq B$. A prime $\mathfrak{q}$ of $B$ lies over a prime $\mathfrak{p}$ of $A$ when $\mathfrak{q} \cap A = \mathfrak{p}$. The extension has

1. **lying over** when every prime of $A$ has a prime of $B$ lying over it;
2. **going up** when for primes $\mathfrak{p} \subseteq \mathfrak{p}'$ of $A$ and $\mathfrak{q}$ over $\mathfrak{p}$ there is a prime $\mathfrak{q}' \supseteq \mathfrak{q}$ over $\mathfrak{p}'$;
3. **going down** when for primes $\mathfrak{p}' \subseteq \mathfrak{p}$ of $A$ and $\mathfrak{q}$ over $\mathfrak{p}$ there is a prime $\mathfrak{q}' \subseteq \mathfrak{q}$ over $\mathfrak{p}'$;
4. **incomparability** when two primes $\mathfrak{q} \subseteq \mathfrak{q}'$ of $B$ over the same prime of $A$ are equal.
:::

::: lean def:intx-lying-over
:::

The primes over $\mathfrak{p}$ form the fibre of @def:lclz-fibre. Lying over says that every fibre is nonempty, and incomparability says that no fibre contains two primes one inside the other (@fig:intx-lying-over). The extension $k[x] \subseteq k[x, 1/x]$ has no prime over $(x)$, since $x$ is a unit above. So lying over fails, and this extension is not integral.

::: figure fig:intx-lying-over {fig=a7-intx-lying-over width=0.9}
Lying over and incomparability for $\mathbb{Z} \subseteq \mathbb{Z}[\sqrt{-5}]$. The spectrum of $\mathbb{Z}[\sqrt{-5}]$ is drawn above that of $\mathbb{Z}$, and each column is the fibre over one prime, read from $x^2 + 5$ modulo $p$. No column is empty, and no two points of a column lie one inside the other. Hollow small points are the generic points $(0)$, and the large hollow point is the inert prime $(11)$.
:::

## Integral extensions of domains

::: proposition prop:intx-field (Fields in an integral extension)
Let $A \subseteq B$ be an integral extension.

1. If $A$ and $B$ are domains, then $A$ is a field exactly when $B$ is a field.
2. Let $\mathfrak{q}$ be a prime of $B$ and $\mathfrak{p} = \mathfrak{q} \cap A$. Then $\mathfrak{q}$ is maximal exactly when $\mathfrak{p}$ is maximal.
:::

::: proof
1. Let $A$ be a field and $b \in B$ nonzero. Take an equation @eq:intx-integral-equation for $b$ of least degree $n$. If $a_n = 0$, then $b$ times an equation of degree $n - 1$ is zero, and since $B$ is a domain this gives a shorter equation. So $a_n \neq 0$, and
$$ b \cdot (b^{n-1} + a_1 b^{n-2} + \dots + a_{n-1}) = -a_n $$
shows that $b$ has the inverse $-a_n^{-1}(b^{n-1} + \dots + a_{n-1}) \in B$. Now let $B$ be a field and $a \in A$ nonzero. Then $a^{-1} \in B$ is integral over $A$, with $a^{-n} + a_1 a^{-n+1} + \dots + a_n = 0$. Multiplying by $a^{n-1}$ gives $a^{-1} = -(a_1 + a_2 a + \dots + a_n a^{n-1}) \in A$.
2. The map $A/\mathfrak{p} \to B/\mathfrak{q}$ is injective, with kernel $(\mathfrak{q} \cap A)/\mathfrak{p} = 0$. Reducing an equation of integral dependence modulo $\mathfrak{q}$ shows that $B/\mathfrak{q}$ is integral over $A/\mathfrak{p}$. Both are domains, so part 1 applies: $B/\mathfrak{q}$ is a field exactly when $A/\mathfrak{p}$ is.
:::

::: lean prop:intx-field
:::

## Lying over

::: theorem thm:intx-lying-over (Lying over)
Let $A \subseteq B$ be an integral extension. For every prime $\mathfrak{p}$ of $A$ there is a prime $\mathfrak{q}$ of $B$ with $\mathfrak{q} \cap A = \mathfrak{p}$.
:::

::: proof
Let $S = A \setminus \mathfrak{p}$, and put $B_{\mathfrak{p}} = S^{-1}B$. By the first half of the proof of @prop:intx-normal-local, $A_{\mathfrak{p}} \subseteq B_{\mathfrak{p}}$ is an integral extension. The ring $B_{\mathfrak{p}}$ is not zero, since it contains $A_{\mathfrak{p}}$, so it has a maximal ideal $\mathfrak{n}$. By part 2 of @prop:intx-field, $\mathfrak{n} \cap A_{\mathfrak{p}}$ is a maximal ideal of $A_{\mathfrak{p}}$. This local ring has only the maximal ideal $\mathfrak{p}A_{\mathfrak{p}}$ (@prop:lclz-local), so $\mathfrak{n} \cap A_{\mathfrak{p}} = \mathfrak{p}A_{\mathfrak{p}}$. Let $\mathfrak{q}$ be the preimage of $\mathfrak{n}$ in $B$, a prime of $B$. The two maps $A \to B \to B_{\mathfrak{p}}$ and $A \to A_{\mathfrak{p}} \to B_{\mathfrak{p}}$ agree. So $\mathfrak{q} \cap A$ is the preimage of $\mathfrak{p}A_{\mathfrak{p}}$ in $A$, which is $\mathfrak{p}$ by @thm:lclz-prime-correspondence.
:::

::: lean thm:intx-lying-over
:::

The inclusion $A \subseteq B$ matters. The map $\mathbb{Z} \to \mathbb{Z}/2$ is onto, so it is integral, but no prime of $\mathbb{Z}/2$ lies over $(3)$. For an integral map $\varphi : A \to B$ the theorem applies to $\varphi(A) \cong A/\ker\varphi$. So the image of $\operatorname{Spec} B \to \operatorname{Spec} A$ is the closed set $V(\ker\varphi)$.

::: proposition prop:intx-incomparability (Incomparability)
Let $A \subseteq B$ be an integral extension, and let $\mathfrak{q} \subseteq \mathfrak{q}'$ be primes of $B$ with $\mathfrak{q} \cap A = \mathfrak{q}' \cap A$. Then $\mathfrak{q} = \mathfrak{q}'$.
:::

::: proof
Put $\mathfrak{p} = \mathfrak{q} \cap A$. As in part 2 of @prop:intx-field, $A/\mathfrak{p} \subseteq B/\mathfrak{q}$ is an integral extension of domains. The prime $\bar{\mathfrak{q}}' = \mathfrak{q}'/\mathfrak{q}$ of $B/\mathfrak{q}$ meets $A/\mathfrak{p}$ in zero, since an $a \in A$ whose class lies in $\bar{\mathfrak{q}}'$ lies in $\mathfrak{q}' \cap A = \mathfrak{p}$. Suppose that $\bar{\mathfrak{q}}'$ has a nonzero element $b$, and take an equation @eq:intx-integral-equation for $b$ over $A/\mathfrak{p}$ of least degree. As in the proof of @prop:intx-field, $a_n \neq 0$. But $a_n = -b(b^{n-1} + \dots + a_{n-1})$ lies in $\bar{\mathfrak{q}}' \cap (A/\mathfrak{p}) = 0$, a contradiction. So $\bar{\mathfrak{q}}' = 0$ and $\mathfrak{q}' = \mathfrak{q}$.
:::

::: lean prop:intx-incomparability
:::

## Going up

::: theorem thm:intx-going-up (Going up)
Let $A \subseteq B$ be an integral extension. Let $\mathfrak{p} \subseteq \mathfrak{p}'$ be primes of $A$ and $\mathfrak{q}$ a prime of $B$ over $\mathfrak{p}$. Then there is a prime $\mathfrak{q}' \supseteq \mathfrak{q}$ of $B$ over $\mathfrak{p}'$.
:::

::: proof
As in part 2 of @prop:intx-field, $A/\mathfrak{p} \subseteq B/\mathfrak{q}$ is an integral extension. By @thm:intx-lying-over it has a prime $\bar{\mathfrak{q}}'$ over the prime $\mathfrak{p}'/\mathfrak{p}$. Its preimage $\mathfrak{q}'$ in $B$ is a prime that contains $\mathfrak{q}$. An $a \in A$ lies in $\mathfrak{q}'$ exactly when its class lies in $\bar{\mathfrak{q}}' \cap (A/\mathfrak{p}) = \mathfrak{p}'/\mathfrak{p}$, that is, when $a \in \mathfrak{p}'$.
:::

::: lean thm:intx-going-up
:::

Repeating the theorem lifts a whole chain, one step at a time (@fig:intx-going-up). In $\mathbb{Z}[x] \subseteq \mathbb{Z}[i][x]$, which is integral since $i$ is a root of $T^2 + 1$, the chain $(0) \subset (x) \subset (x, 5)$ lifts to $(0) \subset (x) \subset (x, 2 + i)$. Indeed $\mathbb{Z}[i][x]/(x, 2 + i) \cong \mathbb{Z}[i]/(2 + i) \cong \mathbb{F}_5$, so $(x, 2 + i)$ contracts to the kernel $(x, 5)$ of $\mathbb{Z}[x] \to \mathbb{F}_5$. The prime $(x, 2 - i)$ is a second lift of the top step.

::: figure fig:intx-going-up {fig=a7-intx-going-up width=0.8}
Going up in $\mathbb{Z}[x] \subseteq \mathbb{Z}[i][x]$. The chain $(0) \subset (x) \subset (x, 5)$ of $\mathbb{Z}[x]$ is on the left, the lifted chain on the right. Each step starts from the prime already chosen and goes up. The top step has two choices, $(x, 2 + i)$ and $(x, 2 - i)$.
:::

::: corollary cor:intx-dimension (Integral extensions keep the dimension)
Let $A \subseteq B$ be an integral extension with $A \neq 0$. Then $\dim B = \dim A$.
:::

::: proof
Let $\mathfrak{q}_0 \subsetneq \dots \subsetneq \mathfrak{q}_n$ be a chain of primes of $B$, in the sense of @def:prsp-chain. The primes $\mathfrak{q}_i \cap A$ form a chain of $A$, and by @prop:intx-incomparability two neighbours never have the same contraction. So $\dim A \ge n$. Conversely, let $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_n$ be a chain of $A$. @thm:intx-lying-over gives $\mathfrak{q}_0$ over $\mathfrak{p}_0$, and @thm:intx-going-up gives $\mathfrak{q}_0 \subseteq \mathfrak{q}_1 \subseteq \dots \subseteq \mathfrak{q}_n$ with $\mathfrak{q}_i$ over $\mathfrak{p}_i$. These primes are distinct, since their contractions are. So $\dim B \ge n$. Taking suprema in @def:prsp-krull-dimension gives $\dim B = \dim A$.
:::

::: lean cor:intx-dimension
:::

For example, $\dim \mathbb{Z}[\omega] = \dim \mathbb{Z} = 1$, and $\dim k[x, y]/(y^2 - x^3) = \dim k[x] = 1$, since the cusp ring is a finite algebra over $k[x]$ with the basis $1, y$.

::: check chk:intx-going-up
1. Find all primes of $\mathbb{Z}[\sqrt{-5}]$ over $(2)$, and check incomparability for them.
2. Find two primes of $k[x, y]/(y^2 - x)$ over $(x - 1)$ in $k[x]$, for $k$ of characteristic not $2$.
3. Why does @cor:intx-dimension fail for $\mathbb{Z} \subseteq \mathbb{Q}$?
:::
