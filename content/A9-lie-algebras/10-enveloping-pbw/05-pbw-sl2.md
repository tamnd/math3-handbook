---
title: Computing in U(sl2)
---

## Rewriting

We order the basis of $\mathfrak{sl}_2$ by $f < h < e$. The PBW basis of $U(\mathfrak{sl}_2)$ consists of the monomials $f^ah^be^c$. To write a word in this basis, we remove one wrong neighbour pair after the other with the rules
$$ hf = fh - 2f, \qquad ef = fe + h, \qquad eh = he - 2e . $$ {#eq:pbw-sl2-rules}

::: example ex:pbw-reorder (Two words)
The word $ef^2$ needs three swaps:
$$ ef^2 = (fe + h)f = f(ef) + hf = f(fe + h) + fh - 2f = f^2e + 2fh - 2f . $$ {#eq:pbw-eff}
This is the case $k = 2$ of $[e, f^k] = kf^{k-1}(h - k + 1)$. @fig:pbw-reordering shows the steps as a tree. For the word $e^2f$,
$$ e^2f = e(fe + h) = (fe + h)e + he - 2e = fe^2 + 2he - 2e . $$ {#eq:pbw-eef}
:::

::: figure fig:pbw-reordering {fig=a9-pbw-reordering width=0.9}
The word $ef^2$ is rewritten with the rules @eq:pbw-sl2-rules. Each word with a wrong pair, which is underlined, has two children: the swapped word, and the word with the bracket in the place of the pair. The shaded leaves are ordered, and their sum is $f^2e + 2fh - 2f$.
:::

::: algorithm alg:pbw-rewrite (Rewriting into a PBW basis)
Input: a Lie algebra with an ordered basis $x_1, \dots, x_d$ and its structure constants, and a combination $u$ of words. Output: the coefficients of $u$ in the PBW basis.

1. Take a word $w$ of $u$ with the coefficient $a$ out of $u$. If no word is left, stop.
2. If $w$ is ordered, add $a$ to the coefficient of $w$ in the result, and go to step 1.
3. Otherwise $w = vx_ix_jv'$ with $i > j$. Add $a \cdot vx_jx_iv'$ and $a \cdot v[x_i, x_j]v'$ to $u$, and go to step 1.
:::

The algorithm stops: in step 3 one new word has the same length and one inversion less, and the others are shorter. Each step replaces a word by an element that is equal in $U(L)$. By @thm:pbw-theorem the result does not depend on the choices of $w$ and of the wrong pair.

```go file=examples/A9/pbw/pbw.go region=rewrite
for len(u) > 0 {
    for w, a := range u {
        delete(u, w)
        i := descent(w) // the first i with w[i] > w[i+1], or -1
        if i < 0 {
            out.add(w, a)
            continue
        }
        x, y := w[i], w[i+1]
        u.add(w[:i]+string([]byte{y, x})+w[i+2:], a) // the swap
        for l, b := range c[x][y] {                  // the bracket
            if b.Sign() != 0 {
                v := w[:i] + string([]byte{byte(l)}) + w[i+2:]
                u.add(v, new(big.Rat).Mul(a, b))
            }
        }
    }
}
return out
```

## Weights

The map $\operatorname{ad} h$, $u \mapsto hu - uh$, is defined on all of $U(\mathfrak{sl}_2)$. It satisfies the product rule $[h, uv] = [h, u]v + u[h, v]$. From $[h, f] = -2f$, $[h, h] = 0$ and $[h, e] = 2e$ we get
$$ [h, f^ah^be^c] = 2(c - a)\, f^ah^be^c . $$ {#eq:pbw-weight}
So the PBW basis consists of eigenvectors of $\operatorname{ad} h$. We call $2(c - a)$ the weight of the monomial (@fig:pbw-weights). An element of $U(\mathfrak{sl}_2)$ over $\mathbb{C}$ commutes with $h$ exactly when it is a combination of the monomials with $a = c$.

::: figure fig:pbw-weights {fig=a9-pbw-weights width=0.9}
The $20$ monomials of degree at most $3$ by their weight under $\operatorname{ad} h$. The column of weight $0$ is shaded. The central elements are combinations of monomials of this kind.
:::

## The center

In this part $k = \mathbb{C}$. Let
$$ c = ef + fe + \tfrac12 h^2 = 2fe + h + \tfrac12 h^2 \in U(\mathfrak{sl}_2) . $$ {#eq:pbw-c}

::: proposition prop:pbw-center-sl2 (The center of $U(\mathfrak{sl}_2)$) {lean="none: needs the PBW theorem and the Casimir element, which Mathlib does not have"}
Over $\mathbb{C}$ the center of $U(\mathfrak{sl}_2)$ is $\mathbb{C}[c]$, and the powers $1, c, c^2, \dots$ are linearly independent.
:::

The letter $c$ keeps its meaning as an exponent in $f^ah^be^c$; the element $c$ never stands in an exponent. We use three facts of Chapter 2. The module $V(m)$ has a basis $v_0, \dots, v_m$, on which $e$, $h$, $f$ act by @eq:sltw-action with $\lambda = m$. For every $\lambda \in \mathbb{C}$ the same formulas define a module on the space with the basis $v_0, v_1, v_2, \dots$ (@prop:sltw-infinite). We call it $M(\lambda)$ here. And $c$ acts on $V(m)$ by the scalar $\tfrac12m(m + 2)$ (@prop:sltw-c-scalar).

::: proof
*The powers of $c$ are central.* The module $V = U(\mathfrak{sl}_2)$ with left multiplication and @prop:sltw-c-central give $c(xu) = x(cu)$ for $x \in \mathfrak{sl}_2$ and $u \in U(\mathfrak{sl}_2)$. For $u = 1$ this is $cx = xc$. So $c$ commutes with the generators, and it is central. So $\mathbb{C}[c]$ lies in the center.

*A central element gives a polynomial.* Let $z$ be central. It commutes with $h$, so by @eq:pbw-weight
$$ z = \sum_{a \ge 0} f^a g_a(h) e^a $$ {#eq:pbw-weight-zero}
with polynomials $g_a$, only finitely many of them not $0$. In $M(\lambda)$ we have $ev_0 = 0$ and $hv_0 = \lambda v_0$, so $zv_0 = g_0(\lambda)v_0$. Since $z$ commutes with $f$ and $v_i = f^iv_0/i!$, $z$ acts on all of $M(\lambda)$ by the scalar $g_0(\lambda)$. The same holds on $V(m)$ with $\lambda = m$.

*The symmetry of $g_0$.* Let $m \ge 0$ be an integer. In $M(m)$ the vector $w = v_{m+1}$ satisfies $ew = (m - (m + 1) + 1)v_m = 0$ and $hw = (m - 2(m + 1))w = (-m - 2)w$. So $zw = g_0(-m - 2)w$. But $z$ acts on $M(m)$ by $g_0(m)$, and $w \neq 0$. So $g_0(m) = g_0(-m - 2)$. Put $q(t) = g_0(t - 1)$. Then $q(t) = q(-t)$ for $t = 1, 2, 3, \dots$ A polynomial with infinitely many zeros is $0$, so $q(t) = q(-t)$ for all $t$, and $q$ is a polynomial in $t^2$. So $g_0(\lambda)$ is a polynomial in $(\lambda + 1)^2 = 2 \cdot \tfrac12\lambda(\lambda + 2) + 1$. So $g_0(\lambda) = P(\tfrac12\lambda(\lambda + 2))$ for a polynomial $P$.

*The difference is $0$.* Let $y = z - P(c)$. It is central, and it acts on each $V(m)$ by $g_0(m) - P(\tfrac12m(m + 2)) = 0$. Suppose $y \neq 0$, and write $y = \sum_a f^ag_a(h)e^a$ with new polynomials $g_a$. Let $a$ be the smallest index with $g_a \neq 0$. For $m \ge a$ apply $y$ to $v_a \in V(m)$. The terms with $e^{a'}$, $a' > a$, give $0$. By @eq:sltw-action, $e^av_a = m(m - 1) \cdots (m - a + 1)v_0$, which is not $0$. And $f^av_0 = a!\,v_a$. So $0 = yv_a$ is a nonzero multiple of $g_a(m)v_a$, and $g_a(m) = 0$ for all integers $m \ge a$. Then $g_a = 0$, a contradiction. So $z = P(c)$.

*Independence.* If $P(c) = 0$ for a polynomial $P$, then $P(\tfrac12m(m + 2)) = 0$ for all $m \ge 0$. So $P = 0$.
:::

@exr:pbw-center-sl2 finds the center again with leading terms.

## Modules of finite dimension

An algebra of infinite dimension may have no modules of finite dimension except $0$. The Weyl algebra $A_1(k)$ in characteristic $0$ is an example (@prop:lmod-weyl-no-finite). Its relation $\partial x - x\partial = 1$ looks like the rules @eq:pbw-sl2-rules, and by @ex:pbw-weyl-graded its graded algebra is a polynomial ring too. But the trace of a commutator is $0$, and the trace of $1$ is the dimension. In $U(\mathfrak{sl}_2)$ no commutator is a nonzero scalar: the homomorphism $\varepsilon$ of @ex:pbw-counit sends every commutator to $0$. Over $\mathbb{C}$ there is one irreducible module $V(m)$ in each dimension $m + 1 \ge 1$ (@thm:sltw-classification). The graded algebra does not see this difference (@fig:pbw-weyl-compare).

::: figure fig:pbw-weyl-compare {fig=a9-pbw-weyl-compare width=0.9}
Two algebras in characteristic $0$, with a polynomial ring as the graded algebra. $U(\mathfrak{sl}_2)$ over $\mathbb{C}$ has one irreducible module of each dimension $1, 2, 3, \dots$ The Weyl algebra has no nonzero module of finite dimension.
:::

::: check chk:pbw-sl2
1. Write $h^2f$ and $eh^2$ in the PBW basis for $f < h < e$.
2. Which scalar does $c^2 - 4c$ act by on $V(2)$? Is $c^2 - 4c = 0$ in $U(\mathfrak{sl}_2)$?
3. Find an element of $U(\mathfrak{sl}_2)$ that commutes with $h$ and is not central.
:::
