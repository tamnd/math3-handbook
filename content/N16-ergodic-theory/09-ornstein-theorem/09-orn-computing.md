---
title: Computing codes and distances
---

A program sees a finite piece of a text, and some partners are outside of it.

::: algorithm alg:orn-meshalkin (Meshalkin's code on a finite text)
*Input:* symbols $(t_j, b_j)$ for $j = 1, \dots, N$. *Output:* $y_1, \dots, y_N$, where a first bit can be unknown, and the number of the open brackets without a partner.

1. Start with an empty stack. Do steps 2 and 3 for $j = 1, \dots, N$.
2. If $t_j = 1$, put $b_j$ on the stack and let $y_j = o$.
3. If $t_j = -1$ and the stack is not empty, take its top bit $b$ and let $y_j = (b, b_j)$. If it is empty, the first bit of $y_j$ is unknown.
4. Return $y$ and the height of the stack.
:::

```go file=examples/N16/codes/codes.go region=encode
// Encode applies Meshalkin's code to a finite text. If the partner of a close
// bracket is before the text, its first bit is Unknown. The number open counts
// the open brackets without a partner in the text.
func Encode(x []Bracket) (y []Pair, open int) {
    y = make([]Pair, len(x))
    var stack []int
    for j, s := range x {
        if s.Open {
            stack = append(stack, s.Bit)
            y[j] = Pair{Open: true}
            continue
        }
        y[j] = Pair{First: Unknown, Second: s.Bit}
        if n := len(stack); n > 0 {
            y[j].First = stack[n-1]
            stack = stack[:n-1]
        }
    }
    return y, len(stack)
}
```

The time grows like $N$. By @lem:orn-open the mean number of open brackets at the end is $\frac12 (1 + u_1 + \dots + u_{N-1})$, about $\sqrt{2N/\pi}$. For $N = 10^6$ this mean is $797$. The test text of the package, with the fixed seed $1$, ends with $24$.

## Distances of blocks

For $\bar d$ we compare blocks. Let $d_n(\mu, \nu)$ be the least mean share of the places $0, \dots, n - 1$ with $x_i \ne y_i$, over all couplings of the laws of the two blocks $x_0 \dots x_{n-1}$ and $y_0 \dots y_{n-1}$. This is a transport problem, and the program solves it exactly for small $n$.

::: proposition prop:orn-blocks (Blocks give the distance)
We have $d_n(\mu, \nu) \le \bar d(\mu, \nu)$ for each $n$, and $d_n(\mu, \nu) \to \bar d(\mu, \nu)$.
:::

::: proof
Take a best $\lambda$ for $\bar d$. The blocks of $x$ and $y$ under $\lambda$ are coupled, and by invariance the mean share is $\lambda \{ x_0 \ne y_0 \}$. This is the first claim.

Now let $\omega_n$ be a measure on the pairs of texts whose blocks at $0, \dots, n - 1$ have the best coupling and whose other symbols are fixed. Let $\lambda_n = \frac1n \sum_{k<n} (\sigma \times \sigma)^k_* \omega_n$. Then $\lambda_n \{ x_0 \ne y_0 \} = d_n(\mu, \nu)$. A cylinder of $x$ lies inside the block for all but a fixed number of the shifts, which does not depend on $n$. So its measure under $\lambda_n$ tends to its value for $\mu$. The same holds for $y$ and $\nu$. By compactness each subsequence has a part that converges weakly to a measure $\lambda$. It is invariant and has the images $\mu$ and $\nu$. So $\lim d_n = \lambda \{ x_0 \ne y_0 \} \ge \bar d(\mu, \nu)$ along this part. With the first claim there is equality.
:::

For the coins of @fig:orn-dbar the program gives $d_1 = d_2 = d_3 = 0.1$.

::: example ex:orn-sticky (A sticky coin)
Let a coin keep its last side with probability $\frac34$. Both sides are equally frequent, so the distance $d_1$ to the fair coin is $0$. For $n = 2, \dots, 6$ the program gives $\frac18$, $\frac5{48}$, $\frac18$, $\frac{153}{1280}$, $\frac{389}{3072}$. So $d_n$ need not increase, and $\bar d \ge \frac{389}{3072} > 0.126$. The sticky coin has $0.811$ bits, so @prop:orn-dbar-entropy yields only $\bar d \ge 0.0288$.
:::

::: check chk:orn-computing
1. The program can print $y_j$ as soon as it has read $x_j$. Why is this not possible for the way back?
2. Show that $d_1(\mu, \nu)$ is the total variation distance of the laws of one symbol.
3. What follows if $d_n(\mu, \nu) = 0$ for all $n$?
:::
