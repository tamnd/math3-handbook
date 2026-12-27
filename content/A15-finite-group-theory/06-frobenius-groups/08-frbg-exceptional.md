---
title: Exceptional characters and odd order
---

The proof of @thm:frbg-frobenius-wielandt induces a class function that is 0 at the element 1 and gets good control over the result. The same idea works for other subgroups. It became one of the main tools in the study of simple groups.

## Induction without loss

::: definition def:frbg-ti (Trivial intersection subgroup) {lean="none: not in Mathlib as a definition"}
A subgroup $A$ of a group $G$ is a **trivial intersection subgroup**, or TI subgroup, if $A \cap gAg^{-1} = 1$ for all $g \in G$ that do not lie in $N_G(A)$.
:::

Each normal subgroup is a TI subgroup, because then no $g$ is left. A subgroup of prime order is a TI subgroup too. A Frobenius complement $H$ is a TI subgroup with $N_G(H) = H$.

Let $A$ be a TI subgroup of a finite group $G$, and let $L = N_G(A)$ and $A^\# = A \setminus \{1\}$. We consider class functions of $L$ that are 0 outside $A^\#$. The next theorem says that induction to $G$ does not change their values on $A^\#$, and it does not change their inner products.

::: theorem thm:frbg-isometry (Isometry) {lean="none: induced characters are not in Mathlib in this form"}
Let $A$ be a trivial intersection subgroup of a finite group $G$ and $L = N_G(A)$. Let $\alpha$ and $\beta$ be class functions of $L$ that are 0 outside $A^\#$.

1. $\operatorname{Ind}_L^G\alpha$ is equal to $\alpha$ on $A^\#$. It is 0 at each element of $G$ that is not conjugate to an element of $A^\#$.
2. $\langle \operatorname{Ind}_L^G\alpha, \operatorname{Ind}_L^G\beta \rangle_G = \langle \alpha, \beta \rangle_L$.
:::

::: proof
*Part 1.* By @def:indr-induced-character the value of $\operatorname{Ind}_L^G\alpha$ at $g$ is the sum of all $\alpha(x^{-1}gx)$ with $x \in G$ and $x^{-1}gx \in L$, divided by $|L|$. Only the $x$ with $x^{-1}gx \in A^\#$ contribute. If $g$ is not conjugate to an element of $A^\#$, there are none, and the value is 0. Now let $g \in A^\#$ and $x^{-1}gx \in A^\#$. Then $g$ lies in $A \cap xAx^{-1}$, and $g \ne 1$. Since $A$ is a TI subgroup, $x \in L$. The terms with $x \in L$ all have the value $\alpha(g)$, because $\alpha$ is a class function of $L$. There are $|L|$ of them, so the value is $\alpha(g)$.

*Part 2.* By @thm:indr-frobenius-reciprocity the left side is $\langle \alpha, \operatorname{Res}_L^G\operatorname{Ind}_L^G\beta \rangle_L$. In this inner product only the elements of $A^\#$ contribute, since $\alpha$ is 0 elsewhere. On $A^\#$ we have $\operatorname{Ind}_L^G\beta = \beta$ by Part 1. So the inner product is $\langle \alpha, \beta \rangle_L$.
:::

How do we get class functions that are 0 outside $A^\#$? Take two irreducible characters of $L$ that are equal outside $A^\#$. Their difference has this property. It has the norm 2, that is, its inner product with itself is 2.

::: proposition prop:frbg-exceptional (Exceptional characters) {lean="none: not in Mathlib"}
Let $A$ be a TI subgroup of a finite group $G$ and $L = N_G(A)$. Let $\chi_1, \dots, \chi_n$ with $n \ge 2$ be different irreducible characters of $L$ that are equal to each other outside $A^\#$. Then there are different irreducible characters $\Theta_1, \dots, \Theta_n$ of $G$ and a sign $\varepsilon \in \{1, -1\}$ with
$$
\operatorname{Ind}_L^G(\chi_i - \chi_j) = \varepsilon(\Theta_i - \Theta_j) \quad \text{for all } i, j .
$$
All $\Theta_i$ have the same degree, and they are equal to each other at each element of $G$ that is not conjugate to an element of $A^\#$. For $a \in A^\#$ the number $\Theta_i(a) - \varepsilon\chi_i(a)$ is the same for all $i$.
:::

The characters $\Theta_1, \dots, \Theta_n$ are the **exceptional characters** of $G$ that belong to $\chi_1, \dots, \chi_n$.

::: proof
Put $\delta_i = \operatorname{Ind}_L^G(\chi_1 - \chi_i)$ for $i \ge 2$. It is a difference of characters, so it is a sum of irreducible characters of $G$ with integer coefficients. By @thm:frbg-isometry $\langle \delta_i, \delta_i \rangle = 2$, and $\langle \delta_i, \delta_j \rangle = 1$ for $i \ne j$. Hence $\delta_i$ is a sum of two different irreducible characters with coefficients 1 or $-1$. Also $\delta_i(1) = 0$ by Part 1 of the theorem. Degrees are positive, so one coefficient is 1 and the other is $-1$.

*The case $n = 2$.* Write $\delta_2 = \Theta_1 - \Theta_2$, with $\varepsilon = 1$.

*The case $n \ge 3$.* Both $\delta_2$ and $\delta_3$ have the form $\Phi - \Phi'$. Since $\langle \delta_2, \delta_3 \rangle = 1$, they have exactly one irreducible character in common, and it has the same coefficient $\varepsilon$ in both. Call it $\Theta_1$. Then $\delta_2 = \varepsilon(\Theta_1 - \Theta_2)$ and $\delta_3 = \varepsilon(\Theta_1 - \Theta_3)$ with $\Theta_2 \ne \Theta_3$. Let $i \ge 4$. If $\Theta_1$ did not occur in $\delta_i$, then both $\Theta_2$ and $\Theta_3$ would occur with the coefficient $-\varepsilon$, because $\langle \delta_i, \delta_2 \rangle = \langle \delta_i, \delta_3 \rangle = 1$. But the two coefficients of $\delta_i$ have different signs. So $\Theta_1$ occurs in $\delta_i$. Its coefficient is $\varepsilon$, since otherwise $\langle \delta_i, \delta_2 \rangle \le 0$. Hence $\delta_i = \varepsilon(\Theta_1 - \Theta_i)$. The $\Theta_i$ are different, because $\langle \delta_i, \delta_j \rangle = 1$ for $i \ne j$.

For all $i, j$ we have $\operatorname{Ind}_L^G(\chi_i - \chi_j) = \delta_j - \delta_i = \varepsilon(\Theta_i - \Theta_j)$, where $\delta_1 = 0$. The last two statements follow from Part 1 of @thm:frbg-isometry. For example, $\varepsilon(\Theta_i - \Theta_j) = \chi_i - \chi_j$ on $A^\#$.
:::

::: example ex:frbg-isometry-a5 (The normalizer of a Sylow 5-subgroup in A5)
Let $G = A_5$ and $A = \langle r \rangle$ with $r = (1\ 2\ 3\ 4\ 5)$. The order of $A$ is a prime, so $A$ is a TI subgroup. Its normalizer $L$ is a dihedral group $D_5$ of order 10. This group has two characters of degree 1, namely $1_L$ and the sign $\lambda$, which is $-1$ on the reflections. It has two irreducible characters $\chi_1, \chi_2$ of degree 2. They are 0 on the reflections. Put $\varphi = (1 + \sqrt5)/2$. Then
$$
\chi_1(r) = \varphi - 1, \quad \chi_1(r^2) = -\varphi, \quad \chi_2(r) = -\varphi, \quad \chi_2(r^2) = \varphi - 1 .
$$

@fig:frbg-isometry shows two class functions of $L$ and what induction makes of them.

*First class function.* Let $\alpha = \chi_1 - \chi_2$. It is $\sqrt5$ at $r^{\pm 1}$, $-\sqrt5$ at $r^{\pm 2}$, and 0 elsewhere. So $\operatorname{Ind}_L^G\alpha$ is $\sqrt5$ on the class of $r$, $-\sqrt5$ on the class of $r^2$, and 0 on the other classes. The table of @thm:ctab-a5 has two characters of degree 3. Let $\Theta_1$ be the one with $\Theta_1(r) = \varphi$, and $\Theta_2$ the one with $\Theta_2(r) = 1 - \varphi$. Then $\operatorname{Ind}_L^G\alpha = \Theta_1 - \Theta_2$. These are the exceptional characters, with $\varepsilon = 1$. Moreover $\Theta_1(r) - \chi_1(r) = 1 = \Theta_2(r) - \chi_2(r)$, as the proposition says.

*Second class function.* Let $\beta = 1_L + \lambda - \chi_1$. At 1 it is $1 + 1 - 2 = 0$, and on the reflections it is $1 - 1 - 0 = 0$. Its values at $r^{\pm 1}$ and $r^{\pm 2}$ are $3 - \varphi$ and $2 + \varphi$. The norm of $\beta$ is 3, and so $\operatorname{Ind}_L^G\beta$ is a sum of three irreducible characters with signs. From the character table one finds $\operatorname{Ind}_L^G\beta = 1_G + \Theta_2 - \chi_4$, where $\chi_4$ has degree 4. At 1 this is $1 + 3 - 4 = 0$.
:::

::: figure fig:frbg-isometry {fig=a15-frbg-isometry width=0.95}
The two class functions $\alpha$ and $\beta$ of $D_5$ (left) and the class functions of $A_5$ induced from them (right). The bars show the values on the conjugacy classes, and the numbers below give the sizes of the classes. The values on the two classes of rotations do not change. All other values are 0.
:::

The example shows how the method works for an unknown group. Suppose that we know only $L$. Then we know the inner products of the induced functions. So we know how many irreducible characters of $G$ occur in them, and with which signs. This gives equations between degrees, although we do not know $G$. In @exr:frbg-self-centralizing you find equations of this kind for each group with such a subgroup $L$ of order 10.

## Three theorems

We state three theorems in which exceptional characters are used. We do not prove them here, and no proof in this chapter depends on them.

*Groups with abelian centralizers.* Suzuki proved in 1957 that a nonabelian finite simple group in which $C_G(x)$ is abelian for each $x \ne 1$ has even order [@suzuki1957].

*Quaternion Sylow subgroups.* Brauer and Suzuki proved in 1959 that a finite group with a generalized quaternion Sylow 2-subgroup is not simple [@brauersuzuki1959]. More exactly, let $K$ be its largest normal subgroup of odd order. Then the center of $G/K$ has order 2.

*Odd order.* The **odd order theorem** of Feit and Thompson says that each finite group of odd order is solvable [@feitthompson1963]. The paper has 255 pages. A computer has verified a formal proof [@gonthier2013]. Chapter 11 explains the place of this theorem in the classification of the finite simple groups.

## An outline of Suzuki's proof

How can one prove that no group of a certain kind exists? The proof of the first theorem shows the plan that Feit and Thompson later followed on a much larger scale. Suppose that $G$ is a nonabelian simple group of odd order, and that $C_G(x)$ is abelian for each $x \ne 1$.

*Local subgroups.* Let $x$, $y$ and $z$ be different from 1. If $x$ and $z$ both commute with $y$, they lie in the abelian group $C_G(y)$, and they commute. So commuting is an equivalence relation on $G \setminus \{1\}$. Its classes, together with 1, are the maximal abelian subgroups of $G$. Any two of them meet in 1. So $G$ has a partition into maximal abelian subgroups, and each of them is a TI subgroup.

Let $A$ be one of them and $L = N_G(A)$. For $a \in A^\#$ we have $C_G(a) = A$. So no element of $L \setminus A$ commutes with an element of $A^\#$. An argument with the transfer shows that $L \ne A$. The orders of $A$ and $L/A$ are coprime, because $L/A$ acts on $A^\#$ with orbits of $|L/A|$ elements. So $A$ has a complement in $L$ by the theorem of Schur and Zassenhaus, and $L$ is a Frobenius group with the kernel $A$.

*Characters.* Let $e = |L : A|$. The group $L$ has $(|A| - 1)/e$ irreducible characters of degree $e$ that are 0 outside $A$. They are equal to each other outside $A^\#$. Since $|L|$ is odd, there are at least two of them. So @prop:frbg-exceptional gives a family of exceptional characters of $G$ for each conjugacy class of maximal abelian subgroups.

*The contradiction.* One shows that the families for different classes have no character in common. Together with $1_G$ they are all irreducible characters of $G$. Now one compares the sum of the squares of the degrees with the sizes of the parts in the partition. For odd order these numbers do not fit together. We refer to [@suzuki1957] for the calculation.

In the odd order theorem the centralizers are not abelian, and the study of the maximal subgroups takes most of the paper.

::: check chk:frbg-exceptional
1. Which of these subgroups of $S_4$ are TI subgroups: $\langle (1\ 2\ 3) \rangle$, $V_4$, a Sylow 2-subgroup?
2. In @ex:frbg-isometry-a5 find $\operatorname{Ind}_L^G(1_L + \lambda - \chi_2)$.
3. For $L = D_5$ in $A_5$ compute the degree of $\operatorname{Ind}_L^G 1_L$. Show that the norm of this character is not 1. Which hypothesis of @thm:frbg-isometry fails?
:::
