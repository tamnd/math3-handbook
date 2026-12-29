---
title: Averages, convolution and restrictions
---

Three operations on functions occur in every later chapter: a mean over some coordinates, a mean over shifts, and the fixing of some coordinates. Each one acts on the Fourier coefficients in a short way.

## Convolution

::: definition def:wcub-convolution (Convolution on the cube) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
For $f, g \colon \{-1, 1\}^n \to \mathbb{R}$, the **convolution** $f \ast g$ is the function

$$ (f \ast g)(x) = \mathbb{E}_y\big[ f(y) \, g(x y) \big] , $$

where $y$ is a uniform random point.
:::

The point $xy$ runs through the cube when $y$ does, since $y \mapsto xy$ is a bijection with inverse $z \mapsto xz$. So $f \ast g = g \ast f$: put $z = xy$, then $y = xz$, and $(f \ast g)(x) = \mathbb{E}_z[f(xz) g(z)]$.

::: proposition prop:wcub-convolution (Coefficients of a convolution) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
For all $f, g \colon \{-1, 1\}^n \to \mathbb{R}$ and $S \subseteq [n]$, $\widehat{f \ast g}(S) = \hat{f}(S) \, \hat{g}(S)$.
:::

::: proof
For independent uniform points $x$ and $y$, the point $z = xy$ is uniform and independent of $y$. Indeed, for fixed $y$ the map $x \mapsto xy$ is a bijection of the cube. Also $x = yz$, and $\chi_S(yz) = \chi_S(y) \chi_S(z)$, because each $\chi_S$ is a product of coordinates. So

$$ \widehat{f \ast g}(S) = \mathbb{E}_x \mathbb{E}_y\big[ f(y) g(xy) \chi_S(x) \big] = \mathbb{E}_y \mathbb{E}_z\big[ f(y) \chi_S(y) \, g(z) \chi_S(z) \big] = \hat{f}(S) \, \hat{g}(S) , $$

where the last step uses the independence of $y$ and $z$.
:::

Two special cases are useful. First, $f \ast \chi_S = \hat{f}(S) \chi_S$, since $\chi_S$ has the single coefficient 1 at $S$. Second, at the point $\boldsymbol{1} = (1, \dots, 1)$ we get $(f \ast g)(\boldsymbol{1}) = \mathbb{E}[f g] = \langle f, g \rangle$. For a Boolean $f$ the value $(f \ast f)(x) = \mathbb{E}_y[f(y) f(xy)]$ is $1 - 2 \Pr_y[f(y) \ne f(xy)]$. Chapter 5 builds a test for characters on this number.

## Means over some coordinates

For a set $I \subseteq [n]$ and a function $f$, let $\mathbb{E}_I f$ be the function

$$ (\mathbb{E}_I f)(x) = \mathbb{E}_{y}\big[ f(x') \big] , \qquad x'_i = y_i \text{ for } i \in I , \quad x'_i = x_i \text{ for } i \notin I , $$

with $y$ uniform. It replaces the coordinates in $I$ by fresh random signs and takes the mean. For one coordinate we write $\mathbb{E}_i = \mathbb{E}_{\{i\}}$, so $(\mathbb{E}_i f)(x) = \frac{1}{2} \big( f(x^{i \to 1}) + f(x^{i \to -1}) \big)$.

::: proposition prop:wcub-averaging (A mean removes the sets that meet it) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
For $f \colon \{-1, 1\}^n \to \mathbb{R}$ and $I \subseteq [n]$,

$$ \mathbb{E}_I f = \sum_{S \cap I = \emptyset} \hat{f}(S) \, \chi_S . $$
:::

::: proof
The map $f \mapsto \mathbb{E}_I f$ is linear, so by @thm:wcub-expansion it is enough to find $\mathbb{E}_I \chi_S$. Write $\chi_S(x') = \chi_{S \setminus I}(x) \prod_{i \in S \cap I} y_i$, since $x'$ agrees with $x$ outside $I$ and with $y$ on $I$. The first factor does not depend on $y$. By @lem:wcub-characters the mean of the second factor is $1$ if $S \cap I = \emptyset$ and $0$ otherwise. So $\mathbb{E}_I \chi_S = \chi_S$ when $S \cap I = \emptyset$, and $\mathbb{E}_I \chi_S = 0$ otherwise.
:::

So $\mathbb{E}_I f$ does not depend on the coordinates in $I$. For $I = [n]$ the proposition says that $\mathbb{E}_{[n]} f$ is the constant $\hat{f}(\emptyset) = \mathbb{E}[f]$.

## Restrictions

Let $J \subseteq [n]$ be a set of *free* coordinates, and let $\bar{J} = [n] \setminus J$ be the others. A point of the cube is a pair $(y, z)$ with $y \in \{-1, 1\}^J$ and $z \in \{-1, 1\}^{\bar{J}}$. For a fixed $z$, the *restriction* $f_z \colon \{-1, 1\}^J \to \mathbb{R}$ is the function $f_z(y) = f(y, z)$. It is a function on a smaller cube, so it has its own coefficients $\hat{f}_z(S)$ for $S \subseteq J$. When $z$ is a uniform random point of $\{-1, 1\}^{\bar{J}}$, the function $f_z$ is a **random restriction** of $f$.

::: proposition prop:wcub-restriction (Coefficients of a restriction) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Let $f \colon \{-1, 1\}^n \to \mathbb{R}$, let $J \subseteq [n]$, and let $S \subseteq J$. For each $z \in \{-1, 1\}^{\bar{J}}$,

$$ \hat{f}_z(S) = \sum_{T \subseteq \bar{J}} \hat{f}(S \cup T) \, \chi_T(z) . $$ {#eq:wcub-restriction}

For a uniform random $z$,

$$ \mathbb{E}_z\big[ \hat{f}_z(S) \big] = \hat{f}(S) , \qquad \mathbb{E}_z\big[ \hat{f}_z(S)^2 \big] = \sum_{T \subseteq \bar{J}} \hat{f}(S \cup T)^2 . $$
:::

::: proof
Plan: split each set of the expansion into its part in $J$ and its part outside $J$. Then read the result once as a function of $y$ and once as a function of $z$.

Each $U \subseteq [n]$ is $S \cup T$ with $S = U \cap J$ and $T = U \cap \bar{J}$, and $\chi_U(y, z) = \chi_S(y) \chi_T(z)$. So the expansion of $f$ gives

$$ f_z(y) = \sum_{S \subseteq J} \Big( \sum_{T \subseteq \bar{J}} \hat{f}(S \cup T) \chi_T(z) \Big) \chi_S(y) . $$

This is a multilinear polynomial in $y$. By the uniqueness in @thm:wcub-expansion, the inner sums are the coefficients $\hat{f}_z(S)$. This proves @eq:wcub-restriction.

Now fix $S$ and look at $g(z) = \hat{f}_z(S)$ as a function on $\{-1, 1\}^{\bar{J}}$. By @eq:wcub-restriction and the uniqueness of the expansion, $g$ has the coefficients $\hat{g}(T) = \hat{f}(S \cup T)$. Then $\mathbb{E}[g] = \hat{g}(\emptyset) = \hat{f}(S)$ by @prop:wcub-mean-variance, and $\mathbb{E}[g^2] = \sum_T \hat{f}(S \cup T)^2$ by @thm:wcub-parseval.
:::

For $S = \emptyset$ the first formula says $\mathbb{E}_z[\mathbb{E}[f_z]] = \mathbb{E}[f]$, the mean of the means of the pieces. The second formula says that a random restriction keeps, on average, the weight of all the sets that meet $J$ in $S$.

::: example ex:wcub-selector (The first bit selects)
Let $f(x) = x_2$ when $x_1 = 1$ and $f(x) = x_3$ when $x_1 = -1$. With the factors $\frac{1 + x_1}{2}$ and $\frac{1 - x_1}{2}$, which are the indicators of $x_1 = 1$ and $x_1 = -1$,

$$ f(x) = \frac{1 + x_1}{2} x_2 + \frac{1 - x_1}{2} x_3 = \frac{1}{2} x_2 + \frac{1}{2} x_3 + \frac{1}{2} x_1 x_2 - \frac{1}{2} x_1 x_3 . $$

Take $J = \{2, 3\}$, so $z$ is the value of $x_1$. By @eq:wcub-restriction, $\hat{f}_z(\{2\}) = \hat{f}(\{2\}) + \hat{f}(\{1, 2\}) z = \frac{1 + z}{2}$ and $\hat{f}_z(\{3\}) = \frac{1 - z}{2}$, and the coefficients at $\emptyset$ and $\{2, 3\}$ are $0$. For $z = 1$ the restriction is $x_2$, and for $z = -1$ it is $x_3$, as the definition of $f$ says. The mean of $\hat{f}_z(\{2\})^2$ over $z$ is $\frac{1}{2}(1 + 0) = \frac{1}{2}$, and $\hat{f}(\{2\})^2 + \hat{f}(\{1, 2\})^2 = \frac{1}{4} + \frac{1}{4}$ agrees. @fig:wcub-restriction shows the two faces.
:::

::: figure fig:wcub-restriction {fig=d9-wcub-restriction width=0.85}
The function of @ex:wcub-selector on the cube $\{-1, 1\}^3$, cut into the two faces $x_1 = 1$ and $x_1 = -1$. Each corner shows the signs of $x_2$ and $x_3$, and a filled corner has the value $-1$. On the face $x_1 = 1$ the function is $x_2$, and on the face $x_1 = -1$ it is $x_3$. Below each face stands the expansion of its restriction.
:::

The program in examples/D9/walsh stores a point as a number whose bit $j$ is 1 when $x_{j+1} = -1$, and a set of coordinates in the same way. The table `v` holds the values of $f$ in this order. The set `fixed` is $\bar{J}$, `z` holds the fixed signs, and `free` lists the free coordinates. For each point `y` of the small cube, the loop builds the point of the large cube and reads the value of $f$ there.

```go file=examples/D9/walsh/walsh.go region=restriction
r := make([]int64, 1<<len(free))
for y := range r {
    x := z & fixed
    for i, j := range free {
        if y&(1<<i) != 0 {
            x |= 1 << j
        }
    }
    r[y] = v[x]
}
```

::: check chk:wcub-restrictions

1. Compute $\mathrm{Maj}_3 \ast \mathrm{Maj}_3$ from the coefficients.
2. Find $\mathbb{E}_{\{3\}} \mathrm{Maj}_3$ as a polynomial, and give its values.
3. Fix $x_3 = -1$ in $\mathrm{Maj}_3$. Which function of $x_1$ and $x_2$ is left? Check its coefficients with @eq:wcub-restriction.
:::
