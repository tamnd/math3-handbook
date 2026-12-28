---
title: Which polynomials occur
---

## The genus of a curve of degree d

Let $X \subset \mathbb{P}^n$ be a curve with the polynomial $dm + 1 - p_a$. Which pairs $(d, p_a)$ occur? The plane curves have $p_a = \frac{(d-1)(d-2)}{2}$. A projection to a plane shows that this is the maximum.

::: lemma lem:hpol-projection (Projection of a curve) {lean="none: this library has not stated projections of projective space yet"}
Let $k$ be an algebraically closed field, $n \geq 3$, and $X \subset \mathbb{P}^n_k$ an integral closed subscheme of dimension $1$ and degree $d$. There is a closed point $Q \notin X$ such that the projection from $Q$ is a finite morphism $\pi : X \to \mathbb{P}^{n-1}_k$ with these properties. The image $X'$ is an integral curve of degree $d$, and the sheaf $\pi_\ast\mathcal{O}_X/\mathcal{O}_{X'}$ has finite length $c$, with
$$ p_a(X') = p_a(X) + c . $$ {#eq:hpol-projection}
We have $c = 0$ if and only if $\pi : X \to X'$ is an isomorphism.
:::

::: proof
*The centre.* Let $K$ be the function field of $X$. By @prop:smo-fields $\Omega_{K/k}$ has dimension $1$, so $X$ is smooth at its generic point (@thm:smo-regular). The smooth points form an open set, so there is a closed point $x \in X$ at which $X$ is smooth. Let $T$ be the tangent line of $X$ at $x$. The projection from $x$ maps $X \setminus x$ to $\mathbb{P}^{n-1}$, and the closure $Y$ of the image has dimension at most $1$. The equations of $Y$ define in $\mathbb{P}^n$ a cone $Z$ of dimension at most $2$, and $Z$ contains each line that joins $x$ to another point of $X$. In particular $X \subseteq Z$. Since $n \geq 3$, there is a closed point $Q$ outside $Z \cup T$.

*The morphism.* We choose coordinates with $Q = (0 : \dots : 0 : 1)$. Then $\pi = (x_0 : \dots : x_{n-1})$ is a morphism on $X$ with $\pi^\ast\mathcal{O}(1) = \mathcal{O}_X(1)$. For $i < n$ the inverse image of the set $x_i \neq 0$ is the closed subscheme $X \cap \{x_i \neq 0\}$ of an affine space, so it is affine. The sheaf $\pi_\ast\mathcal{O}_X$ is coherent, since $\pi$ is proper (@thm:sfin-proper). So $\pi$ is finite.

*The fibre at $\pi(x)$.* As a set this fibre is $\{x\}$: a second point $y$ would lie on the line $Qx$, and then $Q$ would lie on the line that joins $x$ and $y$. The fibre is a closed subscheme of the line $Qx$ and of $X$. Its tangent space at $x$ is $0$, since this line is not $T$. So its local ring has the maximal ideal $0$, and the fibre is one reduced point. Hence $\pi_\ast\mathcal{O}_X \otimes \kappa(\pi(x)) = k$. By Nakayama's lemma $\mathcal{O}_{\mathbb{P}^{n-1}} \to \pi_\ast\mathcal{O}_X$ is onto near $\pi(x)$.

*The count.* Let $X'$ be the closed subscheme whose structure sheaf is the image of this map. It is integral of dimension $1$, and there is an exact sequence
$$ 0 \to \mathcal{O}_{X'} \to \pi_\ast\mathcal{O}_X \to \mathcal{C} \to 0 . $$
The support of $\mathcal{C}$ is a closed subset of $X'$ that does not contain $\pi(x)$. So it is finite, and $\mathcal{C}$ has a finite length $c$. We twist with $\mathcal{O}(m)$. By the projection formula (@prop:cech-projection) and @cor:shfc-leray we get
$$ P_X(m) = \chi(\pi_\ast\mathcal{O}_X(m)) = P_{X'}(m) + c . $$
Comparing coefficients gives $\deg X' = d$ and $p_a(X') = p_a(X) + c$. If $c = 0$, then $\pi_\ast\mathcal{O}_X = \mathcal{O}_{X'}$, and the finite morphism $X \to X'$ is an isomorphism. Conversely an isomorphism gives $c = 0$.
:::

::: theorem thm:hpol-genus-bound (The genus bound) {lean="none: this library has not stated projections of projective space yet"}
Let $X$ be an integral closed subscheme of $\mathbb{P}^n_k$ of dimension $1$ and degree $d$ over an algebraically closed field $k$. Then
$$ p_a(X) \leq \frac{(d-1)(d-2)}{2} , $$ {#eq:hpol-genus-bound}
with equality if $X$ lies in a plane.
:::

::: proof
For $n = 1$ we have $X = \mathbb{P}^1$ and $0 = 0$. For $n = 2$ the curve is given by one form, of degree $d$ (@ex:hpol-list), and equality holds (@ex:sfin-plane-curves). A linear plane in $\mathbb{P}^n$ gives the same numbers. For $n \geq 3$ we apply the lemma $n - 2$ times. The degree remains $d$, the arithmetic genus does not become smaller, and at the end the curve lies in $\mathbb{P}^2$.
:::

So the number $\frac{(d-1)(d-2)}{2} - p_a(X)$ is the total length that the projections add at the singular points of the images. For $d \geq 2$ equality holds only for plane curves (@exr:hpol-genus-equality). The twisted cubic goes to a plane cubic with $c = 1$, which has a cusp or a node. The rational quartic of @ex:hpol-quartic goes to a plane quartic with $c = 3$ (@fig:hpol-projection).

::: figure fig:hpol-projection {fig=g14-hpol-projection width=0.95}
The rational quartic with the points $(1 : t : t^3 : t^4)$, projected from $Q = (3 : 3 : 4 : -5)$. We draw the chart $2x - 3y + 2z + w = 1$, in which $Q$ is a point at infinity and the projection is parallel. Left: the curve in space and its shadow. Right: the image in the plane. It has three double points, so $p_a = 0 + 3$.
:::

## The polynomials of all subschemes

What can we say about schemes that are not integral? The Hilbert polynomials of closed subschemes have a complete description. It goes back to Macaulay [@macaulay1927].

::: theorem thm:hpol-macaulay (Macaulay) {lean="none: a stated result, not proved in this volume"}
Let $k$ be a field and $P \in \mathbb{Q}[z]$ a nonzero polynomial. There is a closed subscheme $X \subseteq \mathbb{P}^n_k$ for some $n$ with $P_X = P$ if and only if there are integers $b_1 \geq b_2 \geq \dots \geq b_r \geq 0$ with $r \geq 1$ and
$$ P(z) = \sum_{j=1}^{r} \binom{z + b_j - j + 1}{b_j} . $$ {#eq:hpol-macaulay}
The numbers $r$ and $b_1, \dots, b_r$ are determined by $P$.
:::

We do not prove this theorem. The statement in this form is Proposition 2.3 of Staal [@staal2020], who names Macaulay and Gotzmann as the sources.

The term with $j = 1$ is the polynomial of a linear space $\mathbb{P}^{b_1}$. What do the others mean? For instance $d$ terms with $b = 1$ give
$$ \sum_{j=1}^{d} (z + 2 - j) = dz + 1 - \frac{(d-1)(d-2)}{2} . $$ {#eq:hpol-plane-terms}
This is the polynomial of a plane curve of degree $d$, such as $d$ lines in a plane. Each term with $b = 0$ adds one point. So for schemes of dimension $1$ the polynomial $dz + 1 - p_a$ has
$$ r = d + \frac{(d-1)(d-2)}{2} - p_a $$ {#eq:hpol-gotzmann-curve}
terms. By the theorem of Macaulay, which we did not prove, $r \geq d$. So the bound @eq:hpol-genus-bound holds even for every closed subscheme of dimension $1$ and over every field. No later proof uses this. There is no lower bound: a plane curve with $e$ further points has $p_a = \frac{(d-1)(d-2)}{2} - e$. For integral curves of degree $d \leq 7$ the bounds are shown in @fig:hpol-genus.

::: figure fig:hpol-genus {fig=g14-hpol-genus width=0.9}
Pairs of degree and arithmetic genus for $d \leq 7$. The plane curves lie on the upper curve $\frac{(d-1)(d-2)}{2}$, and no integral curve lies above it. In characteristic $0$ the integral curves in $\mathbb{P}^3$ that lie in no plane stay on or below the lower curve, which is Castelnuovo's bound (@exr:hpol-castelnuovo). The dots on and below the lower curve are the pairs that this bound allows. Those with a label $(a, b)$ occur on a smooth quadric, as curves of type $(a, b)$. For the others we do not decide here whether they occur.
:::

The number $r$ has a second meaning. It bounds the regularity of all subschemes with the polynomial $P$ at the same time.

::: theorem thm:hpol-gotzmann (Gotzmann) {lean="none: a stated result, not proved in this volume"}
Let $X \subseteq \mathbb{P}^n_k$ be a nonempty closed subscheme over a field, and let $P_X$ have the form @eq:hpol-macaulay with $r$ terms. Then the ideal sheaf $\mathcal{I}_X$ is $r$-regular.
:::

This theorem is also stated without proof. It is due to Gotzmann [@gotzmann1978]. We use the statement of Staal [@staal2020, after Proposition 2.3] and of Haiman and Sturmfels [@haimansturmfels2004, Section 4]. The number $r$ is the **Gotzmann number** of $P$. By @cor:sfin-equations and @prop:hpol-agreement each $X$ with this polynomial is defined by forms of degree $r$, and $H_X(m) = P_X(m)$ for all $m \geq r - 1$.

::: example ex:hpol-gotzmann (The numbers 4 and 6)
The polynomial $3z + 1$ has $r = 3 + 1 - 0 = 4$ terms. The twisted cubic is already $2$-regular (@ex:sfin-regularities). But let $X \subset \mathbb{P}^2$ consist of a plane cubic $V_+(f)$ and a $k$-rational point $p$ of the plane that is not on it. It has the same polynomial. Its ideal is generated by $f\ell_1$ and $f\ell_2$, where $\ell_1, \ell_2$ are linear forms that define $p$. So degree $4$ is necessary, and the bound is sharp. The polynomial $4z$ has $r = 4 + 3 - 1 = 6$ terms, although a curve of two quadrics in $\mathbb{P}^3$ is defined by forms of degree $2$.
:::

The numbers $b_j$ come from $P$ step by step: $b_1$ is the degree of $P$, and $P(z + 1) - \binom{z + 1 + b_1}{b_1}$ has the same form with the numbers $b_2, \dots, b_r$. The following Go method does this. It gives the answer “false” when a leading coefficient becomes negative.

```go file=examples/G14/hilbert/hilbert.go region=terms
// Terms returns the numbers b_1 >= b_2 >= ... >= b_r >= 0 for which p(m) is the sum of the r binomial coefficients
// C(m+b_j-j+1, b_j). The result is false if there are no such numbers.
func (p Poly) Terms() ([]int, bool) {
    var terms []int
    for len(p) > 0 {
        b := len(p) - 1
        if p[b] < 0 {
            return nil, false
        }
        terms = append(terms, b)
        values := make([]int, len(p))
        for m := range values {
            values[m] = p.At(m+1) - binomial(m+1+b, b)
        }
        p = Interpolate(values)
    }
    return terms, true
}
```

For $3z + 1$ the first steps give $3(z+1) + 1 - (z + 2) = 2z + 2$, then $z + 2$, then $1$, and then $0$. So the numbers are $1, 1, 1, 0$. For $z^2 + 1$ the method finds no such numbers, and @exr:hpol-surface shows directly that no closed subscheme has this polynomial.

::: check chk:hpol-bounds

1. A curve $X \subset \mathbb{P}^5$ is integral of degree $5$ over an algebraically closed field, and $P_X(m) = 5m - 6$. Is this possible?
2. Compute the Gotzmann number of $2z + 2$ from @eq:hpol-gotzmann-curve and from the method in the text. Two skew lines have this polynomial. Is their ideal sheaf regular in a smaller degree?
3. In the proof of @lem:hpol-projection we choose $Q$ outside the tangent line at $x$. What could happen at $\pi(x)$ for $Q \in T$?
:::
