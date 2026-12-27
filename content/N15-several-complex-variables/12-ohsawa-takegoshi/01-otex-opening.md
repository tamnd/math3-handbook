---
title: From a hyperplane, with a bound
---

In Section 6.6 we extended a holomorphic function from a slice $\Omega' = \Omega \cap \{ z_n = 0 \}$ of a pseudoconvex domain to all of $\Omega$. The proof says nothing about the size of the extension. In this chapter we ask for a bound.

*Question.* Let $f \in A^2(\Omega')$. Is there an extension $F \in \mathcal{O}(\Omega)$ with
$$ \int_\Omega \lvert F \rvert^2 \, d\lambda \le C \int_{\Omega'} \lvert f \rvert^2 \, d\lambda , $$ {#eq:otex-question}
and which data does the number $C$ depend on? On the left $\lambda$ is the Lebesgue measure of $\mathbb{C}^n$. On the right it is the Lebesgue measure of $\mathbb{C}^{n-1}$, for the coordinates $z' = (z_1, \ldots, z_{n-1})$.

::: example ex:otex-product (A product)
Let $\Omega = \Omega' \times D$ with bounded domains $\Omega' \subset \mathbb{C}^{n-1}$ and $D \subset \mathbb{C}$, where $0 \in D$. The constant extension $F(z', z_n) = f(z')$ satisfies @eq:otex-question with $C = \lambda(D)$. It need not be the best extension: for the disc $D$ with center $\frac12$ and radius 1 we find $C = \frac{9}{16} \pi$ in @exr:otex-capacity-disc.

Now let $D = D(0, R)$. Then no number $C < \pi R^2$ works for $f \ne 0$. Let $F$ be an extension with a finite integral. For almost all $z'$ the function $F(z', \cdot)$ is in $A^2(D)$, and @prop:hsev-mean and the Cauchy-Schwarz inequality give
$$ \lvert f(z') \rvert^2 = \lvert F(z', 0) \rvert^2 \le \frac{1}{\pi R^2} \int_D \lvert F(z', z_n) \rvert^2 \, d\lambda(z_n) . $$
We integrate over $z'$, and this gives $\int_\Omega \lvert F \rvert^2 \ge \pi R^2 \int_{\Omega'} \lvert f \rvert^2$.
:::

So for sets $\Omega \subseteq \mathbb{C}^{n-1} \times D(0, R)$ the best we can hope for is $C = \pi R^2$. Ohsawa and Takegoshi proved in 1987 for bounded $\Omega$ that some finite $C$ works, and it depends only on $n$ and the diameter of $\Omega$ [@ohsawatakegoshi1987]. Moreover their theorem allows a weight $e^{-\varphi}$ on both sides with any plurisubharmonic $\varphi$, and $C$ does not depend on $\varphi$. Błocki proved in 2013 that $C = \pi R^2$ is right [@blocki2013].

We prove this in Sections 12.2 to 12.5. The tool is Hörmander's theorem, used with a second weight. The rest of the chapter has applications. Section 12.6 has a lower bound for the Bergman kernel, and Section 12.7 has Siu's theorem. Section 12.8 is on multiplier ideals, and Section 12.9 on domains that change with a parameter. The freedom in $\varphi$ makes them possible.

::: check chk:otex-opening
1. Let $\Omega = \Omega' \times D$ with $D = \{ 0 < \lvert z_n - 1 \rvert < 2 \}$. Compare the constant extension with the extension $f(z') \, g(z_n)$ for a $g \in A^2(D)$ with $g(0) = 1$. What is the least possible number $C$?
2. Why must a bound of the form @eq:otex-question fail for $\Omega = \Omega' \times \mathbb{C}$?
:::
