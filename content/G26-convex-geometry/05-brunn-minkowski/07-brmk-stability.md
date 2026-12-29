---
title: Near equality
---

## A quantitative form

By @thm:brmk-equality, equality holds only for homothetic bodies. A stability theorem says more: if the two sides are almost equal, then the bodies are almost homothetic. Figalli, Maggi and Pratelli measure both defects for open sets. Let $E, F \subseteq \mathbb{R}^n$ be nonempty, open, bounded and convex, and let $\lambda = (\operatorname{vol}(E)/\operatorname{vol}(F))^{1/n}$, so that $\lambda F$ has the volume of $E$. Their relative asymmetry and their relative size are
$$ A(E, F) = \inf_{x_0 \in \mathbb{R}^n} \frac{\operatorname{vol}(E \,\Delta\, (x_0 + \lambda F))}{\operatorname{vol}(E)} , \qquad \sigma(E, F) = \max\Big( \frac{\operatorname{vol}(F)}{\operatorname{vol}(E)}, \frac{\operatorname{vol}(E)}{\operatorname{vol}(F)} \Big) , $$
where $\Delta$ is the symmetric difference. The deficit is $\beta(E, F) = \operatorname{vol}(E + F)^{1/n} / (\operatorname{vol}(E)^{1/n} + \operatorname{vol}(F)^{1/n}) - 1$. Two sets of volume $\operatorname{vol}(E)$ have a symmetric difference of volume at most $2 \operatorname{vol}(E)$, so $0 \le A \le 2$. The inequality gives $\beta \ge 0$.

::: theorem thm:brmk-stability (Figalli, Maggi and Pratelli) {lean="none: Mathlib has no Brunn-Minkowski inequality"}
For each $n$ there is a constant $C_0(n)$ such that all nonempty, open, bounded and convex sets $E, F \subseteq \mathbb{R}^n$ satisfy
$$ \operatorname{vol}(E + F)^{1/n} \ge \big( \operatorname{vol}(E)^{1/n} + \operatorname{vol}(F)^{1/n} \big) \Big( 1 + \frac{A(E, F)^2}{C_0(n) \, \sigma(E, F)^{1/n}} \Big) . $$
Equivalently, $A(E, F)^2 \le C_0(n) \, \beta(E, F) \, \sigma(E, F)^{1/n}$.
:::

We do not prove the theorem. It is Theorem 1 of [@figallimaggipratelli2009], with the definitions (3) and (4) and the form (6) there. Its proof uses mass transportation. Their earlier paper [@figallimaggipratelli2010] gives $C_0(n)$ of the order $n^7$, with explicit examples that prove the sharpness of the decay rate of $A(E, F)$ and $\sigma(E, F)$ in the regime $\beta(E, F) \to 0$ [@figallimaggipratelli2009, Section 1].

::: example ex:brmk-stability-rectangles (Two rectangles)
Let $E = (0, 1) \times (0, 4)$ and $F = (0, 4) \times (0, 1)$, the open rectangles of @ex:brmk-rectangles. Both have the area $4$, so $\lambda = \sigma = 1$. The sum is $(0, 5) \times (0, 5)$, so $\beta = 5/4 - 1 = \frac14$. A translate of $F$ meets $E$ in a rectangle of width at most $1$ and height at most $1$. So the symmetric difference has an area of at least $4 + 4 - 2 = 6$, with equality for $x_0 = 0$, and $A = \frac32$. The theorem therefore needs $C_0(2) \ge A^2/\beta = 9$.
:::

```go file=examples/G26/brunn/brunn.go region=asymmetry
// RectangleAsymmetry returns the deficit beta and the asymmetry A of two
// rectangles of equal area w1 h1 = w2 h2, placed with sides on the axes.
// A translate of the second rectangle meets the first in at most
// min(w1, w2) min(h1, h2), so the measure of the symmetric difference is
// at least 2 (w1 h1 - min(w1, w2) min(h1, h2)).
func RectangleAsymmetry(w1, h1, w2, h2 float64) (beta, asym float64) {
    a := w1 * h1
    sum := (w1 + w2) * (h1 + h2)
    beta = math.Sqrt(sum)/(2*math.Sqrt(a)) - 1
    overlap := math.Min(w1, w2) * math.Min(h1, h2)
    asym = 2 * (a - overlap) / a
    return beta, asym
}
```

## A form for functions

The inequality has a form for functions, due to Prékopa and Leindler. Let $0 < t < 1$, and let $f, g \ge 0$ be integrable and $h \ge 0$ measurable on $\mathbb{R}^n$, with $h((1 - t) x + t y) \ge f(x)^{1 - t} g(y)^t$ for all $x, y$. Then $\int h \ge (\int f)^{1 - t} (\int g)^t$. Barthe obtains it as a case of a reverse Brascamp-Lieb inequality, and he notes that it gives our inequality [@barthe1998, Remark 2]. For compact $A$ and $B$, the indicator functions of $A$, $B$ and $(1 - t)A + tB$ satisfy the hypothesis, and the conclusion is form 3 of @cor:brmk-measurable. Chapter 9 proves the inequality of Brascamp and Lieb with Barthe's method.

::: check chk:brmk-stability

1. Find $A(E, F)$, $\sigma(E, F)$ and $\beta(E, F)$ for $E = F = (0, 1)^2$.
2. Let $m \ge 1$, $E = (0, 1) \times (0, m)$ and $F = (0, m) \times (0, 1)$. Compute $\beta$ and $A$, and find their limits for $m \to \infty$.
3. Check that the indicator functions of $A$, $B$ and $(1 - t)A + tB$ satisfy the hypothesis of the form for functions.
:::
