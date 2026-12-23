---
title: An integral basis
---

The integers of $\mathbb{Q}(\sqrt d)$ are the sums $a + b\omega$ with integers $a$ and $b$. We now show that the integers of every number field have such a form. Then an integer of $K$ is stored as a vector of $n$ rational integers.

::: definition def:nfld-integral-basis (Integral basis)
An **integral basis** of a number field $K$ is a list $\omega_1, \dots, \omega_n$ of integers of $K$ such that each $\alpha \in \mathcal{O}_K$ is $a_1\omega_1 + \dots + a_n\omega_n$ for exactly one choice of $a_1, \dots, a_n \in \mathbb{Z}$.
:::

::: lean def:nfld-integral-basis
:::

So an integral basis is a basis of the abelian group $\mathcal{O}_K$. A basis of $K$ over $\mathbb{Q}$ that consists of integers need not be one. The list $1, \sqrt{-3}$ is a basis of $\mathbb{Q}(\sqrt{-3})$, but $(1 + \sqrt{-3})/2$ is not a combination of it with integer coefficients.

::: theorem thm:nfld-integral-basis (An integral basis exists)
Let $K$ be a number field of degree $n$. Then $\mathcal{O}_K$ is a free abelian group of rank $n$. Every integral basis of $K$ is also a basis of $K$ over $\mathbb{Q}$.
:::

::: proof
Choose a basis of $K$ over $\mathbb{Q}$. By @prop:nfld-fractions, a positive integer times each of its elements is in $\mathcal{O}_K$. So there is a basis $e_1, \dots, e_n$ of $K$ over $\mathbb{Q}$ with all $e_i \in \mathcal{O}_K$.

For $\alpha \in \mathcal{O}_K$ the products $\alpha e_i$ are integers of $K$, so their traces over $\mathbb{Q}$ are in $\mathbb{Z}$ (A7, @lem:intx-trace-integral). This gives a homomorphism of abelian groups
$$ T \colon \mathcal{O}_K \to \mathbb{Z}^n, \qquad T(\alpha) = (\operatorname{Tr}(\alpha e_1), \dots, \operatorname{Tr}(\alpha e_n)) . $$ {#eq:nfld-trace-map}
We show that $T$ is injective. Let $T(\alpha) = 0$. The trace is linear over $\mathbb{Q}$, and the $e_i$ are a basis, so $\operatorname{Tr}(\alpha\beta) = 0$ for all $\beta \in K$. If $\alpha \neq 0$, then $\beta = \alpha^{-1}$ gives $\operatorname{Tr}(1) = 0$. But $\operatorname{Tr}(1) = n \neq 0$. So $\alpha = 0$.

Then $\mathcal{O}_K$ is isomorphic to a subgroup of $\mathbb{Z}^n$, and it is free of a rank $r \leq n$ (A4, @thm:snf-submodule-free). The $n$ elements $e_1, \dots, e_n$ of $\mathcal{O}_K$ are linearly independent over $\mathbb{Z}$. In a free abelian group of rank $r$, any $r + 1$ elements are dependent, so $r = n$.

Let $\omega_1, \dots, \omega_n$ be an integral basis. A relation between the $\omega_i$ with rational coefficients gives one with integer coefficients, after multiplication by a common denominator. So the $\omega_i$ are independent over $\mathbb{Q}$, and $n$ independent elements form a basis of $K$.
:::

::: lean thm:nfld-integral-basis
:::

The proof gives more than the statement. The injective map $T$ sends $e_1, \dots, e_n$ to independent vectors, and these generate a subgroup of finite index in $\mathbb{Z}^n$. So the sums of the $e_i$ with integer coefficients have finite index in $\mathcal{O}_K$, and only finitely many denominators are possible. Chapter 2 makes this into an algorithm, with the determinant of the matrix $(\operatorname{Tr}(e_ie_j))$ as the measure.

::: corollary cor:nfld-ideal-rank (Ideals are free of rank $n$)
Let $I$ be a nonzero ideal of $\mathcal{O}_K$. Then $I$ is a free abelian group of rank $n$, and the ring $\mathcal{O}_K/I$ is finite.
:::

::: proof
By @prop:nfld-fractions the ideal $I$ contains a positive integer $m$, so $m\mathcal{O}_K \subseteq I \subseteq \mathcal{O}_K$. As a subgroup of a free group of rank $n$, $I$ is free of a rank $r \leq n$. It contains $m\mathcal{O}_K$, which is free of rank $n$, so $r = n$. The quotient $\mathcal{O}_K/I$ is a quotient of $\mathcal{O}_K/m\mathcal{O}_K$, and this group is isomorphic to $(\mathbb{Z}/m\mathbb{Z})^n$, with $m^n$ elements.
:::

::: lean cor:nfld-ideal-rank
:::

::: example ex:nfld-ideal-basis (A basis of an ideal)
In $\mathbb{Z}[\sqrt{-5}]$ let $I = (2, 1 + \sqrt{-5})$. The elements of $I$ are the sums of $2$, $2\sqrt{-5}$, $1 + \sqrt{-5}$ and $\sqrt{-5}(1 + \sqrt{-5}) = -5 + \sqrt{-5}$ with integer coefficients. All four are combinations of $2$ and $1 + \sqrt{-5}$, because $2\sqrt{-5} = 2(1 + \sqrt{-5}) - 2$ and $-5 + \sqrt{-5} = (1 + \sqrt{-5}) - 3 \cdot 2$. So $2, 1 + \sqrt{-5}$ is a basis of the group $I$, and $I$ consists of all $a + b\sqrt{-5}$ with $a \equiv b \pmod 2$. The quotient has two elements.
:::

In this example the two generators of the ideal are also a basis of the group. This is luck. The ideal $(3)$ has one generator and the basis $3, 3\sqrt{-5}$.

## Changing the basis

A field has many integral bases. Let $\omega_1, \dots, \omega_n$ be one, and let $\eta_j = \sum_i c_{ij}\omega_i$ with $c_{ij} \in \mathbb{Z}$. The $\eta_j$ are an integral basis exactly when the matrix $C = (c_{ij})$ has an inverse with integer entries, that is, when $\det C = \pm 1$. For $\mathbb{Q}(\sqrt{-5})$ the lists $1, \sqrt{-5}$ and $1, 7 + \sqrt{-5}$ are integral bases. The list $1, 2 + 3\sqrt{-5}$ has the determinant $3$, and it is a basis of a subgroup of index $3$.

## One generator for the ring

For a quadratic field, $1, \omega$ is an integral basis, and so $\mathcal{O}_K = \mathbb{Z}[\omega]$. The field has a primitive element, and here the ring of integers has one too.

::: definition def:nfld-power-basis (Power integral basis)
A **power integral basis** of $K$ is an integral basis of the form $1, \alpha, \dots, \alpha^{n-1}$. It exists exactly when $\mathcal{O}_K = \mathbb{Z}[\alpha]$ for some $\alpha \in \mathcal{O}_K$. A field with such a basis is called monogenic.
:::

::: lean def:nfld-power-basis
:::

The two conditions agree for the following reason. If $\mathcal{O}_K = \mathbb{Z}[\alpha]$, then $\alpha$ generates $K$, and its minimal polynomial is monic of degree $n$ with integer coefficients. Division by it writes each element of $\mathbb{Z}[\alpha]$ with the powers up to $\alpha^{n-1}$.

::: example ex:nfld-power-basis (The ring $R$ in $\mathbb{Q}(\sqrt[3]{10})$)
In @ex:nfld-cbrt10 and @eq:nfld-cbrt10-products we met the ring $R = \mathbb{Z} + \mathbb{Z}\theta + \mathbb{Z}b$ with $\theta = \sqrt[3]{10}$. Neither $\mathbb{Z}[\theta]$ nor the denominator of $b$ suggests one generator for $R$. But $b^2 = b + 2 + \theta$, so $\theta = b^2 - b - 2$ is in $\mathbb{Z}[b]$, and $R = \mathbb{Z}[b]$. Chapter 2 shows $R = \mathcal{O}_K$, so $1, b, b^2$ is a power integral basis.
:::

Cyclotomic fields are monogenic too. The numbers $1, \zeta_5, \zeta_5^2, \zeta_5^3$ are integers and a basis of $\mathbb{Q}(\zeta_5)$ over $\mathbb{Q}$, and Chapter 9 proves that $\mathbb{Z}[\zeta_m]$ is the ring of integers of $\mathbb{Q}(\zeta_m)$ for every $m$. A list of integers that is a basis over $\mathbb{Q}$ is never proof enough, as $1, \sqrt{-3}$ shows.

Does every number field have a power integral basis? Every ring of integers that we have computed has one. But the answer is no: the field of a root of $x^3 - x^2 - 2x - 8$ has none. This is an example of Dedekind, and Chapter 4 explains it by a count of the primes above $2$. So we cannot build the theory on one generator, and the theorem above, which gives $n$ generators of the group, is the right general statement.

::: check chk:nfld-basis
1. Is $1, \sqrt 2, \sqrt 3, \sqrt 6$ an integral basis of $\mathbb{Q}(\sqrt 2, \sqrt 3)$? Look at $(\sqrt 2 + \sqrt 6)/2$.
2. How many elements does $\mathcal{O}_K/2\mathcal{O}_K$ have in a cubic field?
3. For which integers $a, b$ is $1, a + bi$ an integral basis of $\mathbb{Q}(i)$?
:::
