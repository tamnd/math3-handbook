---
title: An associative algebra behind L
---

## One rule for all modules

A module $V$ over a Lie algebra $L$ gives a linear map $\rho \colon L \to \operatorname{End}(V)$ that obeys one rule:
$$ \rho([x, y]) = \rho(x)\rho(y) - \rho(y)\rho(x) \qquad (x, y \in L) . $$ {#eq:pbw-rule}
The left side uses the bracket of $L$. The right side uses the product of $\operatorname{End}(V)$, and this product does not exist in $L$.

In Chapter 2 we computed with such products all the time. The rule $ef = fe + h$ holds on every module of $\mathfrak{sl}_2$. So does $[e, f^k] = kf^{k-1}(h - k + 1)$ (@lem:sltw-commutation), and $c = ef + fe + \tfrac12 h^2$ commutes with $e$, $h$ and $f$ on every module (@prop:sltw-c-central). None of the proofs looked at the module. They used only the brackets and the associative law. So they are computations in one algebra, in which $e$, $h$ and $f$ are symbols and the only rules are those that the brackets force.

## The algebra with that rule

Let us build this algebra. We start with the tensor algebra $T(L)$ (@def:talg-tensor-algebra). In it we can multiply elements of $L$ freely, and no rule holds between them. By @thm:talg-universal the linear map $\rho$ extends to a homomorphism of algebras $T(L) \to \operatorname{End}(V)$. By @eq:pbw-rule this homomorphism sends each of the elements
$$ x \otimes y - y \otimes x - [x, y] \qquad (x, y \in L) $$ {#eq:pbw-relators}
to $0$. So it sends the whole ideal $J$ that they generate to $0$. The quotient $U(L) = T(L)/J$ acts on $V$, for every module $V$.

If all brackets are $0$, the elements in @eq:pbw-relators are $x \otimes y - y \otimes x$. Then the quotient is the symmetric algebra $S(L)$ (@def:talg-symmetric-algebra). For a basis $x_1, \dots, x_n$ of $L$ it is the polynomial algebra in $n$ variables. In general $U(L)$ is a deformed version of the polynomials: a swap of two letters costs a bracket.

::: example ex:pbw-affine (The algebra with $[x, y] = y$)
Let $L$ have the basis $x, y$ with $[x, y] = y$. In $U(L)$ we have $xy = yx + y = y(x + 1)$. So $x$ passes $y$ and becomes $x + 1$:
$$ x\, y^b = y^b (x + b), \qquad g(x)\, y^b = y^b g(x + b) $$ {#eq:pbw-affine}
for every polynomial $g$. For instance $x^2y = y(x + 1)^2 = yx^2 + 2yx + y$. By @eq:pbw-affine every product of the letters $x$ and $y$ is a combination of the monomials $y^b x^a$.
:::

## How large is it?

The example leaves a question open. Are the monomials $y^bx^a$ linearly independent in $U(L)$? The ideal $J$ is large: it contains $u(x \otimes y - y \otimes x - [x, y])v$ for all $u, v \in T(L)$. Its elements may combine to a relation of low degree that nobody expects. A relation of degree $1$ would be the worst case, for then some $x \neq 0$ of $L$ would be $0$ in $U(L)$, and it would act as $0$ on every module.

This does happen when the bracket is not a Lie bracket.

::: example ex:pbw-no-jacobi (The Jacobi identity is needed)
Let $M$ have the basis $x, y, z$, with a bilinear alternating bracket given by $[x, y] = x$, $[y, z] = 0$ and $[z, x] = y$. The Jacobi sum is
$$ [x, [y, z]] + [y, [z, x]] + [z, [x, y]] = 0 + [y, y] + [z, x] = y , $$
so $M$ is not a Lie algebra. Let $A$ be the quotient of $T(M)$ by the elements @eq:pbw-relators. In an associative algebra the commutator satisfies the Jacobi identity. So the image of $y$ in $A$ is $0$. Then the image of $x = [x, y]$ is $0$ too. The three-dimensional space $M$ shrinks to the line of $z$, and $A = k[z]$.
:::

So the size of the quotient depends on the Jacobi identity. The rest of the chapter asks two questions. Does $L$ lie inside $U(L)$? What is a basis of $U(L)$? Section 10.4 answers both: for a Lie algebra no unexpected relation ever appears.

::: check chk:pbw-opening
1. Let $L$ be as in @ex:pbw-affine. Write $xyx$ and $x^2y^2$ as combinations of the monomials $y^bx^a$.
2. Which algebra is $U(L)$ for the Lie algebra $L = k$ of dimension $1$?
3. In @ex:pbw-no-jacobi, find a nonzero linear map $\rho \colon M \to k$ that obeys @eq:pbw-rule.
:::
