---
title: Class numbers
---

## Counting forms

Siegel's theorem was made for an old question. Gauss studied the forms $a X^2 + b XY + c Y^2$ with integers $a, b, c$ and a fixed discriminant $D = b^2 - 4ac$. For $D < 0$ and $a > 0$ he found in each class of forms one form with small coefficients. Such a form is called *reduced*. The reduced forms are the triples $(a, b, c)$ with
$$ b^2 - 4ac = D , \qquad -a < b \le a \le c , \qquad \text{and } b \ge 0 \text{ if } a = c . $$ {#eq:ansg-reduced}
Let $D < 0$ be a fundamental discriminant. The *class number* $h(D)$ is the number of reduced forms of discriminant $D$. (Then all forms are primitive: if $d > 1$ divided $a$, $b$ and $c$, then $\frac{D}{d^2}$ would be a discriminant too, and this is not possible for a fundamental $D$.)

::: example ex:ansg-class-numbers (Two class numbers by hand)
From $4ac = b^2 + |D| \le a^2 + |D|$ and $c \ge a$ we get $a \le \sqrt{|D|/3}$.

*$D = -23$.* Here $a \le 2$, and $b$ is odd. So $b = \pm 1$ and $ac = \frac{1 + 23}{4} = 6$. The reduced forms are $(1, 1, 6)$, $(2, 1, 3)$ and $(2, -1, 3)$, and $h(-23) = 3$.

*$D = -163$.* Here $a \le 7$, so $b = \pm 1, \pm 3, \pm 5, \pm 7$, and $ac = \frac{b^2 + 163}{4}$ is $41$, $43$, $47$ or $53$. These are primes, so $a = 1$. Only $(1, 1, 41)$ is left, and $h(-163) = 1$.
:::

The analytic class number formula of Dirichlet connects this count with an L-value: for every fundamental discriminant $D < -4$
$$ L(1, \chi_D) = \frac{\pi \, h(D)}{\sqrt{|D|}} . $$ {#eq:ansg-class-formula}
For $D = -3$ and $D = -4$ we have $h(D) = 1$, and the right side must be divided by $3$ and by $2$. We quote this formula, and the Link section says where it is proved. For $D = -163$ it gives $\frac{\pi}{\sqrt{163}} = 0.246069\dots$, and for $D = -23$ it gives $\frac{3 \pi}{\sqrt{23}} = 1.965202\dots$ The Go package compares both sides with ten digits.

## Class numbers go to infinity

::: corollary cor:ansg-class-number (Growth of the class number)
For every $\varepsilon > 0$ there is a $C(\varepsilon) > 0$ such that for every fundamental discriminant $D < 0$
$$ h(D) \ge C(\varepsilon) \, |D|^{\frac12 - \varepsilon} . $$ {#eq:ansg-class-number}
So $h(D) \to \infty$ for $D \to -\infty$, and each number $h$ is the class number of only finitely many $D$. For $\varepsilon < \frac12$ the constant is not effective.
:::

::: proof
By @eq:ansg-class-formula, $h(D) \ge \frac{\sqrt{|D|}}{\pi} L(1, \chi_D)$ for all $D < 0$, with equality for $D < -4$. The character $\chi_D$ is real and primitive modulo $|D|$. So @thm:ansg-siegel gives the claim.
:::

In the other direction @exr:ansg-upper-l-one gives $h(D) \le \frac{\sqrt{|D|}}{\pi} (\log |D| + 2)$ for $D < -4$. So $\log h(D) \sim \frac12 \log |D|$. @fig:ansg-class-number shows this growth.

::: figure fig:ansg-class-number {fig=t3-ansg-class-number width=0.95}
The class number $h(D)$ for the fundamental discriminants $-2000 \le D < 0$ (points) and the curve $\frac{\sqrt{|D|}}{\pi}$ (dashed). A point lies on the curve if $L(1, \chi_D) = 1$. The circles mark the nine discriminants with $h(D) = 1$.
:::

## A finite list that one cannot close

Up to $|D| = 10^6$ the class number is $1$ exactly for
$$ D = -3, -4, -7, -8, -11, -19, -43, -67, -163 . $$ {#eq:ansg-class-one}
By @cor:ansg-class-number the full list is finite. But the corollary does not say where to stop. After a search up to any bound there could be one more $D$ beyond it. This is what an ineffective constant means in practice.

Tatuzawa's theorem comes near. If $h(D) = 1$ and $D < -4$, then $L(1, \chi_D) = \frac{\pi}{\sqrt{|D|}}$. By @thm:ansg-tatuzawa with $\varepsilon = \frac14$ this is at least $\frac{1}{64 \cdot 7776} |D|^{-1/4}$, with at most one exception. So $|D|^{1/4} \le 64 \cdot 7776 \, \pi$, and $|D| < 6 \cdot 10^{24}$. Beyond this bound there is at most one $D$ with class number $1$. Such a $D$ would be a tenth discriminant. K. Heegner, A. Baker and H. Stark showed with other methods that it does not exist [@heegner1952; @baker1966; @stark1967].

For all class numbers there is now an effective theorem. D. Goldfeld showed in 1976 that a zero of high order would help: an elliptic curve whose L-function has a zero of order at least $3$ at its central point gives an effective lower bound for all $h(D)$ [@goldfeld1976]. B. Gross and D. Zagier found such a curve [@gross1986].

::: theorem thm:ansg-goldfeld-gross-zagier (Goldfeld, Gross and Zagier)
There is a constant $C > 0$, which one can compute, such that for every fundamental discriminant $D < 0$
$$ h(D) \ge \frac1C \, \log |D| \, \prod_{\substack{p \mid D \\ p \neq P}} \Big( 1 - \frac{\lfloor 2 \sqrt p \rfloor}{p + 1} \Big) , $$ {#eq:ansg-goldfeld-gross-zagier}
where $P$ is the largest prime that divides $D$. One can take $C = 7000$.
:::

We do not prove this. The statement and the constant are in [@oesterle1985, Théorème 1 and Section 5.1]. The bound is much smaller than the one of Siegel, a logarithm in place of nearly $\sqrt{|D|}$. But a computer can use it. For $h(D) = 1$ only one prime divides $D$, so the product is empty, and $\log |D| \le 7000$. Then a finite search is left, with further ideas to make it short. M. Watkins found in this way all $D$ with $h(D) \le 100$ [@watkins2004].

::: check chk:ansg-class-number
1. Find all reduced forms with $D = -15$.
2. Suppose that $h(D) \ge \frac{1}{10} |D|^{1/4}$ were proved for all fundamental $D < 0$. How far must one search for all $D$ with $h(D) = 1$?
3. Why is the product in @eq:ansg-goldfeld-gross-zagier positive?
:::
