---
title: A group for each algebra
---

A matrix with four entries $a, b, c, d$ lies in $\operatorname{SL}_2$ if $ad - bc = 1$. This makes sense for entries in any commutative ring. So which group is $\operatorname{SL}_2$?

Fix a field $K$. In this chapter an algebra over $K$ is associative with a unit, and $\mathsf{CAlg}_K$ is the category of commutative algebras over $K$ and their homomorphisms. For $R$ in $\mathsf{CAlg}_K$ let $\operatorname{SL}_2(R)$ be the group of the $2 \times 2$ matrices over $R$ with determinant 1. Put
$$ H = K[a, b, c, d] / (ad - bc - 1) . $$
A homomorphism of algebras $H \to R$ is a choice of four elements of $R$ for $a, b, c, d$ with $ad - bc = 1$. So
$$ \operatorname{SL}_2(R) = \operatorname{Hom}(H, R) $$ {#eq:tnag-sl2-points}
as sets, where Hom is taken in $\mathsf{CAlg}_K$. A homomorphism $R \to R'$ acts on both sides by composition. One algebra $H$ stores all the groups $\operatorname{SL}_2(R)$.

::: example ex:tnag-sl2 (The group law of $\operatorname{SL}_2$ inside its algebra)
The elements $a, b, c, d$ of $H$ are functions: $a(g)$ is the entry of the matrix $g$ in row 1 and column 1. The matrix product says
$$ a(gh) = a(g) a(h) + b(g) c(h) . $$
We write the right-hand side as an element of $H \otimes H$, with functions of $g$ on the left and functions of $h$ on the right. This gives the *coproduct*:
$$ \begin{aligned} \Delta(a) &= a \otimes a + b \otimes c , & \Delta(b) &= a \otimes b + b \otimes d , \\ \Delta(c) &= c \otimes a + d \otimes c , & \Delta(d) &= c \otimes b + d \otimes d . \end{aligned} $$ {#eq:tnag-sl2-coproduct}
These four elements are the entries of the product of two matrices of determinant 1 over the commutative algebra $H \otimes H$. So $\Delta(a) \Delta(d) - \Delta(b) \Delta(c) = 1$, and $\Delta$ is a homomorphism $H \to H \otimes H$. The unit matrix gives $\varepsilon(a) = \varepsilon(d) = 1$, $\varepsilon(b) = \varepsilon(c) = 0$. The inverse matrix gives the antipode
$$ S(a) = d , \qquad S(b) = -b , \qquad S(c) = -c , \qquad S(d) = a . $$
For example $\sum S(a_1) a_2 = S(a) a + S(b) c = da - bc = 1 = \varepsilon(a)$.
:::

So $H$ is a commutative Hopf algebra, and its three maps are the product, the neutral element and the inverse of the group.

## Why the points over the field are not enough

Take $K = \mathbb{F}_2$ and the category of $\mathbb{Z}$-graded spaces $V = \bigoplus_n V_n$ of finite dimension. The forgetful functor $\omega$ forgets the grading. A family of linear maps $\theta_V$ that is natural and respects $\otimes$ is a number $t_n$ on each degree $n$, with $t_0 = 1$ and $t_{m + n} = t_m t_n$. So it is given by one unit $t = t_1$ with $t_n = t^n$. Over $\mathbb{F}_2$ the only unit is $1$. The group of these families is trivial, and the category is not the category of spaces.

Now allow scalars from an algebra $R$: let $\theta_V$ be an $R$-linear map of $V \otimes R$. The same computation gives $t \in R^\times$. So the families over $R$ form the group $R^\times$, and for a large $R$ this group sees all degrees. The rule $R \mapsto R^\times$ is a group in the sense of this chapter. No finite group has this category, since $\mathbb{Z}$-graded spaces have infinitely many simple objects.

The groups that we need are given by polynomial equations, as $\operatorname{SL}_2$, or they are limits of such groups. For such limits people also say *pro-algebraic group*. The main theorem of @sec:tnag-main-theorem says that no other groups occur.

::: check chk:tnag-opening
1. Read $\Delta(c)$ from the matrix product, and check $\sum S(b_1) b_2 = \varepsilon(b)$ in $H$.
2. How many elements has $\operatorname{SL}_2(\mathbb{F}_2)$? Which matrices $1 + eN$ lie in $\operatorname{SL}_2(\mathbb{F}_2[e])$, where $e^2 = 0$?
3. Find all natural families over $K = \mathbb{F}_3$ in the category of $\mathbb{Z}$-graded spaces that respect $\otimes$. Which $V$ do they not tell apart from the trivial one?
:::
