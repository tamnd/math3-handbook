---
title: Computing
---

The two moves of Section 11.4 give a fast algorithm, and the completion of Section 11.6 needs only tables of arrows.

::: algorithm alg:spcc-normal-form (Normal form)
Input: a graph $\Gamma$, an order of the letters, and a word $w$. Output: the normal form of $w$ in $A_\Gamma$.

1. Start with the empty word $r$. For each letter $x$ of $w$, from left to right, go back from the end of $r$ over all letters that are joined to $x$. If the next letter is $x^{-1}$, delete it from $r$. Otherwise append $x$ to $r$.
2. Look at the letters of $r$ that are joined to all letters before them. Move the first of these in the order of the letters to the output. Repeat this with the rest of $r$ until $r$ is empty.
:::

*Step 1 is correct.* The word $r$ is reduced at each time. If $rx$ is not reduced, then by @lem:spcc-cancel $r = p\,x^{-1}u$ with $x$ joined to each letter of $u$. This is what the search finds, and $rx = p\,u$ in $A_\Gamma$. Since $r \sim p\,u\,x^{-1}$, the word $p\,u$ is reduced. *Step 2 is correct.* A letter can be moved to the front by swaps exactly if it is joined to all letters before it. So we find the smallest first letter of all words that are equivalent to $r$. What remains is determined up to swaps, as in the proof of @thm:spcc-normal-form. For a word with $n$ letters step 1 needs at most $n^2$ comparisons, and step 2 in the simple form of the program at most a constant times $n^3$.

In the program the letters are numbers: $2v$ stands for the vertex $v$, and $2v + 1$ for its inverse. So `x^1` is the inverse of `x`.

```go file=examples/G17/cubes/raag.go region=reduce
// Reduce cancels each letter against the last letter of the word before it that blocks it.
func (g Graph) Reduce(w []Letter) []Letter {
    var out []Letter
    for _, x := range w {
        i := len(out) - 1
        for i >= 0 && g.Joined(out[i], x) {
            i--
        }
        if i >= 0 && out[i] == x^1 {
            out = slices.Delete(out, i, i+1)
        } else {
            out = append(out, x)
        }
    }
    return out
}
```

For the path $a, b, c, d$ and the order $a, a^{-1}, b, b^{-1}, \dots$ the program gives these normal forms. A capital letter is an inverse.

| Word | Normal form | Word | Normal form |
|---|---|---|---|
| $cabACB$ | empty | $abcABC$ | $acAC$ |
| $adAD$ | $adAD$ | $dacDbA$ | $dacDAb$ |
| $bacBC$ | $a$ | $cbaBdC$ | $caCd$ |

::: algorithm alg:spcc-complete (A cover that shows that $g \notin H$)
Input: a graph $\Gamma$, a compact complex $X$ with a local isometry to $S_\Gamma$ as a table of arrows $\sigma_x$, a vertex $x_0$ and a word $w$. Output: permutations $\tau_v$ that define a finite cover, and the end $y$ of the word.

1. Follow $w$ from $x_0$. If the arrow with the letter $z$ is missing at $q$, find all vertices that can be reached from $q$ by arrows whose letters are joined to $z$. Add a copy of each vertex, the arrows between the copies, and an arrow with the letter $z$ from each vertex to its copy.
2. Let $y$ be the end of the path. For each $v \in V$ follow the arrows of $v$ from each vertex at which no arrow of $v$ ends. From the last vertex add an arrow to the first one.
3. Return the arrows and $y$. If $y \neq x_0$, then $w$ is not in $H$, and the stabilizer of $x_0$ is a subgroup of finite index that contains $H$ and not $w$.
:::

Step 1 is @lem:spcc-attach, and step 2 is @thm:spcc-completion. In the next listing `Step[x][p]` is the end of the arrow with the letter $x$ that starts in $p$, or $-1$.

```go file=examples/G17/cubes/complete.go region=close
// Close adds an arrow from the end of each longest path of arrows with one letter to its start.
func (p *Partial) Close() {
    for v := range p.G {
        x := Letter(2 * v)
        for start := range p.Step[x] {
            if p.Step[x^1][start] >= 0 {
                continue
            }
            end := start
            for p.Step[x][end] >= 0 {
                end = p.Step[x][end]
            }
            p.join(end, x, start)
        }
    }
}
```

If $X$ is one vertex, the algorithm shows that a nonempty reduced word is not $1$. The next table gives the number of sheets.

| $\Gamma$ | Word | Sheets | $\Gamma$ | Word | Sheets |
|---|---|---|---|---|---|
| path $a, b, c$ | $acb$ | $6$ | path $a, b, c, d$ | $abcd$ | $8$ |
| path $a, b, c, d$ | $adAD$ | $5$ | triangle | $abc$ | $8$ |
| path $a, b, c, d$ | $acbd$ | $8$ | cycle $a, b, c, d, e$ | $acebd$ | $6$ |

For the triangle the word $abc$ needs the whole cube. As a test the program took $750$ random words with $8$ letters and $250$ longer words that are $1$ by construction, for a path with four vertices and for cycles with four and five vertices. For each word it reduced the word and completed the path of the result. In all cases the new arrows were permutations and joined letters commuted. The word acted on the start like its reduced word, and it fixed the start exactly if the reduced word was empty. The largest cover had $25$ sheets.

A second program in the same folder finds the hyperplanes of a complex of squares and tests the four conditions of @def:spcc-special. It confirms the claims on the surface in @ex:spcc-genus-two, the Klein bottle and the four pictures of @fig:spcc-pathologies.

::: check chk:spcc-computing
1. Run step 1 of @alg:spcc-normal-form by hand for $c\,a\,b\,a^{-1}c^{-1}b^{-1}$ and the path $a, b, c, d$. What is $r$ after each letter?
2. Why does step 2 of @alg:spcc-complete add a loop at a vertex without an arrow of $v$?
:::
