---
title: The weak Mordell theorem with a point of order 2
---

The finiteness of $E(\mathbb{Q})/2E(\mathbb{Q})$ for every elliptic curve $E$ over $\mathbb{Q}$ is the **weak Mordell theorem**. This section proves it when $E$ has a rational point of order 2. The tool is a pair of maps between $E$ and a second curve, each of which halves the work of multiplication by 2.

## The curve and its partner

Let $T = (x_T, 0)$ be a rational point of order 2 on the model @eq:mord-integral. The shift $x \mapsto x + x_T$ moves $T$ to $(0, 0)$ and keeps integer coefficients, since $x_T$ is a rational root of the monic integer cubic $f$ and hence an integer. So we may assume that $E$ is
$$ y^2 = x^3 + ax^2 + bx , \qquad b(a^2 - 4b) \neq 0 , $$ {#eq:mord-two-torsion}
with $T = (0, 0)$. Its discriminant is $\Delta = 16b^2(a^2 - 4b)$. The partner curve is
$$ \bar{E} : \ y^2 = x^3 + \bar{a}x^2 + \bar{b}x , \qquad \bar{a} = -2a , \quad \bar{b} = a^2 - 4b . $$
It has the same shape, with $\bar{T} = (0, 0)$ and $\bar{a}^2 - 4\bar{b} = 16b$. So $\bar{b}(\bar{a}^2 - 4\bar{b}) \neq 0$, and $\bar{E}$ is an elliptic curve.

::: proposition prop:mord-two-isogeny (The 2-isogeny and its dual)
Let $K$ be a field of characteristic different from 2, and let $E$ and $\bar{E}$ be as above, with $a, b \in K$. Define $\phi : E(K) \to \bar{E}(K)$ and $\psi : \bar{E}(K) \to E(K)$ by $\phi(O) = \phi(T) = \bar{O}$, $\psi(\bar{O}) = \psi(\bar{T}) = O$, and otherwise
$$ \phi(x, y) = \Bigl(\frac{y^2}{x^2}, \frac{y(x^2 - b)}{x^2}\Bigr) , \qquad \psi(\bar{x}, \bar{y}) = \Bigl(\frac{\bar{y}^2}{4\bar{x}^2}, \frac{\bar{y}(\bar{x}^2 - \bar{b})}{8\bar{x}^2}\Bigr) . $$
Then:

(a) $\phi$ and $\psi$ are homomorphisms of groups;

(b) $\psi \circ \phi$ is multiplication by 2 on $E(K)$, and $\phi \circ \psi$ is multiplication by 2 on $\bar{E}(K)$;

(c) $\ker \phi = \{O, T\}$ and $\ker \psi = \{\bar{O}, \bar{T}\}$.
:::

::: proof
The only affine point with $x = 0$ is $T$, so the formulas make sense. Put $\bar{x} = y^2/x^2 = x + a + b/x$. Then
$$ (\bar{x} - a)^2 - 4b = \Bigl(x - \frac{b}{x}\Bigr)^2 = \frac{(x^2 - b)^2}{x^2} , $$
and $\bar{x}^3 + \bar{a}\bar{x}^2 + \bar{b}\bar{x} = \bar{x}((\bar{x} - a)^2 - 4b) = y^2(x^2 - b)^2/x^4$. This is $\bar{y}^2$, so $\phi(P)$ lies on $\bar{E}$.

*Part (c).* An affine point $P \neq T$ goes to an affine point, so $\ker \phi = \{O, T\}$. The same holds for $\psi$.

*Part (a) for $\phi$.* By @exr:glaw-collinear-sum it is enough to show that $\phi(P_1) + \phi(P_2) + \phi(P_3) = \bar{O}$ whenever $P_1$, $P_2$, $P_3$ are the three points of a line, counted with multiplicity. There are three cases.

(i) Lines through $O$. They give $P + (-P) + O$ and $O + O + O$. The map $\phi$ is odd, since $\bar{x}$ is even in $y$ and $\bar{y}$ is odd. So $\phi(-P) = -\phi(P)$.

(ii) Lines $y = \lambda x$ through $T$. The other two points satisfy $x^2 + (a - \lambda^2)x + b = 0$, so $x_1x_2 = b$, and both have $\bar{x} = \lambda^2$. Since $\bar{y} = (y/x)(x - b/x) = \lambda(x_1 - x_2)$ at the first point, $\phi(P_2) = -\phi(P_1)$.

(iii) Lines $y = \lambda x + \nu$ with $\nu \neq 0$. The $x_i$ are the roots of
$$ x^3 + (a - \lambda^2)x^2 + (b - 2\lambda\nu)x - \nu^2 , $$
so $x_1x_2x_3 = \nu^2 \neq 0$. Put $u_i = y_i/x_i = \lambda + \nu/x_i$. Substituting $x = \nu/(u - \lambda)$ shows that the $u_i$ are the roots of
$$ g(u) = \nu u^3 - (b + \lambda\nu)u^2 + (2b\lambda - a\nu)u + (a\lambda\nu - b\lambda^2 - \nu^2) . $$
Now $\phi(P_i) = (u_i^2, u_i(x_i - b/x_i))$. Put $\bar{\lambda} = (\lambda\nu - b)/\nu$ and $\bar{\nu} = (\nu^2 - a\lambda\nu + b\lambda^2)/\nu$. Using $g(u_i) = 0$, a computation gives $u_i(x_i - b/x_i) = \bar{\lambda}u_i^2 + \bar{\nu}$. So the three points $\phi(P_i)$ lie on the line $\bar{y} = \bar{\lambda}\bar{x} + \bar{\nu}$. Their $\bar{x}$ are the roots of $G(\bar{x}) = \bar{x}^3 + \bar{a}\bar{x}^2 + \bar{b}\bar{x} - (\bar{\lambda}\bar{x} + \bar{\nu})^2$, with multiplicity, because
$$ \nu^2\,G(u^2) = -g(u)\,g(-u) = \nu^2 \prod_i (u^2 - u_i^2) . $$
So the $\phi(P_i)$ are the three points of a line on $\bar{E}$, and their sum is $\bar{O}$.

*Part (a) for $\psi$.* Apply the construction to $\bar{E}$. It gives a map to $y^2 = x^3 + 4ax^2 + 16bx$, and the admissible change $(x, y) \mapsto (x/4, y/8)$ takes this curve to $E$. The composite is $\psi$, a composite of homomorphisms.

*Part (b).* Doubling on @eq:mord-two-torsion gives $x(2P) = (x^2 - b)^2/(4y^2)$, by the tangent formula. The formulas give $x(\psi(\phi(P))) = \bar{y}^2/(4\bar{x}^2) = (x^2 - b)^2/(4y^2)$ as well. The $y$-coordinates agree too: both equal
$$ \frac{(x^2 - b)(x^4 + 2ax^3 + 6bx^2 + 2abx + b^2)}{8y^3} $$
after $y^2 = x^3 + ax^2 + bx$ is used. The points $O$, $T$ and the points with $y = 0$ go to $O$ on both sides. The same computation on $\bar{E}$ gives $\phi \circ \psi = 2$.
:::

The map $\phi$ is the *2-isogeny* of $E$, and $\psi$ is its dual. Chapter 5 computes ranks with them, and Chapter 9 places them in the general theory of isogenies (@fig:mord-isogeny).

::: figure fig:mord-isogeny {fig=t4-mord-isogeny width=0.95}
The 2-isogeny $\phi$ from $E : y^2 = x^3 - x$ to $\bar{E} : y^2 = x^3 + 4x$, and its dual $\psi$ back, on real points. The point $P = (2, \sqrt{6})$ goes to $\phi(P) = (\tfrac32, \tfrac54\sqrt{6})$, and $\psi$ brings it to $2P$, with $x = \tfrac{25}{24}$. The map $\phi$ sends $T = (0, 0)$ to $\bar{O}$, and $\psi$ sends $\bar{T}$ to $O$.
:::

## The map to the square classes

Write $\mathbb{Q}^\times/\mathbb{Q}^{\times 2}$ for the group of nonzero rationals modulo squares. Every class contains exactly one squarefree integer, so the classes are $\pm 1, \pm 2, \pm 3, \pm 5, \pm 6, \dots$. Every element has order 1 or 2.

::: proposition prop:mord-alpha-hom (The map alpha)
Let $E$ be @eq:mord-two-torsion over $\mathbb{Q}$, and let $\Gamma = E(\mathbb{Q})$ and $\bar{\Gamma} = \bar{E}(\mathbb{Q})$. Define $\alpha : \Gamma \to \mathbb{Q}^\times/\mathbb{Q}^{\times 2}$ by
$$ \alpha(O) = 1 , \qquad \alpha(T) = b , \qquad \alpha(x, y) = x \quad \text{for } x \neq 0 , $$
each taken modulo squares. Then $\alpha$ is a homomorphism, and its kernel is $\psi(\bar{\Gamma})$.
:::

::: proof
Classes modulo squares have order 1 or 2, and $\alpha(-P) = \alpha(P)$. So by @exr:glaw-collinear-sum it is enough to show $\alpha(P_1)\alpha(P_2)\alpha(P_3) = 1$ for the three points of a line. Lines through $O$ give $P, -P, O$ with product $x^2$, or $T, T, O$ with product $b^2$. A line $y = \lambda x$ meets $E$ again at two points with $x_1x_2 = b \neq 0$, so the product is $b \cdot b$. A line $y = \lambda x + \nu$ with $\nu \neq 0$ misses $T$, and $x_1x_2x_3 = \nu^2$. In every case the product is a square.

For the kernel, $\psi(\bar{x}, \bar{y})$ has first coordinate $(\bar{y}/2\bar{x})^2$, a square. It equals $T$ only when $\bar{y} = 0$ and $\bar{x}^2 + \bar{a}\bar{x} + \bar{b} = 0$, whose discriminant is $16b$, so then $b$ is a square. Conversely, let $\alpha(P) = 1$. If $P = T$, then $b = w^2$ and $\psi(a + 2w, 0) = T$. If $P = (x, y)$ with $x = w^2$ and $w \neq 0$, put
$$ \bar{x} = 2w^2 + a + \frac{2y}{w} , \qquad \bar{y} = 2w\bar{x} . $$
A computation with $y^2 = x^3 + ax^2 + bx$ shows that $(\bar{x}, \bar{y})$ lies on $\bar{E}$ and $\psi(\bar{x}, \bar{y}) = (x, y)$. Here $\bar{x} \neq 0$, since $\bar{x} = 0$ would force $a^2 = 4b$.
:::

The same construction on $\bar{E}$ gives $\bar{\alpha} : \bar{\Gamma} \to \mathbb{Q}^\times/\mathbb{Q}^{\times 2}$, with kernel $\phi(\Gamma)$.

::: proposition prop:mord-alpha-image (The image of alpha)
In @prop:mord-alpha-hom take $a, b \in \mathbb{Z}$. Every class in $\alpha(\Gamma)$ is $d$ modulo squares for a squarefree integer $d$ that divides $b$, of either sign. So $\alpha(\Gamma)$ has at most $2^{k + 1}$ elements, where $k$ is the number of primes that divide $b$.
:::

::: proof
For $O$ and $T$ this holds. Let $P = (x, y)$ with $x \neq 0$, and write $x = m/e^2$ and $y = n/e^3$ by @lem:mord-shape. The class of $x$ is the class of $m$, so let $d$ be the squarefree part of $m$, with $m = dM^2$. Multiplying the equation by $e^6$ gives
$$ n^2 = m(m^2 + ame^2 + be^4) . $$
Let $p$ be a prime that divides $d$ but not $b$. Then $p$ divides $m$ to an odd power and does not divide $e$. So $p$ does not divide $m^2 + ame^2 + be^4 \equiv be^4$ modulo $p$. Then the exponent of $p$ in $n^2$ is odd, which is impossible. So every prime factor of $d$ divides $b$.
:::

The proof also says how to search for the image. For each candidate $d$ put $m = dM^2$. Then the equation becomes
$$ N^2 = dM^4 + aM^2e^2 + \frac{b}{d}e^4 , $$ {#eq:mord-quartic}
and a solution in integers with $M \neq 0$, $e > 0$ gives the point $(dM^2/e^2, dMN/e^3)$ with $\alpha = d$.

::: algorithm alg:mord-alpha (The image of alpha by a search)
Input: integers $a$, $b$ with $b(a^2 - 4b) \neq 0$, and a search bound $B$.
1. $\text{hit} \gets \{1, b\}$ modulo squares, the classes of $O$ and $T$
2. for each squarefree divisor $d > 0$ of $b$ and each sign $\pm d$:
3. for $1 \leq M, e \leq B$: if @eq:mord-quartic has an integer $N$, add $d$ to hit
4. return hit
:::

A candidate that the search misses may still lie in the image, with a point beyond the bound. Chapter 5 adds local tests that prove some candidates absent.

```go file=examples/T4/height/alpha.go region=alpha
// Image finds the classes d among the candidates that alpha hits, by the
// points O, T and a search for N^2 = d M^4 + a M^2 e^2 + (b/d) e^4 with
// 1 <= M, e <= bound, which gives the point (d M^2/e^2, d M N/e^3).
func Image(E *ellcurve.Curve[*big.Rat], bound int64) ([]int64, error) {
    a, b, err := TwoIsogenyForm(E)
    if err != nil {
        return nil, err
    }
    hit := []int64{1, Squarefree(big.NewRat(b, 1))}
    for _, d := range Candidates(b) {
        for M := int64(1); M <= bound && !slices.Contains(hit, d); M++ {
            for e := int64(1); e <= bound; e++ {
                N2 := d*M*M*M*M + a*M*M*e*e + (b/d)*e*e*e*e
                if N := isqrt(N2); N >= 0 && N*N == N2 {
                    hit = append(hit, d)
                    break
                }
            }
        }
    }
    slices.Sort(hit)
    return slices.Compact(hit), nil
}
```

## The weak theorem and the index formula

::: theorem thm:mord-weak (The weak Mordell theorem with a point of order 2)
Let $E$ be @eq:mord-two-torsion with $a, b \in \mathbb{Z}$. Then $E(\mathbb{Q})/2E(\mathbb{Q})$ is finite, and
$$ [\Gamma : 2\Gamma] \leq |\alpha(\Gamma)|\,|\bar{\alpha}(\bar{\Gamma})| . $$
:::

::: proof
Since $\psi(\phi(P)) = 2P$, we have $2\Gamma = \psi(\phi(\Gamma)) \subseteq \psi(\bar{\Gamma}) \subseteq \Gamma$, so $[\Gamma : 2\Gamma] = [\Gamma : \psi(\bar{\Gamma})]\,[\psi(\bar{\Gamma}) : \psi(\phi(\Gamma))]$. The first factor is $|\alpha(\Gamma)|$, by @prop:mord-alpha-hom and the isomorphism theorem. The map $\psi$ sends $\bar{\Gamma}$ onto $\psi(\bar{\Gamma})$ and $\phi(\Gamma)$ onto $2\Gamma$, so the second factor is at most $[\bar{\Gamma} : \phi(\Gamma)] = |\bar{\alpha}(\bar{\Gamma})|$. Both images are finite by @prop:mord-alpha-image.
:::

Now Mordell's theorem holds for every curve over $\mathbb{Q}$ with a rational point of order 2. Bring it to the shape @eq:mord-two-torsion. The naive height has properties (a) to (c) of @thm:mord-descent by @prop:mord-finite-height and @thm:mord-height-lemmas, and @thm:mord-weak gives (d).

The bound of @thm:mord-weak loses a factor, which the exact count recovers. Write $\Gamma[2]$ for the points $P$ with $2P = O$.

::: proposition prop:mord-index-formula (The index formula)
Let $E$ be @eq:mord-two-torsion with $a, b \in \mathbb{Z}$, of rank $r$. Put $\varepsilon = 1$ if $a^2 - 4b$ is a square and $\varepsilon = 2$ otherwise. Then
$$ [\Gamma : 2\Gamma] = \frac{|\alpha(\Gamma)|\,|\bar{\alpha}(\bar{\Gamma})|}{\varepsilon} , \qquad 2^r = \frac{|\alpha(\Gamma)|\,|\bar{\alpha}(\bar{\Gamma})|}{4} . $$
:::

::: proof
As in the proof of @thm:mord-weak, $[\Gamma : 2\Gamma] = |\alpha(\Gamma)|\,[\psi(\bar{\Gamma}) : \psi(\phi(\Gamma))]$. The map $\bar{\Gamma} \to \psi(\bar{\Gamma})/\psi(\phi(\Gamma))$ is onto, with kernel $\phi(\Gamma) + \{\bar{O}, \bar{T}\}$. So the second factor is $|\bar{\alpha}(\bar{\Gamma})|$ divided by 1 or 2, as $\bar{T}$ lies in $\phi(\Gamma)$ or not. Now $\bar{T} = \phi(x, 0)$ for a rational root $x \neq 0$ of $x^2 + ax + b$, which exists exactly when $a^2 - 4b$ is a square. This gives the first formula.

For the second, write $\Gamma \cong \mathbb{Z}^r \times F$ with $F$ finite. Then $\Gamma/2\Gamma \cong (\mathbb{Z}/2\mathbb{Z})^r \times F/2F$. On the finite group $F$ the kernel and the cokernel of multiplication by 2 have the same size, so $|F/2F| = |\Gamma[2]|$. The points of order 2 are $T$ and the roots of $x^2 + ax + b$, so $|\Gamma[2]| = 4/\varepsilon$. Hence $2^r \cdot 4/\varepsilon = |\alpha(\Gamma)|\,|\bar{\alpha}(\bar{\Gamma})|/\varepsilon$.
:::

::: example ex:mord-x3-minus-2x (A curve of rank 1)
Take $y^2 = x^3 - 2x$, so $a = 0$ and $b = -2$. The candidates for $\alpha$ are $\pm 1$ and $\pm 2$. All four occur: $\alpha(T) = -2$, $\alpha(-1, 1) = -1$ and $\alpha(2, 2) = 2$. The partner is $\bar{E} : y^2 = x^3 + 8x$. For $\bar{x} < 0$ the value $\bar{x}(\bar{x}^2 + 8)$ is negative and cannot be $\bar{y}^2$, so the classes $-1$ and $-2$ are missed. The class $\bar{\alpha}(\bar{T}) = 8 = 2$ is hit. So $|\alpha(\Gamma)| = 4$, $|\bar{\alpha}(\bar{\Gamma})| = 2$, and $2^r = 4 \cdot 2/4 = 2$. The rank is 1.
:::

Here $a^2 - 4b = 8$ is not a square, so $\varepsilon = 2$ and $[\Gamma : 2\Gamma] = 8/2 = 4$. The image of $\alpha$ on $y^2 = x^3 - x$ is drawn in @fig:mord-alpha.

::: figure fig:mord-alpha {fig=t4-mord-alpha width=0.9}
The map $\alpha$ on $y^2 = x^3 - x$. The four rational points $O$, $(0, 0)$, $(1, 0)$ and $(-1, 0)$ go to the classes $1$ and $-1$. The candidates are the classes of the divisors $\pm 1$ of $b = -1$, and the other classes, such as $\pm 2$ and $\pm 3$, cannot be hit.
:::

::: check chk:mord-weak
1. Compute $\phi(-1, 1)$ on $y^2 = x^3 - 2x$, and check that it lies on $\bar{E}$.
2. List the candidates for $\alpha$ when $b = 6$.
3. On $y^2 = x^3 - 2x$, why is $\alpha(2, 2)\,\alpha(-1, 1) = \alpha(T)$?
:::
