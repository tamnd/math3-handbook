---
title: A drum that is not uniform
---

## Mass and tension

A membrane over $U$ has the mass $\rho(x)$ and the tension $A(x)$ at the point $x$. It swings with one frequency if its height is $u(x) \cos \omega t$. The equation of motion then gives
$$ -\operatorname{div}(A \nabla u) = \lambda \rho u \ \text{ in } U , \qquad u = 0 \ \text{ on } \partial U , \qquad \lambda = \omega^2 . $$ {#eq:eei-drum}
If we glue two materials together, $A$ and $\rho$ jump. We take them to be bounded and measurable, as in Chapter 3.

For $A = I$ and $\rho = 1$ this is the problem of N9, Chapter 7. There the eigenvalues form a sequence that tends to $\infty$, the eigenfunctions are complete, and a larger domain has lower tones. Which of these facts need the Laplacian?

::: example ex:eei-string (A string with a heavy half)
Let $U = (0, 1)$, $A = 1$, and let $\rho = 1$ on $(0, \frac12)$ and $\rho = 4$ on $(\frac12, 1)$. With $\lambda = \omega^2$ a solution is a multiple of $\sin \omega x$ on the left and of $\sin 2\omega(1 - x)$ on the right. At $x = \frac12$ the function and its derivative are continuous. Let $s = \frac\omega2$. We divide the condition for the slopes by the condition for the values:
$$ \cot s = -2 \cot 2s = -\frac{\cot^2 s - 1}{\cot s} , \qquad \text{so} \quad \tan^2 s = 2 . $$ {#eq:eei-string}
If both sines are $0$ at the middle, then $s$ is a multiple of $\pi$, and this gives a solution too. So $\omega = 2s$ with $s = 0.9553$, $\pi - 0.9553$, $\pi$ and so on, and
$$ \lambda_1 = 3.6505 , \qquad \lambda_2 = 19.119 , \qquad \lambda_3 = 39.478 . $$
The uniform strings with the densities $1$ and $4$ have $\lambda_1 = \pi^2 = 9.870$ and $\frac{\pi^2}{4} = 2.467$. The value for the glued string lies between them. It is lower than $\frac{\pi^2}{2.5} = 3.948$, the value for a string with the same mass spread evenly.
:::

So the list is there, the numbers lie where we expect them, but the position of the mass matters. Mass near an end moves little and counts little. @fig:eei-opening shows the same effect in a square drum, where $\lambda_1 = 6.888$.

@sec:eei-symmetric shows that symmetry and compactness are enough for the list. @sec:eei-principal keeps the first eigenvalue without symmetry, and @sec:eei-ground-state replaces the Rayleigh quotient when the equation is not linear.

::: check chk:eei-opening
1. In @ex:eei-string let $\rho = 4$ on the left and $\rho = 1$ on the right. How do the eigenvalues change?
2. A mass $M$ sits on a small interval of the string near $x = \frac12$, or near $x = 0$. Which one lowers $\lambda_1$ more?
3. Show that $\lambda > 0$ for each eigenvalue of @eq:eei-drum.
:::
