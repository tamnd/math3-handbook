---
title: A missing dimension
---

## Two points on the line

Let $k$ be a field and $X = \mathbb{P}^1_k$ with the coordinates $x$ and $y$. The point $0$ is $(1 : 0)$, and the point $\infty$ is $(0 : 1)$. The form $xy$ vanishes at these two points and nowhere else. Let $Z$ be the closed subscheme $\{0, \infty\}$ with the reduced structure. A section of the sheaf $i_\ast\mathcal{O}_Z$ over $X$ is a pair $(a, b)$ of values in $k$. We write $\mathcal{O}_Z$ for this sheaf on $X$.

Multiplication by $xy$ sends a section of $\mathcal{O}(-2)$ to a function that vanishes on $Z$. This gives a sequence of sheaves on $X$:
$$ 0 \to \mathcal{O}(-2) \xrightarrow{\ xy\ } \mathcal{O} \to \mathcal{O}_Z \to 0 . $$ {#eq:shfc-two-points}
We check that it is exact. On the open set $x \neq 0$ the sheaf $\mathcal{O}(-2)$ has the basis $x^{-2}$, and its image $xy \cdot x^{-2} = t$ is the coordinate $t = y/x$. So the sequence is the sequence $0 \to k[t] \xrightarrow{\ t\ } k[t] \to k \to 0$ of $k[t]$-modules. The other open set is the same with $x$ and $y$ exchanged.

Now take the sections over $X$. By @thm:qcoh-sections the sheaf $\mathcal{O}(-2)$ has no sections except $0$, and $\mathcal{O}$ has only the constants. The sequence of the global sections is
$$ 0 \to 0 \to k \to k^2 , \qquad c \mapsto (c, c) , $$ {#eq:shfc-two-sections}
and the last map is not onto. The cokernel $k^2/k$ has the dimension $1$. This is the missing dimension of the first page.

## Where the missing dimension goes

Try to build a function with the value $1$ at $0$ and the value $0$ at $\infty$. On $U_0 = \{x \neq 0\}$ take $f_0 = 1$, and on $U_1 = \{y \neq 0\}$ take $f_1 = 0$. Each of them has the right value at the point of $Z$ in its open set. On $U_0 \cap U_1$ the two functions differ by $f_1 - f_0 = -1$. This difference vanishes on $Z \cap U_0 \cap U_1 = \varnothing$, so it comes from a section of $\mathcal{O}(-2)$:
$$ -1 = xy \cdot s , \qquad s = -\frac{1}{xy} \in \Gamma(U_0 \cap U_1, \mathcal{O}(-2)) . $$ {#eq:shfc-obstacle}
We may still correct the two functions. A correction of $f_0$ is $xy\,g_0$ with a section $g_0$ of $\mathcal{O}(-2)$ over $U_0$, and a correction of $f_1$ is $xy\,g_1$ with $g_1$ over $U_1$. The corrected functions agree exactly when $s = g_0 - g_1$.

The sections of $\mathcal{O}(-2)$ over $U_0 \cap U_1$ have the basis $x^ay^b$ with $a + b = -2$. Those over $U_0$ use only $b \geq 0$, and those over $U_1$ use only $a \geq 0$. The monomial $x^{-1}y^{-1}$ has neither property. So $s$ is not a difference $g_0 - g_1$, and the function does not exist. All other monomials of degree $-2$ have $a \geq 0$ or $b \geq 0$. The sections on the overlap, modulo the corrections, form the space
$$ \Gamma(U_0 \cap U_1, \mathcal{O}(-2)) \,/\, \bigl( \Gamma(U_0, \mathcal{O}(-2)) + \Gamma(U_1, \mathcal{O}(-2)) \bigr) = k \cdot x^{-1}y^{-1} $$ {#eq:shfc-two-cokernel}
of dimension $1$. We found the missing dimension a second time, and now without the points: the space uses only the sheaf $\mathcal{O}(-2)$.

The language of A10 says the same. The sequence @eq:shfc-two-points has the [[long-exact-cohomology-sequence|long exact sequence]]
$$ 0 \to 0 \to k \to k^2 \xrightarrow{\ \delta\ } H^1(X, \mathcal{O}(-2)) \to H^1(X, \mathcal{O}) \to \cdots . $$ {#eq:shfc-two-long}
So $k^2/k$ is a subspace of $H^1(X, \mathcal{O}(-2))$. The image of the pair $(1, 0)$ under $\delta$ is the obstacle to a function with these values.

## Three points, and a curve

Three points need a form of degree $3$. Let $Z = \{0, 1, \infty\}$ with $1 = (1 : 1)$, the zeros of $xy(x - y)$. The same steps give the sequence
$$ 0 \to \mathcal{O}(-3) \xrightarrow{\ xy(x - y)\ } \mathcal{O} \to \mathcal{O}_Z \to 0 , $$
and $k \to k^3$ on the global sections. Two dimensions are missing. On the overlap of $U_0$ and $U_1$ the monomials of degree $-3$ with two negative exponents are $x^{-1}y^{-2}$ and $x^{-2}y^{-1}$. Again there are as many as we miss.

The sheaf $\mathcal{O}$ in the middle also has a group $H^1(X, \mathcal{O})$. On the line it causes no trouble, as Chapter 2 shows. On other curves it does. Let $C$ be a smooth projective curve over an algebraically closed field $k$, and $p$ a point of $C$. Let $\mathcal{O}(p)$ be the sheaf of the rational functions with at most a simple pole at $p$ and no other pole. A local coordinate $t$ at $p$ gives the exact sequence
$$ 0 \to \mathcal{O}_C \to \mathcal{O}(p) \to k_p \to 0 , \qquad f \mapsto (tf)(p) , $$ {#eq:shfc-one-pole}
where $k_p$ is the [[skyscraper-sheaf|skyscraper sheaf]] $k$ at $p$. Is there a function with a simple pole at $p$ and no other pole? On $\mathbb{P}^1$ there is one: $1/t$ at the point $t = 0$. On the cubic curve $y^2 = x^3 - x$ in characteristic other than $2$ there is none (@cor:cdiv-one-pole). So on the cubic the element $1 \in k$ does not lift, and $\delta(1)$ is a nonzero element of $H^1(C, \mathcal{O}_C)$. The group of the sheaf $\mathcal{O}_C$ knows that $C$ is not the line.

Each of these questions has the same form. A sheaf $\mathcal{G}$ maps onto a sheaf $\mathcal{H}$, and we ask which sections of $\mathcal{H}$ come from sections of $\mathcal{G}$. The kernel $\mathcal{F}$ decides it. For any $\mathcal{F}$ the group $H^1(X, \mathcal{F})$ takes the obstacles, and if it is $0$, all sections lift.

::: check chk:shfc-opening

1. Let $Z$ be the point $0$ of $X = \mathbb{P}^1_k$. Which sheaf stands on the left of the exact sequence? Which dimension is missing?
2. Show with monomials, as in @eq:shfc-two-cokernel, that nothing stays for the sheaves $\mathcal{O}$ and $\mathcal{O}(-1)$. Which dimension do you get for $\mathcal{O}(-5)$?
3. Let $Z$ be the closed subscheme of $X$ of the form $y^2$. What are the global sections of $\mathcal{O}_Z$, and which of them come from functions on $X$?
:::
