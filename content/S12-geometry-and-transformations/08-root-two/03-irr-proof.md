---
title: The proof
---

The proof uses even and odd numbers. A whole number is even when it is $2k$ for a whole number $k$, and odd when it is $2k + 1$. Each whole number is even or odd, and not both.

::: proposition prop:irr-odd-square (The square of an odd number)
The square of an odd number is odd. So if $p^2$ is even, then $p$ is even.
:::

::: proof
Let $p = 2k + 1$ be odd. Then
$$
p^2 = (2k + 1)^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1,
$$
and this is odd. Now let $p^2$ be even. If $p$ were odd, then $p^2$ would be odd, as the first part shows. So $p$ is not odd, and $p$ is even.
:::

@fig:irr-odd-square shows the first part with dots. A square of $2k + 1$ rows of $2k + 1$ dots is four blocks of $k$ by $k$ dots, four strips of $k$ dots, and one dot in the centre. Without the centre dot, the dots make pairs.

::: figure fig:irr-odd-square {fig=s12-irr-odd-square width=0.4}
A square of 7 by 7 dots, with $k = 3$. Four blocks of 3 by 3 dots, four strips of 3 dots and one centre dot. So $7^2 = 4 \cdot 9 + 4 \cdot 3 + 1$ is odd.
:::

## Proof by contradiction

The proof of the next theorem has a form that you have not met often. To prove that a sentence is true, suppose that it is false. Then reason step by step until you get a sentence that is impossible, such as "this number is even and odd". A correct reason cannot start from a true sentence and end at an impossible one. So the first supposition was false, and the sentence is true. This form is a proof by contradiction.

::: theorem thm:irr-root-two ($\sqrt{2}$ is not a fraction)
There are no whole numbers $p$ and $q \ge 1$ with $\left(\frac{p}{q}\right)^2 = 2$. So $\sqrt{2}$ is not a fraction.
:::

::: proof
Suppose that there are such numbers. Each fraction has a simplest form, so we can choose $\frac{p}{q}$ in simplest form: $p$ and $q$ have no common factor larger than 1. As in @sec:irr-search, $p^2 = 2q^2$. So $p^2$ is even, and by @prop:irr-odd-square, $p$ is even. Write $p = 2m$. Then $4m^2 = 2q^2$, so $q^2 = 2m^2$. Now $q^2$ is even, so $q$ is even too. Then $p$ and $q$ have the common factor 2. This is impossible for a fraction in simplest form. So the supposition is false, and no such fraction exists.
:::

@fig:irr-proof-chain shows the steps of the proof in a row. The first box is the supposition, and the last box contradicts it.

::: figure fig:irr-proof-chain {fig=s12-irr-proof-chain width=0.95}
The steps of the proof of @thm:irr-root-two. The supposition is in the first box. Each arrow is one step. The last box says that the fraction is not in simplest form, which contradicts the first box.
:::

Why do we ask for the simplest form? Without it, the proof only shows that $p$ and $q$ are even. Then $\frac{p}{q} = \frac{p/2}{q/2}$, and this fraction has a smaller denominator, so we can do the same steps again. The denominators get smaller and smaller, but a whole number $q \ge 1$ cannot get smaller for ever. The simplest form puts all these steps into one.

::: definition def:irr-irrational (Irrational number)
A number on the number line that is not rational is **irrational**.
:::

The number $\sqrt{2}$ is positive, so if it were rational, it would be a fraction $\frac{p}{q}$. By @thm:irr-root-two, it is not. So $\sqrt{2}$ is irrational. It is the first irrational number of the series.

## A proof with squares

There is also a proof with pictures. Suppose that $p^2 = 2q^2$ for whole numbers $p > q \ge 1$, and take the smallest such $p$. Draw a square of side $p$, and put two squares of side $q$ in two of its corners, as in @fig:irr-squares-proof.

::: figure fig:irr-squares-proof {fig=s12-irr-squares-proof width=0.45}
A square of side $p$ with two squares of side $q$ in opposite corners. They overlap in a square of side $2q - p$, and they leave two corner squares of side $p - q$ uncovered.
:::

The two squares of side $q$ have the total area $2q^2 = p^2$, the area of the big square. So the area that they cover twice, the middle square, is equal to the area that they do not cover, the two corner squares:
$$
(2q - p)^2 = 2(p - q)^2 .
$$
The numbers $2q - p$ and $p - q$ are whole numbers. They are not 0, because $q < p < 2q$, from $q^2 < p^2 < 4q^2$. And $2q - p < p$. So we have a smaller solution, and this contradicts the choice of $p$.

::: check chk:irr-proof
1. Is $15^2$ even or odd? Answer without computing it.
2. In the proof of @thm:irr-root-two, why can we suppose that the fraction is in simplest form?
3. Take $p = 17$ and $q = 12$ in @fig:irr-squares-proof. Compute $2q - p$ and $p - q$, and compare $(2q - p)^2$ with $2(p - q)^2$.
:::
