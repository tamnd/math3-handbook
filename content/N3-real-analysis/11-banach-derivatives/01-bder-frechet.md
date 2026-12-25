---
title: The derivative as a linear map
---

N1 defined the derivative of $f$ at $a$ as the limit of the difference quotients $(f(a + h) - f(a))/h$ (@def:derivative). In a normed space we cannot divide by a vector $h$, so we use the equivalent form of @prop:linear-approximation: the number $f'(a)$ gives the linear map $h \mapsto f'(a) h$, and
$$ f(a + h) = f(a) + f'(a) h + o(h) \qquad \text{as } h \to 0 . $$
This form makes sense for maps between normed spaces. In this chapter $X$, $Y$ and $Z$ are real normed spaces, and $L(X, Y)$ is the normed space of bounded linear maps $X \to Y$ with the operator norm (@def:nsp-operator-norm).

## The definition

::: definition def:bder-frechet (Fréchet derivative)
Let $U \subseteq X$ be open, let $f \colon U \to Y$, and let $a \in U$. The map $f$ is differentiable at $a$ when there is a bounded linear map $A \in L(X, Y)$ with
$$ \lim_{h \to 0} \frac{\lVert f(a + h) - f(a) - A h \rVert}{\lVert h \rVert} = 0 . $$ {#eq:bder-frechet}
Then $A$ is the **Fréchet derivative** of $f$ at $a$, and we write $Df(a) = A$. The map $f$ is differentiable on $U$ when it is differentiable at each point of $U$.
:::

::: lean def:bder-frechet
:::

The limit is over $h \ne 0$ in $X$ with $a + h \in U$, and $U$ contains a ball about $a$. In words, the remainder $r(h) = f(a + h) - f(a) - A h$ satisfies $\lVert r(h) \rVert \le \varepsilon \lVert h \rVert$ for $\lVert h \rVert < \delta$. So for each $\varepsilon > 0$ the graph of the remainder lies in the cone of slope $\varepsilon$ near $h = 0$, as @fig:bder-remainder shows for the sine.

::: figure fig:bder-remainder {fig=n3-bder-remainder width=0.6}
The remainder $r(h) = \sin(1 + h) - \sin 1 - h \cos 1$ of the sine at $a = 1$, with the cones $|y| \le \varepsilon |h|$ for $\varepsilon = 0.4$ and $0.2$. The remainder leaves the wider cone at $h = 0.85$, and the narrower cone at $h = 0.44$ and $h = -0.55$. Each cone, however narrow, contains the graph near $0$.
:::

For $X = Y = \mathbb{R}$ the bounded linear maps are the maps $h \mapsto c h$, and @eq:bder-frechet says that $f'(a) = c$. For $X = \mathbb{R}^n$ and $Y = \mathbb{R}^m$ each linear map is bounded and all norms are equivalent (@cor:nsp-finite-dim). Then the definition is the total derivative of N2, and $Df(a)$ has the Jacobian matrix. Two things change in infinite dimension. A linear map need not be bounded, so the definition asks for a bounded one. And two norms on one space need not be equivalent. A map can be differentiable for one norm and not for another, as @exr:bder-superposition-l1 shows. Equivalent norms give the same derivatives, since they change the quotient in @eq:bder-frechet by bounded factors.

::: proposition prop:bder-unique (The derivative is unique)
Let $f \colon U \to Y$ be differentiable at $a \in U$. Then the map $A$ in @eq:bder-frechet is unique, and $f$ is continuous at $a$.
:::

::: proof
Let $A$ and $B$ both satisfy @eq:bder-frechet. By the triangle inequality,
$$ \lVert (A - B) h \rVert \le \lVert f(a + h) - f(a) - A h \rVert + \lVert f(a + h) - f(a) - B h \rVert , $$
so $\lVert (A - B) h \rVert / \lVert h \rVert \to 0$ as $h \to 0$. Fix $v \ne 0$ and put $h = t v$ for small $t > 0$. The quotient is $\lVert (A - B) v \rVert / \lVert v \rVert$ for all $t$, so it is $0$, and $Av = Bv$. For the continuity, the bound $\lVert f(a + h) - f(a) \rVert \le \lVert A \rVert \, \lVert h \rVert + \lVert r(h) \rVert$ tends to $0$ with $h$.
:::

::: lean prop:bder-unique
:::

The proof uses that $U$ is open: the points $a + tv$ lie in $U$ for small $t$. The same argument shows that a bounded linear map $A$ with $\lVert A h \rVert / \lVert h \rVert \to 0$ is zero.

## Linear and bilinear maps

The first examples have remainders that we can compute exactly. On a product $X \times Y$ we use the norm $\lVert (x, y) \rVert = \max(\lVert x \rVert, \lVert y \rVert)$. A map $b \colon X \times Y \to Z$ is a bounded bilinear map when it is linear in each variable and there is a constant $C$ with $\lVert b(x, y) \rVert \le C \lVert x \rVert \, \lVert y \rVert$.

::: example ex:bder-linear-bilinear (Linear and bilinear maps)
1. A constant map has the derivative $0$ at each point.
2. A map $A \in L(X, Y)$ has $DA(a) = A$ at each $a$, since $A(a + h) - A a - A h = 0$. For instance, the integral $f \mapsto \int_0^1 f$ is its own derivative on $C[0, 1]$.
3. A bounded bilinear map $b$ has the derivative
$$ Db(x, y)(h, k) = b(h, y) + b(x, k) . $$ {#eq:bder-bilinear}
Bilinearity gives $b(x + h, y + k) - b(x, y) - b(h, y) - b(x, k) = b(h, k)$, and $\lVert b(h, k) \rVert \le C \lVert (h, k) \rVert^2$. The map in @eq:bder-bilinear is linear in $(h, k)$ and bounded by $C (\lVert x \rVert + \lVert y \rVert) \, \lVert (h, k) \rVert$.
4. Bounded bilinear maps include the product $(f, g) \mapsto fg$ of $C[0, 1]$ with $C = 1$, the dot product of $\mathbb{R}^n$, and the composition $(S, T) \mapsto ST$ from $L(Y, Z) \times L(X, Y)$ to $L(X, Z)$, with $C = 1$ by @thm:nsp-bounded-continuous.
:::

For the product of functions, @eq:bder-bilinear is the product rule $D(fg) = (Df) g + f (Dg)$ in a new form. For the composition of operators it says that the derivative of $(S, T) \mapsto ST$ is $(H, K) \mapsto HT + SK$. The order of the factors matters, since operators need not commute.

## The inverse of an operator

An operator $A \in L(X, Y)$ is invertible when it is a bijection and its inverse is bounded. Let $\operatorname{GL}(X, Y)$ denote the set of invertible operators. For $X = Y = \mathbb{R}$ these are the numbers $a \ne 0$, and the derivative of $a \mapsto 1/a$ is $h \mapsto -h/a^2$. The same formula holds for operators, with the factors on both sides.

::: proposition prop:bder-inverse-operators (Inverse operators) {lean="none: this library has it only for operators from a space to itself, not between two spaces"}
Let $X$ and $Y$ be Banach spaces, and let $A \in \operatorname{GL}(X, Y)$ with $\beta = \lVert A^{-1} \rVert$.

1. Each $B \in L(X, Y)$ with $\lVert B - A \rVert < 1/\beta$ is invertible, and $\lVert B^{-1} \rVert \le \beta / (1 - \beta \lVert B - A \rVert)$. So $\operatorname{GL}(X, Y)$ is open in $L(X, Y)$.
2. The map $\operatorname{inv}(B) = B^{-1}$ on $\operatorname{GL}(X, Y)$ is differentiable at $A$, with
$$ D \operatorname{inv}(A) H = -A^{-1} H A^{-1} \qquad \text{for } H \in L(X, Y) . $$ {#eq:bder-inverse-derivative}
3. The map $\operatorname{inv}$ is continuous.
:::

::: proof
1. Let $T = A^{-1}(A - B) \in L(X)$. Then $B = A(I - T)$ and $\lVert T \rVert \le \beta \lVert A - B \rVert < 1$. By @prop:cmap-neumann the operator $I - T$ has a bounded inverse of norm at most $1/(1 - \lVert T \rVert)$. So $B$ has the bounded inverse $(I - T)^{-1} A^{-1}$, whose norm is at most $\beta/(1 - \beta \lVert B - A \rVert)$.

2. Let $\lVert H \rVert \le 1/(2\beta)$ and $B = A + H$. By part 1, $B$ is invertible with $\lVert B^{-1} \rVert \le 2\beta$. From $B^{-1} - A^{-1} = B^{-1}(A - B) A^{-1} = -B^{-1} H A^{-1}$ we get
$$ B^{-1} - A^{-1} + A^{-1} H A^{-1} = (A^{-1} - B^{-1}) H A^{-1} = B^{-1} H A^{-1} H A^{-1} . $$
The norm of the right side is at most $2\beta \cdot \beta^2 \lVert H \rVert^2$, which is $o(\lVert H \rVert)$. The map $H \mapsto -A^{-1} H A^{-1}$ is linear with norm at most $\beta^2$.

3. The bound $\lVert B^{-1} - A^{-1} \rVert \le 2\beta^2 \lVert H \rVert$ from part 2 gives the continuity at $A$. Part 3 also follows from part 2 and @prop:bder-unique.
:::

For $X = Y = \mathbb{R}^n$ the proposition says that the invertible matrices form an open set, and that the entries of $B^{-1}$ depend smoothly on those of $B$. Cramer's rule gives the same with the determinant, but the determinant does not exist in infinite dimension.

::: check chk:bder-frechet
1. Show that $f(x) = \lVert x \rVert^2$ on $\mathbb{R}^n$ with the Euclidean norm has $Df(a) h = 2 a \cdot h$.
2. Let $X = C[0, 1]$, and let $\delta(f) = f(\tfrac12)$. Find $D\delta(f)$.
3. Compute the derivative of $A \mapsto A^{-1}$ at $A = I$ in the direction $H$, and compare it with the Neumann series $(I + H)^{-1} = I - H + H^2 - \cdots$.
:::
