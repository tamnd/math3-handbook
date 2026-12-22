---
title: Orthogonal matching pursuit
---

A greedy method builds the support one index at a time. It takes the column that is closest in direction to the part of $y$ that is still unexplained. Then it computes the best approximation of $y$ with all columns taken so far.

::: definition def:sprs-pursuit (Orthogonal matching pursuit)
Let $A$ be a dictionary and $y \in \mathbb{K}^m$. **Orthogonal matching pursuit** starts with $S_0 = \emptyset$, $x^{(0)} = 0$ and $r_0 = y$. While $r_{n-1} \ne 0$, step $n$ does the following.

1. Choose an index $j_n$ for which $|\langle a_j, r_{n-1} \rangle|$ is largest, and set $S_n = S_{n-1} \cup \{j_n\}$.
2. Let $x^{(n)}$ be the vector with support in $S_n$ for which $\lVert y - A x^{(n)} \rVert$ is smallest.
3. Set $r_n = y - A x^{(n)}$. This is the *residual*.
:::

The second step is a least squares problem, so $A x^{(n)}$ is the projection of $y$ on the span of the chosen columns. The residual is orthogonal to these columns: $\langle a_j, r_n \rangle = 0$ for $j \in S_n$ (@prop:orth-projection-matrix). This has three consequences.

- As long as $r_n \ne 0$, some column has a nonzero product with $r_n$, since the columns span $\mathbb{K}^m$. So each step chooses a new index.
- The new column is not in the span of the old ones, since they are orthogonal to $r_n$ and it is not. So the chosen columns are independent, and the least squares problem has one solution.
- After at most $m$ steps the residual is $0$.

::: example ex:sprs-pursuit-hand (Two steps by hand)
Let the columns be $a_1 = (1,0,0)$, $a_2 = (0,1,0)$, $a_3 = (0,0,1)$, $a_4 = \frac13(1,2,2)$, and let $y = (3, 2, 2)$.

Step 1. The products of $r_0 = y$ with the columns are $3, 2, 2$ and $\frac13(3 + 4 + 4) = \frac{11}{3}$. The largest is the last one, so $S_1 = \{4\}$. The projection is $\frac{11}{3} a_4 = \frac{11}{9}(1, 2, 2)$, and $r_1 = \frac19(16, -4, -4)$.

Step 2. The products of $r_1$ are $\frac{16}{9}, -\frac49, -\frac49, 0$, so $S_2 = \{1, 4\}$. The least squares problem has the exact solution $y = 2a_1 + 3a_4$, so $r_2 = 0$ and $x^{(2)} = (2, 0, 0, 3)$.

The coefficient of $a_4$ changed from $\frac{11}{3}$ to $3$ in the second step. The older method called *matching pursuit* keeps the first coefficient and only subtracts $\langle a_j, r \rangle a_j$ at each step. It does not reach $0$ here after two steps.
:::

::: algorithm alg:sprs-pursuit (Orthogonal matching pursuit)
The program keeps an orthonormal basis $q_1, q_2, \dots$ of the span of the chosen columns and extends it by one Gram-Schmidt step for each new column. Then the new residual is $r - \langle q, r \rangle q$. The numbers $t$ write the chosen columns in the basis $q$, and back substitution gives the coefficients at the end.

```go file=examples/C6/sparse/pursuit.go region=pursuit
// Pursuit runs orthogonal matching pursuit on y with the unit columns a,
// for at most k steps, and stops when the residual has norm at most tol.
func Pursuit(a [][]complex128, y []complex128, k int, tol float64) []complex128 {
    r := append([]complex128(nil), y...)
    var set []int           // the chosen columns
    var q, t [][]complex128 // a[set[l]] is the sum of t[l][i] q[i]
    var c []complex128      // c[i] is the product of q[i] and y
    for len(set) < k && Norm(r) > tol {
        best, size := 0, -1.0
        for j := range a {
            if p := cmplx.Abs(Dot(a[j], r)); p > size {
                best, size = j, p
            }
        }
        u, row := append([]complex128(nil), a[best]...), []complex128(nil)
        for _, qi := range q {
            p := Dot(qi, u)
            sub(u, p, qi)
            row = append(row, p)
        }
        d := complex(Norm(u), 0)
        for i := range u {
            u[i] /= d
        }
        p := Dot(u, r)
        sub(r, p, u)
        set, q, t, c = append(set, best), append(q, u), append(t, append(row, d)), append(c, p)
    }
    x := make([]complex128, len(a))
    for l := len(set) - 1; l >= 0; l-- { // back substitution
        x[set[l]] = c[l] / t[l][l]
        for i := range l {
            c[i] -= x[set[l]] * t[l][i]
        }
    }
    return x
}
```
:::

One step costs about $2mN$ operations for the products with the columns and $4mn$ for the Gram-Schmidt step. So $k$ steps cost about $2kmN$ operations when $k$ is small compared with $N$. The program stops at a small tolerance instead of $0$, because of rounding errors and of noise in $y$.

## When the greedy choice is right

::: theorem thm:sprs-pursuit (Exact recovery by orthogonal matching pursuit)
Let $A$ be a dictionary with coherence $\mu > 0$. Let $y = Ax$ with $k = \lVert x \rVert_0 \ge 1$ and
$$ k < \frac12 \Big( 1 + \frac1\mu \Big) . $$ {#eq:sprs-pursuit-condition}
Then orthogonal matching pursuit chooses an index of $\operatorname{supp} x$ in each step, and it stops after exactly $k$ steps with $x^{(k)} = x$.
:::

::: proof
Let $S = \operatorname{supp} x$. Suppose that $S_{n-1} \subseteq S$ and $r_{n-1} \ne 0$. This holds for $n = 1$. Then $r_{n-1} = Ax - Ax^{(n-1)} = Ac$ with a vector $c \ne 0$ supported in $S$. Let $i \in S$ be an index with the largest $|c_i|$. For this $i$,
$$ |\langle a_i, r_{n-1} \rangle| \ge |c_i| - \sum_{j \in S, \, j \ne i} |c_j| |\langle a_i, a_j \rangle| \ge |c_i| \big( 1 - (k-1)\mu \big) . $$
For $l \notin S$ we get $|\langle a_l, r_{n-1} \rangle| \le \sum_{j \in S} |c_j| |\langle a_l, a_j \rangle| \le |c_i| k\mu$. The condition @eq:sprs-pursuit-condition says that $(2k - 1)\mu < 1$, that is $k\mu < 1 - (k-1)\mu$. So the largest product belongs to an index of $S$, and $S_n \subseteq S$.

The chosen indices are different, so the method makes at most $k$ steps. It cannot stop earlier. If $r_n = 0$ with $n < k$, then $x^{(n)}$ is a representation of $y$ with fewer than $k$ nonzero entries, and this contradicts @thm:sprs-uniqueness. So $S_k = S$. Then $x$ itself has support in $S_k$ and residual $0$, and since the least squares problem has one solution, $x^{(k)} = x$.
:::

The proof uses the sizes $|c_j|$ only through their maximum. So the theorem covers every choice of the values on the support, even with entries of different scales. The condition is the one that gave uniqueness in @thm:sprs-uniqueness.

For the spikes and the sinusoids in $\mathbb{C}^{64}$ we have $\mu = \frac18$, and the condition is $k < 4.5$. We ran the program on $1000$ random vectors with at most $4$ nonzero entries, and it found all of them. For the spikes and the cosines the condition is $k < 3.33$. The experiment of @fig:sprs-recovery in the next section shows that the method also finds most vectors with $10$ nonzero entries. The theorem is about the worst vector, and random vectors are seldom the worst.

But the worst case exists. In @ex:sprs-pursuit-hand the coherence is $\frac23$, and the theorem promises only $k = 1$. @exr:sprs-greedy-fails gives a similar dictionary in which a vector with two nonzero entries misleads the method.

::: check chk:sprs-greedy
1. The columns of $A$ are an orthonormal basis. Which entries does orthogonal matching pursuit find first?
2. What is the residual after $n$ steps if the first $n$ chosen columns span $\mathbb{K}^m$?
3. How many nonzero entries does @thm:sprs-pursuit allow for $\mu = 0.05$?
:::
