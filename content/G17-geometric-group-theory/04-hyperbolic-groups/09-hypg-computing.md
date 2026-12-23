---
title: Computing
---

The next function runs @alg:hypg-dehn-algorithm with the two stacks of Section 4.4 and one relator $r$. A capital letter stands for an inverse. The table is the word $rr$ and its inverse.

```go file=examples/G17/hyperbolic/dehn.go region=dehn
// Dehn shortens the word w with the relator r and counts the replacements. It replaces a part u with at least run
// letters if uv is a cyclic conjugate of r or of its inverse. The inverse of the letter s is s^0x20.
func Dehn(w, r string, run int) (string, int) {
    table := r + r + "|" + Inverse(r+r)
    left, right := []byte{}, []byte{} // the tops of both stacks are at the end
    for i := len(w) - 1; i >= 0; i-- {
        right = append(right, w[i])
    }
    count := 0
    for len(right) > 0 {
        s := right[len(right)-1]
        right = right[:len(right)-1]
        if n := len(left); n > 0 && left[n-1] == s^0x20 {
            left = left[:n-1]
            continue
        }
        left = append(left, s)
        for k := min(len(r), len(left)); k >= run; k-- {
            cut := len(left) - k
            i := strings.Index(table, string(left[cut:]))
            if i < 0 {
                continue
            }
            for _, x := range []byte(table[i+k : i+len(r)]) {
                right = append(right, x^0x20)
            }
            left = left[:cut]
            count++
            break
        }
    }
    return string(left), count
}
```

For the surface group the relator $r$ is `abABcdCD`, and `run` is $5$. A test makes $1000$ random products of conjugates of $r$ and $r^{-1}$, and each becomes empty. By @lem:hypg-surface-dehn this holds even for `run` $= 6$, and the test confirms it.

::: algorithm alg:hypg-four-points (The constant of the condition with four points)
Input: the distances between the points of a finite metric space. Output: the least $\eta$ in @eq:hypg-four-sums.

1. For each set of four points compute the three sums of distances for the three ways to make two pairs.
2. Subtract the second largest sum from the largest one.
3. Return half of the largest difference found in step 2.
:::

```go file=examples/G17/hyperbolic/fourpoints.go region=fourpoints
// FourPoints returns the least constant in the condition with four points for the distance table d.
func FourPoints(d [][]int) float64 {
    worst := 0
    for x := range d {
        for y := range x {
            for z := range y {
                for t := range z {
                    a, b, c := d[x][y]+d[z][t], d[x][z]+d[y][t], d[x][t]+d[y][z]
                    a, b = max(a, b), min(a, b)
                    a, b = max(a, c), max(b, min(a, c))
                    worst = max(worst, a-b)
                }
            }
        }
    }
    return float64(worst) / 2
}
```

The time grows like the fourth power of the number of points. Some values:

| Space | Points | Least $\eta$ |
| --- | --- | --- |
| a random tree | $40$ | $0$ |
| the grid of $n \times n$ points, $n = 2, \dots, 7$ | $n^2$ | $n - 1$ |
| a cycle of $12$ and of $24$ edges | $12$, $24$ | $3$, $6$ |
| the balls $B(1)$ and $B(2)$ in the octagon group | $9$, $65$ | $0$, $0$ |
| the ball $B(3)$ in the octagon group | $457$ | $2$ |

The octagon group is $\Gamma$ of @thm:qiso-octagon with the eight side pairings $t_k$ as generators. For the grids the constant grows with the diameter, as it must by @ex:hypg-lattice. A finite part of a group gives only a lower bound for the $\eta$ of the whole group. The relators have $8$ letters, so $B(2)$ still has the distances of a tree, and $B(3)$ does not.

::: check chk:hypg-computing
1. How many sets of four points does the program check for the $65$ points of $B(2)$?
2. The program returns $\eta = 1$ for the grid of $2 \times 2$ points. Which four points give it?
3. What does the function `Dehn` return for the word `acAC` and `run` $= 5$? What does this say about $a$ and $c$?
:::
