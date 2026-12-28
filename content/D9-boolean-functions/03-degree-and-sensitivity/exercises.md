---
title: Exercises
---

::: exercise exr:dsen-and {level=1}
Find $s$, $\mathrm{bs}$, $C^0$, $C^1$, $D$ and $\deg$ of $\mathrm{AND}_n$, which is $-1$ only at $(-1, \dots, -1)$.
:::

::: exercise exr:dsen-parity {level=1}
Let $S \ne \emptyset$. Find all the measures of this chapter for $\chi_S$ on $n$ bits.
:::

::: exercise exr:dsen-address {level=1}
The address function on $k + 2^k$ bits reads an address $a$ from the first $k$ bits and returns the bit $y_a$ (@exr:wcub-address). Show that its sensitivity is $k + 1$ and that $D = k + 1$.
:::

::: exercise exr:dsen-influence-sensitivity {level=1}
@eq:dsen-mean-sensitivity gives $\mathbf{I}[f] \le s(f)$. Show that equality holds exactly when $s(f, x) = s(f)$ at every point $x$. Check that $\chi_S$ has equality and that $\mathrm{Maj}_3$ does not.
:::

::: exercise exr:dsen-tree-coefficients {level=1}
Let $f$ have a decision tree of depth $d$. Write $f$ as a sum over the leaves, and show that each coefficient $\hat{f}(S)$ is an integer multiple of $2^{-d}$. Compare with @prop:dsen-granularity.
:::

::: exercise exr:dsen-equal {level=2}
Let $n \ge 2$ and let $\mathrm{Equ}_n$ be $-1$ when all $n$ bits are equal and $1$ otherwise. Show that $C^0 = 2$, $C^1 = n$, $C = \max(C^0, C^1) = n$ and $D = n$.
:::

::: exercise exr:dsen-degree-one {level=2}
Show that a Boolean function of degree 1 is $x_i$ or $-x_i$ for some $i$.
:::

::: exercise exr:dsen-degree-two {level=2 compute=true}
Check that $\frac{1}{2}(x_1 x_2 + x_1 x_3 + x_2 x_4 - x_3 x_4)$ is Boolean. Then count, by program, the Boolean functions on 4 bits of degree 2 that depend on all 4 bits.
:::

::: exercise exr:dsen-minimal-blocks {level=2}
Let $f$ be Boolean. Call a sensitive block $B$ at $x$ *locally minimal* if no $B \setminus \{i\}$ with $i \in B$ is sensitive at $x$.

1. Show that $|B| \le s(f)$ holds for these blocks too.
2. Give a function on 3 bits with a locally minimal block that is not minimal.
:::

::: exercise exr:dsen-smallest-degree {level=2 compute=true}
Use `SmallestMaxDegree` of examples/D9/measures to find $h(n)$ for $n = 1, 2, 3, 4$ by a full search. Compare with $\lceil \sqrt{n} \rceil$.
:::

::: exercise exr:dsen-adjacency {level=2}
Let $A$ be the usual adjacency matrix of $Q_n$, with entries $0$ and $1$. Show that $A \chi_S = (n - 2|S|) \chi_S$. Find the eigenvalue $\lambda_{2^{n-1}}(A)$, and say what @lem:dsen-interlacing gives for $|H| = 2^{n-1} + 1$ with $A$ in place of $A_n$.
:::

::: exercise exr:dsen-monotone {level=2}
Let $f$ be increasing. Show that $s(f) = \mathrm{bs}(f) = C(f)$. Hint: a smallest certificate at $x$ can be chosen among the coordinates where $x_i = f(x)$.
:::

::: exercise exr:dsen-rubinstein {level=2}
Let $k \ge 1$ and cut $4k^2$ bits into $2k$ blocks of $2k$ bits. A block is true if its coordinates $-1$ are exactly the two coordinates $2p - 1$ and $2p$ of the block, for some $p$. Let $f$ be $-1$ when some block is true.

1. At a point with $f = 1$, show that each block has at most one sensitive coordinate.
2. At a point with $f = -1$, show that $s(f, x) \le 2k$.
3. Find $2k^2$ disjoint sensitive blocks at $(1, \dots, 1)$. So $\mathrm{bs}(f) \ge s(f)^2 / 2$.
:::

::: exercise exr:dsen-second-signing {level=3}
1. Put the sign $(-1)^{u_1 + \dots + u_{i-1}}$ on each edge of $Q_n$ in the direction $i$. Show that each square has an odd number of minus signs.
2. Let $B$ be a symmetric matrix with entries $\pm 1$ on the edges of $Q_n$ and $0$ elsewhere, such that each square has an odd number of minus signs. Show that $B^2 = nI$.
:::

::: exercise exr:dsen-symmetric {level=3}
Let $f$ be a Boolean function that is not constant and is *symmetric*: $f(x)$ depends only on the number of coordinates $-1$ of $x$. Show that $s(f) \ge \frac{n + 1}{2}$.
:::

::: exercise exr:dsen-subcube {level=3}
1. Fix $n - k$ coordinates of $Q_n$. Show that the principal submatrix of $A_n$ on the subcube of dimension $k$ that remains has the square $kI$.
2. Show that no nonzero vector that is $0$ on the points with $x_n = -1$ is an eigenvector of $A_n$ for $\sqrt{n}$. Why does this agree with the dimensions in the proof of @thm:dsen-huang?
:::

::: exercise exr:dsen-prime {level=4 source=buhrmandewolf2002}
Let $p$ be an odd prime and $n = p - 1$. Let $f(x) = F(k)$ for the points $x$ with $k$ coordinates $-1$, where each $F(k)$ is $1$ or $-1$ and $F$ is not constant. Show that $\deg f = n$ in these steps.

1. Show that $\binom{p-1}{k} \equiv (-1)^k \pmod{p}$ for $0 \le k \le p - 1$.
2. Show that $2^n \hat{f}([n]) = \sum_k (-1)^k \binom{n}{k} F(k)$, and that this integer is $\equiv \sum_{k=0}^{p-1} F(k) \pmod{p}$.
3. A sum of $p$ terms $\pm 1$ that are not all equal is not divisible by $p$. Conclude.
:::

::: exercise exr:dsen-lean-signed {level=2 lean=true}
In Lean, write $A_2$ as a matrix of integers and prove $A_2^2 = 2I$.

```lean
def A2 : Matrix (Fin 4) (Fin 4) ℤ := !![0, 1, 1, 0; 1, 0, 0, 1; 1, 0, 0, -1; 0, 1, -1, 0]

example : A2 * A2 = (2 : ℤ) • (1 : Matrix (Fin 4) (Fin 4) ℤ) := by
  sorry
```
:::

## Talk about it

- Explain to a friend why a set of $2^{n-1} + 1$ vertices cannot avoid the eigenvalue $\sqrt{n}$ of $A_n$. Use the dimensions of the two subspaces.
- The degree and the sensitivity are close for every function, but $\mathbf{I}[f]$ can be much smaller than $s(f)$. Which function of this chapter shows it?
- Project: extend `SmallestMaxDegree` to $n = 5$ with a search that uses the symmetry of the cube, and compare with $\lceil \sqrt{5} \rceil = 3$.
