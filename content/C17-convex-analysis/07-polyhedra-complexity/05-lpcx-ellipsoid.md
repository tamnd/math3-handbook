---
title: The ellipsoid method
---

To find a point of an interval inside $[-R, R]$, test the midpoint. If it misses the interval, keep the half on the side of the interval and repeat. Each test halves the length, so after $k$ tests the interval is found or the search interval has the length $2^{1 - k} R$. In $\mathbb{R}^n$ the half of a ball is not a ball. The ellipsoid method keeps an ellipsoid instead, and it replaces each half by an ellipsoid around it with a smaller volume. @exr:lpcx-half-ball compares this ellipsoid with others around the half.

## The half-ellipsoid

For $z \in \mathbb{R}^n$ and a positive definite matrix $Q$, put $E(z, Q) = \{ x : (x - z)^{\mathsf T} Q^{-1} (x - z) \le 1 \}$. So $E(0, r^2 I) = B(0, r)$. If $Q = M M^{\mathsf T}$, then $E(z, Q) = \{ z + M y : \lVert y \rVert \le 1 \}$, and its volume is $\omega_n \sqrt{\det Q}$, where $\omega_n$ is the volume of the unit ball $B$.

::: lemma lem:lpcx-half-ellipsoid (Half-ellipsoid) {lean="none: ellipsoids given by positive definite matrices are not in Mathlib in this form"}
Let $E = E(z, Q)$, let $c \ne 0$, and put $b = Q c / \sqrt{c^{\mathsf T} Q c}$. For $n \ge 2$ put
$$ z' = z - \frac{1}{n + 1} b , \qquad Q' = \frac{n^2}{n^2 - 1} \Bigl( Q - \frac{2}{n + 1} b b^{\mathsf T} \Bigr) , $$ {#eq:lpcx-update}
and for $n = 1$ put $z' = z - b/2$ and $Q' = Q/4$. Then $Q'$ is positive definite, and $E' = E(z', Q')$ contains $\{ x \in E : c^{\mathsf T} x \le c^{\mathsf T} z \}$. For $n = 1$, $\operatorname{vol} E' / \operatorname{vol} E = 1/2$. For $n \ge 2$,
$$ \frac{\operatorname{vol} E'}{\operatorname{vol} E} = \frac{n}{n + 1} \Bigl( \frac{n^2}{n^2 - 1} \Bigr)^{(n - 1)/2} < e^{-1/(2(n + 1))} . $$
:::

::: proof
For $n = 1$, $E = [z - \sqrt Q, z + \sqrt Q]$ and $b = \pm \sqrt Q$ with the sign of $c$. The half is the interval with the ends $z - b$ and $z$, and this is $E'$.

Let $n \ge 2$. Choose $M_0$ with $M_0 M_0^{\mathsf T} = Q$, and an orthogonal $U$ that maps $M_0^{\mathsf T} c$ to $-\lVert M_0^{\mathsf T} c \rVert e_1$. Put $M = M_0 U^{\mathsf T}$. Then $M M^{\mathsf T} = Q$, $M^{\mathsf T} c = -\sqrt{c^{\mathsf T} Q c} \, e_1$, and $b = M M^{\mathsf T} c / \sqrt{c^{\mathsf T} Q c} = -M e_1$. The map $T(y) = z + M y$ maps $B$ onto $E$, and $c^{\mathsf T} T(y) = c^{\mathsf T} z - \sqrt{c^{\mathsf T} Q c} \, y_1$. So $T$ maps $B_+ = \{ y \in B : y_1 \ge 0 \}$ onto the half of $E$.

Let $w = e_1/(n + 1)$ and $D = \operatorname{diag}(n^2/(n + 1)^2, n^2/(n^2 - 1), \dots, n^2/(n^2 - 1))$. For $y \in B_+$ use $\sum_{j \ge 2} y_j^2 \le 1 - y_1^2$:
$$ (y - w)^{\mathsf T} D^{-1} (y - w) \le \frac{(n + 1)^2}{n^2} \Bigl( y_1 - \frac{1}{n + 1} \Bigr)^2 + \frac{n^2 - 1}{n^2} (1 - y_1^2) = 1 + \frac{2n + 2}{n^2} y_1 (y_1 - 1) \le 1 , $$
since $0 \le y_1 \le 1$. So $B_+ \subseteq E(w, D)$. The image $T(E(w, D))$ is $E(z + M w, M D M^{\mathsf T})$. Here $z + M w = z'$, and since $D = \frac{n^2}{n^2 - 1}(I - \frac{2}{n + 1} e_1 e_1^{\mathsf T})$, we get $M D M^{\mathsf T} = Q'$. This matrix is positive definite, and $E' \supseteq T(B_+)$. The ratio of the volumes is $\sqrt{\det D}$, which is the product in the lemma. Finally $\frac{n}{n + 1} = 1 - \frac{1}{n + 1} < e^{-1/(n + 1)}$ and $\frac{n^2}{n^2 - 1} = 1 + \frac{1}{n^2 - 1} < e^{1/(n^2 - 1)}$. So the ratio is less than $e^{-1/(n + 1) + (n - 1)/(2(n^2 - 1))} = e^{-1/(2(n + 1))}$.
:::

For $n = 1$ the formula @eq:lpcx-update divides by $n^2 - 1 = 0$, and that is why $n = 1$ is its own case. The bound $e^{-1/(2(n + 1))}$ also holds for $n = 1$, since $\frac12 < e^{-1/4}$.

```go file=examples/C17/polyhedra/ellipsoid.go region=cut
// Cut returns the ellipsoid of the half-ellipsoid lemma that contains
// {x in E : <c, x> <= <c, C>}. For n = 1 it is the half itself.
func (e Ellipsoid) Cut(c []float64) Ellipsoid {
    n := len(e.C)
    qc := make([]float64, n)
    for i := range qc {
        for j := range c {
            qc[i] += e.Q[i][j] * c[j]
        }
    }
    s := 0.0
    for i := range c {
        s += c[i] * qc[i]
    }
    s = math.Sqrt(s)
    b := make([]float64, n)
    for i := range b {
        b[i] = qc[i] / s
    }
    f := Ellipsoid{C: make([]float64, n), Q: make([][]float64, n)}
    nf := float64(n)
    for i := range f.C {
        f.C[i] = e.C[i] - b[i]/(nf+1)
        f.Q[i] = make([]float64, n)
        for j := range f.Q[i] {
            if n == 1 {
                f.Q[i][j] = e.Q[i][j] / 4
            } else {
                f.Q[i][j] = nf * nf / (nf*nf - 1) * (e.Q[i][j] - 2/(nf+1)*b[i]*b[j])
            }
        }
    }
    return f
}
```

## Deciding feasibility

The method works on a rational system $A x \le b$ with $n \ge 1$ unknowns and bit size $L$. It starts with $E_0 = B(0, 2^L)$. If the center $z_k$ of $E_k$ satisfies all rows of $A x \le b + \varepsilon \mathbf{1}$, it stops. Otherwise let $i$ be the first violated row. If $a_i = 0$, it stops. If $a_i \ne 0$, then $E_{k + 1} = E'$ for $E = E_k$ and $c = a_i$. This is a step. It costs $O(m n + n^2)$ additions, multiplications and divisions of real numbers, and one square root. The function `Feasible` in `ellipsoid.go` runs these steps in floating point.

The proof has four parts. The relaxation lemma gives a ball of radius $2^{-3L}$ in $P_\varepsilon \cap E_0$ if $P \ne \emptyset$. Each $E_k$ contains $P_\varepsilon \cap E_0$. The volumes shrink by $e^{-1/(2(n + 1))}$ in each step. After $N$ steps the volume is below that of the ball.

::: theorem thm:lpcx-khachiyan (Khachiyan) {lean="none: ellipsoids given by positive definite matrices are not in Mathlib in this form"}
Let $A x \le b$ be a rational system with $n \ge 1$ unknowns and bit size $L$, let $\varepsilon = 2^{-2L}$, and let $N = 6 n (n + 1) L$. Use exact real arithmetic.

1. If one of $z_0, \dots, z_{N - 1}$ satisfies $A x \le b + \varepsilon \mathbf{1}$, then $A x \le b$ has a solution. If the method stops at a zero row, or if no such center exists, then $A x \le b$ has no solution. So $N$ steps decide whether $P \ne \emptyset$.
2. If $P \ne \emptyset$, a point of $P$ with rational entries can be found. This takes at most $m + 1$ runs of (1) on systems of bit size at most $2L$, and Gaussian elimination on at most $m$ equations.
:::

::: proof
(1) If $z_k$ satisfies $A x \le b + \varepsilon \mathbf{1}$, then part (2) of @lem:lpcx-relaxation shows that $A x \le b$ has a solution. A violated zero row means $0 > b_i + \varepsilon$, so $P_\varepsilon = \emptyset$, and $P \subseteq P_\varepsilon$ is empty.

Now let $P \ne \emptyset$, and suppose that $z_0, \dots, z_{N - 1}$ all violate the relaxed system. By part (1) of @lem:lpcx-relaxation, $P_\varepsilon \cap E_0$ contains a ball of radius $r = 2^{-3L}$, so no zero row is violated. We show $P_\varepsilon \cap E_0 \subseteq E_k$ by induction. If step $k$ cuts with row $i$, then each $x \in P_\varepsilon$ has $a_i^{\mathsf T} x \le b_i + \varepsilon < a_i^{\mathsf T} z_k$. So $P_\varepsilon \cap E_k$ lies in the half of $E_k$ and in $E_{k + 1}$ by @lem:lpcx-half-ellipsoid. The same lemma gives
$$ \omega_n 2^{-3 n L} \le \operatorname{vol} E_N < e^{-N/(2(n + 1))} \omega_n 2^{n L} \le e^{-3 n L} \omega_n 2^{n L} . $$
So $2^{-4 n L} < e^{-3 n L}$. But $4 \ln 2 < 3$, so $e^{-3 n L} < 2^{-4 n L}$. This is a contradiction, and some $z_k$ with $k < N$ satisfies the relaxed system.

(2) First run (1) on $A x \le b$. Then for $i = 1, \dots, m$ in turn, run (1) on $A x \le b$ together with $-a_j^{\mathsf T} x \le -b_j$ for $j \in J \cup \{ i \}$, where $J$ holds the rows added before. If this system has a solution, add $i$ to $J$. Each system adds at most the rows of $A x \le b$ once more with the opposite sign, so its bit size is at most $2L$. At the end, $P_J = \{ x \in P : A_J x = b_J \}$ is not empty. For $i \notin J$, the test of $i$ failed for $J' \cup \{ i \}$ with some $J' \subseteq J$, so $P_{J \cup \{ i \}} \subseteq P_{J' \cup \{ i \}} = \emptyset$.

Let $M = \{ y : A_J y = b_J \}$, and let $x \in P_J$. Suppose that $y \in M \setminus P$, and let $t^*$ be the largest $t \in [0, 1]$ with $x + t (y - x) \in P$. At $x + t^*(y - x)$ some row $i$ with $a_i^{\mathsf T}(y - x) > 0$ is tight. This row is not in $J$, since $a_j^{\mathsf T}(y - x) = 0$ for $j \in J$. So $P_{J \cup \{ i \}} \ne \emptyset$, a contradiction. Hence $M \subseteq P$, and Gaussian elimination on $A_J y = b_J$ gives a rational point of $M$.
:::

In (2) each run costs at most $N' = 12 n (n + 1) L$ steps. So the whole search uses $O((m + 1) n^2 L (m n + n^2))$ operations and square roots, a polynomial in $L$, since $m, n \le L$.

::: example ex:lpcx-three-steps (Three steps in the plane)
Let $P$ be the triangle $x_1 \ge 1$, $x_2 \ge 1$, $x_1 + x_2 \le 4$, and start with $E_0 = B(0, 8)$, without relaxation (@fig:lpcx-half-ellipsoid). The center $0$ violates $-x_1 \le -1$. With $c = (-1, 0)$ we get $b = (-8, 0)$, so $z_1 = (\frac83, 0)$ and $Q_1 = \operatorname{diag}(\frac{256}{9}, \frac{256}{3})$. The center $z_1$ violates $-x_2 \le -1$. Now $b = (0, -16/\sqrt3)$, so $z_2 = (\frac83, \frac{16}{3\sqrt3}) = (2.667, 3.079)$ and $Q_2 = \frac{1024}{27} I$. This center violates $x_1 + x_2 \le 4$. Now $b = \frac{16\sqrt6}{9}(1, 1) = 4.355(1, 1)$, and $z_3 = (1.215, 1.628)$ lies in $P$. The matrix $Q_3$ has the diagonal entries $\frac{8192}{243}$ and the other entries $-\frac{4096}{243}$. The numbers $\sqrt{\det Q_k}$ are $64$, $49.27$, $37.93$ and $29.20$. Each ratio is $\frac23 \sqrt{4/3} = 0.770$, below the bound $e^{-1/6} = 0.846$. The test `TestEllipsoid` repeats these numbers.
:::

::: figure fig:lpcx-half-ellipsoid {fig=c17-lpcx-half-ellipsoid width=1}
Left: the disk $E_0 = B(0, 8)$, the cut $x_1 = 0$, the half disk that contains $P$, and the ellipse $E_1$ around it. Right: $E_1$, $E_2$ and $E_3$ with their centers, and the triangle $P$. The center $z_3$ lies in $P$.
:::

The relaxation is necessary. Let $P = \{ x \in \mathbb{R} : x \le \frac13, \ -x \le -\frac13 \}$ and $E_0 = [-1, 1]$. In dimension $1$ each step halves the interval, so each center is a fraction $p/2^k$. None of them equals $\frac13$, and $P = \{ \frac13 \}$ has length $0$. So without $\varepsilon$ the method never stops. With $\varepsilon > 0$ the set $P_\varepsilon = [\frac13 - \varepsilon, \frac13 + \varepsilon]$ has length $2 \varepsilon$, and the volume argument stops the method.

## Rounding and optimization

The proof used the rows only to find a half-space that contains $P_\varepsilon$ and misses the center. So the method works for each convex set with a procedure that gives such a half-space. With exact square roots the entries are irrational in general, so a computer must round them. Grötschel, Lovász and Schrijver round each number, and they enlarge each ellipsoid a little to absorb the error. For $\delta \ge 0$, let $S(K, \delta)$ be the set of points at distance at most $\delta$ from $K$.

::: theorem thm:lpcx-rounded (Ellipsoid method with rounding, stated) {lean="none: stated without proof"}
Let $K \subseteq B(0, R)$ be a closed convex set in $\mathbb{R}^n$, with $R$ rational. Suppose that a procedure, for each $y \in \mathbb{Q}^n$ and each rational $\delta > 0$, asserts that $y \in S(K, \delta)$, or finds $c \in \mathbb{Q}^n$ with $\lVert c \rVert_\infty = 1$ and $c^{\mathsf T} x \le c^{\mathsf T} y + \delta$ for each $x \in K$. Then there is an algorithm with the following property. For each rational $\varepsilon > 0$ it finds a vector $a \in S(K, \varepsilon)$, or a positive definite rational matrix $Q$ and a point $a \in \mathbb{Q}^n$ with $K \subseteq E(a, Q)$ and $\operatorname{vol} E(a, Q) \le \varepsilon$. Its count of steps is polynomial in $n$ and the sizes of $R$ and $\varepsilon$, and each call of the procedure counts as one step.
:::

This is stated from [@grotschellovaszschrijver1988, Theorem 3.2.1], and it is not proved here. In the proof there, the method makes at most $N = \lceil 5 n \lvert \log \varepsilon \rvert + 5 n^2 \lvert \log (2R) \rvert \rceil$ steps, rounds each number to $p = 8N$ binary digits behind the point, and calls the procedure with $\delta = 2^{-p}$. Each step multiplies the matrix of @eq:lpcx-update by $(2n^2 + 3)/(2n^2)$ in place of $n^2/(n^2 - 1)$.

The theorem turns the count of @thm:lpcx-khachiyan into polynomial time with rational numbers. Take $K = P_\varepsilon \cap B(0, 2^L)$ with $\varepsilon = 2^{-2L}$, and ask for the precision $2^{-4 n L}$. A zero row that is violated shows $P = \emptyset$. Otherwise a violated row $a_i$, or $y$ itself if $\lVert y \rVert > 2^L$, gives the vector of the procedure after a scaling. If $P \ne \emptyset$, then $K$ contains a ball of radius $2^{-3L}$. Its volume is larger than $2^{-4 n L}$, since $\omega_n \ge (2/\sqrt n)^n$ and $\sqrt n \le 2^L$. So the algorithm finds a point $x \in S(K, 2^{-4 n L})$, and $\lVert a_i \rVert < 2^L$ gives $A x \le b + 2 \varepsilon \mathbf{1}$. The proof of part (2) of @lem:lpcx-relaxation also holds with $2 \varepsilon$ in place of $\varepsilon$. So $P \ne \emptyset$ if and only if the algorithm finds a point $x$ with $A x \le b + 2 \varepsilon \mathbf{1}$.

::: corollary cor:lpcx-optimization (Linear programs in polynomial time) {lean="none: ellipsoids given by positive definite matrices are not in Mathlib in this form"}
Let $A \in \mathbb{Q}^{m \times n}$, $b \in \mathbb{Q}^m$ and $c \in \mathbb{Q}^n$ have bit size $L$. With operations and square roots whose count is polynomial in $L$, the ellipsoid method decides whether $\max \{ c^{\mathsf T} x : A x \le b \}$ is infeasible, unbounded or attained. If it is attained, it finds an optimal $x$ and an optimal solution $y$ of $\min \{ b^{\mathsf T} y : A^{\mathsf T} y = c, \ y \ge 0 \}$.
:::

::: proof
The program $\min \{ b^{\mathsf T} y : A^{\mathsf T} y = c, \ y \ge 0 \}$ is in standard form, and $\max \{ c^{\mathsf T} x : A x \le b \}$ is its dual (@def:lpsx-dual). If the equations are dependent, deleting some of them is no loss. First decide whether $A x \le b$ has a solution with @thm:lpcx-khachiyan. If not, the program is infeasible. Then decide whether $A^{\mathsf T} y = c$, $y \ge 0$ has a solution. If not, the dual is feasible and the primal is not, so by @prop:lpsx-four-cases the program is unbounded. If both are feasible, then by @prop:lpsx-four-cases both have optimal solutions, and by @thm:lpsx-duality their values agree. So the system
$$ A x \le b , \quad A^{\mathsf T} y = c , \quad y \ge 0 , \quad c^{\mathsf T} x \ge b^{\mathsf T} y $$
in the unknowns $(x, y)$ has a solution. By @prop:lpsx-weak-duality, each solution has $c^{\mathsf T} x = b^{\mathsf T} y$, so $x$ and $y$ are optimal. Write the equations as two inequalities each. The system has $2m + 2n + 1$ rows and $m + n$ columns. The data $A$, $b$ and $c$ appear at most three times, and each other entry is $0$ or $\pm 1$ and costs at most $4$. So its bit size is at most $3L + 4(2m + 2n + 1)(m + n + 1)$, a polynomial in $L$. Part (2) of @thm:lpcx-khachiyan finds a solution.
:::

::: check chk:lpcx-ellipsoid
1. Let $n = 1$, $E = [-1, 3]$ and $c = 1$. Find $z'$ and $Q'$.
2. Compute the volume ratio of @lem:lpcx-half-ellipsoid for $n = 2$ and $n = 3$.
3. For the line $x_1 + x_2 = 1$ in $\mathbb{R}^2$, written as two inequalities, why does the proof of @thm:lpcx-khachiyan fail without $\varepsilon$?
:::
