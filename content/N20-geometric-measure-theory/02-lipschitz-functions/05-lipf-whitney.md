---
title: Whitney's extension theorem
---

McShane's formula extends a function with a bound for its slope. Now you want more: the extension shall have a continuous derivative. You know $f$ on a closed set $F \subset \mathbb{R}^n$, and you know at each point of $F$ what the derivative shall be. Which condition do the data satisfy if they come from a function of class $C^1$? Is it enough?

Off $F$ there is much freedom. We cut the open set $\mathbb{R}^n \setminus F$ into cubes that become small near $F$. On each cube we use the data of a point of $F$ that is not far away, and then we glue.

## Cubes that become small near the boundary

A closed dyadic cube is a set $2^{-j}(m + [0, 1]^n)$ with $j \in \mathbb{Z}$ and $m \in \mathbb{Z}^n$. Its side is $2^{-j}$, and its diameter is $\sqrt n \, 2^{-j}$. If two such cubes have a common interior point, one contains the other. For a cube $Q$ let $Q^*$ be the cube with the same center and $\frac54$ times the side.

::: lemma lem:lipf-whitney-cubes (A cover by cubes of the right size)
Let $U \subset \mathbb{R}^n$ be open, $\varnothing \ne U \ne \mathbb{R}^n$, and $F = \mathbb{R}^n \setminus U$. Let $d(Q, F)$ be the smallest distance of a point of $Q$ from $F$. Let $\mathcal{W}$ be the family of the maximal cubes among the closed dyadic cubes $Q$ with
$$ \operatorname{diam} Q \le d(Q, F) . $$ {#eq:lipf-whitney-size}

1. The cubes of $\mathcal{W}$ have disjoint interiors, their union is $U$, and $d(Q, F) < 4 \operatorname{diam} Q$.
2. If two cubes of $\mathcal{W}$ have a common point, their sides have a ratio between $\frac14$ and $4$.
3. For $Q \in \mathcal{W}$ and $x \in Q^*$ we have $\frac78 \operatorname{diam} Q \le d(x, F) \le \frac{41}{8} \operatorname{diam} Q$. In particular $Q^* \subset U$. If $p_Q$ is a point of $F$ nearest to $Q$, then $|x - p_Q| \le 6 \, d(x, F)$.
4. Each point of $U$ is in at most $3 \cdot 2^n$ of the cubes $Q^*$, $Q \in \mathcal{W}$.
:::

::: proof
*Part 1.* Let $x \in U$. A dyadic cube $Q$ that contains $x$ with $\operatorname{diam} Q \le \frac12 d(x, F)$ satisfies $d(Q, F) \ge d(x, F) - \operatorname{diam} Q \ge \operatorname{diam} Q$. So $x$ is in a cube with @eq:lipf-whitney-size. The dyadic cubes that contain $Q$ form a chain, and those with @eq:lipf-whitney-size have a diameter of at most $d(x, F)$. So one of them is maximal. The union of the maximal cubes is $U$, since every cube with @eq:lipf-whitney-size lies in $U$. Two maximal cubes do not contain each other, so their interiors are disjoint.

Let $Q \in \mathcal{W}$, and let $P$ be the dyadic cube of twice the side that contains $Q$. It does not satisfy @eq:lipf-whitney-size, so $d(P, F) < \operatorname{diam} P$. Hence $d(Q, F) \le \operatorname{diam} P + d(P, F) < 2 \operatorname{diam} P = 4 \operatorname{diam} Q$.

*Part 2.* For $x \in Q$ we have
$$ \operatorname{diam} Q \le d(Q, F) \le d(x, F) \le \operatorname{diam} Q + d(Q, F) < 5 \operatorname{diam} Q . $$ {#eq:lipf-whitney-distance}
If $x$ is also in $Q'$, then $\operatorname{diam} Q' \le d(x, F) < 5 \operatorname{diam} Q$. The ratio of the sides is a power of $2$ and less than $5$, so it is at most $4$. The same holds with $Q$ and $Q'$ exchanged.

*Part 3.* A point $x \in Q^*$ has a distance of at most $\frac18 \operatorname{diam} Q$ from some $y \in Q$, because in each coordinate $Q^*$ is wider than $Q$ by $\frac18$ of the side at each end. Now @eq:lipf-whitney-distance for $y$ gives the bounds for $d(x, F)$, with $1 - \frac18 = \frac78$ and $5 + \frac18 = \frac{41}{8}$. Finally
$$ |x - p_Q| \le \tfrac18 \operatorname{diam} Q + \operatorname{diam} Q + d(Q, F) \le \tfrac{41}{8} \operatorname{diam} Q \le \tfrac{41}{7} \, d(x, F) . $$

*Part 4.* Let $x \in Q^*$. By part 3 the diameter of $Q$ is between $\frac{8}{41} d(x, F)$ and $\frac87 d(x, F)$. The ratio of these numbers is $\frac{41}{7} < 8$, so at most three dyadic sizes are possible. For one size $s$, each coordinate of $x$ divided by $s$ is in the interval $[m - \frac18, \, m + \frac98]$ for an integer $m$. This leaves at most two choices of $m$ for each coordinate, so at most $2^n$ cubes.
:::

The cubes of $\mathcal{W}$ are the **Whitney cubes** of $U$. The numbers $\frac54$, $6$ and $3 \cdot 2^n$ are not important. Important is that the size of a cube is comparable with its distance from $F$, and that only a bounded number of enlarged cubes meet at a point.

::: example ex:lipf-point-cubes (The complement of a point in the plane)
Let $F = \{0\} \subset \mathbb{R}^2$. The squares of side $1$ in the first quadrant are $[m, m + 1] \times [l, l + 1]$ with integers $m, l \ge 0$. The distance from $0$ is $\sqrt{m^2 + l^2}$, so @eq:lipf-whitney-size says $m^2 + l^2 \ge 2$. A square is maximal if the square of side $2$ around it fails this condition. The squares of side $2$ that fail are the three squares nearest to $0$, with the indices $(0, 0)$, $(1, 0)$ and $(0, 1)$. They consist of $12$ squares of side $1$, and three of these fail too. So $9$ squares are left in this quadrant and $36$ in the plane.

The picture does not change if we multiply all by $2$. So there are $36$ squares of each side $2^{-j}$, $j \in \mathbb{Z}$. @fig:lipf-whitney-cubes shows them, and the squares around a disc.
:::

::: figure fig:lipf-whitney-cubes {fig=n20-lipf-whitney-cubes width=0.95}
Whitney cubes in the plane. (a) For the complement of a point: the squares of the sides $1$, $\frac12$, $\frac14$, and so on; the $36$ squares of side $\frac12$ are shaded. (b) For the complement of a closed disc (grey), down to the side $\frac{1}{32}$. The squares shrink as they come near the disc.
:::

From the cubes we get functions that are smooth in $U$ and add up to $1$. Let $\psi \ge 0$ be a smooth function on $\mathbb{R}^n$ with $\psi = 1$ on $[-\frac12, \frac12]^n$ and $\psi = 0$ outside $[-\frac58, \frac58]^n$. For $Q \in \mathcal{W}$ with the center $c$ and the side $s$ let $\psi_Q(x) = \psi \big( \frac{x - c}{s} \big)$, and let
$$ \varphi_Q = \frac{\psi_Q}{\sum_{Q' \in \mathcal{W}} \psi_{Q'}} . $$ {#eq:lipf-whitney-partition}

::: lemma lem:lipf-partition (A partition of unity)
The functions $\varphi_Q$ are smooth on $U$ and zero outside $Q^*$, with $0 \le \varphi_Q \le 1$ and $\sum_Q \varphi_Q = 1$ on $U$. For each multi-index $\alpha$ there is a constant $C$ that depends only on $n$ and $\alpha$ with
$$ |\partial^\alpha \varphi_Q(x)| \le C \, d(x, F)^{-|\alpha|} \qquad \text{for all } x \in U \text{ and } Q \in \mathcal{W} . $$ {#eq:lipf-partition-bound}
:::

::: proof
Let $x_0 \in U$ and $\delta = d(x_0, F)$. If $Q^*$ meets the ball $B(x_0, \frac\delta2)$, then by part 3 of the last lemma the side of $Q$ is between two positive numbers that depend on $\delta$ and $n$. Only finitely many dyadic cubes of these sizes come near $x_0$. So the sum in @eq:lipf-whitney-partition is a finite sum near $x_0$, and it is smooth. It is at least $1$, because $x_0$ lies in some $Q$, and at most a constant that depends on $n$.

On $Q^*$ we have $|\partial^\alpha \psi_Q| \le C s^{-|\alpha|}$, and $\frac1s \le \frac{C}{d(x, F)}$ by part 3. By part 4 the sum satisfies the same bounds with another constant. The rule for the derivatives of a quotient gives @eq:lipf-partition-bound.
:::

## The theorem

For $a \in F$ let $L(a)$ be a vector in $\mathbb{R}^n$, the candidate for the gradient at $a$. Let
$$ P_a(x) = f(a) + L(a) \cdot (x - a) , \qquad x \in \mathbb{R}^n . $$

::: theorem thm:lipf-whitney (Whitney's theorem for C^1)
Let $F \subseteq \mathbb{R}^n$ be closed and nonempty, and let $f \colon F \to \mathbb{R}$ and $L \colon F \to \mathbb{R}^n$ be continuous. For a compact set $K \subseteq F$ and $t > 0$ let
$$ \rho_K(t) = \sup \Big\{ \frac{|f(b) - f(a) - L(a) \cdot (b - a)|}{|b - a|} : a, b \in K , \; 0 < |b - a| \le t \Big\} , $$ {#eq:lipf-whitney-condition}
with $\rho_K(t) = 0$ if there is no such pair. There is a function $g \in C^1(\mathbb{R}^n)$ with $g = f$ and $\nabla g = L$ on $F$ if and only if $\rho_K(t) \to 0$ for $t \to 0$, for every compact $K \subseteq F$.
:::

This is the **Whitney extension theorem** for one derivative. For maps into $\mathbb{R}^N$ apply it to each coordinate.

::: proof
*The condition is necessary.* Let $g$ be as in the theorem, let $K \subseteq F$ be compact, and let $H$ be a closed ball that contains $K$. For $a, b \in K$
$$ g(b) - g(a) - \nabla g(a) \cdot (b - a) = \int_0^1 \big( \nabla g(a + t(b - a)) - \nabla g(a) \big) \cdot (b - a) \, dt . $$
Since $\nabla g$ is uniformly continuous on $H$, the integral is at most $|b - a|$ times a quantity that tends to $0$ with $|b - a|$.

*The construction.* If $F = \mathbb{R}^n$, the condition says that $f$ is differentiable with the continuous gradient $L$, and $g = f$. Otherwise let $U = \mathbb{R}^n \setminus F$, with the cubes $Q \in \mathcal{W}$, the points $p_Q \in F$ and the functions $\varphi_Q$ from above. Let $g = f$ on $F$ and
$$ g(x) = \sum_{Q \in \mathcal{W}} \varphi_Q(x) \, P_{p_Q}(x) , \qquad x \in U . $$ {#eq:lipf-whitney-extension}
Then $g$ is smooth on $U$. We must study $g$ near a point $a \in F$. Let $K = F \cap \overline{B}(a, 7)$. Let $\omega(t)$ be the larger of $\rho_K(t)$ and the supremum of $|L(b) - L(c)|$ over $b, c \in K$ with $|b - c| \le t$. The function $\omega$ is nondecreasing, and $\omega(t) \to 0$ for $t \to 0$, since $L$ is uniformly continuous on $K$.

*Step 1: two nearby polynomials.* For $b, c \in K$ and $x \in \mathbb{R}^n$
$$ P_b(x) - P_c(x) = \big( f(b) - f(c) - L(c) \cdot (b - c) \big) + \big( L(b) - L(c) \big) \cdot (x - b) , $$
and therefore
$$ |P_b(x) - P_c(x)| \le \omega(|b - c|) \, \big( |b - c| + |x - b| \big) . $$ {#eq:lipf-whitney-polynomials}

*Step 2: $g$ is differentiable at $a$ with the gradient $L(a)$.* Let $x \in U$ with $|x - a| \le 1$, and let $\varphi_Q(x) \ne 0$. Then $x \in Q^*$, and $|x - p_Q| \le 6 \, d(x, F) \le 6|x - a|$. So $|p_Q - a| \le 7|x - a| \le 7$, and $p_Q \in K$. By @eq:lipf-whitney-polynomials with $b = p_Q$ and $c = a$
$$ |P_{p_Q}(x) - P_a(x)| \le 13 \, \omega(7|x - a|) \, |x - a| . $$
Since $\sum_Q \varphi_Q(x) = 1$, the mean of these inequalities is
$$ |g(x) - P_a(x)| \le 13 \, \omega(7|x - a|) \, |x - a| . $$ {#eq:lipf-whitney-value}
For $x \in F$ with $|x - a| \le 1$ this holds too, by the definition of $\rho_K$. So $g$ is differentiable at $a$ with $\nabla g(a) = L(a)$.

*Step 3: $\nabla g$ is continuous at $a$.* For $x \in F$ near $a$ we have $|\nabla g(x) - L(a)| = |L(x) - L(a)| \le \omega(|x - a|)$. Let $x \in U$ with $|x - a| \le 1$, and let $b \in F$ be a nearest point of $x$. Then $|x - b| = d(x, F) \le |x - a|$ and $|b - a| \le 2|x - a|$, so $b \in K$. Since $\sum_Q \nabla \varphi_Q(x) = 0$, we can subtract $P_b(x)$ in the second sum:
$$ \nabla g(x) = \sum_Q \varphi_Q(x) \, L(p_Q) + \sum_Q \big( P_{p_Q}(x) - P_b(x) \big) \nabla \varphi_Q(x) . $$ {#eq:lipf-whitney-gradient}
In the first sum $|L(p_Q) - L(a)| \le \omega(7|x - a|)$. In the second sum $|p_Q - b| \le 7 \, d(x, F)$, so @eq:lipf-whitney-polynomials gives $|P_{p_Q}(x) - P_b(x)| \le 13 \, \omega(7|x - a|) \, d(x, F)$. By @eq:lipf-partition-bound $|\nabla \varphi_Q(x)| \le \frac{C}{d(x, F)}$. The two powers of the distance cancel, and at most $3 \cdot 2^n$ terms are not $0$. So
$$ |\nabla g(x) - L(a)| \le C' \, \omega(7|x - a|) $$
with a constant $C'$ that depends only on $n$. The right side tends to $0$ for $x \to a$.

So $\nabla g$ exists everywhere and is continuous on $F$ and on the open set $U$.
:::

Step 3 is the reason for the cubes. The derivative of $\varphi_Q$ is of the size $\frac{1}{d(x, F)}$, and the difference of the polynomials is smaller than $d(x, F)$. With cubes of one fixed size this would fail.

## What the condition says

::: example ex:lipf-cantor (A strictly increasing function with derivative zero)
Let $F \subset [0, 1]$ be the [[cantor-set|Cantor set]], the set of the numbers $\sum_j a_j 3^{-j}$ with digits $a_j \in \{0, 2\}$. Let
$$ f \Big( \sum_{j=1}^{\infty} a_j 3^{-j} \Big) = \sum_{j=1}^{\infty} a_j 9^{-j} , \qquad L = 0 . $$
Let $x \ne y$ in $F$, and let $k$ be the first index at which their digits differ. Then $|x - y| \ge 2 \cdot 3^{-k} - \sum_{j > k} 2 \cdot 3^{-j} = 3^{-k}$, and
$$ |f(x) - f(y)| \le \sum_{j \ge k} 2 \cdot 9^{-j} = \tfrac94 \cdot 9^{-k} \le \tfrac94 |x - y|^2 . $$ {#eq:lipf-cantor}
So $\rho_F(t) \le \frac94 t$, and the condition of Whitney holds with the derivative $0$. There is a function $g \in C^1(\mathbb{R})$ with $g = f$ and $g' = 0$ on $F$.

But $f$ is not constant on any part of $F$ with two points. If $x < y$, then the digit of $y$ at the index $k$ is $2$ and that of $x$ is $0$, and
$$ f(y) - f(x) \ge 2 \cdot 9^{-k} - \sum_{j > k} 2 \cdot 9^{-j} = \tfrac74 \cdot 9^{-k} > 0 . $$
In particular $g(0) = 0$ and $g(1) = \frac14$, although $g' = 0$ on a closed set that is as large as the real line in the sense of cardinal numbers. At the two ends of a gap of length $3^{-k}$ the quotient $\frac{|f(x) - f(y)|}{|x - y|^2}$ is exactly $\frac74$.
:::

The remainder must be small for all pairs of points near each other, not only for pairs with one fixed point.

::: example ex:lipf-pairs (A condition at each point is not enough)
Let $F = \{0\} \cup \{2^{-j}, \, 2^{-j} + 8^{-j} : j \ge 1\}$, let $f(2^{-j} + 8^{-j}) = 8^{-j}$ and $f = 0$ at the other points, and let $L = 0$. For each fixed $a \in F$ we have $\frac{f(b) - f(a)}{b - a} \to 0$ for $b \to a$ in $F$. Only $a = 0$ is a limit point, and $8^{-j}$ is much smaller than $2^{-j}$.

But the quotient for the pair $2^{-j}$, $2^{-j} + 8^{-j}$ is $1$. So $\rho_F(t) \ge 1$ for all $t > 0$. No function of class $C^1$ is equal to $f$ on $F$. Its derivative at $0$ would be $0$, and by the mean value theorem it would be $1$ at points as close to $0$ as we like.
:::

::: check chk:lipf-whitney
1. Which cubes are the Whitney cubes of the half-line $(0, \infty) \subset \mathbb{R}$?
2. Where does the proof of @thm:lipf-whitney use that the supports of the functions $\varphi_Q$ lie in the cubes $Q^*$?
3. Let $F$ be a finite set. Which data $f$ and $L$ satisfy the condition?
:::
