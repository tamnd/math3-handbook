---
title: Four lines
---

## The theorem

We come back to the question of @sec:grsm-opening. Let $L_1, \dots, L_4$ be lines in $\mathbb{P}^3$ with Plücker coordinates $p_1, \dots, p_4 \in k^6$. A line $p$ meets all four if and only if
$$ Q(p) = 0 \quad \text{and} \quad B(p_1, p) = B(p_2, p) = B(p_3, p) = B(p_4, p) = 0 . $$ {#eq:grsm-system}
The numbers $b_{ij} = B(p_i, p_j)$ tell which of the four lines meet each other. From them we form
$$ x = b_{12}b_{34} , \quad y = b_{13}b_{24} , \quad z = b_{14}b_{23} , \qquad \Delta = x^2 + y^2 + z^2 - 2xy - 2yz - 2zx . $$ {#eq:grsm-delta}
If we multiply one of the vectors $p_i$ by $c \in k^*$, then $x$, $y$ and $z$ are multiplied by $c$, and $\Delta$ by $c^2$. So the condition $\Delta \ne 0$ depends only on the lines.

::: theorem thm:grsm-four-lines (Four lines)
Let $k$ be an algebraically closed field of any characteristic.

1. If $\Delta \ne 0$, then exactly two lines in $\mathbb{P}^3$ meet all four lines $L_1, \dots, L_4$. The condition $\Delta \ne 0$ holds on a nonempty open subset of the irreducible variety $\mathrm{Gr}(2, 4)^4$.
2. Let $L_1, L_2, L_3$ be pairwise skew, and let $L_4$ be skew to $L_2$. Then there are coordinates $(u, v)$ in which the lines are $u = 0$, $v = 0$, $u = v$ and $u = Av$ with a $2 \times 2$ matrix $A$. The common transversals correspond to the eigenlines of $A$. There are two if $A$ has two different eigenvalues, and one if $A$ has only one eigenvalue and is not a scalar matrix. If $A$ is a scalar matrix, there are infinitely many. With the Plücker coordinates of @ex:grsm-four-equations, $\Delta = (\operatorname{tr} A)^2 - 4 \det A$.
:::

::: proof
1. *Two transversals.* We have $b_{ii} = 2Q(p_i) = 0$. So the symmetric matrix $(b_{ij})$ has zeros on the diagonal, and the expansion of its determinant gives $\det (b_{ij}) = \Delta$. Let $\Delta \ne 0$. Then $p_1, \dots, p_4$ are linearly independent, since a relation between them would be a relation between the rows of $(b_{ij})$. Let $M$ be their span in $k^6$, and let $M^\perp$ be the space of all $p$ with $B(p_i, p) = 0$ for all $i$. The form $B$ is [[nondegenerate-form|nondegenerate]] on $k^6$, so $\dim M^\perp = 6 - 4 = 2$. It is nondegenerate on $M$, because $\Delta \ne 0$, so $M \cap M^\perp = 0$ and $k^6 = M \oplus M^\perp$. Hence $B$ is nondegenerate on $M^\perp$, too.

   Let $m, n$ be a basis of $M^\perp$. By @eq:grsm-system the transversals are the zeros $[s : t] \in \mathbb{P}^1$ of
$$ Q(sm + tn) = Q(m)s^2 + B(m, n)st + Q(n)t^2 . $$ {#eq:grsm-pencil-form}
   The matrix of $B$ in the basis $m, n$ has the determinant $4Q(m)Q(n) - B(m, n)^2 \ne 0$. So the discriminant of the form @eq:grsm-pencil-form is not $0$. The form is not $0$, and it is a product of two linear forms (@prop:pvar-line-hypersurface). If they were proportional, the form would be $c(\alpha s + \beta t)^2$ with the discriminant $(2c\alpha\beta)^2 - 4c^2\alpha^2\beta^2 = 0$. So there are exactly two zeros. This works in characteristic $2$ as well.

   *An open set.* The variety $\mathrm{Gr}(2, 4)^4$ is irreducible by @prop:vdim-product. On each product of four charts $\Delta$ is a polynomial in the coordinates of the charts. So $\Delta \ne 0$ is an open condition. By part 2, which does not use part 1, the matrix $A$ with the diagonal entries $0$ and $1$ gives four lines with $\Delta = 1$. So the open set is not empty.
2. *Coordinates.* Let $L_i = \mathbb{P}(U_i)$ with planes $U_i \subset k^4$. Since $U_1 \cap U_2 = 0$, we have $k^4 = U_2 \oplus U_1$, and we write vectors as $(u, v)$ with $u \in U_2$ and $v \in U_1$. So $L_1$ is $u = 0$ and $L_2$ is $v = 0$. The plane $U_3$ meets $U_1$ and $U_2$ only in $0$, so both projections $U_3 \to U_2$ and $U_3 \to U_1$ are isomorphisms. Hence $U_3$ is the graph of an isomorphism $U_1 \to U_2$. We choose a basis of $U_1$ and take its image as the basis of $U_2$. Then $L_3$ is $u = v$. The plane $U_4$ meets $U_2$ only in $0$. So it is the graph of a linear map $U_1 \to U_2$, that is, $L_4$ is $u = Av$.

   *Transversals.* By @ex:grsm-golden, whose argument holds for every matrix $A$, the transversals are the lines $T_a$ for the eigenvectors $a$ of $A$. Proportional vectors give the same line. Different eigenlines give different lines, since $T_a$ meets $L_2$ in $[a : 0]$. A $2 \times 2$ matrix over $k$ has two eigenlines if its eigenvalues are different. If the only eigenvalue is $\lambda$, the eigenlines are those of $\ker(A - \lambda)$. This kernel has dimension $1$, or it is $k^2$ and $A = \lambda$.

   *The number $\Delta$.* With the coordinates of @ex:grsm-four-equations we get $b_{12} = b_{13} = b_{23} = b_{24} = 1$, $b_{14} = \det A$ and $b_{34} = 1 - \operatorname{tr} A + \det A$. So $y = 1$, $z = \det A$ and $x = y + z - \operatorname{tr} A$. As $\Delta = (x - y - z)^2 - 4yz$, we obtain $\Delta = (\operatorname{tr} A)^2 - 4\det A$.
:::

In part 2 there are exactly two transversals if and only if $\Delta \ne 0$, since $\Delta$ is the discriminant of the characteristic polynomial of $A$. In classical geometry one says that four lines are in *general position*, and then one has to say what this means. Here it means $\Delta \ne 0$.

What does the picture look like? The transversals $T_a$ of the first three lines cover the points $[sa : ta]$, that is, the points $[u : v]$ with $u$ and $v$ proportional. These are the points of the quadric $u_0v_1 = u_1v_0$. The lines $L_1$, $L_2$, $L_3$ belong to one family of lines on this quadric, and the transversals are the other family. The line $L_4$ meets the quadric in two points, or in one, or lies in it. Through each common point goes one transversal (@fig:grsm-ruling).

::: figure fig:grsm-ruling {fig=g7-grsm-ruling width=0.7}
Three skew lines lie on one quadric surface, and their transversals are the lines of the other family. A fourth line cuts the surface in two points. Through each of these points goes a line that meets all four.
:::

## How to compute the transversals

::: algorithm alg:grsm-transversals (Common transversals of four lines)
*Input:* the Plücker coordinates $p_1, \dots, p_4$ of four lines over a field $K$. *Output:* the lines over $K$ that meet all four, or the answer "infinitely many over an algebraic closure of $K$".

1. Find a basis of the space of all $p \in K^6$ with $B(p_i, p) = 0$ for $i = 1, 2, 3, 4$.
2. If the dimension is at least $3$, answer "infinitely many" and stop.
3. Let $m, n$ be the basis. Compute the form @eq:grsm-pencil-form. If all its coefficients are $0$, answer "infinitely many" and stop.
4. Find the zeros $[s : t]$ of the form in $\mathbb{P}^1(K)$. Return the lines $sm + tn$.
:::

In step 2 the answer is right: a space of dimension at least $3$ gives a projective space of dimension at least $2$. Its intersection with the hypersurface $Q = 0$ has dimension at least $1$ (@cor:vdim-many-equations). The function `Transversals` in `examples/G7/grassmannian` works over $\mathbb{F}_p$. For the golden ratio matrix it finds two lines over $\mathbb{F}_{11}$, one line over $\mathbb{F}_5$ and no line over $\mathbb{F}_2$ and $\mathbb{F}_3$. Over $\mathbb{F}_{11}$ the eigenvalues are $8$ and $4$, since $8 + 4 = 1$ and $8 \cdot 4 = -1$ there.

## Rules for special positions

There is an older way to find the number two: move the lines into a special position in which we can see the answer.

::: proposition prop:grsm-rules (Conditions on lines in space)
Let $M, M'$ be lines, $P, P'$ points and $H, H'$ planes in $\mathbb{P}^3$.

1. If $M$ and $M'$ meet in exactly one point $P$ and lie in the plane $H$, then the lines that meet both are the lines through $P$ and the lines in $H$.
2. If $P \notin M$, the lines through $P$ that meet $M$ form the pencil of $P$ in the plane of $P$ and $M$. If $M \not\subset H$, the lines in $H$ that meet $M$ form the pencil of the point $M \cap H$ in $H$.
3. If $P \in H$, $P \notin M$ and $M \not\subset H$, then exactly one line of the pencil $(P, H)$ meets $M$.
4. If $P \ne P'$, exactly one line contains $P$ and $P'$. If $H \ne H'$, exactly one line lies in $H$ and $H'$. If $P \notin H$, no line contains $P$ and lies in $H$.
:::

::: proof
1. Let $L$ meet both lines. If $P \notin L$, then $L$ meets $M$ and $M'$ in two different points of $H$, so $L \subset H$. Conversely, a line through $P$ meets both, and so does a line in $H$, because two lines in a plane meet.
2. A line through $P$ and a point of $M$ lies in the plane of $P$ and $M$, and every line in this plane meets $M$. A line in $H$ meets $M$ in a point of $M \cap H$, and this is one point.
3. The common point of the line with $M$ must be the point $M \cap H$. It is different from $P$, so there is exactly one line.
4. This is linear algebra.
:::

In the nineteenth century these rules were written as products and sums. For a flag $P \in M \subset H$ let $\sigma_1$ stand for the condition "meets $M$", $\sigma_2$ for "contains $P$" and $\sigma_{11}$ for "lies in $H$". Let $\sigma_{21}$ stand for "contains $P$ and lies in $H$", and $\sigma_{22}$ for "is $M$". A product means that both conditions hold, each for its own flag. A sum means that one of them holds. Then the rules are
$$ \sigma_1^2 = \sigma_2 + \sigma_{11} , \quad \sigma_1\sigma_2 = \sigma_1\sigma_{11} = \sigma_{21} , \quad \sigma_1\sigma_{21} = \sigma_2^2 = \sigma_{11}^2 = \sigma_{22} , \quad \sigma_2\sigma_{11} = 0 . $$ {#eq:grsm-rules}
We can now calculate as in a ring:
$$ \sigma_1^4 = (\sigma_2 + \sigma_{11})^2 = \sigma_2^2 + 2\sigma_2\sigma_{11} + \sigma_{11}^2 = 2\sigma_{22} . $$ {#eq:grsm-sigma-four}
This way to compute with conditions is the **Schubert calculus**. The result says that two lines meet four given lines.

::: example ex:grsm-special (What the calculation shows)
Let $L_1$ and $L_2$ meet in the point $P$ and span the plane $H$. Let $L_3$ and $L_4$ meet in $P'$ and span $H'$, with $P \notin H'$ and $P' \notin H$. By rule 1 a common transversal contains $P$ or lies in $H$, and it contains $P'$ or lies in $H'$. By rule 4 there are exactly two such lines: the line $PP'$ and the line $H \cap H'$. They are different, since $P \notin H'$.

So @eq:grsm-sigma-four is a true statement about four lines in this special position. Does it say anything about other positions? Not without a proof that the number stays the same. For our problem we have a proof. Here $b_{12} = b_{34} = 0$, so $x = 0$ and $\Delta = (y - z)^2$. This is not $0$. Suppose that $\Delta = 0$. If the four points $p_i$ are linearly dependent, then infinitely many lines meet all four. If they are independent, then $B$ is degenerate on their span, so it is degenerate on the orthogonal space too. Then the form @eq:grsm-pencil-form has the discriminant $0$, and it does not have exactly two zeros. But here there are exactly two transversals. The number two of @thm:grsm-four-lines holds for all lines with $\Delta \ne 0$, the special ones and the general ones.
:::

For other problems this step is harder. In Schubert's time the number was assumed to stay the same, as long as it remains finite. The fifteenth problem of Hilbert asks for a proof [@hilbert1902b]. The theorem below is one form of the answer. We state it without proof. A *full flag* $E$ in $k^n$ is a chain of subspaces as in @eq:grsm-flag, and $X_I(E)$ is the Schubert variety for the flag $E$ in place of the standard one. Its codimension in $\mathrm{Gr}(r, n)$ is $r(n - r) - d(I)$.

::: theorem thm:grsm-schubert (Schubert calculus, stated)
Let $k$ be algebraically closed of characteristic $0$, and let $0 < r < n$.

1. Let the codimensions of $X_{I_1}, \dots, X_{I_m}$ have the sum $r(n - r)$. There is a nonempty open set of lists $(E^1, \dots, E^m)$ of full flags for which $X_{I_1}(E^1) \cap \dots \cap X_{I_m}(E^m)$ is a finite set. The number $N(I_1, \dots, I_m)$ of its points is the same for all lists in this open set.
2. There is a commutative ring whose additive group has a basis of elements $\sigma_I$, one for each Schubert cell, such that $N(I_1, \dots, I_m)$ is the coefficient of the class of a point in the product $\sigma_{I_1} \cdots \sigma_{I_m}$.
:::

Part 1 follows from the theorem of Kleiman on general translates [@kleiman1974]. For part 2 see [@kleimanlaksov1972] and Chapters 3 and 4 of [@eisenbudharris2016]. For $\mathrm{Gr}(2, 4)$ the ring has six basis elements: $1$ and $\sigma_1, \sigma_2, \sigma_{11}, \sigma_{21}, \sigma_{22}$, with the products @eq:grsm-rules. @exr:grsm-catalan and @exr:grsm-quintic use the theorem in other Grassmannians.

::: check chk:grsm-four-lines
1. The lines $L_1, L_2, L_3$ are pairwise skew, and $L_4$ lies on the quadric of their transversals, in the family of $L_1$. How many common transversals are there? What is $A$?
2. Compute $\Delta$ if $L_1$ meets both $L_2$ and $L_3$. What does the theorem say in this case?
3. Use @eq:grsm-rules to find $\sigma_1^3$, and say what the result means.
:::
