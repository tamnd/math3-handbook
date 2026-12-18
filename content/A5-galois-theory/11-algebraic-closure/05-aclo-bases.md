---
title: Transcendence bases and transcendence degree
---

A basis of a vector space is an independent set that spans. A transcendence basis is an algebraically independent set over which the whole field is algebraic. This section proves that one exists, that all have the same size, and computes that size in examples.

## Transcendence bases

::: definition def:aclo-basis (Transcendence basis and transcendence degree)
Let $L/K$ be an extension. A **transcendence basis** of $L/K$ is a subset $B \subseteq L$ that is algebraically independent over $K$ and such that $L$ is algebraic over $K(B)$. The **transcendence degree** of $L/K$, written $\operatorname{trdeg}_K L$, is the cardinality of a transcendence basis.
:::

The definition of the transcendence degree makes sense only after @thm:aclo-degree-invariant, which shows that all transcendence bases have the same size. A transcendence basis splits the extension into two parts (@fig:aclo-tower): a purely transcendental part $K(B)/K$ (@def:aclo-pure), isomorphic to a field of rational functions, and an algebraic part $L/K(B)$.

::: figure fig:aclo-tower {fig=a5-aclo-tower width=0.8}
The tower $K \subseteq K(B) \subseteq L$ for a transcendence basis $B$. Left: the general case. Right: $L = \mathbb{Q}(x, y, \sqrt{x^2 + y^2})$ with $B = \{x, y\}$, where $L$ has degree 2 over $\mathbb{Q}(x, y)$.
:::

By @lem:aclo-adjoin, an algebraically independent set $B$ is a transcendence basis exactly when no element can be added to it: every $t \in L$ is algebraic over $K(B)$. So a transcendence basis is a maximal algebraically independent set.

::: theorem thm:aclo-degree-invariant (Transcendence bases exist and have the same size)
Let $L/K$ be an extension.

1. Let $S \subseteq T \subseteq L$, with $S$ algebraically independent over $K$ and $L$ algebraic over $K(T)$. Then there is a transcendence basis $B$ with $S \subseteq B \subseteq T$. In particular $L/K$ has a transcendence basis.
2. Any two transcendence bases of $L/K$ have the same cardinality.
:::

::: proof
1. Let $P$ be the set of algebraically independent sets $A$ with $S \subseteq A \subseteq T$, ordered by inclusion. It contains $S$. The union of a chain in $P$ is independent, since a finite list of its elements lies in one member of the chain. By Zorn's lemma (@thm:fld-zorn), $P$ has a maximal element $B$. Each $t \in T \setminus B$ is algebraic over $K(B)$, by @lem:aclo-adjoin and the maximality of $B$. The elements of $L$ algebraic over $K(B)$ form a field by @thm:fext-algebraic-subfield. It contains $T$, so it contains $K(T)$, and $K(T)$ is algebraic over $K(B)$. Since $L$ is algebraic over $K(T)$, @thm:fext-algebraic-tower shows that $L$ is algebraic over $K(B)$. For the last sentence take $S = \emptyset$ and $T = L$.

2. First let $B = \{b_1, \dots, b_n\}$ be a finite transcendence basis, and let $c_1, \dots, c_m$ be distinct elements of an algebraically independent set $C$. We show that $m \leq n$.

We prove by induction on $k \leq \min(m, n)$ that, after renumbering the $b_i$, the set $B_k = \{c_1, \dots, c_k, b_{k+1}, \dots, b_n\}$ is a transcendence basis. For $k = 0$ it is $B$. Suppose it holds for $k < \min(m, n)$. The element $c_{k+1}$ is algebraic over $K(B_k)$, and transcendental over $K(c_1, \dots, c_k)$, by @lem:aclo-adjoin. Let $D \subseteq \{b_{k+1}, \dots, b_n\}$ be a smallest set such that $c_{k+1}$ is algebraic over $K(c_1, \dots, c_k, D)$. It is not empty. Renumber so that $b_{k+1} \in D$. By the choice of $D$, $c_{k+1}$ is transcendental over $K(c_1, \dots, c_k, D \setminus \{b_{k+1}\})$. By @prop:aclo-exchange, $b_{k+1}$ is algebraic over $K(B_{k+1})$.

So every element of $B_k$ is algebraic over $K(B_{k+1})$, and $L$ is algebraic over $K(B_{k+1})$ by the argument of part 1. It remains to show that $B_{k+1}$ is independent. Let $R = B_{k+1} \setminus \{c_{k+1}\} = B_k \setminus \{b_{k+1}\}$. It is independent, as a subset of $B_k$. If $c_{k+1}$ were algebraic over $K(R)$, then $b_{k+1}$, which is algebraic over $K(R \cup \{c_{k+1}\})$, would be algebraic over $K(R)$, against the independence of $B_k$. So $c_{k+1}$ is transcendental over $K(R)$, and $B_{k+1} = R \cup \{c_{k+1}\}$ is independent by @lem:aclo-adjoin.

If $m > n$, the induction reaches $k = n$, and $B_n = \{c_1, \dots, c_n\}$ is a transcendence basis. Then $c_{n+1}$ is algebraic over $K(c_1, \dots, c_n)$, against the independence of $C$. So $m \leq n$. Hence every independent set has at most $n$ elements. Every other transcendence basis $C$ is then finite with $|C| \leq n$, and by symmetry $n \leq |C|$.

Now let $B$ and $C$ be infinite transcendence bases. Each $b \in B$ is algebraic over $K(C)$, so it is algebraic over $K(C_b)$ for a finite set $C_b \subseteq C$. Let $C' = \bigcup_{b \in B} C_b$. Then $B \subseteq \operatorname{cl}(C')$, so $L$ is algebraic over $K(C')$. If some $c \in C$ were not in $C'$, then $c$ would be algebraic over $K(C')$, against the independence of $C$. So $C = C'$ is a union of $|B|$ finite sets, and $|C| \leq |B| \cdot \aleph_0$ by @thm:crd-union-bound. Since $B$ is infinite, $|B| \cdot \aleph_0 = |B|$ (@prop:crd-max), so $|C| \leq |B|$. By symmetry $|B| \leq |C|$, and $|B| = |C|$ by the Schröder-Bernstein theorem (@thm:schroeder-bernstein).
:::

Part 1 says more than existence. Every algebraically independent set extends to a transcendence basis, and every set over which $L$ is algebraic contains one. These are the two halves of @thm:fld-basis-exists for vector spaces.

## Computing the degree

::: example ex:aclo-trdeg (Transcendence degrees)
1. $\operatorname{trdeg}_K K(x_1, \dots, x_n) = n$, with the basis $\{x_1, \dots, x_n\}$.
2. $L/K$ is algebraic exactly when $\operatorname{trdeg}_K L = 0$, with the empty basis. So $\operatorname{trdeg}_{\mathbb{Q}} \overline{\mathbb{Q}} = 0$ and $\operatorname{trdeg}_{\mathbb{F}_p} \overline{\mathbb{F}}_p = 0$.
3. Let $L = \mathbb{Q}(x, y, z)$ with $z = \sqrt{x^2 + y^2}$. Then $\{x, y\}$ is a transcendence basis, since $z$ is a root of $Z^2 - x^2 - y^2$ over $\mathbb{Q}(x, y)$. So $\operatorname{trdeg}_{\mathbb{Q}} L = 2$. The set $\{x, z\}$ is another basis, since $y$ is a root of $Y^2 - (z^2 - x^2)$, and so is $\{y, z\}$.
4. $\mathbb{Q}(e, e^2) = \mathbb{Q}(e)$ has transcendence degree 1, since $e$ is transcendental by @prop:aclo-hermite-lindemann.
5. $\mathbb{Q}(e, \pi)$ has transcendence degree 1 or 2, and nobody knows which.
6. The function field of the circle (@prop:aclo-circle) is $\mathbb{Q}(x, y)$ with $x$ transcendental and $y^2 = 1 - x^2$. Its transcendence degree is 1, with the basis $\{x\}$.
:::

The third example comes in many shapes. If $L$ is generated by $n$ elements and has transcendence degree $n$, then the $n$ elements are a basis, by part 1 of the theorem. If $L$ is generated by $n$ elements, its transcendence degree is at most $n$.

In characteristic 0 there is a practical test. Polynomials $f_1, \dots, f_m \in K[x_1, \dots, x_n]$ are algebraically independent exactly when their Jacobian matrix $J = (\partial f_i/\partial x_j)$ has rank $m$ over $K(x_1, \dots, x_n)$.

::: remark rem:aclo-jacobian (The Jacobian criterion)
Let $K$ have characteristic 0 and $f_1, \dots, f_m \in K[x_1, \dots, x_n]$. Then $\operatorname{trdeg}_K K(f_1, \dots, f_m)$ equals the rank of the Jacobian matrix $J$ over $K(x_1, \dots, x_n)$. We do not prove this here. One direction is the chain rule. Suppose that $F(f_1, \dots, f_m) = 0$ for a nonzero $F$ of least degree. Then the vector $(\partial F/\partial y_i)(f_1, \dots, f_m)$ is nonzero, and $J$ multiplied by it from the left is zero. The rank of $J$ at a point is at most its rank over $K(x_1, \dots, x_n)$, with equality at every point off a proper hypersurface. So the largest rank at a few random points gives the degree with high probability.
:::

The package computes the rank exactly, over $\mathbb{Q}$, at five fixed points.

```go file=examples/A5/transcend/transcend.go region=jacobian
// Term is a monomial c x_1^e_1 ... x_n^e_n.
type Term struct {
    Coef int64
    Exp  []int
}

// MPoly is a polynomial in n variables with integer coefficients, a sum
// of terms.
type MPoly []Term

// Diff returns the partial derivative of f by the variable j.
func (f MPoly) Diff(j int) MPoly {
    var g MPoly
    for _, t := range f {
        if t.Exp[j] == 0 {
            continue
        }
        e := append([]int(nil), t.Exp...)
        e[j]--
        g = append(g, Term{t.Coef * int64(t.Exp[j]), e})
    }
    return g
}

// Eval returns the value of f at the rational point x.
func (f MPoly) Eval(x []*big.Rat) *big.Rat {
    s := new(big.Rat)
    for _, t := range f {
        v := new(big.Rat).SetInt64(t.Coef)
        for j, e := range t.Exp {
            for range e {
                v.Mul(v, x[j])
            }
        }
        s.Add(s, v)
    }
    return s
}

// TrDeg returns the transcendence degree over Q of the field generated by
// the polynomials fs in n variables. In characteristic 0 it is the rank of
// the Jacobian matrix (d f_i / d x_j) over Q(x_1, ..., x_n), and the rank at
// a point is at most that rank, with equality off a proper hypersurface.
// TrDeg takes the largest rank at a few fixed points.
func TrDeg(fs []MPoly, n int) int {
    best := 0
    seed := int64(7)
    for range 5 {
        x := make([]*big.Rat, n)
        for j := range x {
            seed = (seed*1103515245 + 12345) % 2147483648
            x[j] = big.NewRat(seed%97+2, seed%13+1)
        }
        m := make([][]*big.Rat, len(fs))
        for i, f := range fs {
            m[i] = make([]*big.Rat, n)
            for j := range n {
                m[i][j] = f.Diff(j).Eval(x)
            }
        }
        best = max(best, rank(m))
    }
    return best
}

// rank returns the rank of a matrix over Q by Gaussian elimination.
func rank(m [][]*big.Rat) int {
    r := 0
    if len(m) == 0 {
        return 0
    }
    for c := 0; c < len(m[0]) && r < len(m); c++ {
        piv := -1
        for i := r; i < len(m); i++ {
            if m[i][c].Sign() != 0 {
                piv = i
                break
            }
        }
        if piv < 0 {
            continue
        }
        m[r], m[piv] = m[piv], m[r]
        for i := r + 1; i < len(m); i++ {
            if m[i][c].Sign() == 0 {
                continue
            }
            k := new(big.Rat).Quo(m[i][c], m[r][c])
            for j := c; j < len(m[i]); j++ {
                m[i][j] = new(big.Rat).Sub(m[i][j], new(big.Rat).Mul(k, m[r][j]))
            }
        }
        r++
    }
    return r
}
```

::: example ex:aclo-jacobian (Degrees from the Jacobian rank)
1. $x + y$, $xy$ and $x^2 + y^2$ in $\mathbb{Q}(x, y)$: the rows of $J$ are $(1, 1)$, $(y, x)$ and $(2x, 2y)$. The rank is 2, since $x - y \neq 0$, so $\operatorname{trdeg} = 2$. Indeed $x^2 + y^2 = (x + y)^2 - 2xy$.
2. $x$ and $x^2$: the rows are $(1)$ and $(2x)$, of rank 1.
3. The elementary symmetric polynomials $e_1, e_2, e_3$ in three variables: the rank is 3, and $J$ has determinant $\pm(x_1 - x_2)(x_1 - x_3)(x_2 - x_3)$.
4. The power sums $p_1, p_2, p_3, p_4$ in three variables: the rank is at most 3, since there are three columns, and the first three, $p_1, p_2, p_3$, already have rank 3. Newton's identities (@prop:splf-newton-identities) write $p_4$ as a polynomial in $p_1$, $p_2$ and $p_3$.
5. $x^2 + y^2 - z^2$, $x$ and $y$: the rank is 3. Indeed $\mathbb{Q}(x, y, z)$ is algebraic over the field these three generate, since $z^2 = x^2 + y^2 - (x^2 + y^2 - z^2)$. In the ring $\mathbb{Q}[x, y, z]/(x^2 + y^2 - z^2)$ the first polynomial becomes 0, and the fraction field has transcendence degree 2 (@exr:aclo-cone).
:::

::: pitfall pit:aclo-jacobian-char-p (The Jacobian test fails in characteristic p)
In $\mathbb{F}_p(x)$ the element $x^p$ is transcendental over $\mathbb{F}_p$, but its derivative $px^{p-1}$ is 0. So the Jacobian of the single polynomial $x^p$ has rank 0, while $\operatorname{trdeg} \mathbb{F}_p(x^p) = 1$. The criterion needs characteristic 0, or at least a separable extension.
:::

## Algebraically closed fields of the same degree

An algebraically closed field is determined by two numbers, its characteristic and its transcendence degree over the prime field. This is Steinitz's theorem of 1910 [@steinitz1910].

::: proposition prop:aclo-closed-isomorphic (Classification of algebraically closed fields)
Let $L$ and $L'$ be algebraically closed fields with the same characteristic, and let $k$ be their common prime field, $\mathbb{Q}$ or $\mathbb{F}_p$. If $\operatorname{trdeg}_k L = \operatorname{trdeg}_k L'$, then $L \cong L'$.
:::

::: proof
Let $B$ and $B'$ be transcendence bases of $L/k$ and $L'/k$, and let $\beta \colon B \to B'$ be a bijection. Since $B$ and $B'$ are algebraically independent, $\beta$ extends to an isomorphism $\sigma \colon k(B) \to k(B')$, as in the discussion after @def:aclo-independent. Now $L$ is algebraic over $k(B)$ and algebraically closed, so it is an algebraic closure of $k(B)$. In the same way $L'$ is an algebraic closure of $k(B')$, and so of $k(B)$ through $\sigma$. By @thm:aclo-uniqueness, $\sigma$ extends to an isomorphism $L \to L'$.
:::

For $\mathbb{C}$ the transcendence degree over $\mathbb{Q}$ is the cardinality of $\mathbb{R}$. A transcendence basis $B$ cannot be countable: then $\mathbb{Q}(B)$ would be countable, and so would the elements algebraic over it, by the proof of @prop:aclo-countable. The algebraic closure of $\mathbb{Q}(B)$ inside $\mathbb{C}$ is all of $\mathbb{C}$, so $B$ is uncountable. A sharper count of the same kind gives $|B| = |\mathbb{R}|$.

::: example ex:aclo-automorphisms-c (Wild automorphisms of the complex numbers)
Extend $\{\pi\}$ to a transcendence basis $B$ of $\mathbb{C}/\mathbb{Q}$ and $\{e\}$ to a basis $B'$. Both sets $B \setminus \{\pi\}$ and $B' \setminus \{e\}$ have the cardinality of $\mathbb{R}$, so there is a bijection $B \to B'$ that sends $\pi$ to $e$. The proof of @prop:aclo-closed-isomorphic turns it into an automorphism $\sigma$ of $\mathbb{C}$ with $\sigma(\pi) = e$. Such a $\sigma$ is not continuous, since the only continuous automorphisms of $\mathbb{C}$ are the identity and complex conjugation, and both fix $\pi$. It exists only by Zorn's lemma, and nobody can write it down.
:::

::: check chk:aclo-bases
1. Find a transcendence basis of $\mathbb{Q}(x, y, z, xy/z)$ over $\mathbb{Q}$, and its transcendence degree.
2. Compute the Jacobian matrix of $x^2 - y^2$ and $x - y$ in $\mathbb{Q}(x, y)$. Are the two polynomials independent?
3. Why is $\mathbb{C}$ not isomorphic to an algebraic closure of $\mathbb{Q}(t)$?
:::
