---
title: Givens rotations
---

A reflection makes zeros in a whole column at once. Sometimes only one entry needs to go, because the others are zero already. Then a rotation in the plane of two coordinates does the work at a cost that does not depend on the length of the column.

## Rotations

::: definition def:qrl-givens (Givens rotation)
Let $1 \le i < k \le m$, and let $c$ and $s$ be real with $c^{2} + s^{2} = 1$. The **Givens rotation** $G(i, k)$ is the identity matrix of order $m$ with the entries in rows and columns $i$ and $k$ replaced by
$$ \begin{pmatrix} g_{ii} & g_{ik} \\ g_{ki} & g_{kk} \end{pmatrix} = \begin{pmatrix} c & s \\ -s & c \end{pmatrix} . $$
:::

The product $G(i, k) A$ changes only rows $i$ and $k$ of $A$: row $i$ becomes $c$ times row $i$ plus $s$ times row $k$, and row $k$ becomes $-s$ times row $i$ plus $c$ times row $k$. This costs $6$ flops per column. The matrix is orthogonal, since its columns $i$ and $k$ are orthonormal and the others are columns of $I$. For a pair of numbers $(a, b) \ne (0, 0)$, the choice
$$ r = \pm \sqrt{a^{2} + b^{2}} , \qquad c = \frac{a}{r} , \qquad s = \frac{b}{r} $$ {#eq:qrl-givens-cs}
gives $\begin{pmatrix} c & s \\ -s & c \end{pmatrix} \begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} r \\ 0 \end{pmatrix}$, because $c a + s b = (a^{2} + b^{2})/r = r$ and $-s a + c b = (-b a + a b)/r = 0$. For $(a, b) = (3, 4)$ this is $c = \tfrac35$, $s = \tfrac45$ and $r = 5$. @fig:qrl-rotation shows it.

::: figure fig:qrl-rotation {fig=c3-qrl-rotation width=0.8}
The Givens rotation with $c = \tfrac35$ and $s = \tfrac45$ turns $x = (3, 4)$ through the angle $\theta = \arctan \tfrac43 \approx 53.1°$ clockwise onto $(5, 0)$. The arc of radius 5 shows that the length stays the same.
:::

A rotation and a reflection can both send $(3, 4)$ to $(5, 0)$, but they are different maps. The reflection $\begin{pmatrix} 0.6 & 0.8 \\ 0.8 & -0.6 \end{pmatrix}$, whose mirror is orthogonal to $(-1, 2)$, has determinant $-1$ and reverses the orientation of the plane. The rotation has determinant $c^{2} + s^{2} = 1$ and keeps it. @fig:qrl-reflection-rotation shows the difference on a shape that is not symmetric.

::: figure fig:qrl-reflection-rotation {fig=c3-qrl-reflection-rotation width=0.95}
A letter F (grey, left of each panel) and its images. (a) The reflection with the matrix $\begin{pmatrix} 0.6 & 0.8 \\ 0.8 & -0.6 \end{pmatrix}$ maps it to a mirror image (accent): the letter reads backward, and the determinant is $-1$. (b) The rotation with $c = 0.6$ and $s = 0.8$ maps it to a turned copy (accent) that still reads forward, and the determinant is $+1$. Both maps send $(3, 4)$ to $(5, 0)$; the dashed line in (a) is the mirror.
:::

## Computing c and s without overflow

The formula @eq:qrl-givens-cs squares $a$ and $b$. In double precision $a^{2}$ overflows when $\lvert a \rvert > 1.3 \cdot 10^{154}$, and it rounds to 0 when $\lvert a \rvert < 1.5 \cdot 10^{-162}$, even though $r$ itself is a normal number. The cure is to divide by the larger of the two first.

::: algorithm alg:qrl-givens (A Givens rotation without overflow)
1. if $b = 0$: return $c = 1$, $s = 0$, $r = a$
2. if $\lvert b \rvert > \lvert a \rvert$:
3. | $t \leftarrow a/b$, $\tau \leftarrow \operatorname{sign}(b) \sqrt{1 + t^{2}}$, $s \leftarrow 1/\tau$, $c \leftarrow t/\tau$, $r \leftarrow b \tau$
4. else:
5. | $t \leftarrow b/a$, $\tau \leftarrow \operatorname{sign}(a) \sqrt{1 + t^{2}}$, $c \leftarrow 1/\tau$, $s \leftarrow t/\tau$, $r \leftarrow a \tau$
:::

::: proposition prop:qrl-givens-safe (The rotation is safe)
In exact arithmetic @alg:qrl-givens returns $c$, $s$ and $r$ with $c^{2} + s^{2} = 1$ and $\begin{pmatrix} c & s \\ -s & c \end{pmatrix} \begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} r \\ 0 \end{pmatrix}$, and $\lvert r \rvert = \sqrt{a^{2} + b^{2}}$. Every intermediate quantity is bounded in absolute value by $\sqrt{2}$ or by $\lvert r \rvert$. So in floating point no intermediate result overflows unless $r$ does.
:::

::: proof
Take the case $\lvert b \rvert > \lvert a \rvert$; the other is the same with $a$ and $b$ exchanged, and the case $b = 0$ is direct. Then $\lvert t \rvert < 1$, so $1 \le 1 + t^{2} < 2$ and $1 \le \lvert \tau \rvert < \sqrt{2}$. The numbers $s = 1/\tau$ and $c = t/\tau$ have absolute values at most 1, and
$$ c^{2} + s^{2} = \frac{t^{2} + 1}{\tau^{2}} = 1 . $$
Next, $r = b \tau$ has $r^{2} = b^{2} (1 + a^{2}/b^{2}) = a^{2} + b^{2}$. Finally $c a + s b = (t a + b)/\tau = (a^{2}/b + b)/\tau = b \tau^{2}/\tau = r$, and $-s a + c b = (-a + t b)/\tau = 0$. The intermediate quantities are $t$, $1 + t^{2}$, $\tau$, $s$ and $c$, all at most 2 in absolute value, and $r$.
:::

When $\lvert a \rvert \ll \lvert b \rvert$ the quotient $t$ can underflow. This is harmless: $c$ is then tiny, and its absolute error is below the smallest normal number. The function `Givens` follows the algorithm:

```go file=examples/C3/qr/qr.go region=givens
switch {
case b == 0:
    c, s, r = 1, 0, a
case math.Abs(b) > math.Abs(a):
    t := a / b // |t| < 1
    u := math.Copysign(math.Sqrt(1+t*t), b)
    s = 1 / u
    c = t / u
    r = b * u
default:
    t := b / a // |t| <= 1
    u := math.Copysign(math.Sqrt(1+t*t), a)
    c = 1 / u
    s = t / u
    r = a * u
}
```

For $(3, 4)$ the program computes $t = 0.75$ and $\tau = 1.25$ exactly, and $c = 0.75/1.25$ rounds to the same double as $0.6$. So the test `TestGivens` finds $c = 0.6$, $s = 0.8$ and $r = 5$ in double precision. For $(3 \cdot 10^{200}, 4 \cdot 10^{200})$ the formula @eq:qrl-givens-cs gives $r = +\infty$, while `Givens` returns $r = 4.9999999999999995 \cdot 10^{200}$, one unit in the last place below $5 \cdot 10^{200}$. For $(3 \cdot 10^{-200}, 4 \cdot 10^{-200})$ the formula gives $r = 0$, because both squares underflow, and `Givens` returns $5 \cdot 10^{-200}$.

The function `math.Hypot` of Go computes $\sqrt{a^{2} + b^{2}}$ in the same way, by dividing by the larger number first.

## QR by rotations

A full $m \times n$ matrix can be reduced to triangular form by rotations. Column $k$ needs $m - k$ of them, each acting on two rows from column $k$ on, at $6 (n - k + 1)$ flops. The sum is $3 m n^{2} - n^{3}$ flops to leading order, half as much again as Householder QR. Rotations pay off when most of the entries below the diagonal are zero already. The most important case is the Hessenberg matrix, with zeros below the first subdiagonal. It is the form in which the QR algorithm for eigenvalues of Chapter 7 works.

To factor an upper Hessenberg matrix $H$ of order $n$, rotation $k$ acts on rows $k$ and $k + 1$ and makes the entry $(k + 1, k)$ zero:
$$ G_{n - 1} \cdots G_2 G_1 H = R , \qquad H = G_1^{\mathsf T} G_2^{\mathsf T} \cdots G_{n - 1}^{\mathsf T} R = Q R . $$ {#eq:qrl-hessenberg-qr}
Rotation $k$ costs $6 (n - k + 1)$ flops, so the factorization costs $3 n^{2}$ flops to leading order, against $\tfrac43 n^{3}$ for Householder QR of a full matrix. The function `HessenbergQR` returns $R$ and the pairs $(c_k, s_k)$. The test `TestHessenbergQR` factors a random Hessenberg matrix of order 8 by 7 rotations and finds $\lVert H - Q R \rVert_F / \lVert H \rVert_F = 1.7 \cdot 10^{-16}$. @fig:qrl-givens-order shows the order of the rotations for a Hessenberg and for a full matrix.

::: figure fig:qrl-givens-order {fig=c3-qrl-givens-order width=0.95}
The order in which Givens rotations make entries zero. (a) For a Hessenberg matrix of order 6, the five entries below the diagonal (accent) are made zero by the rotations 1 to 5, each on two adjacent rows. (b) For a full $6 \times 4$ matrix, the 14 entries below the diagonal are made zero column by column from the bottom up, each by a rotation of two adjacent rows. The number in each cell is the step at which it becomes zero.
:::

The product $R Q = R G_1^{\mathsf T} \cdots G_{n - 1}^{\mathsf T}$ is again upper Hessenberg. The rotation $G_k^{\mathsf T}$ on the right combines columns $k$ and $k + 1$, so it can create a nonzero entry only in position $(k + 1, k)$. The test checks that every entry below the first subdiagonal of $R Q$ is exactly zero. This is the step of the QR algorithm of Chapter 7: one step costs $O(n^{2})$ flops on a Hessenberg matrix, against $O(n^{3})$ on a full one.

::: check chk:qrl-givens
1. Find $c$, $s$ and $r$ for $(a, b) = (-1, 1)$ with @alg:qrl-givens.
2. Why does $G(i, k) A$ cost $6$ flops per column, whatever the number of rows?
3. A reflection and a rotation both send $(3, 4)$ to $(5, 0)$. What are their determinants?
:::
