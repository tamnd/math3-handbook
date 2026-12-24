---
title: Computing
---

The proof of @thm:hcob-basis says that slides reach every basis. A program can find these slides. Its input is the matrix $D_{\lambda+1}$ of a cobordism with handles of two indices only. Its output is a list of slides that ends with the identity matrix. A second function checks the list, so you need not trust the first one.

## From the matrix to the list

Let $W$ have $c$ handles $g_1, \dots, g_c$ of index $\lambda$ and $c$ handles $h_1, \dots, h_c$ of index $\lambda + 1$, and no others. If $W$ is an h-cobordism, $\det D_{\lambda+1} = \pm 1$. The $i$-th column belongs to $h_i$. If $h_i$ slides $|m|$ times over $h_j$ with the sign of $m$, column $i$ becomes column $i$ plus $m$ times column $j$.

::: algorithm alg:hcob-reduce (Slides to the identity)
Input: an integral $c \times c$ matrix $D$ with $\det D \neq 0$. For each row $k = 1, \dots, c$ do Steps 1 to 4.

1. Among the entries $d_{kk}, \dots, d_{kc}$ take a nonzero entry $d_{ks}$ with the least absolute value.
2. If $d_{ks}$ does not divide all these entries, subtract from each column $j \geq k$ with $j \neq s$ the column $s$, $q$ times. Here $q$ is the quotient $d_{kj}/d_{ks}$, rounded towards $0$. Go back to Step 1.
3. Let $g = |d_{ks}|$. If $k < c$, use one or two slides between the columns $k, \dots, c$ to bring $d_{kk}$ to the value $g$.
4. Subtract multiples of column $k$ from all other columns, such that the other entries of row $k$ lie between $0$ and $g - 1$.

If $d_{cc} < 0$ at the end, change the orientation of the last handle.

Output: the new matrix, the list of slides, and whether the orientation was changed.
:::

*Why it is correct.* Each slide changes $D$ to $D(I + mE_{ji})$ and keeps the determinant. In Step 2 each remainder is smaller than $|d_{ks}|$ in absolute value, and one of them is not $0$. So the least value in Step 1 falls, and the loop ends. After Step 2 the number $g$ is the greatest common divisor of $d_{kk}, \dots, d_{kc}$. In Step 3 all these entries are multiples of $d_{ks}$. If $s \neq k$, one slide of $h_k$ over $h_s$ gives the value $g$. If $s = k$ and $d_{kk} = -g$, a slide of $h_{k+1}$ over $h_k$ first brings the value $g$ to the column $k + 1$. Since $g$ divides $d_{kk}, \dots, d_{kc}$, Step 4 makes the entries of row $k$ behind the diagonal $0$. Later slides use only multiples of columns behind column $k$, so they do not change row $k$.

At the end the matrix is triangular. Its determinant is the product of the $c$ values of $g$, and up to the sign it is the determinant of the input. If this is $\pm 1$, each $g$ is $1$, and Step 4 leaves only zeros beside the diagonal. The result is the identity.

```go file=examples/G9/hcobordism/reduce.go region=slides
// Slide says that the handle H slides over the handle Over, M times with the
// sign of M. Column H becomes column H plus M times column Over.
type Slide struct {
    H, Over int
    M       *big.Int
}

func (d Matrix) do(s Slide) {
    t := new(big.Int)
    for i := range d {
        d[i][s.H].Add(d[i][s.H], t.Mul(s.M, d[i][s.Over]))
    }
}

// flip changes the orientation of the core of the last handle.
func (d Matrix) flip() {
    for i := range d {
        d[i][len(d)-1].Neg(d[i][len(d)-1])
    }
}

// Reduction is the result of Reduce.
type Reduction struct {
    D       Matrix
    Slides  []Slide
    Flip    bool // one change of orientation at the end
    Largest *big.Int
}
```

In the program a line of the list has the number $m$ of slides in one direction. The numbers are integers of any size. The three functions after `Reduce` in the file find the least entry, test the division, and compute $-q$.

```go file=examples/G9/hcobordism/reduce.go region=reduce
// Reduce brings d to the unit matrix if the determinant is 1 or -1. For
// another determinant that is not 0 it ends with a triangular matrix whose
// diagonal is positive. It returns false if the determinant is 0.
func Reduce(d Matrix) (Reduction, bool) {
    r := Reduction{D: d.Copy(), Largest: d.Largest()}
    d = r.D
    slide := func(h, over int, m *big.Int) {
        if m.Sign() == 0 {
            return
        }
        r.Slides = append(r.Slides, Slide{h, over, m})
        d.do(r.Slides[len(r.Slides)-1])
        if l := d.Largest(); l.Cmp(r.Largest) > 0 {
            r.Largest = l
        }
    }
    last := len(d) - 1
    for k, row := range d {
        s := pivot(row, k)
        for s >= 0 && !divides(row, k, s) {
            for j := k; j <= last; j++ {
                if j != s {
                    slide(j, s, minusQuo(row[j], row[s]))
                }
            }
            s = pivot(row, k)
        }
        if s < 0 {
            return r, false
        }
        g := new(big.Int).Abs(row[s])
        if s == k && row[k].Sign() < 0 && k < last {
            s = k + 1
            slide(s, k, minusQuo(new(big.Int).Sub(row[s], g), row[k]))
        }
        if s != k {
            slide(k, s, minusQuo(new(big.Int).Sub(row[k], g), row[s]))
        }
        for j := 0; j <= last; j++ {
            if j != k {
                q := new(big.Int).Div(row[j], row[k])
                slide(j, k, q.Neg(q))
            }
        }
    }
    if d[last][last].Sign() < 0 {
        r.Flip = true
        d.flip()
    }
    return r, true
}
```

## A check that is independent

::: algorithm alg:hcob-check (Check of a list of slides)
Input: the matrix $D$, the final matrix $D'$, and the list.

1. Start with $D'$. If the orientation was changed, change it back. Then go through the list from the end, with $-m$ in the place of $m$. Compare the result with $D$.
2. Start with the identity and do all steps of the list in order. If the orientation was changed, change the sign of the last column too. This gives a matrix $P$. Compare $DP$ with $D'$.

Output: yes, if both comparisons succeed.
:::

*Why it is correct.* The slide with $-m$ is the inverse of the slide with $m$. So Step 1 finds $D$ exactly if the list leads from $D$ to $D'$. The steps and the change of sign multiply from the right, so the product of their matrices is $P$, and $DP = D'$. This is the change of basis in @thm:hcob-basis.

```go file=examples/G9/hcobordism/reduce.go region=check
// Undo starts from the reduced matrix and makes all steps backwards.
func Undo(r Reduction) Matrix {
    d := r.D.Copy()
    if r.Flip {
        d.flip()
    }
    for i := len(r.Slides) - 1; i >= 0; i-- {
        s := r.Slides[i]
        d.do(Slide{s.H, s.Over, new(big.Int).Neg(s.M)})
    }
    return d
}

// Basis returns the matrix P of the new basis. Its columns are the classes
// of the handles after the slides, written in the old basis.
func Basis(r Reduction) Matrix {
    p := Identity(len(r.D))
    for _, s := range r.Slides {
        p.do(s)
    }
    if r.Flip {
        p.flip()
    }
    return p
}

// Check says whether the steps lead from d to the reduced matrix.
func Check(d Matrix, r Reduction) bool {
    return Undo(r).Equal(d) && d.Times(Basis(r)).Equal(r.D)
}
```

The second comparison follows from the first one. We make both, since $P$ is useful by itself: its columns say which combinations of the old handles the new ones are.

::: example ex:hcob-list (A list for size 3)
For the matrix on the left the program returns the identity matrix after seven lines:
$$ \begin{pmatrix} 7 & 5 & 3 \\ 4 & 3 & 2 \\ 5 & 3 & 2 \end{pmatrix} \longrightarrow \begin{pmatrix} 1 & 2 & 3 \\ 0 & 1 & 2 \\ 1 & 1 & 2 \end{pmatrix} \longrightarrow \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 2 \\ 1 & -1 & -1 \end{pmatrix} \longrightarrow \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 1 & -1 & 1 \end{pmatrix} \longrightarrow \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix} . $$ {#eq:hcob-list}
First $h_1$ slides over $h_3$ twice and $h_2$ over $h_3$ once, each time with the sign $-1$. Then $h_2$ slides over $h_1$ twice and $h_3$ over $h_1$ three times, and $h_3$ slides over $h_2$ twice, all with the sign $-1$. At the end $h_1$ slides over $h_3$ once with the sign $-1$, and $h_2$ over $h_3$ once with the sign $+1$. So a cobordism of dimension at least $6$ with this matrix and with trivial fundamental groups is a cylinder.
:::

For the matrix $(2)$ the list is empty and the result is $(2)$, as @ex:hcob-matrix-two says it must be. For determinant $2$ the program ends with a triangular matrix that has one entry $2$ on the diagonal.

## How long is the list?

We made 500 random matrices of determinant $1$. A matrix of size $c$ is a product of $6c$ random matrices $I \pm E_{ji}$. The program reduced all of them to the identity, and every list passed the check.

| size | matrices | lines, mean | lines, most | digits before | digits on the way |
| --- | --- | --- | --- | --- | --- |
| 2 | 72 | 3.5 | 9 | 3 | 3 |
| 3 | 72 | 9.2 | 14 | 2 | 2 |
| 4 | 72 | 16.2 | 22 | 2 | 4 |
| 5 | 71 | 24.2 | 36 | 2 | 5 |
| 6 | 71 | 35.6 | 56 | 2 | 5 |
| 7 | 71 | 51.2 | 71 | 2 | 9 |
| 8 | 71 | 67.1 | 88 | 2 | 10 |

The last two columns give the number of digits of the largest entry, in the matrices at the start and in all matrices on the way. The number of lines is about $c^2$. But the entries grow: matrices of size $8$ start with at most two digits and reach ten digits. A line with a large $m$ stands for $|m|$ slides. So the list is short to write and long to carry out with handles.

The program works for the algebra of the proof. It does not find the arcs of the slides or the Whitney discs. For these the theorem gives the existence only.

::: check chk:hcob-computing
1. Bring $\begin{pmatrix} 5 & 2 \\ 7 & 3 \end{pmatrix}$ to the identity by hand with @alg:hcob-reduce. How many lines has the list, and how many slides?
2. Why does a matrix with determinant $2$ not reach the identity, even with a change of orientation?
3. A list has passed the check. Does the list by itself give the motion of the handles that turns $W$ into a cylinder?
:::
