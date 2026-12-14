---
title: Solutions
---

## Check yourself

::: answer chk:axioms
1. The line $y = 2x$ is closed: $(a, 2a) + (b, 2b) = (a + b, 2(a + b))$ and $c(a, 2a) = (ca, 2(ca))$. The line $y = 2x + 1$ is not: $(0, 1) + (0, 1) = (0, 2)$ is off it, and so is $0(0, 1) = (0, 0)$.
2. By rules 1 and 4, $(-\mathbf{v}) + \mathbf{v} = \mathbf{v} + (-\mathbf{v}) = \mathbf{0}$. So $\mathbf{v}$ adds to $-\mathbf{v}$ to give $\mathbf{0}$, and part 2 of @prop:zero-unique, applied to the vector $-\mathbf{v}$, gives $\mathbf{v} = -(-\mathbf{v})$.
3. Rules 1, 2, 5, 6 and 7 hold. Each sum $(x, y) \oplus \mathbf{z}$ has second entry 0, so no zero vector exists when $y \neq 0$: rules 3 and 4 fail. Rule 8 fails too: $(1 + 1)(0, 1) = (0, 2)$, while $1(0, 1) \oplus 1(0, 1) = (0, 0)$.
:::

::: answer chk:examples
1. $2 - 2x + 2x^3 - 3x + 3x^2 = 2 - 5x + 3x^2 + 2x^3$, with the coefficients $(2, -5, 3, 2)$.
2. A function on $\{a, b\}$ is the pair of its values $(f(a), f(b))$, and the operations act on each value. So $\mathcal{F}(S)$ is $\mathbb{R}^2$ in disguise.
3. With weights $\alpha$ and $\beta$, the first two terms give $0\alpha + 2\beta = 1$ and $\alpha + \beta = 3$, so $\beta = \tfrac12$ and $\alpha = \tfrac52$. Both sides obey @eq:fibonacci-rule and agree in the first two terms, so they agree in all terms.
:::

::: answer chk:subspaces
1. The plane $x + y + z = 0$ is a subspace, the null space of $\begin{bmatrix} 1 & 1 & 1 \end{bmatrix}$. The plane $x + y + z = 1$ misses $\mathbf{0}$. The set $xyz = 0$ contains $(1, 1, 0)$ and $(0, 0, 1)$ but not their sum $(1, 1, 1)$.
2. Yes. The zero matrix has trace 0, and the trace of $A + B$ is $\operatorname{tr} A + \operatorname{tr} B$ and the trace of $cA$ is $c \operatorname{tr} A$.
3. The condition $p(0) = p(1)$ is the homogeneous equation $p(0) - p(1) = 0$, so it gives a subspace. The condition $p(0) = 1$ does not: the zero polynomial fails it.
:::

::: answer chk:span
1. $a(1, 0, 1) + b(0, 1, 1) = (a, b, a + b)$. With $a = 1$ and $b = 2$ this is $(1, 2, 3)$, so yes.
2. Yes. $a(1 + x) + b(1 - x) = (a + b) + (a - b)x$ equals $c_0 + c_1x$ for $a = \tfrac12(c_0 + c_1)$ and $b = \tfrac12(c_0 - c_1)$. In particular $x = \tfrac12(1 + x) - \tfrac12(1 - x)$.
3. The combinations are $\begin{bmatrix} a & b \\ b & c \end{bmatrix}$, so the three matrices span the symmetric $2 \times 2$ matrices.
:::

::: answer chk:column-null
1. $N(A)$ is the line $\operatorname{span}((-1, 1))$, that is $y = -x$, and $C(A)$ is the line $\operatorname{span}((1, 1))$, that is $y = x$.
2. $N(A) = \{\mathbf{0}\}$, since $A\mathbf{x} = \mathbf{0}$ gives $\mathbf{x} = A^{-1}\mathbf{0} = \mathbf{0}$, and $C(A) = \mathbb{R}^n$, since $\mathbf{x} = A^{-1}\mathbf{b}$ solves $A\mathbf{x} = \mathbf{b}$ for each $\mathbf{b}$.
3. No: $2 - 3 + 4 = 3 \neq 0$.
:::

::: answer chk:sums
1. The $x$-axis lies in the plane $z = 0$. So $U + W = W$ and $U \cap W = U$. The sum is not direct, since $U \cap W \neq \{\mathbf{0}\}$.
2. Each $p$ is $p(0) + (p - p(0))$, a constant plus a polynomial with the value 0 at 0. A constant $c$ with $c = 0$ at 0 is the zero polynomial, so $U \cap W = \{0\}$ and $\mathcal{P}_2 = U \oplus W$.
3. $(3, 1) = (x - y)(1, 0) + y(1, 1)$ with $x = 3$, $y = 1$: the parts are $(2, 0)$ and $(1, 1)$.
:::

::: answer chk:fields
1. $(1, 1, 0) + (0, 1, 1) = (1, 0, 1)$ and $(1, 0, 1) + (1, 0, 1) = (0, 0, 0)$.
2. $\{000, 111\}$ is a subspace: it contains $000$, and $111 + 111 = 000$. The set $\{000, 100, 010\}$ is not, since $100 + 010 = 110$ is not in it.
3. The data go to places 3, 5, 6, 7 as $0, 0, 0, 1$, and $c_1 = c_2 = c_4 = 1$, so the code word is $1101001$. If bit 2 changes, the received word $1001001$ has 1s at places 1, 4, 7, and the syndrome is column 1 plus column 4 plus column 7, which is $(0, 1, 0)$, the number 2.
:::

## Exercises

::: solution exr:which-subspaces
1. A subspace: it is the null space of $\begin{bmatrix} 1 & -2 & 0 \\ 0 & 0 & 1 \end{bmatrix}$, the line spanned by $(2, 1, 0)$.
2. Not a subspace. It is the union of the lines $y = x$ and $y = -x$, and $(1, 1) + (1, -1) = (2, 0)$ is on neither. Condition 2 fails.
3. A subspace: the null space of $\begin{bmatrix} 1 & -1 & 3 \end{bmatrix}$.
4. Not a subspace. It holds $(1, 0)$ and $(0, -1)$ but not $(1, -1)$. Condition 2 fails; conditions 1 and 3 hold.
5. A subspace. Each condition is a homogeneous linear equation in the coefficients, so each gives a subspace, and the set is their intersection (@prop:sum-intersection).
:::

::: solution exr:span-membership
1. $a(1, 0, 1) + b(1, 1, 2) = (a + b, b, a + 2b)$. For $(3, 1, 5)$ the first two entries give $b = 1$, $a = 2$, and then $a + 2b = 4 \neq 5$, so it is not in the span. For $(1, 2, 3)$ they give $b = 2$, $a = -1$, and $a + 2b = 3$: it is in the span, as $-(1, 0, 1) + 2(1, 1, 2)$.
2. $a(1 + x) + b(x - x^2) + c(1 + x^2) = (a + c) + (a + b)x + (c - b)x^2$. The equations $a + c = 2$, $a + b = 3$, $c - b = -1$ have the solutions $a = t$, $b = 3 - t$, $c = 2 - t$ for each $t$. So the polynomial is in the span, for example as $3(x - x^2) + 2(1 + x^2)$ with $t = 0$. The weights are not unique, because $1 + x^2 = (1 + x) - (x - x^2)$; Chapter 5 studies this.
3. $(x, y) = \tfrac12(x + y)(1, 1) + \tfrac12(x - y)(1, -1)$.
:::

::: solution exr:axioms-check
1. The addition, the zero and the negatives are those of $\mathbb{R}^2$, so rules 1 to 4 hold, and rule 5 holds since $1 \ge 0$. Rule 7 holds: both sides are $\mathbf{0}$ when $c < 0$. Rule 6 fails: $((-1)(-1)) \odot \mathbf{v} = \mathbf{v}$, but $(-1) \odot ((-1) \odot \mathbf{v}) = \mathbf{0}$. Rule 8 fails: $(1 + (-1)) \odot \mathbf{v} = \mathbf{0}$, but $1 \odot \mathbf{v} + (-1) \odot \mathbf{v} = \mathbf{v}$.
2. The zero vector is 1, since $x \oplus 1 = x$, and the negative of $x$ is $1/x$, since $x \oplus (1/x) = 1$. The sum $xy$ and the power $x^c$ of positive numbers are positive. The eight rules are the laws $xy = yx$, $(xy)z = x(yz)$, $x \cdot 1 = x$, $x \cdot (1/x) = 1$, $x^1 = x$, $x^{cd} = (x^d)^c$, $(xy)^c = x^cy^c$ and $x^{c+d} = x^cx^d$. All hold, so $V$ is a vector space.
3. The zero vector is $-1$, since $x \oplus (-1) = x$, and the negative of $x$ is $-x - 2$. Let $\varphi(x) = x + 1$. Then $\varphi(x \oplus y) = \varphi(x) + \varphi(y)$ and $\varphi(c \odot x) = c\varphi(x)$, so the new operations are the usual ones after the shift by 1. Each rule follows from the same rule for real numbers; for example $(c + d) \odot x = (c + d)x + c + d - 1 = (c \odot x) \oplus (d \odot x)$. So it is a vector space.
:::

::: solution exr:null-column-small
1. $\operatorname{rref}(A) = \begin{bmatrix} 1 & 2 \\ 0 & 0 \end{bmatrix}$ and $\mathbf{s} = (-2, 1)$. $C(A)$ is the line through $(1, 3)$, with the equation $3b_1 - b_2 = 0$.
2. $A$ is already reduced, with $x_3$ free and $\mathbf{s} = (1, -2, 1)$. There are two pivots, so $C(A) = \mathbb{R}^2$ and there is no equation.
3. Both columns have pivots, so $N(A) = \{\mathbf{0}\}$ and there are no special solutions. Elimination on $[A \mid \mathbf{b}]$ leaves the last row $0 = b_1 - 2b_2 + b_3$, the equation of the plane $C(A)$.
:::

::: solution exr:f2-arithmetic
1. $(1, 0, 1, 1) + (1, 1, 0, 1) = (0, 1, 1, 0)$. The span is $\{0000, 1100, 0110, 1010\}$.
2. Addition: $0 + a = a$, $1 + 1 = 2$, $1 + 2 = 0$, $2 + 2 = 1$. Multiplication: $0a = 0$, $1a = a$, $2 \cdot 2 = 1$. The inverses are $1^{-1} = 1$ and $2^{-1} = 2$. The other rules hold because they hold for whole numbers and the remainder of a sum or product depends only on the remainders, as for $\mathbb{F}_2$.
3. $3^2 = 9$ vectors. Each line through the origin is $\{\mathbf{0}, \mathbf{v}, 2\mathbf{v}\}$ with two nonzero vectors, and the 8 nonzero vectors fall into $8/2 = 4$ lines.
:::

::: solution exr:sum-intersection-small
1. $(x, y, z) = (x, y - z, 0) + z(0, 1, 1)$, so $U + W = \mathbb{R}^3$. A vector $t(0, 1, 1)$ of $U$ has $t = 0$, so $U \cap W = \{\mathbf{0}\}$, and $\mathbb{R}^3 = U \oplus W$.
2. $W'$ is the plane $x - y + z = 0$. $U + W' = \mathbb{R}^3$, since it contains $U$ and $(0, 1, 1)$. $U \cap W'$ is given by $z = 0$ and $x = y$, the line spanned by $(1, 1, 0)$. That sum is not direct.
:::

::: solution exr:null-column-space
1. $R_2 \to R_2 - 2R_1$, $R_3 \to R_3 - 3R_1$ and $R_3 \to R_3 - R_2$ give $\operatorname{rref}(A) = \begin{bmatrix} 1 & 2 & 0 & 3 \\ 0 & 0 & 1 & -2 \\ 0 & 0 & 0 & 0 \end{bmatrix}$. The special solutions are $\mathbf{s}_1 = (-2, 1, 0, 0)$ and $\mathbf{s}_2 = (-3, 0, 2, 1)$, and $N(A) = \operatorname{span}(\mathbf{s}_1, \mathbf{s}_2)$.
2. $C(A) = \operatorname{span}((1, 2, 3), (0, 1, 1))$, the pivot columns. The same steps on $[A \mid \mathbf{b}]$ leave $0 = -b_1 - b_2 + b_3$, so $C(A)$ is the plane $b_1 + b_2 - b_3 = 0$.
3. $(1, 3, 4)$ passes, with $1 + 3 - 4 = 0$, and $(1, 3, 5)$ fails. For $(1, 3, 4)$ the reduced augmented matrix has the last column $(1, 1, 0)$, so the algorithm returns $\mathbf{x} = (1, 0, 1, 0)$, and $A\mathbf{x} = \mathbf{a}_1 + \mathbf{a}_3 = (1, 3, 4)$. All solutions are $(1, 0, 1, 0) + c_1\mathbf{s}_1 + c_2\mathbf{s}_2$.
:::

::: solution exr:recurrence-subspace
1. The zero sequence obeys the rule. If $\mathbf{a}$ and $\mathbf{b}$ obey it, then $a_{k+2} + b_{k+2} = (a_{k+1} + b_{k+1}) + 2(a_k + b_k)$ and $ca_{k+2} = ca_{k+1} + 2ca_k$. So $W$ is a subspace by @thm:subspace-test.
2. The rule for $(1, r, r^2, \dots)$ reads $r^{k+2} = r^{k+1} + 2r^k$. For $k = 0$ this is $r^2 = r + 2$, so $r = 2$ or $r = -1$, and then each equation is $r^k$ times the first.
3. A sequence of $W$ is fixed by $a_0$ and $a_1$, since the rule gives the other terms one by one. The combination $\alpha(2^k) + \beta((-1)^k)$ has $a_0 = \alpha + \beta = 0$ and $a_1 = 2\alpha - \beta = 3$, so $\alpha = 1$ and $\beta = -1$. Hence $a_k = 2^k - (-1)^k$, which gives $0, 3, 3, 9, 15, \dots$
:::

::: solution exr:matrix-subspaces
Write $E_{ij}$ for the matrix with 1 in place $(i, j)$ and 0 elsewhere.

1. A subspace, spanned by $E_{11}$, $E_{12} + E_{21}$ and $E_{22}$.
2. A subspace, since the trace keeps sums and multiples. It is spanned by $E_{11} - E_{22}$, $E_{12}$ and $E_{21}$.
3. A subspace, spanned by $E_{11}$, $E_{12}$ and $E_{22}$.
4. Not a subspace: the zero matrix is not invertible.
5. Not a subspace: $E_{12}^2 = 0$ and $E_{21}^2 = 0$, but $(E_{12} + E_{21})^2 = I$.
6. A subspace: if $AB = BA$ and $A'B = BA'$, then $(A + A')B = B(A + A')$ and $(cA)B = B(cA)$. With $B = I + E_{12}$, the condition is $AE_{12} = E_{12}A$, that is $\begin{bmatrix} 0 & a_{11} \\ 0 & a_{21} \end{bmatrix} = \begin{bmatrix} a_{21} & a_{22} \\ 0 & 0 \end{bmatrix}$. So $a_{21} = 0$ and $a_{11} = a_{22}$, and the subspace is spanned by $I$ and $E_{12}$.
:::

::: solution exr:function-subspaces
1. A subspace: $0 + 0 = 0$ and $c \cdot 0 = 0$ at the point 0.
2. Not a subspace: the zero function fails.
3. A subspace: the condition is linear and the zero function obeys it.
4. Not a subspace: the constant 1 is in it and $-1$ times it is not.
5. A subspace: the sum is nonzero only at points where $f$ or $g$ is nonzero, and there are finitely many.
6. Not a subspace: the constant 1 is in it, and $2$ times it is not.
:::

::: solution exr:even-odd
1. $f$ has the even part $2x^2 + 5$ and the odd part $x^3 - x$. For $g$, $g(-x) = 1/(1 + x)$, so the even part is $\tfrac12\left(\frac{1}{1 - x} + \frac{1}{1 + x}\right) = \frac{1}{1 - x^2}$ and the odd part is $\frac{x}{1 - x^2}$.
2. For $p = a_0 + a_1x + \dots + a_nx^n$, $p(x) - p(-x) = 2\sum_{k \text{ odd}} a_kx^k$. So $p$ is even exactly when its odd coefficients are 0, and it is then a combination of even powers. In the same way the odd polynomials are the combinations of odd powers. Only 0 is both, and $p$ is the sum of its even terms and its odd terms, so $\mathcal{P}_n$ is the direct sum.
3. The two sets are $N(P - I)$ and $N(P + I)$, so they are subspaces. Each $\mathbf{v}$ is $\tfrac12(\mathbf{v} + P\mathbf{v}) + \tfrac12(\mathbf{v} - P\mathbf{v})$, and $P$ keeps the first part and negates the second, since $P^2 = I$. A vector with $P\mathbf{v} = \mathbf{v} = -\mathbf{v}$ is $\mathbf{0}$. For $(1, 2, 3, 4)$ the parts are $(2.5, 2.5, 2.5, 2.5)$ and $(-1.5, -0.5, 0.5, 1.5)$.
:::

::: solution exr:negatives-from-axioms
1. Suppose $c\mathbf{v} = \mathbf{0}$ and $c \neq 0$. Then $\mathbf{v} = 1\mathbf{v} = (c^{-1}c)\mathbf{v} = c^{-1}(c\mathbf{v}) = c^{-1}\mathbf{0} = \mathbf{0}$, by rules 5 and 6 and @prop:scalar-rules.
2. By rule 8 and @prop:scalar-rules, $c\mathbf{v} + (-c)\mathbf{v} = (c + (-c))\mathbf{v} = 0\mathbf{v} = \mathbf{0}$, so $(-c)\mathbf{v} = -(c\mathbf{v})$ by part 2 of @prop:zero-unique. By rules 7 and 4, $c\mathbf{v} + c(-\mathbf{v}) = c(\mathbf{v} + (-\mathbf{v})) = c\mathbf{0} = \mathbf{0}$, so $c(-\mathbf{v}) = -(c\mathbf{v})$ as well.
3. Add $-\mathbf{w}$ on the right of both sides. By rules 2, 4 and 3, the left side becomes $\mathbf{u} + (\mathbf{w} + (-\mathbf{w})) = \mathbf{u} + \mathbf{0} = \mathbf{u}$, and the right side becomes $\mathbf{v}$.
4. From $c\mathbf{v} = d\mathbf{v}$, add $-(d\mathbf{v}) = (-d)\mathbf{v}$ to both sides: $(c - d)\mathbf{v} = \mathbf{0}$ by rule 8. Since $\mathbf{v} \neq \mathbf{0}$, part 1 gives $c - d = 0$.
:::

::: hint exr:union-of-two
For part 1, suppose neither subspace holds the other, and take $\mathbf{u}$ in $U$ but not in $W$, and $\mathbf{w}$ in $W$ but not in $U$. Where can $\mathbf{u} + \mathbf{w}$ lie? If it lies in $U$, then $\mathbf{w} = (\mathbf{u} + \mathbf{w}) - \mathbf{u}$ does too. For part 2, $V$ itself is a subspace, so part 1 applies. For part 3, use @prop:sum-intersection. The Lean library proves parts 1 and 2 as `Math3.A1.union_isSubspace_iff` and `Math3.A1.union_ne_univ`.
:::

::: hint exr:hamming-distance
For part 1, a place of $\mathbf{u} + \mathbf{v}$ holds 1 exactly when the two words differ there. For part 2, a word $\mathbf{e}_j$ of weight 1 has $H\mathbf{e}_j$ equal to column $j$, which is not zero, and a word $\mathbf{e}_i + \mathbf{e}_j$ of weight 2 gives the sum of two different columns. For part 3, the sum of two code words is a code word, because the code is a subspace. There are 1, 7, 7 and 1 code words of weights 0, 3, 4 and 7.
:::

::: hint exr:same-null-space
For part 1, multiply $EA\mathbf{x} = \mathbf{0}$ by $E^{-1}$, and recall from Chapter 3 that $\operatorname{rref}(A) = EA$ for a product $E$ of elementary matrices. For part 2, $AB\mathbf{x} = A(B\mathbf{x})$. For part 3, apply part 2 to $(AB)B^{-1}$, and try $A = I$ and $B = 0$. For part 4, $A^{\mathsf T}A\mathbf{x} = \mathbf{0}$ gives $\lVert A\mathbf{x} \rVert^2 = 0$.
:::

::: hint exr:subspaces-of-plane
For part 1 use condition 3 of @thm:subspace-test. For part 2, the matrix with columns $\mathbf{v}$ and $\mathbf{w}$ is invertible, so each $\mathbf{b}$ is a combination of $\mathbf{v}$ and $\mathbf{w}$, and that combination lies in $S$.
:::

::: hint exr:finite-union
Use induction on $k$. If two of the $k + 1$ vectors $\mathbf{w} + t\mathbf{u}$ and $\mathbf{w} + t'\mathbf{u}$ lie in the same $U_i$, their difference $(t - t')\mathbf{u}$ does too, so $\mathbf{u}$ is in $U_i$, and then $\mathbf{w}$ is in $U_i$. For $i = 1$ the first fact fails, and for $i \ge 2$ the second fails. The proof needs $k + 1$ different scalars, and $\mathbb{F}_2$ has only two. In $F^2$ each line through the origin holds $q - 1$ of the $q^2 - 1$ nonzero vectors, and each nonzero vector lies on one line.
:::

::: hint exr:fibonacci-space
For part 2 the numbers are the roots of $r^2 = r + 1$, namely $\varphi$ and $\psi$, and the weights come from $F_0 = 0$ and $F_1 = 1$. For part 3, a `float64` holds about 16 significant digits. The relative error of the computed $\varphi^k / \sqrt5$ stays near $10^{-16}$, so its absolute error grows with $F_k$ and passes $\tfrac12$ when $F_k$ has about 15 digits. With the usual library power the rounded formula first fails at $k = 71$, where $F_{71} = 308061521170129$ and the formula gives one more. For part 4, $\lvert \psi \rvert < 1$, so $\psi^k$ tends to 0.
:::
