---
title: Nonnegative matrices
---

A1 used the theorem of Perron for stochastic matrices with positive entries, @thm:perron-positive, and left its proof to this volume. Here we prove a stronger form, due to Perron [@perron1907] and Frobenius [@frobenius1912], for nonnegative matrices whose entries may be zero.

We write $A \ge 0$ when every entry of $A$ is at least $0$, and $A > 0$ when every entry is positive. The same signs apply to vectors, and $|x|$ is the vector of the sizes $|x_i|$. If $A \ge 0$ and $x \ge y$, then $Ax \ge Ay$. The pattern of the zeros of $A$ is a directed graph on the vertices $1, \dots, n$, with an edge $j \to i$ when $a_{ij} > 0$. Then the entry $(i, j)$ of $A^k$ is positive exactly when the graph has a path of length $k$ from $j$ to $i$.

::: definition def:man-irreducible (Irreducible matrix)
We call a square matrix $A \ge 0$ an **irreducible matrix** if for all $i$ and $j$, also for $i = j$, its graph has a path of length at least 1 from $j$ to $i$.
:::

::: lean def:man-irreducible
:::

::: definition def:man-primitive (Primitive matrix)
We call a square matrix $A \ge 0$ a **primitive matrix** if $A^m > 0$ for some $m \ge 1$.
:::

::: lean def:man-primitive
:::

A primitive matrix is irreducible, since $A^m > 0$ gives a path of length $m$ between any two vertices. The converse fails. The cyclic shift $C = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ is irreducible, but its powers are $C$ and $I$, and they always have zeros. Its eigenvalues $1$ and $-1$ have the same size. For a stochastic matrix, primitive means regular in the sense of @def:regular-chain.

::: lemma lem:man-irreducible-positive (A positive power) {lean="none: the proof needs the paths of the graph of an irreducible matrix and a count of their lengths, and it is long"}
If an $n \times n$ matrix $A \ge 0$ is irreducible, then $(I + A)^{n - 1} > 0$.
:::

::: proof
$(I + A)^{n - 1}$ is the sum of the terms $\binom{n-1}{k} A^k$ for $0 \le k \le n - 1$. For $i \ne j$, a shortest path from $j$ to $i$ visits no vertex twice, so its length $k$ is at most $n - 1$, and $(A^k)_{ij} > 0$. For $i = j$ the term $k = 0$ gives $1$.
:::

For $x \ge 0$ with $x \ne 0$, let $r(x)$ be the least of the quotients $(Ax)_i / x_i$ over the $i$ with $x_i > 0$. Then $r(x)$ is the largest $t$ with $Ax \ge t x$, and $r(cx) = r(x)$ for $c > 0$. L. Collatz [@collatz1942] and H. Wielandt [@wielandt1950] used this function to find the eigenvalue of Perron as a maximum.

::: theorem thm:man-perron-frobenius (Perron and Frobenius)
Let $A \ge 0$ be an irreducible $n \times n$ matrix and $r = \rho(A)$.

1. $r > 0$, and $r$ is an eigenvalue of $A$ with an eigenvector $x > 0$.
2. The eigenvalue $r$ has algebraic multiplicity 1.
3. Every eigenvector $y \ge 0$ of $A$ is a multiple of $x$.
4. If $A$ is primitive, every eigenvalue $\lambda \ne r$ has $|\lambda| < r$.
:::

::: proof
Let $B = (I + A)^{n - 1}$. Then $B > 0$ by @lem:man-irreducible-positive, and $B$ commutes with $A$. We take five steps.

*Step 1: a maximum.* Let $\Delta$ be the set of $x \ge 0$ with entries of sum $1$. If $Ax \ge tx$, then $A Bx = B Ax \ge t Bx$, so $r(Bx) \ge r(x)$. The set $B(\Delta)$ is compact and holds only positive vectors, and $r$ is continuous on it. So $r$ has a largest value $s$ on $B(\Delta)$ at some $z > 0$, and $r(x) \le r(Bx) \le s$ for every $x \in \Delta$.

*Step 2: an eigenvector.* We have $Az - sz \ge 0$. If $Az - sz \ne 0$, then $B(Az - sz) > 0$, so $A(Bz) > s Bz$ and $r(Bz) > s$, which is false. So $Az = sz$. Also $s > 0$, since $Az = 0$ with $z > 0$ would give $A = 0$. The argument shows more: if $w \ge 0$, $w \ne 0$ and $Aw \ge sw$, then $Aw = sw$.

*Step 3: $s = r$.* Let $Aw = \lambda w$ with $w \ne 0$. The triangle inequality gives $|\lambda| \, |w| = |Aw| \le A|w|$, so $|\lambda| \le r(|w|) \le s$. So $s = \rho(A) = r$, and part 1 holds with $x = z$.

*Step 4: one eigenvector.* Let $Aw = rw$ with $w$ real and not a multiple of $x$. Change the sign of $w$ if needed, so that $w$ has a positive entry, and take the largest $t$ with $x - tw \ge 0$. Then $v = x - tw$ is an eigenvector for $r$ with a zero entry, but $v = Bv / (1 + r)^{n - 1} > 0$, which is false. For a complex $w$ apply this to the real and imaginary parts. So the eigenspace of $r$ is the line of $x$. Now $A^{\mathsf T}$ is irreducible too, so it has an eigenvector $u > 0$ with $u^{\mathsf T} A = r u^{\mathsf T}$. If $r$ had algebraic multiplicity at least 2, the Jordan form would give a $v$ with $(A - rI) v = x$, and then $u^{\mathsf T} x = u^{\mathsf T} (A - rI) v = 0$. But $u^{\mathsf T} x > 0$. This proves part 2. For part 3, let $Ay = \mu y$ with $y \ge 0$, $y \ne 0$. Then $r u^{\mathsf T} y = u^{\mathsf T} A y = \mu u^{\mathsf T} y$, and $u^{\mathsf T} y > 0$, so $\mu = r$.

*Step 5: the primitive case.* Let $A^m > 0$, $Aw = \lambda w$, $w \ne 0$ and $|\lambda| = r$. Step 3 gives $A|w| \ge r|w|$, so $A|w| = r|w|$ by step 2, and $|w| = c x > 0$. Then $|A^m w| = r^m |w| = A^m |w|$. In row $i$ this says $|\sum_j (A^m)_{ij} w_j| = \sum_j (A^m)_{ij} |w_j|$, with every $(A^m)_{ij} > 0$. Equality in the triangle inequality forces all $w_j$ to have the same argument, so $w = e^{i\theta} |w|$. Then $\lambda w = e^{i\theta} A|w| = r w$, and $\lambda = r$.
:::

::: lean thm:man-perron-frobenius
:::

We call $r = \rho(A)$ the **Perron root** of $A$. The positive eigenvector $x$ with entries of sum $1$ is the Perron vector. Step 1 found $r$ as the maximum of $r(x)$, and the left vector $u$ of step 4 gives a matching upper bound.

::: corollary cor:man-collatz-wielandt (Collatz and Wielandt)
Let $A \ge 0$ be irreducible with Perron root $r$. For every $x > 0$,
$$ \min_i \frac{(Ax)_i}{x_i} \le r \le \max_i \frac{(Ax)_i}{x_i} . $$
In particular $r$ lies between the least and the largest row sum of $A$.
:::

::: proof
Let $m$ and $M$ be the two bounds, so $mx \le Ax \le Mx$. Multiply by $u^{\mathsf T}$ with $u > 0$ as in step 4: $m \, u^{\mathsf T} x \le r \, u^{\mathsf T} x \le M \, u^{\mathsf T} x$. Divide by $u^{\mathsf T} x > 0$. For the row sums take $x = (1, \dots, 1)$.
:::

::: lean cor:man-collatz-wielandt
:::

@fig:man-perron-cone shows the geometry. A positive matrix maps the cone $Q$ of the vectors $x \ge 0$ into itself, and its powers pull the cone together onto the line of the Perron vector. Along the way the two bounds of @cor:man-collatz-wielandt close in on $r$.

::: figure fig:man-perron-cone {fig=a2-man-perron-cone width=0.95}
(a) For $A = \begin{bmatrix} 1 & 1 \\ 1/4 & 1 \end{bmatrix}$, with the eigenvalues $3/2$ and $1/2$, the cones $A(Q) \supset A^2(Q) \supset A^3(Q)$ close in on the line of the Perron vector $(2, 1)$. (b) For a nonnegative $4 \times 4$ matrix $M$ with $r \approx 3.548$, the bounds of @cor:man-collatz-wielandt for $x = M^k (1, 1, 1, 1)$, $k = 0, \dots, 12$. They start at the row sums $3$ and $4$.
:::

The bounds give a computation with its own error bar. `examples/A2/perron` runs the power method of A1 on $A + I$ and stops when the bounds agree to a relative tolerance:

```go file=examples/A2/perron/perron.go region=power
x := make([]float64, n)
for i := range x {
    x[i] = 1 / float64(n)
}
y := make([]float64, n)
for step := 1; step <= maxSteps; step++ {
    sum := 0.0
    for i, row := range a {
        s := x[i] // the shift: (A + I)x
        for j, v := range row {
            s += v * x[j]
        }
        y[i] = s
        sum += s
    }
    for i := range x {
        x[i] = y[i] / sum
    }
    lo, hi := Bounds(a, x)
    if hi-lo <= tol*hi {
        return Result{Lower: lo, Upper: hi, X: x, Steps: step}, nil
    }
}
```

The shift by $I$ matters. The eigenvalues of $A + I$ are the $\lambda + 1$, and $|\lambda + 1| \le |\lambda| + 1 \le r + 1$, with equality only for $\lambda = r$. So $r + 1$ is larger in size than every other eigenvalue of $A + I$, also when $A$ is not primitive, as for the cyclic shift.

Now the proof of @thm:perron-positive is short. Let $P > 0$ be stochastic. Then $P$ is primitive, and the vector $(1, \dots, 1)$ is a positive eigenvector of $P^{\mathsf T}$ for the eigenvalue $1$. By part 3 for $P^{\mathsf T}$, $\rho(P) = 1$. Parts 1, 2 and 4 then give a positive steady state $q$, the multiplicity 1 and the bound $|\lambda| < 1$. The convergence $P^k x \to q$ is the subject of the next section.

::: check chk:man-perron-frobenius
1. Which of $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ and $\begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}$ are irreducible, and which are primitive?
2. Bound the Perron root of $\begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 3 \\ 1 & 1 & 1 \end{bmatrix}$.
3. Find the Perron root and the Perron vector of $\begin{bmatrix} 1 & 1 \\ 2 & 2 \end{bmatrix}$.
:::
