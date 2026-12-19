---
title: Alternating tensors
---

A differential form takes tangent vectors and returns a number, as a covector field does. A $2$-form takes two vectors, and it changes sign when they swap. The first picture is the plane. For two vectors $u = (u^1, u^2)$ and $v = (v^1, v^2)$ put
$$ (dx \wedge dy)(u, v) = u^1 v^2 - u^2 v^1 = \det \begin{pmatrix} u^1 & v^1 \\ u^2 & v^2 \end{pmatrix} . $$
This is the area of the parallelogram of $u$ and $v$, with the sign $+$ when the turn from $u$ to $v$ is counterclockwise. For $u = (2, 0.5)$ and $v = (0.5, 1.5)$ the value is $2 \cdot 1.5 - 0.5 \cdot 0.5 = 2.75$, and for the swapped pair it is $-2.75$, as @fig:dfm-wedge shows. This section studies such functions on one vector space. The next section puts one at each point of a manifold.

::: figure fig:dfm-wedge {fig=g4-dfm-wedge width=1.0}
The $2$-form $dx \wedge dy$ as a signed area. (a) The vectors $u = (2, 0.5)$ and $v = (0.5, 1.5)$ of the plane and their parallelogram. The value $(dx \wedge dy)(u, v) = 2.75$ is its area, with the sign $+$ since the turn from $u$ to $v$ is counterclockwise. (b) The vectors $u = (1.6, 0.3, 0.8)$ and $v = (0.4, 1.2, 1.0)$ of $\mathbb{R}^3$, their parallelogram, and its shadow in the $(x, y)$-plane. The value $(dx \wedge dy)(u, v) = 1.8$ is the signed area of the shadow, not the area $\lvert u \times v \rvert \approx 2.305$ of the parallelogram.
:::

## Alternating tensors on a vector space

Let $V$ be a real vector space of dimension $n$. Chapter 7 wrote $T^k(V^*)$ for the space of the covariant $k$-tensors on $V$, the $k$-linear maps $V^k \to \mathbb{R}$ (@def:tlie-tensor-field). The area of a parallelogram is one of them, with an extra property.

::: definition def:dfm-alternating-tensor (Alternating tensor)
A covariant $k$-tensor $\alpha$ on $V$ is an **alternating tensor** when it changes sign each time two of its arguments are swapped:
$$ \alpha(v_1, \dots, v_i, \dots, v_j, \dots, v_k) = -\alpha(v_1, \dots, v_j, \dots, v_i, \dots, v_k) . $$
The alternating $k$-tensors form a subspace $\Lambda^k(V^*)$ of $T^k(V^*)$. We set $\Lambda^0(V^*) = \mathbb{R}$, and $\Lambda^1(V^*) = V^*$, since the condition is empty for $k = 1$.
:::

An alternating tensor is an alternating map in the sense of A2 (@def:wedge-alternating): it is $0$ when two arguments are equal. Indeed, if $v_i = v_j$, then the swap gives $\alpha = -\alpha$. Conversely, expand $\alpha(\dots, v + w, \dots, v + w, \dots) = 0$ to get the sign rule. For a permutation $\sigma$ of $\{1, \dots, k\}$, a product of swaps gives
$$ \alpha(v_{\sigma(1)}, \dots, v_{\sigma(k)}) = \operatorname{sgn}(\sigma) \, \alpha(v_1, \dots, v_k) . $$ {#eq:dfm-alt-permutation}
An alternating tensor vanishes on dependent vectors. After a reordering, $v_k = \sum_{i<k} c_i v_i$; then linearity in the last slot gives a sum of terms with a repeated argument. So $\Lambda^k(V^*) = 0$ for $k > n$.

The determinant is the first example. On $V = \mathbb{R}^n$, $\det(v_1, \dots, v_n)$ of the matrix with the columns $v_j$ is an alternating $n$-tensor. The dot product of $\mathbb{R}^n$ is a $2$-tensor that is not alternating, since $u \cdot u > 0$ for $u \ne 0$.

## The wedge product of covectors

Covectors give alternating tensors through determinants. For covectors $\omega^1, \dots, \omega^k$ in $V^*$ define
$$ (\omega^1 \wedge \dots \wedge \omega^k)(v_1, \dots, v_k) = \det \big( \omega^i(v_j) \big)_{i, j = 1}^{k} . $$ {#eq:dfm-wedge-det}
The determinant is linear in each column and changes sign when two columns swap, so this is an alternating $k$-tensor. It is also linear in each $\omega^i$ and alternating in the covectors, since these are the rows. For two covectors,
$$ (\omega \wedge \eta)(u, v) = \omega(u) \, \eta(v) - \omega(v) \, \eta(u) . $$
With $\omega = dx$ and $\eta = dy$ on $\mathbb{R}^2$ this is the signed area of the opening.

The wedge extends to alternating tensors of any degrees. For $\alpha \in \Lambda^k(V^*)$ and $\beta \in \Lambda^l(V^*)$, the tensor $\alpha \wedge \beta$ is the $(k + l)$-tensor
$$ (\alpha \wedge \beta)(v_1, \dots, v_{k+l}) = \frac{1}{k! \, l!} \sum_{\sigma} \operatorname{sgn}(\sigma) \, \alpha(v_{\sigma(1)}, \dots, v_{\sigma(k)}) \, \beta(v_{\sigma(k+1)}, \dots, v_{\sigma(k+l)}) , $$ {#eq:dfm-wedge}
where $\sigma$ runs over the permutations of $\{1, \dots, k + l\}$. A swap of two arguments permutes the terms and changes the sign of each, so $\alpha \wedge \beta$ is alternating. The factor $1/(k! \, l!)$ removes the repeats: the permutations that only reorder the first $k$ or the last $l$ slots give the same term. For $\alpha \in \Lambda^0(V^*) = \mathbb{R}$ the wedge is the product with a number.

The wedge @eq:dfm-wedge agrees with @eq:dfm-wedge-det. For two covectors, the sum has two terms, $\sigma = \mathrm{id}$ and the swap, with the factor $1$. For $k$ covectors, an induction on $k$ with @eq:dfm-wedge shows that the product is the sum of $\operatorname{sgn}(\sigma) \, \omega^1(v_{\sigma(1)}) \cdots \omega^k(v_{\sigma(k)})$ over all $\sigma$. This sum is the determinant. The wedge obeys the rules of N2 (@prop:df-wedge-rules) and of A2 (@prop:wedge-product-rules).

For $\alpha \in \Lambda^k(V^*)$, $\beta \in \Lambda^l(V^*)$ and $\gamma \in \Lambda^m(V^*)$:

1. $\alpha \wedge \beta$ is bilinear in $\alpha$ and $\beta$.
2. $(\alpha \wedge \beta) \wedge \gamma = \alpha \wedge (\beta \wedge \gamma)$.
3. $\beta \wedge \alpha = (-1)^{kl} \, \alpha \wedge \beta$. In particular $\omega \wedge \omega = 0$ for a covector $\omega$.

Rule 1 is clear from @eq:dfm-wedge. For rule 2, both sides are $1/(k! \, l! \, m!)$ times the sum over the permutations of $k + l + m$ slots, by a regrouping of the sums. For rule 3, the permutation that moves the last $l$ slots in front of the first $k$ is a product of $kl$ swaps. The rule $\omega \wedge \omega = 0$ holds for every $\omega$ of odd degree, but it can fail in even degree. On $\mathbb{R}^4$,
$$ (dx^1 \wedge dx^2 + dx^3 \wedge dx^4) \wedge (dx^1 \wedge dx^2 + dx^3 \wedge dx^4) = 2 \, dx^1 \wedge dx^2 \wedge dx^3 \wedge dx^4 , $$ {#eq:dfm-square}
since the two cross terms are equal by rule 3, and the squares $dx^1 \wedge dx^2 \wedge dx^1 \wedge dx^2$ have a repeated factor.

## A basis of increasing indices

Let $e_1, \dots, e_n$ be a basis of $V$, with the dual basis $\varepsilon^1, \dots, \varepsilon^n$ of $V^*$. For an increasing index set $I = (i_1 < \dots < i_k)$ write
$$ \varepsilon^I = \varepsilon^{i_1} \wedge \dots \wedge \varepsilon^{i_k} . $$
By @eq:dfm-wedge-det, $\varepsilon^I(e_{j_1}, \dots, e_{j_k})$ is $1$ for $(j_1, \dots, j_k) = I$, and $0$ for every other increasing tuple $J$, since then some row of the matrix $\big( \varepsilon^{i_a}(e_{j_b}) \big)$ is $0$.

::: proposition prop:dfm-wedge-basis (A basis of the alternating tensors)
The tensors $\varepsilon^I$, for the increasing $k$-tuples $I$ of $\{1, \dots, n\}$, form a basis of $\Lambda^k(V^*)$. Each $\alpha \in \Lambda^k(V^*)$ is
$$ \alpha = \sum_{I} \alpha(e_{i_1}, \dots, e_{i_k}) \, \varepsilon^I , $$ {#eq:dfm-basis-expansion}
so $\dim \Lambda^k(V^*) = \binom{n}{k}$. For $k = n$ there is one basis element, and $\varepsilon^1 \wedge \dots \wedge \varepsilon^n (v_1, \dots, v_n)$ is the determinant of the matrix of the coordinates of $v_1, \dots, v_n$.
:::

::: proof
Let $\beta$ be the right side of @eq:dfm-basis-expansion. Then $\beta$ and $\alpha$ agree on each increasing tuple of basis vectors, by the values of $\varepsilon^I$ above. By @eq:dfm-alt-permutation they agree on each tuple of distinct basis vectors, and both are $0$ on tuples with a repeat. Two $k$-linear maps that agree on all tuples of basis vectors are equal, so $\alpha = \beta$, and the $\varepsilon^I$ span. If $\sum_I c_I \varepsilon^I = 0$, evaluate it on $(e_{j_1}, \dots, e_{j_k})$ for an increasing $J$. This gives $c_J = 0$, so the $\varepsilon^I$ are independent. For $k = n$, @eq:dfm-wedge-det gives the determinant of the matrix $\big( \varepsilon^i(v_j) \big)$ of the coordinates.
:::

In the coordinates $x^1, \dots, x^n$ of $\mathbb{R}^n$ we write $dx^i$ for the dual basis, as in Chapter 7, and $dx^I$ for $\varepsilon^I$. Then $dx^I(v_1, \dots, v_k)$ is the minor of the matrix $(v_1 \cdots v_k)$ on the rows $I$. A wedge of $dx^i$ in any order is $0$ or $\pm dx^I$: sort the indices and count the swaps. For example $dx^3 \wedge dx^1 \wedge dx^2 = dx^1 \wedge dx^2 \wedge dx^3$, a cyclic shift of three factors.

::: example ex:dfm-oriented-plane (A $2$-form on $\mathbb{R}^3$ as an oriented plane)
By @prop:dfm-wedge-basis, a $2$-form on $\mathbb{R}^3$ is $\alpha = a \, dy \wedge dz + b \, dz \wedge dx + c \, dx \wedge dy$, with three numbers. Its value on $u$ and $v$ is
$$ \alpha(u, v) = a (u^2 v^3 - u^3 v^2) + b (u^3 v^1 - u^1 v^3) + c (u^1 v^2 - u^2 v^1) = \mathbf{n} \cdot (u \times v) , \qquad \mathbf{n} = (a, b, c) . $$
So $\alpha$ is the flux of the vector $\mathbf{n}$ through the parallelogram of $u$ and $v$. For $\mathbf{n} \ne 0$ it is the signed area of the shadow of the parallelogram on the plane $\mathbf{n}^\perp$, times $\lvert \mathbf{n} \rvert$. We may draw $\alpha$ as the plane $\mathbf{n}^\perp$ with a sense of turning, the one that is counterclockwise seen from the tip of $\mathbf{n}$, and the scale $\lvert \mathbf{n} \rvert$. For $\alpha = dx \wedge dy$, $\mathbf{n} = (0, 0, 1)$, and panel (b) of @fig:dfm-wedge shows the shadow on the $(x, y)$-plane. For the vectors there, $u \times v = (-0.66, -1.28, 1.8)$. So $(dy \wedge dz)(u, v) = -0.66$, $(dz \wedge dx)(u, v) = -1.28$ and $(dx \wedge dy)(u, v) = 1.8$. The area of the parallelogram is $\sqrt{0.66^2 + 1.28^2 + 1.8^2} \approx 2.305$.
:::

In $\mathbb{R}^4$ this picture fails. The form @eq:dfm-square is not a wedge $\omega \wedge \eta$ of two covectors, since $(\omega \wedge \eta) \wedge (\omega \wedge \eta) = 0$ by rule 3, while @eq:dfm-square is not $0$.

## The interior product

A vector $v$ turns a $k$-tensor into a $(k - 1)$-tensor: put $v$ into the first slot.

::: definition def:dfm-interior-product (Interior product)
For $v \in V$ and $\alpha \in \Lambda^k(V^*)$ with $k \ge 1$, the **interior product** of $v$ and $\alpha$ is the alternating $(k - 1)$-tensor
$$ (i_v \alpha)(v_1, \dots, v_{k-1}) = \alpha(v, v_1, \dots, v_{k-1}) . $$
For $k = 0$ we set $i_v \alpha = 0$.
:::

For covectors, expand the determinant @eq:dfm-wedge-det along its first column:
$$ i_v (\omega^1 \wedge \dots \wedge \omega^k) = \sum_{r=1}^k (-1)^{r-1} \, \omega^r(v) \, \omega^1 \wedge \dots \wedge \widehat{\omega^r} \wedge \dots \wedge \omega^k , $$ {#eq:dfm-interior-covectors}
where the hat marks a factor that is left out. On $\mathbb{R}^3$ with $v = e_1$ this gives $i_{e_1}(dx \wedge dy \wedge dz) = dy \wedge dz$, and $i_{e_2}(dx \wedge dy \wedge dz) = -dx \wedge dz = dz \wedge dx$. For a general $v$, $i_v(dx \wedge dy \wedge dz) = v^1 \, dy \wedge dz + v^2 \, dz \wedge dx + v^3 \, dx \wedge dy$, the $2$-form whose vector in @ex:dfm-oriented-plane is $v$.

The interior product has two rules. First, $i_v i_v \alpha = 0$, since $\alpha(v, v, \dots) = 0$. Second, $i_v$ is an antiderivation: for $\alpha \in \Lambda^k(V^*)$ and $\beta \in \Lambda^l(V^*)$,
$$ i_v(\alpha \wedge \beta) = (i_v \alpha) \wedge \beta + (-1)^k \, \alpha \wedge (i_v \beta) . $$ {#eq:dfm-interior-antiderivation}
Both sides are bilinear in $\alpha$ and $\beta$, so it suffices to take $\alpha$ and $\beta$ wedges of covectors, by @prop:dfm-wedge-basis. Then @eq:dfm-interior-covectors splits its sum into the first $k$ factors and the last $l$. The terms of the last $l$ get the extra sign $(-1)^k$, since their place in the list is shifted by $k$.

## Alternating tensors by computer

A form on $\mathbb{R}^n$ whose coefficients are polynomials has an exact representation in a program. An increasing index set $I \subseteq \{1, \dots, n\}$ is a bit mask, bit $i - 1$ for $dx^i$. A form is a map from masks to polynomials. Only the sign of a wedge $dx^I \wedge dx^J$ takes work.

::: algorithm alg:dfm-exterior-algebra (The exterior algebra of polynomial forms)
Input: forms $\alpha = \sum_I a_I \, dx^I$ and $\beta = \sum_J b_J \, dx^J$ on $\mathbb{R}^n$ with polynomial coefficients, stored as maps from bit masks to polynomials; a polynomial map $F \colon \mathbb{R}^m \to \mathbb{R}^n$; a point and vectors.

1. For each pair $(I, J)$ with $I \cap J = \emptyset$, the sign of $dx^I \wedge dx^J = \pm dx^{I \cup J}$ is $(-1)^N$, where $N$ counts the pairs $i \in I$, $j \in J$ with $i > j$. For each $j \in J$, count the bits of $I$ above $j$.
2. The wedge $\alpha \wedge \beta$ adds $\pm a_I b_J$ to the coefficient of $I \cup J$, for each such pair.
3. The pullback $F^* \alpha$ replaces each term $a_I \, dx^{i_1} \wedge \dots \wedge dx^{i_k}$ by $(a_I \circ F) \, dF^{i_1} \wedge \dots \wedge dF^{i_k}$, with $dF^i = \sum_j (\partial F^i / \partial y^j) \, dy^j$, by step 2.
4. The value of $\alpha$ at a point $x$ on vectors $v_1, \dots, v_k$ is $\sum_I a_I(x) \det(v_j^{i})_{i \in I}$, a sum of minors, each by the sum over permutations with their signs.

Output: $\alpha \wedge \beta$, $F^* \alpha$, and the value $\alpha_x(v_1, \dots, v_k)$.
:::

```go file=examples/G4/forms/forms.go region=algebra
// Form is a k-form on R^n with polynomial coefficients. The key of a term is the increasing index set I as a bit
// mask, bit i for dx_{i+1}, and its value is the coefficient of dx^I.
type Form struct {
    N, K int
    C    map[uint32]Poly
}

// NewForm returns the zero k-form on R^n.
func NewForm(n, k int) Form { return Form{N: n, K: k, C: map[uint32]Poly{}} }

// Fn returns the 0-form f.
func Fn(n int, f Poly) Form { return NewForm(n, 0).Plus(0, f) }

// Plus adds the term f dx^I, with I given as a bit mask, and returns the form.
func (w Form) Plus(I uint32, f Poly) Form {
    g := w.C[I].Add(f)
    if len(g) == 0 {
        delete(w.C, I)
    } else {
        w.C[I] = g
    }
    return w
}

// Sign returns the sign of the permutation p of 0, ..., len(p)-1: +1 for an even and -1 for an odd count of
// inversions.
func Sign(p []int) int {
    s := 1
    for i := range p {
        for j := i + 1; j < len(p); j++ {
            if p[i] > p[j] {
                s = -s
            }
        }
    }
    return s
}

// wedgeSign returns the sign of dx^I ∧ dx^J = sign dx^{I∪J}, which is 0 when I and J meet. It is the sign of the
// shuffle that sorts the indices of I followed by those of J, (-1) to the count of pairs i in I, j in J with i > j.
func wedgeSign(I, J uint32) int {
    if I&J != 0 {
        return 0
    }
    s := 1
    for j := J; j != 0; j &= j - 1 {
        low := uint32(1)<<bits.TrailingZeros32(j) - 1
        if bits.OnesCount32(I&^low&^(low+1))%2 == 1 {
            s = -s
        }
    }
    return s
}

// Add returns w + v, two forms of one degree.
func (w Form) Add(v Form) Form {
    out := NewForm(w.N, w.K)
    for I, f := range w.C {
        out.Plus(I, f)
    }
    for I, f := range v.C {
        out.Plus(I, f)
    }
    return out
}

// Wedge returns w ∧ v: the products of the coefficients times dx^I ∧ dx^J = ± dx^{I∪J}.
func (w Form) Wedge(v Form) Form {
    out := NewForm(w.N, w.K+v.K)
    for I, f := range w.C {
        for J, g := range v.C {
            if s := wedgeSign(I, J); s != 0 {
                out.Plus(I|J, f.Mul(g).Scale(int64(s)))
            }
        }
    }
    return out
}

// Pullback returns F^*w for the polynomial map F: R^m -> R^n with the components F[0], ..., F[n-1]: each term
// f dx^I becomes (f∘F) dF^{i_1} ∧ ... ∧ dF^{i_k}, with dF^i = sum_j (∂F^i/∂y^j) dy^j.
func (w Form) Pullback(F []Poly, m int) Form {
    out := NewForm(m, w.K)
    for I, f := range w.C {
        term := Fn(m, f.Compose(F))
        for i := 0; i < w.N; i++ {
            if I&(1<<i) != 0 {
                term = term.Wedge(Diff(m, F[i]))
            }
        }
        out = out.Add(term)
    }
    return out
}

// Value returns w_x(v_1, ..., v_k) = sum_I f_I(x) det(v_j^{i}) with i in I, the rows of I of the vectors v_j.
func (w Form) Value(x []float64, v [][]float64) float64 {
    s := 0.0
    for I, f := range w.C {
        var rows []int
        for i := 0; i < w.N; i++ {
            if I&(1<<i) != 0 {
                rows = append(rows, i)
            }
        }
        s += f.Eval(x) * minor(rows, v)
    }
    return s
}

// minor returns the determinant of the k x k matrix (v_j^{rows[a]}), by the sum over permutations.
func minor(rows []int, v [][]float64) float64 {
    k := len(rows)
    perm := make([]int, k)
    for i := range perm {
        perm[i] = i
    }
    s := 0.0
    var walk func(a int)
    walk = func(a int) {
        if a == k {
            t := float64(Sign(perm))
            for j := 0; j < k; j++ {
                t *= v[j][rows[perm[j]]]
            }
            s += t
            return
        }
        for b := a; b < k; b++ {
            perm[a], perm[b] = perm[b], perm[a]
            walk(a + 1)
            perm[a], perm[b] = perm[b], perm[a]
        }
    }
    walk(0)
    return s
}
```

The tests of the package check the rules of this section exactly, on polynomials with integer coefficients. The value of $dx \wedge dy$ on the vectors of @fig:dfm-wedge is $2.75$, and $-2.75$ for the swapped pair. On $30$ random triples of forms on $\mathbb{R}^4$ the wedge is associative and satisfies rule 3. The square @eq:dfm-square comes out as $2 \, dx^1 \wedge dx^2 \wedge dx^3 \wedge dx^4$, and on $20$ random pairs the interior product satisfies @eq:dfm-interior-antiderivation and $i_v i_v = 0$.

## The exterior power of A2 {#sec:dfm-alternating-link-a2 link=A2}

A2 built the [[exterior-power|exterior power]] $\Lambda^k V$ of a vector space by a universal property (@def:wedge-exterior-power): each [[alternating-map|alternating map]] $f \colon V^k \to W$ factors through a unique linear map $\Lambda^k V \to W$. With $W = \mathbb{R}$, this says that the alternating $k$-tensors on $V$ are the linear forms on $\Lambda^k V$, so $\Lambda^k(V^*) \cong (\Lambda^k V)^*$. A2 also showed that the elements $e_S$ form a basis of $\Lambda^k V$ (@thm:wedge-basis). The basis $\varepsilon^I$ of @prop:dfm-wedge-basis is its dual basis, since $\varepsilon^I(e_{j_1}, \dots, e_{j_k})$ is $1$ for $J = I$ and $0$ otherwise.

There is a second view. The pairing $\langle \omega^1 \wedge \dots \wedge \omega^k , v_1 \wedge \dots \wedge v_k \rangle = \det(\omega^i(v_j))$ identifies $\Lambda^k(V^*)$ with $\Lambda^k$ of the space $V^*$, and then the [[exterior-product|exterior product]] of A2 (@def:wedge-exterior-product) on $\Lambda(V^*)$ is the wedge @eq:dfm-wedge-det. A2 found the determinant as the action of an operator on the top power $\Lambda^n V$ (@thm:wedge-det-top). On the dual side, a linear map $T \colon V \to V$ acts on $\Lambda^n(V^*)$ by $\alpha \mapsto \alpha(T \cdot, \dots, T \cdot)$, and this is multiplication by $\det T$. @sec:dfm-pullback uses this rule for maps of manifolds.

::: check chk:dfm-alternating
1. Compute $(dx \wedge dy)(u, v)$ and $(dy \wedge dx)(u, v)$ for $u = (1, 2)$ and $v = (3, 1)$. Is the turn from $u$ to $v$ counterclockwise?
2. Write $\alpha = dx \wedge dy + 2 \, dy \wedge dz$ on $\mathbb{R}^3$ as $\mathbf{n} \cdot (u \times v)$. For which vectors $u$ is $i_u \alpha = 0$?
3. What is the dimension of $\Lambda^2(V^*)$ for $\dim V = 4$, and of $\Lambda^5(V^*)$?
:::
