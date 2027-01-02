---
title: The cup product in all degrees
---

In this section $G$ is a finite group. For $G$-modules $A$ and $B$, the module $A \otimes B$ is the tensor product over $\mathbb{Z}$ with the action $g(a \otimes b) = ga \otimes gb$, as in @def:grco-cup. We extend the cup product of A10 to the Tate groups in all degrees. One formula on the standard complete resolution gives the product. Three properties make it unique, so the formula does not matter after the proof.

## The diagonal

We use the complete resolution $X = X(F)$ of @prop:tcoh-standard, where $F$ is the bar resolution of @thm:grco-bar in the homogeneous form @eq:grco-bar-homogeneous. We fix names for its bases over $\mathbb{Z}$.

- For $n \geq 0$, the group $X_n = F_n$ has the basis of all tuples $x = (x_0, \dots, x_n)$ in $G^{n+1}$.
- For $m \geq 1$, the group $X_{-m} = F_{m-1}^*$ has the dual basis. For $y \in G^m$ we write $(y)^* = (y_1, \dots, y_m)^*$ for the coordinate function of the tuple $y$ of $F_{m-1}$.

The group acts on all entries from the left. On the dual basis this is $g(y)^* = (gy)^*$, by the argument of @eq:tcoh-dual-basis, since $G$ permutes the basis of $F_{m-1}$.

We need three pieces of notation for tuples. The tuple $x^{(k)}$ is $x$ with the entry $x_k$ left out, and for $s = (s_1, \dots, s_r)$ the tuple $s^{(l)}$ is $s$ without $s_l$. The tuple $\overleftarrow{s} = (s_r, \dots, s_1)$ is $s$ in reverse order. For $y \in G^m$, $u \in G$ and $0 \leq k \leq m$, the tuple $y \ast_k u = (y_1, \dots, y_k, u, y_{k+1}, \dots, y_m)$ puts $u$ into the gap after the first $k$ entries. A comma between tuples joins them, so $(x, s) = (x_0, \dots, x_n, s_1, \dots, s_r)$.

The differential of $X$ in degrees $n \geq 1$ is @eq:grco-bar-homogeneous, $\partial x = \sum_k (-1)^k x^{(k)}$. At the joint, $\partial_0 = \varepsilon^*\varepsilon$ sends $(x_0)$ to $\varepsilon = \sum_{s \in G} (s)^*$. In negative degrees $\partial_{-m} = d_m^*$ sends $(y)^*$ to the function $z \mapsto \sum_k (-1)^k (y)^*(z^{(k)})$ on $G^{m+1}$. Its value at $z$ is the sum of the signs $(-1)^k$ over the $k$ with $z^{(k)} = y$, that is, with $z = y \ast_k u$ for some $u$. It is $0$ at the other tuples. So
$$ \partial (x_0) = \sum_{s \in G} (s)^* , \qquad \partial (y)^* = \sum_{k=0}^{m} (-1)^k \sum_{u \in G} (y \ast_k u)^* . $$ {#eq:clfm-boundary-dual}

::: lemma lem:clfm-diagonal (The diagonal of the complete resolution) {lean="none: Mathlib has no complete resolutions, so it has no diagonal on them"}
For integers $i$ and $j$ let $n = i + j$, and define a homomorphism $\Delta_{i,j}\colon X_n \to X_i \otimes X_j$ on the basis by the following rules. Here $x = (x_0, \dots, x_n)$ when $n \geq 0$, and $x = (y)^*$ with $y \in G^m$, $m = -n$, when $n < 0$.

1. If $i \geq 0$ and $j \geq 0$: $\Delta_{i,j}(x) = (x_0, \dots, x_i) \otimes (x_i, \dots, x_n)$.
2. If $i \geq 0 > j$ and $n \geq 0$, with $r = -j$: $\Delta_{i,j}(x) = \sum_{s \in G^r} (x, s) \otimes (\overleftarrow{s})^*$.
3. If $i \geq 0 > j$ and $n < 0$: $\Delta_{i,j}(y)^* = \sum_{s \in G^i} (y_1, s) \otimes (\overleftarrow{s}, y)^*$.
4. If $j \geq 0 > i$ and $n \geq 0$, with $r = -i$: $\Delta_{i,j}(x) = \sum_{s \in G^r} (\overleftarrow{s})^* \otimes (s, x)$.
5. If $j \geq 0 > i$ and $n < 0$: $\Delta_{i,j}(y)^* = \sum_{s \in G^j} (y, \overleftarrow{s})^* \otimes (s, y_m)$.
6. If $i < 0$ and $j < 0$: $\Delta_{i,j}(y)^* = (y_1, \dots, y_{-i})^* \otimes (y_{1-i}, \dots, y_m)^*$.

In rule 3 with $i = 0$ and in rule 5 with $j = 0$ the sum has one term, with $s$ the empty tuple. Then each $\Delta_{i,j}$ is a homomorphism of $G$-modules, $(\varepsilon \otimes \varepsilon)\Delta_{0,0} = \varepsilon$, and on $X_{i+j+1}$
$$ \Delta_{i,j}\,\partial = (\partial \otimes 1)\,\Delta_{i+1,j} + (-1)^i (1 \otimes \partial)\,\Delta_{i,j+1} . $$ {#eq:clfm-chain}
:::

Before the proof, here is the reindexing that cancels the extra terms. Let $r \geq 1$, $s \in G^r$ and $1 \leq l \leq r$. Put $t = s^{(l)}$, $u = s_l$ and $k = r - l$. In $\overleftarrow{s}$ the entry $s_l$ comes after the $r - l$ entries $s_r, \dots, s_{l+1}$, so $\overleftarrow{s} = \overleftarrow{t} \ast_k u$. The map $(s, l) \mapsto (t, u, k)$ is a bijection from $G^r \times \{1, \dots, r\}$ to $G^{r-1} \times G \times \{0, \dots, r-1\}$, and $(-1)^l = (-1)^r(-1)^k$. So for every function $\Phi$ with values in an abelian group
$$ \sum_{s \in G^r} \sum_{l=1}^{r} (-1)^l\, \Phi(s^{(l)}, \overleftarrow{s}) = (-1)^r \sum_{t \in G^{r-1}} \sum_{u \in G} \sum_{k=0}^{r-1} (-1)^k\, \Phi(t, \overleftarrow{t} \ast_k u) . $$ {#eq:clfm-reindex}

::: proof
The group acts on each tuple entry by entry, and left multiplication by $g$ permutes $G^r$. So each rule commutes with the action. Also $(\varepsilon \otimes \varepsilon)((x_0) \otimes (x_0)) = 1 = \varepsilon(x_0)$.

For @eq:clfm-chain fix $i$, $j$ and a basis element of $X_{n}$, now with $n = i + j + 1$. Write $L$ for the left side and $T_1$, $T_2$ for the two terms on the right. In each case we show that $T_1 + T_2$ consists of the terms of $L$ and of extra terms that cancel. There are six cases.

*Case 1: $i, j \geq 0$.* Here $x = (x_0, \dots, x_n)$ with $n \geq 1$, and
$$ \begin{aligned} T_1 &= \sum_{k=0}^{i+1} (-1)^k (x_0, \dots, x_{i+1})^{(k)} \otimes (x_{i+1}, \dots, x_n) , \\ T_2 &= (-1)^i \sum_{k=0}^{j+1} (-1)^k (x_0, \dots, x_i) \otimes (x_i, \dots, x_n)^{(k)} . \end{aligned} $$
The term $k = i + 1$ of $T_1$ and the term $k = 0$ of $T_2$ are $\mp (x_0, \dots, x_i) \otimes (x_{i+1}, \dots, x_n)$, and they cancel. For $k \leq i$ the term $k$ of $T_1$ is $(-1)^k\Delta_{i,j}(x^{(k)})$. For $k \geq 1$ the term $k$ of $T_2$ is $(-1)^{i+k}\Delta_{i,j}(x^{(i+k)})$. Together they give $L = \sum_k (-1)^k\Delta_{i,j}(x^{(k)})$.

*Case 2: $i \geq 0 > j$ and $n \geq 0$.* Let $r = -j$, so $i + 1 = n + r$, and $T_1 = \sum_{s \in G^r} \partial(x, s) \otimes (\overleftarrow{s})^*$ by rule 2. In $(x, s)$ the entry $x_k$ has the index $k$ and $s_l$ has the index $n + l$, so
$$ \partial(x, s) = \sum_{k=0}^{n} (-1)^k (x^{(k)}, s) + \sum_{l=1}^{r} (-1)^{n+l} (x, s^{(l)}) , $$
where for $n = 0$ the first sum is the single tuple $(s)$. If $n \geq 1$, the first sum gives $\sum_k (-1)^k \Delta_{i,j}(x^{(k)}) = L$ by rule 2. If $n = 0$, then $\partial x = \sum_v (v)^*$, and rule 3 with $m = 1$ gives $L = \sum_v \sum_{s' \in G^{i}} (v, s') \otimes (\overleftarrow{s}', v)^*$. The first sum gives $\sum_s (s) \otimes (\overleftarrow{s})^*$, which is the same sum, with $s = (v, s')$. By @eq:clfm-reindex the second sum gives
$$ E = (-1)^{n+r} \sum_{t, u, k} (-1)^k\, (x, t) \otimes (\overleftarrow{t} \ast_k u)^* . $$
If $r \geq 2$, rule 2 gives $\Delta_{i,j+1}(x) = \sum_{t \in G^{r-1}} (x, t) \otimes (\overleftarrow{t})^*$. By @eq:clfm-boundary-dual, $T_2 = (-1)^i \sum_{t,u,k} (-1)^k (x, t) \otimes (\overleftarrow{t} \ast_k u)^*$. Since $i = n + r - 1$, this is $-E$. If $r = 1$, rule 1 gives $\Delta_{n,0}(x) = x \otimes (x_n)$, so $T_2 = (-1)^n \sum_u x \otimes (u)^*$. This is again $-E$, with $t$ the empty tuple.

*Case 3: $i \geq 0 > j$ and $n < 0$.* Here $x = (y)^*$ with $y \in G^m$ and $m = -n$. By rule 3 applied to $\partial(y)^*$,
$$ L = \sum_{k=0}^{m} (-1)^k \sum_{u \in G} \sum_{s \in G^i} (z_1, s) \otimes (\overleftarrow{s}, z)^* , \qquad z = y \ast_k u , $$
and $z_1 = u$ for $k = 0$, $z_1 = y_1$ for $k \geq 1$. Rule 3 gives $\Delta_{i+1,j}(y)^* = \sum_{s \in G^{i+1}} (y_1, s) \otimes (\overleftarrow{s}, y)^*$. Here $\partial(y_1, s) = (s) + \sum_{l=1}^{i+1} (-1)^l (y_1, s^{(l)})$. With $s = (u, s')$ the part $(s)$ gives the terms $k = 0$ of $L$. By @eq:clfm-reindex the rest of $T_1$ is
$$ E = (-1)^{i+1} \sum_{t \in G^i} \sum_{u} \sum_{k=0}^{i} (-1)^k (y_1, t) \otimes (\overleftarrow{t} \ast_k u, y)^* . $$
Rule 3 gives $\Delta_{i,j+1}(y)^* = \sum_{t \in G^i} (y_1, t) \otimes (\overleftarrow{t}, y)^*$. In $\partial(\overleftarrow{t}, y)^*$ the gaps $k \leq i$ lie in $\overleftarrow{t}$ or at its end, and give $(\overleftarrow{t} \ast_k u, y)$. With the factor $(-1)^i$ these terms of $T_2$ are $-E$. The gaps $k = i + k'$ with $1 \leq k' \leq m$ lie in $y$, and give $(\overleftarrow{t}, y \ast_{k'} u)$ with the sign $(-1)^i(-1)^{i+k'} = (-1)^{k'}$. These are the terms $k' \geq 1$ of $L$.

*Case 4: $j \geq 0 > i$ and $n \geq 0$.* Let $r = -i$, so $j + 1 = n + r$, and $T_2 = (-1)^r \sum_{s \in G^r} (\overleftarrow{s})^* \otimes \partial(s, x)$ by rule 4. In $(s, x)$ the entry $s_l$ has the index $l - 1$ and $x_k$ has the index $r + k$, so
$$ \partial(s, x) = \sum_{l=1}^{r} (-1)^{l-1} (s^{(l)}, x) + \sum_{k=0}^{n} (-1)^{r+k} (s, x^{(k)}) , $$
where for $n = 0$ the second sum is $(-1)^r (s)$. If $n \geq 1$, the second sum gives $\sum_k (-1)^k \Delta_{i,j}(x^{(k)}) = L$ by rule 4. If $n = 0$, it gives $\sum_s (\overleftarrow{s})^* \otimes (s)$. With $s = (s', v)$ this is $\sum_v \sum_{s'} (v, \overleftarrow{s}')^* \otimes (s', v)$, which is $L = \sum_v \Delta_{i,j}(v)^*$ by rule 5 with $m = 1$. By @eq:clfm-reindex the first sum gives
$$ E = -\sum_{t, u, k} (-1)^k\, (\overleftarrow{t} \ast_k u)^* \otimes (t, x) . $$
If $r \geq 2$, rule 4 and @eq:clfm-boundary-dual give $T_1 = \sum_{t,u,k} (-1)^k (\overleftarrow{t} \ast_k u)^* \otimes (t, x) = -E$. If $r = 1$, rule 1 gives $\Delta_{0,j}(x) = (x_0) \otimes x$, so $T_1 = \sum_u (u)^* \otimes x = -E$.

*Case 5: $j \geq 0 > i$ and $n < 0$.* Here $x = (y)^*$ with $y \in G^m$, $m = -n$ and $-i = m + 1 + j$. By rule 5 applied to $\partial(y)^*$,
$$ L = \sum_{k=0}^{m} (-1)^k \sum_{u \in G} \sum_{s \in G^j} (z, \overleftarrow{s})^* \otimes (s, z_{m+1}) , \qquad z = y \ast_k u , $$
and $z_{m+1} = u$ for $k = m$, $z_{m+1} = y_m$ for $k < m$. Since $i + 1 = -(m + j) < 0$, rule 5 gives $\Delta_{i+1,j}(y)^* = \sum_{t \in G^j} (y, \overleftarrow{t})^* \otimes (t, y_m)$. In $\partial(y, \overleftarrow{t})^*$ the gaps $k \leq m - 1$ lie in $y$ before $y_m$. They give the terms $k < m$ of $L$. The gaps $k = m + k''$ with $0 \leq k'' \leq j$ give
$$ E_1 = (-1)^m \sum_{t, u, k''} (-1)^{k''} (y, \overleftarrow{t} \ast_{k''} u)^* \otimes (t, y_m) . $$
Rule 5 gives $\Delta_{i,j+1}(y)^* = \sum_{s \in G^{j+1}} (y, \overleftarrow{s})^* \otimes (s, y_m)$, and $\partial(s, y_m) = \sum_{l=1}^{j+1} (-1)^{l-1} (s^{(l)}, y_m) + (-1)^{j+1}(s)$. Since $-i = m + j + 1$, the last part gets the sign $(-1)^{m}$. With $s = (s', u)$ it gives the term $k = m$ of $L$. By @eq:clfm-reindex the first part gives $-E_1$.

*Case 6: $i, j < 0$.* Let $a = -i$ and $b = -j$. Here $x = (y)^*$ with $m = a + b - 1$, and by rule 6
$$ L = \sum_{k=0}^{m} (-1)^k \sum_{u \in G} (z_1, \dots, z_a)^* \otimes (z_{a+1}, \dots, z_{m+1})^* , \qquad z = y \ast_k u . $$
If $a \geq 2$, then $T_1 = \partial(y_1, \dots, y_{a-1})^* \otimes (y_a, \dots, y_m)^*$ gives the terms $k \leq a - 1$ of $L$. If $a = 1$, rule 3 gives $\Delta_{0,j}(y)^* = (y_1) \otimes (y)^*$, and $T_1 = \sum_u (u)^* \otimes (y)^*$ is the term $k = 0$ of $L$. If $b \geq 2$, then $T_2 = (-1)^a (y_1, \dots, y_a)^* \otimes \partial(y_{a+1}, \dots, y_m)^*$ gives the terms $k = a + k'$ of $L$ with $0 \leq k' \leq b - 1$. If $b = 1$, then $m = a$, rule 5 gives $\Delta_{i,0}(y)^* = (y)^* \otimes (y_m)$, and $T_2 = (-1)^a \sum_u (y)^* \otimes (u)^*$ is the term $k = m$ of $L$. No extra terms occur.
:::

The program of this chapter has the same six rules. The test `TestChainMap` checks @eq:clfm-chain for $-3 \leq i, j \leq 2$ and the groups $C_2$, $C_3$, $C_4$ and $S_3$. It checks it at the basis elements of degree $i + j + 1$ between $-3$ and $3$ whose first entry is $1$. The test `TestEquivariant` checks that the rules commute with the action, and this gives the other basis elements.

```go file=examples/T6/cup/cup.go region=diagonal
// Diagonal returns Delta_{i,j}(x) for a basis element x of X_{i+j}. All coefficients are 1.
func (g Group) Diagonal(i, j int, x []int) []Pair {
    n := i + j
    var out []Pair
    switch {
    case i >= 0 && j >= 0: // (g_0..g_i) (x) (g_i..g_n)
        out = append(out, Pair{1, x[:i+1], x[i:]})
    case i < 0 && j < 0: // [g_1..g_p] (x) [g_{p+1}..g_{p+q}]
        out = append(out, Pair{1, x[:-i], x[-i:]})
    case i >= 0 && n >= 0: // j = -q: sum of (x, s) (x) [s reversed] over s in G^q
        for _, s := range Tuples(g.Order(), -j) {
            out = append(out, Pair{1, cat(x, s), reversed(s)})
        }
    case i >= 0: // n < 0: sum of (g_1, s) (x) [s reversed, x] over s in G^i
        for _, s := range Tuples(g.Order(), i) {
            out = append(out, Pair{1, cat(x[:1], s), cat(reversed(s), x)})
        }
    case n >= 0: // i = -p, j >= 0: sum of [s reversed] (x) (s, x) over s in G^p
        for _, s := range Tuples(g.Order(), -i) {
            out = append(out, Pair{1, reversed(s), cat(s, x)})
        }
    default: // i = -p, j >= 0, n < 0: sum of [x, s reversed] (x) (s, g_m) over s in G^j
        for _, s := range Tuples(g.Order(), j) {
            out = append(out, Pair{1, cat(x, reversed(s)), cat(s, x[len(x)-1:])})
        }
    }
    return out
}
```

## The theorem

For a cochain $f \in \operatorname{Hom}_G(X_p, A)$ and a cochain $h \in \operatorname{Hom}_G(X_q, B)$ we put
$$ f \cup h = (f \otimes h) \circ \Delta_{p,q} \in \operatorname{Hom}_G(X_{p+q}, A \otimes B) , \qquad (f \otimes h)(y \otimes z) = f(y) \otimes h(z) . $$ {#eq:clfm-cochain-cup}
This is $G$-linear, because $f \otimes h$ and $\Delta_{p,q}$ are. The differential of the complex $\operatorname{Hom}_G(X, A)$ is $df = f\partial$ (@def:tcoh-tate). So $(f \otimes h)(\partial \otimes 1) = df \otimes h$ and $(f \otimes h)(1 \otimes \partial) = f \otimes dh$, and @eq:clfm-chain with $(i, j) = (p, q)$ gives
$$ d(f \cup h) = df \cup h + (-1)^p\, f \cup dh . $$ {#eq:clfm-leibniz}

```go file=examples/T6/cup/cup.go region=cup
// Cup returns f u h = (f (x) h) o Delta_{i,j}. The coefficients multiply in Z/a (x) Z/b = Z/gcd(a, b).
func (g Group) Cup(f, h Cochain) Cochain {
    m := gcd(f.Mod, h.Mod)
    return Cochain{f.Deg + h.Deg, m, func(x []int) int64 {
        var v int64
        for _, p := range g.Diagonal(f.Deg, h.Deg, x) {
            v = reduce(v+p.C*f.F(p.L)*h.F(p.R), m)
        }
        return v
    }}
}
```

::: theorem thm:clfm-cup (Cup product in Tate cohomology) {lean="none: Mathlib has no cup product on its Tate cohomology tateCohomology, in any degree"}
There is exactly one family of bilinear maps
$$ \cup \colon \widehat{H}^p(G, A) \times \widehat{H}^q(G, B) \to \widehat{H}^{p+q}(G, A \otimes B) , $$
one for each pair of integers $p$, $q$ and each pair of $G$-modules $A$, $B$, with these three properties.

1. The maps are natural in $A$ and in $B$.
2. For $p = q = 0$ the map is induced by $A^G \times B^G \to (A \otimes B)^G$, $(a, b) \mapsto a \otimes b$.
3. Let $0 \to A' \to A \to A'' \to 0$ be exact, and let it stay exact after $\otimes B$. Then $\delta(a \cup b) = \delta a \cup b$ for $a \in \widehat{H}^p(G, A'')$ and $b \in \widehat{H}^q(G, B)$. Let $0 \to B' \to B \to B'' \to 0$ be exact, and let it stay exact after $A \otimes$. Then $\delta(a \cup b) = (-1)^p\, a \cup \delta b$ for $a \in \widehat{H}^p(G, A)$ and $b \in \widehat{H}^q(G, B'')$.

The family is already unique if property 3 is asked only for sequences that split over $\mathbb{Z}$. For $p, q \geq 0$ the product agrees with the cup product of @def:grco-cup, through @prop:tcoh-agree and the quotient map $H^0 \to \widehat{H}^0$.
:::

For the uniqueness we use a lemma with several variables, since the rules of the next subsection need it with two or three factors and with subgroups.

::: lemma lem:clfm-shifting (Uniqueness by dimension shifting) {lean="none: Mathlib has no cup product on Tate cohomology to which the lemma could apply"}
Let $r \geq 1$, and let $H_0, H_1, \dots, H_r$ be subgroups of $G$. For all integers $p_1, \dots, p_r$ and all $G$-modules $A_1, \dots, A_r$ let
$$ \mu, \mu' \colon \widehat{H}^{p_1}(H_1, A_1) \times \cdots \times \widehat{H}^{p_r}(H_r, A_r) \to \widehat{H}^{p_1 + \cdots + p_r}(H_0, A_1 \otimes \cdots \otimes A_r) $$
be maps that are additive in each variable. Suppose that both $\mu$ and $\mu'$ have the following properties.

1. They are natural in each $A_k$.
2. Let $0 \to A_k' \to A_k \to A_k'' \to 0$ be exact and split over $\mathbb{Z}$, and let $a_k \in \widehat{H}^{p_k}(H_k, A_k'')$. Then $\delta\mu(\dots, a_k, \dots) = (-1)^{p_1 + \cdots + p_{k-1}} \mu(\dots, \delta a_k, \dots)$. On the left, $\delta$ belongs to the sequence tensored with the other $A_l$, which again splits over $\mathbb{Z}$.

If moreover $\mu = \mu'$ whenever $p_1 = \cdots = p_r = 0$, then $\mu = \mu'$.
:::

::: proof
First, $\widehat{H}^q(H, \mathbb{Z}[G] \otimes M) = 0$ for every subgroup $H$, every $G$-module $M$ and every $q$. Indeed, as an $H$-module $\mathbb{Z}[G]$ is the direct sum of the modules $\mathbb{Z}[H]t$ over the right cosets $Ht$, and $h \mapsto ht$ is an isomorphism $\mathbb{Z}[H] \cong \mathbb{Z}[H]t$. So $\mathbb{Z}[G] \otimes M$ is a finite direct sum of modules $\mathbb{Z}[H] \otimes M$. These are induced $H$-modules by @lem:tcoh-diagonal, and @prop:tcoh-induced-trivial for $H$ gives the claim. The tensor product of $\mathbb{Z}[G] \otimes M$ with other modules is again of this form.

We use two sequences from @prop:tcoh-shift, tensored with $A_k$:
$$ 0 \to A_k \to \mathbb{Z}[G] \otimes A_k \to J_G \otimes A_k \to 0 , \qquad 0 \to I_G \otimes A_k \to \mathbb{Z}[G] \otimes A_k \to A_k \to 0 . $$
They come from $0 \to \mathbb{Z} \to \mathbb{Z}[G] \to J_G \to 0$, with $1 \mapsto N_G$, and from $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$. The groups $J_G$ and $\mathbb{Z}$ are free abelian, so these two sequences split over $\mathbb{Z}$, and so do their tensor products with $A_k$.

We use induction on $\lvert p_1 \rvert + \cdots + \lvert p_r \rvert$. If this sum is $0$, then $\mu = \mu'$ by hypothesis. Otherwise choose $k$ with $p_k \neq 0$, and put $\epsilon = (-1)^{p_1 + \cdots + p_{k-1}}$.

Let $p_k > 0$. In the first sequence the middle term has no Tate cohomology over $H_k$, so $\delta\colon \widehat{H}^{p_k - 1}(H_k, J_G \otimes A_k) \to \widehat{H}^{p_k}(H_k, A_k)$ is onto. Write $a_k = \delta a'$. Then $\mu(\dots, a_k, \dots) = \epsilon\,\delta\mu(\dots, a', \dots)$, and the same holds for $\mu'$ with the same $\delta$. By induction $\mu(\dots, a', \dots) = \mu'(\dots, a', \dots)$.

Let $p_k < 0$. In the second sequence, tensored with the other modules, the middle term has no Tate cohomology over $H_0$. So the map $\delta$ on the left side of property 2 is injective. We have $\delta\mu(\dots, a_k, \dots) = \epsilon\,\mu(\dots, \delta a_k, \dots)$ with $\delta a_k$ in degree $p_k + 1$, and $\lvert p_k + 1 \rvert < \lvert p_k \rvert$. By induction the right side is the same for $\mu'$. So $\delta\mu(\dots, a_k, \dots) = \delta\mu'(\dots, a_k, \dots)$, and $\mu(\dots, a_k, \dots) = \mu'(\dots, a_k, \dots)$.
:::

::: proof
We prove @thm:clfm-cup.

*Existence.* By @eq:clfm-leibniz, a product of two cocycles is a cocycle. A product of a cocycle and a coboundary is a coboundary: if $dh = 0$, then $df \cup h = d(f \cup h)$, and if $df = 0$, then $f \cup dh = (-1)^p d(f \cup h)$. So @eq:clfm-cochain-cup induces a bilinear map on the cohomology of $\operatorname{Hom}_G(X, -)$, which is $\widehat{H}$.

Property 1 holds for cochains: for homomorphisms $\varphi\colon A \to A_1$ and $\psi\colon B \to B_1$ we have $(\varphi f) \cup (\psi h) = (\varphi \otimes \psi)(f \cup h)$.

Property 2. By the proof of @prop:tcoh-agree, a cocycle of degree $0$ is $f = j(a)$ with $a \in A^G$, so $f(x_0) = a$ for each $x_0 \in G$. Let $h = j(b)$. By rule 1, $(f \cup h)(x_0) = f(x_0) \otimes h(x_0) = a \otimes b$. So $f \cup h = j(a \otimes b)$.

Property 3. Let $0 \to A' \to A \to A'' \to 0$ stay exact after $\otimes B$. Since each $X_p$ is free, the sequences of the groups $\operatorname{Hom}_G(X_p, -)$ are exact, also for the modules tensored with $B$. Let $f''$ be a cocycle for $a$ and $h$ a cocycle for $b$. Lift $f''$ to a cochain $f$ with values in $A$. Then $f \cup h$ lifts $f'' \cup h$. By @eq:clfm-leibniz, $d(f \cup h) = df \cup h$, and $df$ has its values in $A'$, where it is a cocycle for $\delta a$. So $df \cup h$ is a cocycle for $\delta a \cup b$, and by the rule for $\delta$ (lift, apply $d$, pull back) it is also a cocycle for $\delta(a \cup b)$. In the second variable, lift $h''$ to $h$. Then $d(f \cup h) = (-1)^p f \cup dh$ gives $\delta(a \cup b) = (-1)^p a \cup \delta b$.

Agreement. For $p, q \geq 0$ the cochains in degrees $p$, $q$ and $p + q$ are the cochains of the bar resolution, and rule 1 is the formula @eq:grco-cup-homogeneous. So the two products agree on cochains. In degree $0$, the class in $\widehat{H}^0$ is the image of the class in $H^0$.

*Uniqueness.* Sequences that split over $\mathbb{Z}$ stay split, and so exact, after a tensor product. So a second family with properties 1, 2 and 3 for such sequences satisfies the hypotheses of @lem:clfm-shifting with $r = 2$ and $H_0 = H_1 = H_2 = G$, and the sign $\epsilon = (-1)^p$ in the second variable. The lemma gives that the two families agree.
:::

*Nothing depends on the choices.* The construction used cocycles, and the product of classes does not depend on them, by the existence part. It also used one complete resolution, $X(F)$. Let $X'$ be another complete resolution, and let $\Phi\colon X \to X'$ be as in @prop:tcoh-independent. The isomorphisms $\Phi^*$ are natural and commute with $\delta$. In degree $0$ they respect the identification with $M^G/N_GM$, since $\Phi^*j'(m) = j'(m)\Phi_0 = m\,\varepsilon'\Phi_0 = j(m)$. So if we carry the product over to $X'$ by $\Phi^*$, it still has properties 1, 2 and 3. By the uniqueness, every construction of a product with these properties gives the same product.

::: pitfall pit:clfm-exact-after-tensor (The sequence must stay exact)
Property 3 makes sense only when the tensored sequence is exact, since $\delta$ needs a short exact sequence. The sequence $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$ becomes $\mathbb{Z}/2 \xrightarrow{0} \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0$ after $\otimes \mathbb{Z}/2$, and the first map is not injective. This is why the uniqueness proof uses only sequences that split over $\mathbb{Z}$. Also keep the sign $(-1)^p$ in the second variable when $p$ is negative: for $p = -1$ it is $-1$.
:::

## The rules

Restriction and corestriction are natural and commute with $\delta$ by @prop:tcoh-cor-res, and so does conjugation by @prop:tcoh-conjugation. In degree $0$ they are induced by the inclusion $M^G \subseteq M^H$, by the norm $N_{G/H} = \sum_{t \in G/H} t \colon M^H \to M^G$, and by $m \mapsto gm\colon M^H \to M^{gHg^{-1}}$ (@prop:tcoh-res-cor-low and part 1 of @prop:tcoh-conjugation). For a subgroup $H$ and $g \in G$ we write $c_g$ for the conjugation map $\widehat{H}^q(H, M) \to \widehat{H}^q(gHg^{-1}, M)$.

::: proposition prop:clfm-cup-rules (Rules for the cup product) {lean="none: Mathlib has no cup product on Tate cohomology"}
Let $H$ be a subgroup of $G$, let $A$, $B$, $C$ be $G$-modules, and let $a \in \widehat{H}^p(G, A)$, $b \in \widehat{H}^q(G, B)$ and $c \in \widehat{H}^r(G, C)$.

1. $(a \cup b) \cup c = a \cup (b \cup c)$, and $1 \in \widehat{H}^0(G, \mathbb{Z})$ is a unit on both sides.
2. Let $t\colon B \otimes A \to A \otimes B$ exchange the factors. Then $t_*(b \cup a) = (-1)^{pq}\, a \cup b$.
3. $\operatorname{res}(a \cup b) = \operatorname{res}(a) \cup \operatorname{res}(b)$ in $\widehat{H}^{p+q}(H, A \otimes B)$.
4. For $a' \in \widehat{H}^p(H, A)$ and $b' \in \widehat{H}^q(H, B)$: $\operatorname{cor}(a' \cup \operatorname{res} b) = \operatorname{cor}(a') \cup b$ and $\operatorname{cor}(\operatorname{res} a \cup b') = a \cup \operatorname{cor}(b')$.
5. For $g \in G$ and $a'$, $b'$ as in part 4: $c_g(a' \cup b') = c_g(a') \cup c_g(b')$.
6. Let $N$ be a normal subgroup of $G$, and let $p, q \geq 0$. For $x \in H^p(G/N, A^N)$ and $y \in H^q(G/N, B^N)$, $\inf(x \cup y) = \inf(x) \cup \inf(y)$ in $H^{p+q}(G, A \otimes B)$. Here $x \cup y$ has its values in $A^N \otimes B^N$, which maps to $(A \otimes B)^N$.
:::

::: proof
Each of parts 1 to 5 compares two maps that are additive in each variable. We check the hypotheses of @lem:clfm-shifting for both maps. Each map is natural, so we check the rule for $\delta$ and the degree $0$.

*Part 1.* Take $r = 3$ and all $H_k = G$. By property 3 of @thm:clfm-cup, used twice, $\delta((a \cup b) \cup c)$ is $(\delta a \cup b) \cup c$, $(-1)^p (a \cup \delta b) \cup c$ or $(-1)^{p+q} (a \cup b) \cup \delta c$, when $\delta$ acts on $a$, on $b$ or on $c$. The same signs occur for $a \cup (b \cup c)$. In degree $0$ both sides are $a \otimes b \otimes c$. For the unit, rules 1, 3 and 5 of @lem:clfm-diagonal give $\Delta_{0,q}(x) = (x_0) \otimes x$ and $\Delta_{0,q}(y)^* = (y_1) \otimes (y)^*$. The cocycle of $1$ is the constant function $1$. So $1 \cup h = h$ already for cochains, and in the same way $h \cup 1 = h$.

*Part 2.* Put $a \cup' b = (-1)^{pq} t_*(b \cup a)$. This is natural and is $a \otimes b$ in degree $0$. The map $t$ turns the tensored sequences into each other, so $t_*$ commutes with $\delta$. If $\delta$ acts on $a$, then
$$ \delta(a \cup' b) = (-1)^{pq} t_*\delta(b \cup a) = (-1)^{pq+q} t_*(b \cup \delta a) = (-1)^{pq+q+(p+1)q}\, \delta a \cup' b = \delta a \cup' b . $$
If $\delta$ acts on $b$, then $\delta(a \cup' b) = (-1)^{pq} t_*(\delta b \cup a) = (-1)^{pq + p(q+1)}\, a \cup' \delta b = (-1)^p\, a \cup' \delta b$. So $\cup'$ has the properties of @thm:clfm-cup, and $\cup' = \cup$ by the uniqueness.

*Part 3.* Take $H_1 = H_2 = G$ and $H_0 = H$. Since res commutes with $\delta$, both sides follow the rules of property 3. In degree $0$ both sides are $a \otimes b$.

*Part 4.* For the first formula take $H_1 = H$, $H_2 = G$ and $H_0 = G$. If $\delta$ acts on $b$, then $\operatorname{cor}(a' \cup \operatorname{res}\delta b) = \operatorname{cor}(a' \cup \delta\operatorname{res} b) = (-1)^p\delta\operatorname{cor}(a' \cup \operatorname{res} b)$, and the same sign occurs for $\operatorname{cor}(a') \cup \delta b$. The variable $a'$ is similar. In degree $0$, with $a' \in A^H$ and $b \in B^G$,
$$ N_{G/H}(a' \otimes b) = \sum_{t \in G/H} ta' \otimes tb = \Big(\sum_{t \in G/H} ta'\Big) \otimes b . $$
The second formula has the same proof.

*Part 5.* Take $H_1 = H_2 = H$ and $H_0 = gHg^{-1}$. In degree $0$ both sides are $ga' \otimes gb'$.

*Part 6.* On inhomogeneous cochains the inflation is $\inf(x)(g_1, \dots, g_p) = x(g_1N, \dots, g_pN)$. In the formula @eq:grco-cup the element $g_1 \cdots g_p$ acts on a value of $y$ in $B^N$ through its image in $G/N$. So the two sides of part 6 agree already on cochains.
:::

## Low degrees and the classes of group elements

The next formulas describe the products of classes in degrees $-1$, $0$ and $1$. Here a class of $\widehat{H}^{-1}(G, B) = \ker(N_G)/I_GB$ is given by an element $b \in B$ with $N_Gb = 0$, as in @prop:tcoh-agree. In the complex this class is the cocycle $\beta$ with $\beta(1)^* = b$, because the identification of @prop:tcoh-agree sends $\beta$ to $\beta(1)^*$. A class of $H^1(G, A)$ is given by a crossed homomorphism $f$. Its cocycle is $h(x_0, x_1) = x_0 f(x_0^{-1}x_1)$, so $f(s) = h(1, s)$.

::: lemma lem:clfm-low-degrees (Products in low degrees) {lean="none: Mathlib has no cup product on Tate cohomology"}
Let $A$ and $B$ be $G$-modules.

1. Let $a \in A^G$ give a class in $\widehat{H}^0(G, A)$, and let $h$ be a cocycle for a class $b \in \widehat{H}^q(G, B)$. Then the cocycle $x \mapsto a \otimes h(x)$ represents $a \cup b$, and $x \mapsto h(x) \otimes a$ represents $b \cup a$.
2. Let $b \in B$ with $N_Gb = 0$, and let $f$ be a crossed homomorphism $G \to A$. Then in $\widehat{H}^0$
$$ [f] \cup [b] = \Big[\sum_{s \in G} f(s) \otimes sb\Big] , \qquad [b] \cup [f] = -\Big[\sum_{s \in G} sb \otimes f(s)\Big] . $$ {#eq:clfm-low}
:::

::: proof
*Part 1.* Rules 1 and 3 of @lem:clfm-diagonal give $\Delta_{0,q}(x) = (x_0) \otimes x$ and $\Delta_{0,q}(y)^* = (y_1) \otimes (y)^*$. The cocycle of $a$ is the constant function $a$. So $(j(a) \cup h)(x) = a \otimes h(x)$. Rules 1 and 5 give the other order.

*Part 2.* A class of degree $0$ is given by the value of its cocycle at $(1)$. By rule 2 with $n = 0$ and $r = 1$, $\Delta_{1,-1}(1) = \sum_s (1, s) \otimes (s)^*$. So
$$ (h \cup \beta)(1) = \sum_{s} h(1, s) \otimes \beta(s)^* = \sum_s f(s) \otimes s\,\beta(1)^* = \sum_s f(s) \otimes sb . $$
By rule 4 with $n = 0$ and $r = 1$, $\Delta_{-1,1}(1) = \sum_s (s)^* \otimes (s, 1)$. So $(\beta \cup h)(1) = \sum_s sb \otimes h(s, 1)$, and $h(s, 1) = s f(s^{-1})$. From $0 = f(ss^{-1}) = f(s) + sf(s^{-1})$ we get $h(s, 1) = -f(s)$.
:::

Now we name the classes of $\widehat{H}^{-2}(G, \mathbb{Z})$. By @prop:tcoh-agree and @prop:grco-h1-homology, $\widehat{H}^{-2}(G, \mathbb{Z}) \cong H_1(G, \mathbb{Z}) \cong G^{\mathrm{ab}}$. For $g \in G$ let $\bar g \in \widehat{H}^{-2}(G, \mathbb{Z})$ be the class that belongs to $g$. The isomorphism of @prop:grco-h1-homology is the connecting map of $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$, and @prop:tcoh-agree says that the connecting maps agree. So, with $\delta_I$ for the connecting map of this sequence,
$$ \delta_I(\bar g) = (g - 1) + I_G^2 \in \widehat{H}^{-1}(G, I_G) = I_G/I_G^2 . $$ {#eq:clfm-gbar}
Here $\widehat{H}^{-1}(G, I_G) = I_G/I_G^2$, because $N_G$ is $0$ on $I_G$.

::: proposition prop:clfm-character-cup (The cup product with a character) {lean="none: Mathlib has no cup product on Tate cohomology"}
Let $n = \lvert G \rvert$, let $g \in G$, and let $\chi\colon G \to \mathbb{Q}/\mathbb{Z}$ be a homomorphism. Then
$$ \bar g \cup \delta\chi = \delta\chi \cup \bar g = n\tilde\chi(g) + n\mathbb{Z} \in \widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}/n\mathbb{Z} , $$
where $\tilde\chi(g) \in \frac1n\mathbb{Z}$ is a lift of $\chi(g)$. So under $\mathbb{Z}/n\mathbb{Z} \cong \frac1n\mathbb{Z}/\mathbb{Z}$, $k \mapsto \frac kn$, the class $\bar g \cup \delta\chi$ is $\chi(g)$.
:::

::: proof
The plan: compute $\bar g \cup \chi \in \widehat{H}^{-1}(G, \mathbb{Q}/\mathbb{Z})$ with @eq:clfm-gbar and @eq:clfm-low, then apply $\delta$.

With the trivial action, $I_G(\mathbb{Q}/\mathbb{Z}) = 0$ and $N_G$ is multiplication by $n$. So $\widehat{H}^{-1}(G, \mathbb{Q}/\mathbb{Z}) = \frac1n\mathbb{Z}/\mathbb{Z}$. Let $\delta'$ be the connecting map of $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$. From degree $-1$ to degree $0$ it lifts $x$ to $\tilde x \in \mathbb{Q}$ and applies $N_G$ (@prop:tcoh-agree), so $\delta'(x) = n\tilde x + n\mathbb{Z}$. The sequence stays exact after $\mathbb{Z} \otimes$. Property 3 of @thm:clfm-cup in the second variable, with the sign $(-1)^{-2} = 1$, gives $\bar g \cup \delta\chi = \delta'(\bar g \cup \chi)$. So it suffices to show $\bar g \cup \chi = \chi(g)$.

Tensor $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$ with $\mathbb{Q}/\mathbb{Z}$. This sequence splits over $\mathbb{Z}$, and its middle term has no Tate cohomology. So its connecting map $\delta_I\colon \widehat{H}^{-1}(G, \mathbb{Q}/\mathbb{Z}) \to \widehat{H}^0(G, I_G \otimes \mathbb{Q}/\mathbb{Z})$ is injective. We compute $\delta_I$ on both elements.

For $x \in \frac1n\mathbb{Z}/\mathbb{Z}$, lift $x$ to $1 \otimes x$ and apply $N_G$. This gives $\sum_t t \otimes x = \sum_t (t - 1) \otimes x + 1 \otimes nx = \sum_t (t - 1) \otimes x$. So $\delta_I(x) = [\sum_t (t - 1) \otimes x]$.

By property 3 in the first variable, @eq:clfm-gbar and @eq:clfm-low,
$$ \delta_I(\bar g \cup \chi) = \delta_I(\bar g) \cup \chi = -\Big[\sum_{s \in G} s(g - 1) \otimes \chi(s)\Big] . $$
Write $s(g - 1) = (sg - 1) - (s - 1)$, and put $t = sg$, so $\chi(s) = \chi(t) - \chi(g)$. The sum becomes
$$ -\sum_t (t - 1) \otimes (\chi(t) - \chi(g)) + \sum_s (s - 1) \otimes \chi(s) = \sum_t (t - 1) \otimes \chi(g) = \delta_I(\chi(g)) . $$
Since $\delta_I$ is injective, $\bar g \cup \chi = \chi(g)$. Finally part 2 of @prop:clfm-cup-rules with $(p, q) = (-2, 2)$ gives $\delta\chi \cup \bar g = (-1)^{-4}\,\bar g \cup \delta\chi$, since $t$ is the identity of $\mathbb{Z} \otimes \mathbb{Z} = \mathbb{Z}$.
:::

For the layer of degree $n$ over a finite field, with the Frobenius $F$ and $\chi_0(F) = \frac1n$, the proposition gives $\bar F \cup \delta\chi_0 = n \cdot \frac1n = 1$. This is the promise of Section 2.1: the map $g \mapsto \bar g \cup u$ with $u = \delta\chi_0$ sends the Frobenius to $1$.

::: example ex:clfm-cup-c4 (The pairing for the cyclic group of order 4)
Let $G = C_4$ with the generator $\sigma$, and let $\chi_b(\sigma) = \frac b4$. We want the table of $\overline{\sigma^a} \cup \delta\chi_b \in \mathbb{Z}/4$. For the program we need a cocycle for $\bar g$. Let $\mathrm{Bar}_g \in \operatorname{Hom}_G(X_{-2}, \mathbb{Z})$ take the value $1$ at $(a, b)^*$ when $b = ag^{-1}$, and $0$ otherwise. It is invariant, since $kb = kag^{-1}$ exactly when $b = ag^{-1}$. It lifts to $\Psi\colon X_{-2} \to \mathbb{Z}[G]$ with $\Psi(a, b)^* = a$ when $b = ag^{-1}$ and $0$ otherwise, and $\Psi$ is $G$-linear. By @eq:clfm-boundary-dual
$$ \Psi\,\partial (1)^* = \sum_s \Psi(s, 1)^* - \sum_s \Psi(1, s)^* = g - 1 , $$
since only $s = g$ contributes to the first sum and only $s = g^{-1}$ to the second. By $G$-linearity $\Psi\partial(y)^* = y(g - 1) \in I_G$. So $d\,\mathrm{Bar}_g = \varepsilon\Psi\partial = 0$, and $\mathrm{Bar}_g$ is a cocycle with $\delta_I[\mathrm{Bar}_g] = [g - 1]$. By @eq:clfm-gbar and the injectivity of $\delta_I$ on $\widehat{H}^{-2}(G, \mathbb{Z})$, $\mathrm{Bar}_g$ represents $\bar g$.

```go file=examples/T6/cup/cup.go region=bar
// Bar returns a cochain of degree -2 for the class e-bar in H^-2(G, Z) = G^ab. Its value on [a, b] is 1 when
// b = a e^-1 and 0 otherwise.
func (g Group) Bar(e int) Cochain {
    return Cochain{-2, 0, func(x []int) int64 {
        if x[1] == g.Mul[x[0]][g.Inv[e]] {
            return 1
        }
        return 0
    }}
}
```

The class $\delta\chi_b$ has the inhomogeneous cocycle $(s, t) \mapsto \tilde\chi_b(s) + \tilde\chi_b(t) - \tilde\chi_b(st)$, where $\tilde\chi_b$ takes its values in $[0, 1)$. This is the carry when we add $\chi_b(s)$ and $\chi_b(t)$. The program forms $\mathrm{Bar}_{\sigma^a} \cup \delta\chi_b$ with the six rules and reads the class at $(1)$. Row $a$ and column $b$ of its output are

| $\overline{\sigma^a} \cup \delta\chi_b$ | $b = 0$ | $b = 1$ | $b = 2$ | $b = 3$ |
|---|---|---|---|---|
| $a = 0$ | $0$ | $0$ | $0$ | $0$ |
| $a = 1$ | $0$ | $1$ | $2$ | $3$ |
| $a = 2$ | $0$ | $2$ | $0$ | $2$ |
| $a = 3$ | $0$ | $3$ | $2$ | $1$ |

The entry is $ab \bmod 4 = 4\chi_b(\sigma^a)$, as @prop:clfm-character-cup says. The pairing is perfect: row $1$ lists each class once. The test `TestCharacterCup` checks the proposition in both orders, $\bar g \cup \delta\chi$ and $\delta\chi \cup \bar g$. It takes all cyclic groups of order at most $12$ with all their characters, and $S_3$ with the sign character. So it also checks part 2 of @prop:clfm-cup-rules in the degrees $(-2, 2)$ on these examples.
:::

## Cyclic groups

Let $G$ be cyclic of order $n$ with a generator $\sigma$. Multiplication by $\sigma - 1$ on $\mathbb{Z}[G]$ has the kernel $\mathbb{Z}N_G$ and the image $I_G$, since $\sigma^k - 1 = (\sigma - 1)(1 + \sigma + \cdots + \sigma^{k-1})$. So we have two exact sequences
$$ 0 \to I_G \to \mathbb{Z}[G] \xrightarrow{\ \varepsilon\ } \mathbb{Z} \to 0 , \qquad 0 \to \mathbb{Z} \xrightarrow{\ N_G\ } \mathbb{Z}[G] \xrightarrow{\ \sigma - 1\ } I_G \to 0 . $$ {#eq:clfm-cyclic-sequences}
Both split over $\mathbb{Z}$. Tensor them with a $G$-module $A$, and let $\delta_1$ and $\delta_2$ be the connecting maps. The middle terms have no Tate cohomology, so
$$ \theta_\sigma = \delta_2\delta_1 \colon \widehat{H}^q(G, A) \to \widehat{H}^{q+1}(G, I_G \otimes A) \to \widehat{H}^{q+2}(G, A) $$
is an isomorphism for every $q$. This is a second proof of part 2 of @thm:tcoh-periodic, and the next proposition writes $\theta_\sigma$ as a cup product.

In fact $\theta_\sigma$ is the isomorphism of part 2 of @thm:tcoh-periodic. To see this, we compute with the periodic complete resolution of its proof, which @prop:tcoh-independent allows. There a class of even degree is given by $a \in A^G$, a class of odd degree by $a \in A$ with $N_Ga = 0$, and the isomorphism of part 2 keeps $a$. Let $a \in A^G$. It lifts to $1 \otimes a$, and $(\sigma - 1)(1 \otimes a) = (\sigma - 1) \otimes a$, so $\delta_1[a] = [(\sigma - 1) \otimes a]$. This element lifts to $1 \otimes a$ under $(\sigma - 1) \otimes 1$, and $N_G(1 \otimes a) = N_G \otimes a$. So $\theta_\sigma[a] = [a]$. Now let $N_Ga = 0$. Then $\delta_1[a]$ is the class of $y = N_G(1 \otimes a) = \sum_i \sigma^i \otimes \sigma^i a$, with $0 \leq i \leq n - 1$. Put $c_i = -\sum_{j=1}^{i} \sigma^j a$ and $x = \sum_i \sigma^i \otimes c_i$. Then $((\sigma - 1) \otimes 1)x = y$, since $c_{i-1} - c_i = \sigma^i a$ for $i \geq 1$, and $c_{n-1} - c_0 = a$ because $N_Ga = 0$. Also $\sigma c_{i-1} - c_i = \sigma a$ for all $i$, with $c_{-1} = c_{n-1}$, so $(\sigma - 1)x = N_G \otimes \sigma a$. So $\theta_\sigma[a] = [\sigma a] = [a]$, since $\sigma a - a \in (\sigma - 1)A$.

::: proposition prop:clfm-periodic-cup (Periodicity is a cup product) {lean="none: Mathlib has no cup product on Tate cohomology"}
Let $\chi_\sigma\colon G \to \mathbb{Q}/\mathbb{Z}$ be the character with $\chi_\sigma(\sigma) = \frac1n$. Then $\delta\chi_\sigma$ generates $\widehat{H}^2(G, \mathbb{Z})$, and $\theta_\sigma(a) = a \cup \delta\chi_\sigma$ for every $G$-module $A$, every $q$ and every $a \in \widehat{H}^q(G, A)$. So the cup product with any generator of $\widehat{H}^2(G, \mathbb{Z})$ is an isomorphism $\widehat{H}^q(G, A) \to \widehat{H}^{q+2}(G, A)$.
:::

::: proof
The character $\chi_\sigma$ generates $\operatorname{Hom}(G, \mathbb{Q}/\mathbb{Z}) \cong \mathbb{Z}/n$, so $\delta\chi_\sigma$ generates $H^2(G, \mathbb{Z})$ by @eq:grco-characters.

Write $a = 1 \cup a$ with $1 \in \widehat{H}^0(G, \mathbb{Z})$. Property 3 of @thm:clfm-cup in the first variable, for the two sequences tensored with $A$, gives $\theta_\sigma(a) = \theta_\sigma(1) \cup a$. By part 2 of @prop:clfm-cup-rules this is $a \cup \theta_\sigma(1)$, with the sign $(-1)^{2q} = 1$. So we must show $\theta_\sigma(1) = \delta\chi_\sigma$ in $H^2(G, \mathbb{Z})$. We use inhomogeneous cochains.

The cocycle of $1$ is the constant map $1$. It lifts to the map $x_0 \mapsto x_0$ into $\mathbb{Z}[G]$, whose coboundary is the crossed homomorphism $c(s) = s - 1$ with values in $I_G$. So $\delta_1(1) = [c]$. To apply $\delta_2$, lift $c$ along $\sigma - 1$: for $0 \leq k < n$ put
$$ e(\sigma^k) = 1 + \sigma + \cdots + \sigma^{k-1} , \qquad\text{so}\qquad (\sigma - 1)e(\sigma^k) = \sigma^k - 1 = c(\sigma^k) . $$
Let $0 \leq k, l < n$. The coboundary of $e$ is $(de)(\sigma^k, \sigma^l) = \sigma^ke(\sigma^l) - e(\sigma^{k+l}) + e(\sigma^k)$. Here $e(\sigma^k) + \sigma^ke(\sigma^l) = 1 + \sigma + \cdots + \sigma^{k+l-1}$. If $k + l < n$, this is $e(\sigma^{k+l})$. If $k + l \geq n$, then $e(\sigma^{k+l}) = e(\sigma^{k+l-n})$, and the difference is $N_G$. So $de = N_G \cdot w$ with
$$ w(\sigma^k, \sigma^l) = 1 \text{ if } k + l \geq n , \qquad w(\sigma^k, \sigma^l) = 0 \text{ if } k + l < n , $$
and $\theta_\sigma(1) = [w]$. On the other side, lift $\chi_\sigma$ to $\tilde\chi(\sigma^k) = \frac kn \in \mathbb{Q}$. With the trivial action, $(d\tilde\chi)(\sigma^k, \sigma^l) = \frac{k + l - m}{n}$, where $m$ is the remainder of $k + l$ modulo $n$. This is $w(\sigma^k, \sigma^l)$. So $\delta\chi_\sigma = [w] = \theta_\sigma(1)$.

Every generator of $\widehat{H}^2(G, \mathbb{Z})$ is $\delta\chi_{\sigma'}$ for a generator $\sigma'$ of $G$, so the last claim follows.
:::

::: check chk:clfm-cup
1. Let $G = C_3$ with the generator $\sigma$, and let $\chi(\sigma) = \frac13$. Find $\overline{\sigma^2} \cup \delta\chi$ in $\mathbb{Z}/3$.
2. Let $G = \{1, \tau\}$ act on $\mathbb{Z}^-$ by $\tau x = -x$. Show that $b = 1$ gives a class in $\widehat{H}^{-1}(G, \mathbb{Z}^-)$ and that $f(\tau) = 1$ defines a crossed homomorphism. Use @lem:clfm-low-degrees to find $[b] \cup [f]$ in $\widehat{H}^0(G, \mathbb{Z}^- \otimes \mathbb{Z}^-) = \mathbb{Z}/2$.
3. In the proof of @lem:clfm-shifting, which of the two sequences do you use to move a class of degree $-3$ toward degree $0$, and why must $\delta$ be injective there?
:::
