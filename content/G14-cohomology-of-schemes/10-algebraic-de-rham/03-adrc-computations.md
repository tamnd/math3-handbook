---
title: Computations
---

## Lines without points

::: example ex:adrc-line (The line without points)
Let $k$ have characteristic $0$, and let $X = \mathbb{A}^1 \smallsetminus \{a_1, \dots, a_r\}$ with different $a_i \in k$ and $r \geq 0$. By partial fractions the functions on $X$ have the basis $z^m$ with $m \geq 0$ and $(z - a_i)^{-j}$ with $j \geq 1$. Each of them, times $dz$, has an integral, except $(z - a_i)^{-1}$. No differential of a function contains a term $(z - a_i)^{-1}\,dz$. By @prop:adrc-cech
$$ H^0_{\mathrm{dR}}(X/k) = k , \qquad H^1_{\mathrm{dR}}(X/k) = \bigoplus_{i=1}^r k \cdot \Bigl[\frac{dz}{z - a_i}\Bigr] . $$ {#eq:adrc-line}
So $\mathbb{A}^1$ has only $H^0_{\mathrm{dR}} = k$, and $\mathbb{G}_m$ has two groups of dimension $1$. The first Betti number of a plane without $r$ points is $r$ too.
:::

In characteristic $\ell > 0$ we have $d(z^{\ell m}) = 0$. So $H^0_{\mathrm{dR}}(\mathbb{A}^1/k) = k[z^\ell]$, and $H^1_{\mathrm{dR}}(\mathbb{A}^1/k)$ has the basis $z^{\ell m-1}\,dz$ with $m \geq 1$. Both have infinite dimension.

## Homotopy

A product with a line does not change the topology. The next statement is the algebraic form of this fact.

::: proposition prop:adrc-homotopy (Homotopy) {lean="none: the statement uses the complex of the sheaves of forms on a scheme, which Mathlib does not have"}
Let $k$ have characteristic $0$, and let $X$ be smooth over $k$. The projection $\pi : X \times \mathbb{A}^1 \to X$ induces isomorphisms $H^n_{\mathrm{dR}}(X/k) \cong H^n_{\mathrm{dR}}(X \times \mathbb{A}^1/k)$ for all $n$. For every $a \in k$ the inverse is the pullback along $x \mapsto (x, a)$.
:::

::: proof
*Affine pieces.* Let $X = \operatorname{Spec} B$ and let $t$ be the coordinate of $\mathbb{A}^1$. Then $\Omega_{B[t]/k} = \Omega_{B/k}[t] \oplus B[t]\,dt$. So a form of degree $p$ on $X \times \mathbb{A}^1$ is a sum of terms $t^m\alpha$ and $t^m\,dt \wedge \beta$ in exactly one way, with $m \geq 0$ and forms $\alpha$, $\beta$ on $X$ of the degrees $p$ and $p - 1$. We integrate along the line:
$$ h(t^m\alpha) = 0 , \qquad h(t^m\,dt \wedge \beta) = \frac{t^{m+1}}{m+1}\,\beta . $$ {#eq:adrc-homotopy}
The denominators are the only place where we need characteristic $0$. Let $e$ be the map that puts $t = 0$ and $dt = 0$. We claim $dh + hd = 1 - e$. For $\alpha$ this is trivial. For $t^m\alpha$ with $m \geq 1$ we have $hd(t^m\alpha) = h(mt^{m-1}\,dt \wedge \alpha) = t^m\alpha$. Finally
$$ dh(t^m\,dt \wedge \beta) = t^m\,dt \wedge \beta + \frac{t^{m+1}}{m+1}\,d\beta , \qquad hd(t^m\,dt \wedge \beta) = h(-t^m\,dt \wedge d\beta) = -\frac{t^{m+1}}{m+1}\,d\beta . $$
So the inclusion $\Omega^\bullet_{B/k} \to \Omega^\bullet_{B[t]/k}$ is a quasi-isomorphism.

*The general case.* Take a finite affine cover $(U_i)$ of $X$ and the cover $(U_i \times \mathbb{A}^1)$ of $X \times \mathbb{A}^1$. For fixed $q$ the map $\pi^\ast$ of the double complexes @eq:adrc-double is a finite product of the maps of the first step. So $\pi^\ast$ is a quasi-isomorphism on the total complexes (@cor:chcx-rows-qis). If $s(x) = (x, a)$, then $\pi \circ s = 1$, so $s^\ast\pi^\ast = 1$ and $s^\ast$ is the inverse.
:::

By induction $H^n_{\mathrm{dR}}(\mathbb{A}^m/k)$ is $k$ for $n = 0$ and $0$ for $n > 0$ in characteristic $0$. In characteristic $\ell$ the proposition fails already for a point $X$.

## Projective space

Let $\Omega^{\geq p}_X$ be the subcomplex of $\Omega^\bullet_X$ with the terms $\Omega^j_X$ for $j \geq p$, and $0$ in the lower degrees. There are short exact sequences of complexes
$$ 0 \to \Omega^{\geq p+1}_X \to \Omega^{\geq p}_X \to \Omega^p_X[-p] \to 0 , $$ {#eq:adrc-truncation}
where $\Omega^p_X[-p]$ is the sheaf $\Omega^p_X$ in degree $p$. We have $H^n(X, \Omega^p_X[-p]) = H^{n-p}(X, \Omega^p_X)$. So a long exact sequence goes from one step to the next.

::: theorem thm:adrc-projective-space (Projective space) {lean="none: the statement uses the complex of the sheaves of forms on a scheme, which Mathlib does not have"}
Let $k$ be any field and $n \geq 0$. Then
$$ \dim_k H^m_{\mathrm{dR}}(\mathbb{P}^n_k/k) = \begin{cases} 1 & \text{if } m \text{ is even and } 0 \leq m \leq 2n , \\ 0 & \text{otherwise.} \end{cases} $$ {#eq:adrc-projective-space}
:::

::: proof
For $n = 0$ the scheme is a point. Let $n \geq 1$ and $X = \mathbb{P}^n_k$. By Bott's formula (@thm:cpsp-bott) $H^q(X, \Omega^p_X)$ is $k$ for $q = p$ and $0$ for $q \neq p$. So $H^m(X, \Omega^p_X[-p])$ is $k$ for $m = 2p$ and $0$ otherwise.

We show by descending induction on $p$ that $H^m(X, \Omega^{\geq p}_X)$ has dimension $1$ for $m = 2p, 2p + 2, \dots, 2n$ and dimension $0$ for all other $m$. For $p = n + 1$ the complex is $0$. Let the claim hold for $p + 1$. The group $H^m(X, \Omega^{\geq p+1}_X)$ is $0$ for $m = 2p$ and $m = 2p + 1$. In the long exact sequence of @eq:adrc-truncation the third term is nonzero only for $m = 2p$. So $H^{2p}(X, \Omega^{\geq p}_X) \cong k$, and for $m \neq 2p$ we get $H^m(X, \Omega^{\geq p+1}_X) \cong H^m(X, \Omega^{\geq p}_X)$. The case $p = 0$ is the theorem.
:::

These are the Betti numbers of $\mathbb{P}^n(\mathbb{C})$. The infinite groups of $\mathbb{A}^1$ in characteristic $\ell$ are gone, because the projective scheme has finite cohomology for each $\Omega^p$.

## An elliptic curve

Let $k$ have a characteristic different from $2$. Let $E \subset \mathbb{P}^2$ be the curve $y^2 = x^3 + ax + b$, where $f = x^3 + ax + b$ has no multiple root in an algebraic closure of $k$. Then $E$ is smooth. The point $O$ at infinity is the only one outside $U_0 = E \smallsetminus \{O\}$. As second affine piece we take $U_1 = \{y \neq 0\}$, which contains $O$. On $U_1$ we have the functions $w = x/y$ and $v = 1/y$, and
$$ v = w^3 + awv^2 + bv^3 . $$ {#eq:adrc-at-infinity}
So $w$ is a local parameter at $O$, and $v = w^3 + aw^7 + \cdots$. This gives the expansions $y = w^{-3} + \cdots$ and $x = w^{-2} - aw^2 + \cdots$. The form
$$ \omega = \frac{dx}{y} = (-2 + \cdots)\,dw $$
is regular at $O$. By @cor:smo-hypersurface $\Omega^1_E \cong \mathcal{O}_E$, so $\omega$ is a basis of $H^0(E, \Omega^1_E)$. On $U_0$ it generates $\Omega^1_E$, and $dy = \frac{1}{2}f'(x)\,\omega$.

The form $x\omega$ is regular on $U_0$. At $O$ it has the expansion $(-2w^{-2} + \cdots)\,dw$ with a double pole. We remove the pole by an exact form. The function $x^2/y = w^{-1} + \cdots$ is regular on $U_0 \cap U_1$, and
$$ x\omega - 2\,d\Bigl(\frac{x^2}{y}\Bigr) = \Bigl(x - 4x + \frac{x^2(3x^2 + a)}{y^2}\Bigr)\omega = -(2aw^2 + 3bwv)\,\omega . $$ {#eq:adrc-second-kind}
For the last step replace $-3x$ by $-3xy^2/y^2$ and $y^2$ by $f$. The right side is regular on $U_1$. So by @eq:adrc-two-sets we have two cocycles for the cover $U_0$, $U_1$:
$$ [\omega] = (\omega, \omega; 0) , \qquad [\eta] = \Bigl(x\omega,\ -(2aw^2 + 3bwv)\,\omega;\ -\frac{2x^2}{y}\Bigr) . $$ {#eq:adrc-elliptic-basis}
This is the exact meaning of the words *the class of $x\,dx/y$*: a form with a pole at $O$, a correction near $O$, and the function between them.

::: proposition prop:adrc-elliptic (An elliptic curve) {lean="none: the statement uses the complex of the sheaves of forms on a scheme, which Mathlib does not have"}
Let $k$ have a characteristic different from $2$, and let $E$ be as above. Then $H^0_{\mathrm{dR}}(E/k)$, $H^1_{\mathrm{dR}}(E/k)$ and $H^2_{\mathrm{dR}}(E/k)$ have the dimensions $1$, $2$, $1$, and the classes $[\omega]$ and $[\eta]$ form a basis of $H^1_{\mathrm{dR}}(E/k)$.
:::

::: proof
For $p = 0$ the sequence @eq:adrc-truncation is $0 \to \Omega^1_E[-1] \to \Omega^\bullet_E \to \mathcal{O}_E \to 0$. It gives
$$ \begin{aligned} 0 &\to H^0_{\mathrm{dR}}(E/k) \to H^0(E, \mathcal{O}_E) \xrightarrow{d} H^0(E, \Omega^1_E) \to H^1_{\mathrm{dR}}(E/k) \\ &\xrightarrow{\ \varepsilon\ } H^1(E, \mathcal{O}_E) \xrightarrow{\delta} H^1(E, \Omega^1_E) \to H^2_{\mathrm{dR}}(E/k) \to 0 . \end{aligned} $$ {#eq:adrc-curve-sequence}
All four groups of sheaves have dimension $1$: $h^0(\mathcal{O}_E) = h^1(\mathcal{O}_E) = 1$ by @prop:cpsp-hypersurface with degree $3$ in $\mathbb{P}^2$, and $\Omega^1_E \cong \mathcal{O}_E$. The first map $d$ is $0$ on constants.

The map $\varepsilon$ sends a triple $(\alpha_0, \alpha_1; g)$ to the class of $g$. We claim that $g = -2x^2/y$ is not $0$ in $H^1(E, \mathcal{O}_E)$. Otherwise $g = f_1 - f_0$ with $f_i$ regular on $U_i$. Then $f_0$ has a pole of order exactly $1$ at $O$, because $g$ has one and $f_1$ has none; here we use $2 \neq 0$. But $f_0 \in k[x] \oplus k[x]y$, and $x^i$, $x^iy$ have poles of the orders $2i$ and $2i + 3$. These numbers are all different, and none is $1$. This is a contradiction.

So $\varepsilon([\eta]) \neq 0$ and $\varepsilon$ is onto. Hence $\delta = 0$, and @eq:adrc-curve-sequence gives all dimensions and the basis.
:::

The proof works in characteristic $3$ too, although $H^1_{\mathrm{dR}}(U_0/k)$ has infinite dimension there.

## An affine curve of genus 2

::: example ex:adrc-genus-two (The curve $y^2 = x^5 + 1$)
Let $k$ have characteristic $0$ and $B = k[x, y]/(y^2 - x^5 - 1)$. Then $2y\,dy = 5x^4\,dx$. The form $\omega = y\,dx - \frac{2}{5}x\,dy$ satisfies $y\omega = dx$ and $\frac{5}{2}x^4\omega = dy$. So $\omega = dx/y$ generates $\Omega_{B/k}$, and every form is $(P(x) + Q(x)y)\,\omega$ with polynomials $P$, $Q$ in exactly one way. We have
$$ d(x^m) = mx^{m-1}y\,\omega , \qquad d(x^my) = \Bigl(\bigl(m + \tfrac{5}{2}\bigr)x^{m+4} + mx^{m-1}\Bigr)\omega . $$ {#eq:adrc-reduction}
The first rule shows that all $Q(x)y\,\omega$ are exact. In the second rule the factor $m + \frac{5}{2}$ is never $0$. So we can lower every degree $\geq 4$ of $P$, and a nonzero $P$ of degree $\leq 3$ never gives an exact form. Hence $H^1_{\mathrm{dR}}$ has the basis $x^i\,dx/y$ with $i = 0, 1, 2, 3$. For $m = 1$ we read off $x^5\omega \sim -\frac{2}{7}\omega$, where $\sim$ means equal up to an exact form.
:::

The dimension is $4 = 2g$ for the genus $g = 2$. The program of this chapter does this *reduction of poles* for every curve $y^r = f(x)$ (@exr:adrc-pole-order).

```go file=examples/G14/derham/derham.go region=reduce
// Reduce writes the class of x^n dx/y^j on y^r = f(x) in the basis x^i dx/y^j with 0 <= i < deg f - 1.
// The entry f[i] is the coefficient of x^i, f has no multiple root, and 0 < j < r.
func Reduce(f []int64, r, j, n int) []*big.Rat {
    e := len(f) - 1
    v := make([]*big.Rat, max(n+1, e-1))
    for i := range v {
        v[i] = new(big.Rat)
    }
    v[n].SetInt64(1)
    for ; n >= e-1; n-- { // subtract c d(x^m y^(r-j)), so that the term x^n goes away
        m := n - e + 1
        // term is the coefficient of x^(m+i-1) dx/y^j in d(x^m y^(r-j)).
        term := func(i int) *big.Rat { return big.NewRat(int64(m*r+i*(r-j))*f[i], int64(r)) }
        c := new(big.Rat).Quo(v[n], term(e))
        for i := range f {
            if m+i > 0 {
                w := v[m+i-1]
                w.Sub(w, new(big.Rat).Mul(c, term(i)))
            }
        }
    }
    return v[:e-1]
}
```

::: check chk:adrc-computations

1. Find $H^n_{\mathrm{dR}}(\mathbb{G}_m \times \mathbb{A}^1/k)$ for all $n$ in characteristic $0$.
2. In @ex:adrc-genus-two write $x^4\,\omega$ and $x^6\,\omega$ in the basis.
3. Why does the proof of @thm:adrc-projective-space need no condition on the characteristic?
4. In @prop:adrc-elliptic, which step fails in characteristic $2$ for a curve $y^2 = f(x)$ before we come to cohomology?
:::
