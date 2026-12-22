---
title: The first uniqueness theorem
---

A decomposition can carry waste. The ideal $(x^2, xy)$ is also $(x) \cap (x^2, y) \cap (x, y)^2$, and the third piece adds nothing. We first remove the waste, and then show that what is left has radicals fixed by the ideal.

## Minimal decompositions

::: definition def:pdec-minimal-decomposition (Minimal primary decomposition)
Let $I$ be an ideal of a ring $A$. A primary decomposition of $I$ is an expression $I = \mathfrak{q}_1 \cap \dots \cap \mathfrak{q}_r$ with each $\mathfrak{q}_i$ primary. It is a **minimal primary decomposition** if

1. the radicals $\operatorname{rad}(\mathfrak{q}_1), \dots, \operatorname{rad}(\mathfrak{q}_r)$ are distinct, and
2. no $\mathfrak{q}_i$ contains the intersection $\bigcap_{j \neq i} \mathfrak{q}_j$ of the others.
:::

Every primary decomposition can be made minimal. By @lem:pdec-intersection, the pieces with one radical meet in a primary ideal with the same radical, so we replace them by their intersection. Then we drop a piece that contains the intersection of the others, as long as there is one. The intersection stays $I$ at each step, and the radicals stay distinct. With A4, @thm:noeth-lasker-noether this gives:

::: proposition prop:pdec-minimal-exists (Minimal decompositions exist)
In a Noetherian ring every ideal $I \neq A$ has a minimal primary decomposition.
:::

So $(x^2, xy) = (x) \cap (x^2, y)$ is minimal: the radicals $(x)$ and $(x, y)$ differ, $x \notin (x^2, y)$, and $y \notin (x)$. In $\mathbb{Z}$, the decomposition $(360) = (8) \cap (9) \cap (5)$ of A4, @sec:noeth-primary is minimal. In general, A4, @prop:noeth-primary-z shows that a minimal decomposition of $(n)$ for $n \ge 2$ is the factorization $n = p_1^{e_1} \cdots p_r^{e_r}$ in disguise (@exr:pdec-integers).

## The radicals are fixed

The quotients $(I : x)$ of @eq:pdec-colon detect the radicals. In a decomposition, the quotient by $x$ keeps the pieces that do not contain $x$.

::: theorem thm:pdec-first-uniqueness (First uniqueness theorem)
Let $I = \mathfrak{q}_1 \cap \dots \cap \mathfrak{q}_r$ be a minimal primary decomposition, with $\mathfrak{p}_i = \operatorname{rad}(\mathfrak{q}_i)$. Then $\mathfrak{p}_1, \dots, \mathfrak{p}_r$ are exactly the prime ideals among the ideals $\operatorname{rad}(I : x)$ for $x \in A$. So the set $\{\mathfrak{p}_1, \dots, \mathfrak{p}_r\}$, and the number $r$, depend only on $I$.
:::

::: proof
An element $a$ satisfies $ax \in I$ exactly when $ax \in \mathfrak{q}_i$ for every $i$. So $(I : x) = \bigcap_i (\mathfrak{q}_i : x)$. The radical of a finite intersection is the intersection of the radicals, and @lem:pdec-colon-primary gives the radical of each $(\mathfrak{q}_i : x)$. Hence
$$ \operatorname{rad}(I : x) = \bigcap_{i \,:\, x \notin \mathfrak{q}_i} \mathfrak{p}_i . $$ {#eq:pdec-radical-colon}
where an empty intersection means $A$.

Suppose that $\operatorname{rad}(I : x) = \mathfrak{p}$ is prime. Then $\mathfrak{p} \neq A$, so the intersection in @eq:pdec-radical-colon is over a set $T \neq \emptyset$. If $\mathfrak{p}$ contained no $\mathfrak{p}_i$ with $i \in T$, we could pick $a_i \in \mathfrak{p}_i \setminus \mathfrak{p}$ for each $i \in T$. Their product lies in every $\mathfrak{p}_i$ with $i \in T$, so in $\mathfrak{p}$, and this contradicts the primality of $\mathfrak{p}$. So $\mathfrak{p} \supseteq \mathfrak{p}_i$ for some $i \in T$. Also $\mathfrak{p} \subseteq \mathfrak{p}_i$, so $\mathfrak{p} = \mathfrak{p}_i$.

Conversely, fix $i$. By part 2 of @def:pdec-minimal-decomposition there is an $x_i \in \bigcap_{j \neq i} \mathfrak{q}_j$ with $x_i \notin \mathfrak{q}_i$. In @eq:pdec-radical-colon only the index $i$ survives, so $\operatorname{rad}(I : x_i) = \mathfrak{p}_i$.
:::

@exr:pdec-first-uniqueness writes out the steps. The proof uses no chain condition. It also shows that the condition of minimality matters. In the wasteful decomposition $(x) \cap (x^2, y) \cap (x, y)^2$ the radical $(x, y)$ appears twice.

This keeps the promise of A4, @sec:noeth-primary. The radicals in a minimal decomposition depend only on $I$, while the pieces themselves need not, as @eq:pdec-opening-a shows. The primes $\mathfrak{p}_i$ are called the primes *belonging to* $I$. Over a Noetherian ring @sec:pdec-associated finds them as the associated primes of the module $A/I$.

::: example ex:pdec-colon-xy (The quotients of $(x^2, xy)$)
Let $I = (x^2, xy)$ in $k[x, y]$. For a monomial $m = x^a y^b$ the quotient is
$$ (I : m) = \begin{cases} I & \text{if } a = b = 0, \\ (x) & \text{if } a = 0, \ b \ge 1, \\ (x, y) & \text{if } a = 1, \ b = 0, \\ A & \text{if } a \ge 2 \text{ or } a, b \ge 1 . \end{cases} $$
The radicals are $(x)$, $(x)$, $(x, y)$ and $A$. The primes among them are $(x)$ and $(x, y)$, the radicals of @eq:pdec-opening. @fig:pdec-colon shows the quotients for the monomials of degree at most $3$.
:::

::: figure fig:pdec-colon {fig=a7-pdec-colon width=0.7}
The monomial $x^a y^b$ sits at $(a, b)$, coloured by the radical of $(I : x^a y^b)$ for $I = (x^2, xy)$. The radical $(x)$ appears on the vertical axis, and $(x, y)$ at the point $x$, which is the element $x_i$ of the proof for the component $(x^2, y)$. Every other monomial lies in $I$ and gives $A$.
:::

In $\mathbb{Z}$, take $I = (12) = (4) \cap (3)$. Then $\operatorname{rad}(12 : 3) = \operatorname{rad}(4) = (2)$ and $\operatorname{rad}(12 : 4) = (3)$, while $\operatorname{rad}(12 : 1) = (6)$ is not prime.

## Quotients by monomials

For a monomial ideal the quotients by monomials are monomial ideals, and they are easy to compute. Let $I = (g_1, \dots, g_s)$ be a monomial ideal of $k[x_1, \dots, x_n]$ (A4, @def:noeth-monomial-ideal) and $m$ a monomial. A monomial $u$ satisfies $um \in I$ exactly when some $g_j$ divides $um$, by A4, @lem:noeth-monomial-membership. That holds when $g_j / \gcd(g_j, m)$ divides $u$. By part 2 of the same lemma, a polynomial $f$ lies in $(I : m)$ exactly when each of its terms does. So
$$ (I : m) = \left( \frac{g_1}{\gcd(g_1, m)}, \dots, \frac{g_s}{\gcd(g_s, m)} \right) . $$ {#eq:pdec-monomial-colon}

::: algorithm alg:pdec-colon (The quotient by a monomial)
Input: the exponent vectors of generators $g_1, \dots, g_s$ of a monomial ideal $I$, and of a monomial $m$. Output: the minimal generators of $(I : m)$.

1. For each $j$, form $h_j = g_j / \gcd(g_j, m)$: the exponent of $x_i$ in $h_j$ is the larger of $0$ and the exponent of $x_i$ in $g_j$ minus that in $m$.
2. Drop each $h_j$ that another $h_l$ divides, as in A4, @alg:noeth-minimal-generators.
3. Return the rest. The single generator $1$ means that $m \in I$ and $(I : m) = A$.
:::

```go file=examples/A7/primdec/primdec.go region=colon
q := make([]Mono, len(I))
for j, g := range I {
    h := make(Mono, len(g))
    for i := range g {
        h[i] = max(g[i]-m[i], 0) // the exponent of x_i in g / gcd(g, m)
    }
    q[j] = h
}
return Minimalize(q) // a generator 1 means that m lies in I and (I : m) = (1)
```

The test of the package runs @thm:pdec-first-uniqueness backwards. For each monomial $m$ that divides the least common multiple of the generators, it computes the radical of $(I : m)$ and keeps the primes. It finds the same primes as the decomposition of @sec:pdec-computing. @exr:pdec-monomial-witness shows that these monomials suffice.

::: check chk:pdec-first-uniqueness
1. Is $(12) = (4) \cap (6)$ a primary decomposition in $\mathbb{Z}$?
2. Find $((x^3, y) : x^2)$ and its radical.
3. Make $(x) \cap (x^2, y) \cap (x^2, y + x)$ minimal.
:::
