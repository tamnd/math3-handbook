---
title: A field with several extensions
---

Now let $K$ be any field with a nontrivial absolute value $\lvert x \rvert_v$, archimedean or not, and let $K_v$ be its completion. The field $K$ need not be complete. Let $L$ be a finite separable extension of $K$ of degree $n$. A place $w$ of $L$ is a place *over* $v$ if it contains an absolute value that extends $\lvert x \rvert_v$. There is only one such absolute value in $w$, and we write it as $\lvert x \rvert_w$. The completion of $L$ is $L_w$, and it contains $K_v$, the closure of $K$ in $L_w$.

By the primitive element theorem (@thm:sepn-primitive-element) $L = K(a)$. Let $h(x)$ be the minimal polynomial of $a$ over $K$. Over the larger field $K_v$ it can be reducible,
$$ h(x) = h_1(x) \cdots h_g(x) , $$ {#eq:lext-local-factors}
with monic irreducible $h_j \in K_v[x]$. They are different, because $h(x)$ is separable.

::: theorem thm:lext-tensor (Places over $v$) {lean="none: Mathlib has the places of a number field and their completions, but not the decomposition of the tensor product"}
Let $K$, $v$ and $L = K(a)$ be as above.

1. For each $j$ there is exactly one place $w_j$ of $L$ over $v$ with an isomorphism $K_v[x]/(h_j) \cong L_{w_j}$ over $K_v$ that maps $x$ to $a$. The places $w_1, \dots, w_g$ are different, and they are all the places of $L$ over $v$.
2. The map $y \otimes c \mapsto (cy)_w$ is an isomorphism of $K_v$-algebras
$$ L \otimes_K K_v \cong \prod_{w \mid v} L_w . $$ {#eq:lext-tensor}
In particular, $\sum_{w \mid v} [L_w : K_v] = [L : K]$.
:::

::: proof
**From a factor to a place.** The field $E_j = K_v[x]/(h_j)$ is a finite extension of $K_v$, so exactly one absolute value of $E_j$ extends the one of $K_v$. This is @thm:lext-extension, and the start of @sec:lext-extension for an archimedean $K_v$. The map $a \mapsto x$ embeds $L$ in $E_j$ over $K$, and we restrict the absolute value to $L$. This gives a place $w_j$ over $v$. The powers of $x$ are a basis of $E_j$ over $K_v$, and $K$ is dense in $K_v$. So by @thm:lext-norms the image of $L$ is dense in $E_j$. Hence $E_j$ is the completion $L_{w_j}$ (@cor:lcmp-recognize).

**Different places.** In the field $L_{w_j}$ the element $a$ has the minimal polynomial $h_j(x)$ over $K_v$. So the place determines the factor, and in part 1 there is only one place for each $j$.

**All places.** Let $w$ be a place over $v$. The subfield $K_v(a)$ of $L_w$ is a finite extension of $K_v$, so it is closed in $L_w$ (@cor:lext-unique). It contains the dense subfield $L$. Hence $L_w = K_v(a)$. The minimal polynomial of $a$ over $K_v$ is an irreducible factor of $h(x)$, say $h_j(x)$. So $L_w \cong E_j$ with $a \mapsto x$. This isomorphism keeps the absolute value, because $E_j$ has only one. So $w = w_j$.

**The product.** By @thm:tnsm-fields the algebra $L \otimes_K K_v$ is isomorphic to $K_v[x]/(h)$, and to the product of the fields $E_j$. The element $a \otimes 1$ goes to $x$ in each factor, so with $E_j \cong L_{w_j}$ this is the map in part 2. The degrees over $K_v$ give the last claim.
:::

For $K = \mathbb{Q}$ and $v = p$ this is @thm:padl-factors. Here it holds for all fields with an absolute value. For $K = \mathbb{Q}$ and $v = \infty$ the factors $h_j(x)$ have degree $1$ or $2$, and we get the real places and the complex places of a number field.

::: corollary cor:lext-local-norm (Local degrees, norms and traces) {lean="none: the proof needs the decomposition of the tensor product into completions, which Mathlib does not have"}
Let $y \in L$.

1. The norm and the trace are $N_{L/K}(y) = \prod_{w \mid v} N_{L_w/K_v}(y)$ and $\operatorname{Tr}_{L/K}(y) = \sum_{w \mid v} \operatorname{Tr}_{L_w/K_v}(y)$.
2. We have $\prod_{w \mid v} \lvert y \rvert_w^{[L_w : K_v]} = \lvert N_{L/K}(y) \rvert_v$.
3. If the valuation $v$ is discrete, then $\sum_{w \mid v} e_wf_w = [L : K]$, where $e_w$ and $f_w$ are the ramification index and the residue degree of $w$ over $v$.
:::

::: proof
1. A basis of $L$ over $K$ is also a basis of $L \otimes_K K_v$ over $K_v$. Multiplication by $y$ has the same matrix for both. By @eq:lext-tensor this matrix is, in another basis, a block diagonal matrix with one block for each $w$. The block is the matrix of multiplication by $y$ on $L_w$.
2. This follows from part 1 and $\lvert y \rvert_w^{[L_w : K_v]} = \lvert N_{L_w/K_v}(y) \rvert_v$.
3. A completion has the same value group and residue field (@prop:lcmp-invariants). So $e_w$ and $f_w$ belong to $L_w/K_v$, and $[L_w : K_v] = e_wf_w$ by @thm:lext-ef.
:::

Now we understand the pitfall in the opening (@pit:lext-formula). Over $\mathbb{Q}_7$ the polynomial $x^2 - 2$ has two factors, so $\mathbb{Q}(\sqrt2)$ has two places over $7$. The formula with the norm gives $(\lvert y \rvert_{w_1}\lvert y \rvert_{w_2})^{1/2}$.

::: pitfall pit:lext-inseparable (The extension must be separable)
In @ex:lext-defect we have $L = K(u)$, and $x^p - u^p$ is the minimal polynomial of $u$. The completion of $K$ is $\mathbb{F}_p((t))$, and it contains $u$. So over $K_v$ the polynomial is $(x - u)^p$. There is only one place over $v$, with $L_w = K_v$, and the local degree is $1$ and not $p$. The algebra $L \otimes_K K_v$ has nilpotent elements, so it is not a product of fields.
:::

::: example ex:lext-cube-root-ten (The places of $\mathbb{Q}(\sqrt[3]{10})$)
We factor $h(x) = x^3 - 10$ over $\mathbb{Q}_p$. The result is in @fig:lext-several.

- $p = 2$ and $p = 5$. The Newton polygon has one side of slope $-\frac13$. So $h(x)$ is irreducible with $e = 3$ and $f = 1$.
- $p = 3$. The substitution $x = z + 1$ gives $z^3 + 3z^2 + 3z - 9$, with the vertices $(0, 2)$, $(1, 1)$, $(3, 0)$. So there is a root in $\mathbb{Q}_3$, and a quadratic factor with $e = 2$. If $c$ is the root, the other roots are $c\zeta$ and $c\zeta^2$ with $\zeta$ of order $3$. So the two completions are $\mathbb{Q}_3$ and $\mathbb{Q}_3(\zeta)$.
- $p = 7$. The cubes modulo $7$ are $0, 1, 6$, and $10 \equiv 3$. So $h(x)$ is irreducible modulo $7$, and there is one place with $f = 3$.
- $p = 11$. Each class modulo $11$ is a cube in exactly one way, because $3$ does not divide $10$. So there are two places, with $f = 1$ and $f = 2$.
- $p = 37$. Here $3^3 = 27 \equiv -10$, so $-3$ is a cube root of $10$. Also $3 \mid 36$, so there are three roots and three places with $e = f = 1$.
- $v = \infty$. There is one real root and a pair of complex roots, so one real place and one complex place.
:::

::: figure fig:lext-several {fig=t5-lext-several width=0.95}
The places of $\mathbb{Q}(\sqrt[3]{10})$ over $p = 2, 3, 5, 7, 11$. Each box is an irreducible factor of $x^3 - 10$ over $\mathbb{Q}_p$, and its width is the degree $ef$. In each row the widths have the sum $3$. The darker boxes have $e > 1$.
:::

::: example ex:lext-all-places (One element at all places)
Let $y = \sqrt[3]{10} - 2$ in $L = \mathbb{Q}(\sqrt[3]{10})$. It is a root of $(z + 2)^3 - 10 = z^3 + 6z^2 + 12z - 2$, so $N_{L/\mathbb{Q}}(y) = 2$.

- Over $p \neq 2$ the coefficients are in $\mathbb{Z}_p$ and the last one is a unit. So all roots have the size $1$, and $\lvert y \rvert_w = 1$ for each $w$ over $p$.
- Over $2$ there is one place, with the local degree $3$. So $\lvert y \rvert_w = \lvert 2 \rvert_2^{1/3} = 2^{-1/3}$, and $\lvert y \rvert_w^3 = \frac12$.
- At the real place $\lvert y \rvert = 0.1544\dots$, and at the complex place the square of the size is $12.95\dots$. By part 2 of the corollary with $v = \infty$, the product of these two numbers is exactly $2$.

So the product of all numbers $\lvert y \rvert_w^{[L_w : \mathbb{Q}_v]}$ is $\frac12 \cdot 2 = 1$. The check at the end of this section asks for a proof that this holds for every $y \neq 0$ in a number field.
:::

@prop:lext-residual makes the example a method. We factor $g(x)$ modulo $p$, and we look at the Newton polygon after a shift for each multiple root.

::: algorithm alg:lext-places (Places from Newton polygons)
Input: a monic polynomial $g \in \mathbb{Z}[x]$ without multiple roots, and a prime $p$. Output: the pairs $(e, f)$ of the irreducible factors of $g(x)$ over $\mathbb{Q}_p$, or the answer "not decided". If $g(x)$ is irreducible over $\mathbb{Q}$, these are the pairs $(e_w, f_w)$ for the places $w$ of $\mathbb{Q}[x]/(g)$ over $p$.

1. Factor $\bar g(x)$ modulo $p$. A simple factor of degree $d$ gives a place with $e = 1$ and $f = d$. If a multiple factor has a degree larger than $1$, stop without a decision.
2. For a multiple factor $x - \bar c$ find the places that belong to the roots $\alpha$ with $v(\alpha - c) > 0$, by step 3 with $n = 0$.
3. To treat the roots with $v(\alpha - c) > n$, look first at $g(c)$. If $g(c) = 0$, then $c$ gives a place with $e = f = 1$, and we divide $g(x)$ by $x - c$. Then compute the sides of the polygon of $g(x + c)$ with slopes $-m$ and $m > n$. For each side factor the residual polynomial. A simple factor of degree $d$ gives a place with $e$ from $m = \frac he$ and $f = d$. If a multiple factor is $y - \bar u$ and $e = 1$, do step 3 again with $c + up^m$ and $m$ in the place of $c$ and $n$. Each other multiple factor stops the algorithm without a decision.

```go file=examples/T5/newton/newton.go region=places
// Places returns the places over p of Q[x]/(g) for a monic g without multiple
// roots. The second result is false if the method does not decide.
func Places(g []*big.Int, p int64) ([]Place, bool) {
    r := make([]int64, len(g))
    for i, a := range g {
        r[i] = new(big.Int).Mod(a, big.NewInt(p)).Int64()
    }
    var out []Place
    for _, u := range FactorMod(r, p) {
        if u.M == 1 { // Hensel's lemma: an unramified extension
            out = append(out, Place{1, len(u.R) - 1})
        } else if len(u.R) > 2 { // a multiple factor of degree 2 or more
            return nil, false
        } else if t, ok := near(g, p, big.NewInt((p-u.R[0])%p), 0); ok {
            out = append(out, t...)
        } else {
            return nil, false
        }
    }
    return out, true
}

// near returns the places that belong to the roots a with v(a - c) > n.
func near(g []*big.Int, p int64, c *big.Int, n int) (out []Place, ok bool) {
    g = Shift(g, c)
    if g[0].Sign() == 0 { // c is a root
        out, g = append(out, Place{1, 1}), g[1:]
    }
    for _, s := range Polygon(g, p) {
        if s.H <= n*s.E {
            break // the other roots are farther from c
        }
        for _, u := range FactorMod(Residual(g, p, s), p) {
            if u.M == 1 {
                out = append(out, Place{s.E, len(u.R) - 1})
            } else if s.E > 1 || len(u.R) > 2 {
                return nil, false
            } else { // a multiple root u of the residual polynomial
                w := new(big.Int).Exp(big.NewInt(p), big.NewInt(int64(s.H)), nil)
                w.Mul(w, big.NewInt(p-u.R[0]))
                t, ok := near(g, p, w, s.H)
                if !ok {
                    return nil, false
                }
                out = append(out, t...)
            }
        }
    }
    return out, true
}
```
:::

The algorithm ends. If the distance of $c$ from a root $\alpha$ is smaller than the distances between the roots, then only $\alpha$ is left, and its side has length $1$. When the algorithm gives an answer, the answer is right by Hensel's lemma and @prop:lext-residual. For $x^3 - 10$ it decides all primes. The method of Guàrdia, Montes and Nart also treats the cases that are left. It uses polygons of higher order, with polynomials of higher degree in the place of $x - c$ [@guardia2012].

::: check chk:lext-several
1. Find the places of $\mathbb{Q}(\sqrt[3]{10})$ over $13$ with their $e$ and $f$.
2. Let $L = \mathbb{Q}(\sqrt m)$ with $m$ without square factors. Describe the places over $2$ with the class of $m$ modulo $8$.
3. The product formula holds for $\mathbb{Q}$. Prove with @cor:lext-local-norm that it holds for each number field $L$, if we use the absolute values $\lvert y \rvert_w^{[L_w : \mathbb{Q}_v]}$.
:::
