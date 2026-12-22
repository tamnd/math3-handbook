---
title: The diagonal of sl_3
---

We start with the algebra whose picture the whole chapter copies.

## Six eigenvectors for all diagonal matrices

Let $H$ be the space of the diagonal matrices $h = \operatorname{diag}(h_1, h_2, h_3)$ with $h_1 + h_2 + h_3 = 0$. It has dimension $2$. By @eq:lalg-matrix-units,
$$ [h, E_{ij}] = (h_i - h_j)E_{ij}, \qquad [h, h'] = 0 \quad \text{for } h, h' \in H . $$ {#eq:rtsp-diagonal}
So $E_{ij}$ is an eigenvector of $\operatorname{ad} h$ for every $h \in H$ at the same time. The eigenvalue changes with $h$, and it does so linearly. It is the value at $h$ of the function $\varepsilon_i - \varepsilon_j \in H^*$. For $i \neq j$ these six functions are different, and none of them is $0$. So
$$ \mathfrak{sl}_3 = H \oplus \mathbb{C}E_{12} \oplus \mathbb{C}E_{13} \oplus \mathbb{C}E_{23} \oplus \mathbb{C}E_{21} \oplus \mathbb{C}E_{31} \oplus \mathbb{C}E_{32}, $$ {#eq:rtsp-sl3}
with $8 = 2 + 6$. The space $H$ is the part on which all of $H$ acts as $0$. @fig:rtsp-matrix-positions shows which function belongs to which place of the matrix.

::: figure fig:rtsp-matrix-positions {fig=a9-rtsp-matrix-positions width=0.7}
The nine places of a $3 \times 3$ matrix. A place $(i, j)$ off the diagonal carries the function $\varepsilon_i - \varepsilon_j$. The three shades above the diagonal return below it for the opposite functions. The diagonal places belong to $H$.
:::

Not every element of $H$ is enough for this splitting. For $h = \operatorname{diag}(1, 0, -1)$ both $E_{12}$ and $E_{23}$ have the eigenvalue $1$, so the eigenspace of $\operatorname{ad} h$ for $1$ is a plane. The element $\operatorname{diag}(1, -1, 0)$ separates these two, with the eigenvalues $2$ and $-1$. The functions on all of $H$ separate all six.

## What the functions know about brackets

The six functions already contain a large part of the multiplication of $\mathfrak{sl}_3$. For example, $[E_{12}, E_{23}] = E_{13}$, and $(\varepsilon_1 - \varepsilon_2) + (\varepsilon_2 - \varepsilon_3) = \varepsilon_1 - \varepsilon_3$. Also $[E_{12}, E_{13}] = 0$, and the sum $2\varepsilon_1 - \varepsilon_2 - \varepsilon_3$ is not one of the six functions. The bracket $[E_{12}, E_{21}] = \operatorname{diag}(1, -1, 0)$ lies in $H$, and the two functions add up to $0$. In each case the bracket goes to the place that the sum names, or it is $0$.

::: example ex:rtsp-values (The six values for one matrix)
Let $h = \operatorname{diag}(2, 1, -3)$. The values of the six functions at $h$ are $h_1 - h_2 = 1$, $h_2 - h_3 = 4$ and $h_1 - h_3 = 5$, and their negatives. So the characteristic polynomial of $\operatorname{ad} h$ on $\mathfrak{sl}_3$ is $t^2(t^2 - 1)(t^2 - 16)(t^2 - 25)$. The factor $t^2$ comes from $H$. The other factors come in pairs, since with $\varepsilon_i - \varepsilon_j$ also its negative occurs. The relation $1 + 4 = 5$ is the sum above.
:::

## The questions

Does every semisimple Lie algebra over $\mathbb{C}$ have a subalgebra $H$ and a splitting as in @eq:rtsp-sl3? If it has, what can the set of functions be? The hexagon has three properties that we can test in general.

- With each function also its negative occurs, and no other multiple.
- Each function belongs to one line in $L$.
- The hexagon goes to itself under the reflection in the line orthogonal to each of the six vectors.

Sections 6.2 to 6.4 build $H$, and Sections 6.5 to 6.8 prove the three properties for all $L$.

::: check chk:rtsp-opening
1. Which of the six functions have the value $3$ at $h = \operatorname{diag}(2, -1, -1)$?
2. Find $[E_{13}, E_{32}]$ and $[E_{13}, E_{21}]$, and compare them with the sums of the functions.
3. How many functions $\varepsilon_i - \varepsilon_j$ with $i \neq j$ are there for $\mathfrak{sl}_n$? Check that their number and the dimension of $H$ add up to $n^2 - 1$.
:::
