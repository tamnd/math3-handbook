---
title: Characters and the expansion
---

The polynomial of the majority in @sec:wcub-opening is a sum of products of coordinates. These products are the building blocks of every function on the cube.

::: definition def:wcub-character (Character of the cube) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
For a set $S \subseteq [n]$, the **character** $\chi_S \colon \{-1, 1\}^n \to \{-1, 1\}$ is the product of the coordinates in $S$:

$$ \chi_S(x) = \prod_{i \in S} x_i . $$

The empty product is $1$, so $\chi_\emptyset$ is the constant function $1$.
:::

There are $2^n$ characters, one for each subset of $[n]$. Each character is Boolean. In bits, $\chi_S(x) = -1$ exactly when an odd number of the bits in $S$ are $1$. So $\chi_S$ is the parity of the bits in $S$, and $\chi_{\{i\}}(x) = x_i$ is the $i$-th coordinate. @fig:wcub-characters shows the eight characters on three bits.

::: figure fig:wcub-characters {fig=d9-wcub-characters width=0.9}
The eight characters $\chi_S$ on $\{-1, 1\}^3$, one cube for each set $S$. A filled corner has the value $-1$ and a hollow corner has the value $1$. The corner at the lower left in front is $(1, 1, 1)$. Each character other than $\chi_\emptyset$ has four filled corners and four hollow ones.
:::

For two sets $S$ and $T$, the set $S \triangle T = (S \setminus T) \cup (T \setminus S)$ is their symmetric difference.

::: lemma lem:wcub-characters (Products and means of characters) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Let $S, T \subseteq [n]$.

1. $\chi_S \chi_T = \chi_{S \triangle T}$.
2. $\mathbb{E}[\chi_S] = 1$ if $S = \emptyset$, and $\mathbb{E}[\chi_S] = 0$ if $S \ne \emptyset$.
3. $\langle \chi_S, \chi_T \rangle = 1$ if $S = T$, and $\langle \chi_S, \chi_T \rangle = 0$ if $S \ne T$.
:::

::: proof

1. In the product $\chi_S(x) \chi_T(x)$, each $x_i$ with $i \in S \cap T$ occurs twice, and $x_i^2 = 1$. The other factors are the $x_i$ with $i$ in exactly one of the two sets, that is, with $i \in S \triangle T$.

2. For $S = \emptyset$ the function is $1$. For $S \ne \emptyset$, the coordinates of a uniform point are independent, so $\mathbb{E}[\chi_S] = \prod_{i \in S} \mathbb{E}[x_i]$, and each factor is $\frac{1}{2} \cdot 1 + \frac{1}{2} \cdot (-1) = 0$.

3. By part 1, $\langle \chi_S, \chi_T \rangle = \mathbb{E}[\chi_{S \triangle T}]$, and $S \triangle T = \emptyset$ exactly when $S = T$. Part 2 ends the proof.
:::

Part 3 says that the characters are an [[orthonormal-basis|orthonormal]] list in the sense of @def:orthonormal. A list of $2^n$ orthonormal vectors in a space of dimension $2^n$ is a basis. This gives the main theorem of the chapter.

A *multilinear polynomial* in $x_1, \dots, x_n$ is a sum $\sum_S c_S \prod_{i \in S} x_i$ with real numbers $c_S$, one for each $S \subseteq [n]$. No variable occurs with a power larger than 1. Each multilinear polynomial is a function on the cube, the function $\sum_S c_S \chi_S$.

::: theorem thm:wcub-expansion (Fourier expansion on the cube) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
The $2^n$ characters are an orthonormal basis of the space of functions $\{-1, 1\}^n \to \mathbb{R}$. Each such function $f$ is

$$ f = \sum_{S \subseteq [n]} \hat{f}(S) \, \chi_S , \qquad \text{with} \qquad \hat{f}(S) = \langle f, \chi_S \rangle = \mathbb{E}[f \chi_S] . $$ {#eq:wcub-expansion}

If real numbers $c_S$ satisfy $\sum_S c_S \chi_S(x) = f(x)$ at each point $x$, then $c_S = \hat{f}(S)$ for each $S$. So exactly one multilinear polynomial has the values of $f$.
:::

::: proof
Plan: orthonormal vectors are independent, and there are as many of them as the dimension. The coefficients come from inner products with the characters.

First, the characters are linearly independent. Let $\sum_S c_S \chi_S = 0$. Take the inner product of both sides with $\chi_T$. By part 3 of @lem:wcub-characters only the term $S = T$ is left, so $c_T = 0$, and this holds for each $T$.

The space has dimension $2^n$ (@sec:wcub-cube), and the $2^n$ characters are independent, so they are a basis. Then each $f$ is $\sum_S c_S \chi_S$ with some real $c_S$, and these numbers are unique. The inner product with $\chi_T$ gives

$$ \langle f, \chi_T \rangle = \sum_S c_S \langle \chi_S, \chi_T \rangle = c_T . $$

So $c_T = \hat{f}(T)$. This proves @eq:wcub-expansion, and the uniqueness of the $c_S$ is the last statement of the theorem.
:::

The sum @eq:wcub-expansion is the **Fourier expansion** of $f$, and $\hat{f}(S)$ is the *Fourier coefficient* of $f$ at $S$. Linear algebra knows the same idea: [[fourier-coefficient|Fourier coefficients]] in A1 are the coefficients of a vector in an orthonormal basis. Here the basis is the list of characters. The Fourier expansion is linear: the coefficients of $f + g$ are $\hat{f}(S) + \hat{g}(S)$, and those of $c f$ are $c \hat{f}(S)$.

The *degree* $\deg f$ of a nonzero function $f$ is the largest size $|S|$ with $\hat{f}(S) \ne 0$. It is the degree of the multilinear polynomial of $f$. A coordinate $x_i$ has degree 1, the majority of three bits has degree 3, and $\chi_S$ has degree $|S|$.

## Two ways to find the coefficients

There are two ways to find the expansion of a given function. The first uses the formula $\hat{f}(S) = \mathbb{E}[f \chi_S]$. The second writes $f$ with indicators of points. For a point $a$,

$$ 1_{\{a\}}(x) = \prod_{i=1}^n \frac{1 + a_i x_i}{2} , $$ {#eq:wcub-point}

since each factor is $1$ when $x_i = a_i$ and $0$ when $x_i \ne a_i$. Then $f = \sum_a f(a) 1_{\{a\}}$, and we multiply out the products. This is interpolation through the $2^n$ values.

::: example ex:wcub-majority-expansion (The majority of three bits)
We compute $\hat{f}(S) = \frac{1}{8} \sum_x \mathrm{Maj}_3(x) \chi_S(x)$ for $f = \mathrm{Maj}_3$. Four points give $1$ and four give $-1$, so $\hat{f}(\emptyset) = 0$. For $S = \{1\}$, the value $\mathrm{Maj}_3(x)$ equals $x_1$ at six points and differs at two, so $\hat{f}(\{1\}) = \frac{6 - 2}{8} = \frac{1}{2}$. The same holds for $\{2\}$ and $\{3\}$.

For $S = \{1, 2\}$, change all signs. The majority changes its sign and $x_1 x_2$ does not. So the points $x$ and $-x$ give opposite terms, and $\hat{f}(\{1, 2\}) = 0$, as for the two other pairs. For $S = \{1, 2, 3\}$, sort the points by the number of signs $-1$. The numbers of points are 1, 3, 3, 1, the values of $\chi_S$ are $1, -1, 1, -1$, and those of the majority are $1, 1, -1, -1$. So $\hat{f}(\{1, 2, 3\}) = \frac{1 - 3 - 3 + 1}{8} = -\frac{1}{2}$. We get $\mathrm{Maj}_3 = \frac{1}{2} x_1 + \frac{1}{2} x_2 + \frac{1}{2} x_3 - \frac{1}{2} x_1 x_2 x_3$, the formula of @sec:wcub-opening.
:::

::: example ex:wcub-and-two (AND on two bits)
The function $\mathrm{AND}_2$ is $-1$ only at $(-1, -1)$. By @eq:wcub-point,

$$ \mathrm{AND}_2(x) = 1 - 2 \cdot 1_{\{(-1, -1)\}}(x) = 1 - \frac{(1 - x_1)(1 - x_2)}{2} = \frac{1}{2} + \frac{1}{2} x_1 + \frac{1}{2} x_2 - \frac{1}{2} x_1 x_2 . $$

Check the signs. At $(-1, -1)$ the value is $\frac{1}{2} - \frac{1}{2} - \frac{1}{2} - \frac{1}{2} = -1$. At $(1, -1)$ it is $\frac{1}{2} + \frac{1}{2} - \frac{1}{2} + \frac{1}{2} = 1$, and $(-1, 1)$ is the same by symmetry. At $(1, 1)$ it is $\frac{1}{2} + \frac{1}{2} + \frac{1}{2} - \frac{1}{2} = 1$.
:::

::: pitfall pit:wcub-zero-one-polynomial (The polynomial depends on the code)
In bits with values $0$ and $1$, the function AND on two bits is the polynomial $a_1 a_2$, with one term. In signs it has four terms. All coefficients $\hat{f}(S)$ in this chapter are for inputs in $\{-1, 1\}$, and the values of $f$ can be any real numbers. For a function $F$ with values in $\{0, 1\}$, the function $1 - 2F$ is its Boolean form in signs, and $\widehat{1 - 2F}(S) = 1_{S = \emptyset} - 2 \hat{F}(S)$.
:::

::: check chk:wcub-expansion

1. Compute $\chi_{\{1, 2\}} \chi_{\{2, 3\}}$ and $\mathbb{E}[\chi_{\{1, 2\}} \chi_{\{2, 3\}}]$.
2. Write $x_1^2 x_2 + 3 x_1 x_2^3 x_3^2$ as a multilinear polynomial on the cube, and give its degree.
3. Find the expansion of $f(x) = 1_{\{(1, 1)\}}(x)$ on two bits by @eq:wcub-point.
:::
