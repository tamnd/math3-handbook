---
title: From a guess to a proof
---

A guess from a table says what is true; a proof must say why. In combinatorics the usual bridge is a recursion: the answer for $n$ comes from the answers for smaller values, and [[proof-by-induction|induction]] proves the guess. The recursion comes from the structure of the problem, not from the table: we look for a smaller copy of the problem inside the larger one.

## The Josephus circle

Play the game with $2n$ people. On the first trip round the circle, the people $2, 4, \dots, 2n$ leave, and the turn comes back to person 1, who is skipped. The people standing are $1, 3, 5, \dots, 2n - 1$, and the game goes on exactly as a game with $n$ people, starting again from the first of them. Only the names are different: the person called $k$ in the small game is the person $2k - 1$ in the large one.

With $2n + 1$ people, the first trip removes $2, 4, \dots, 2n$, and then the person after $2n + 1$ is person 1, who leaves next. The people standing are $3, 5, \dots, 2n + 1$, and the next to be skipped is 3. This is again a game with $n$ people, in which the person called $k$ is $2k + 1$.

::: lemma lem:atk-josephus-rec (The halving recursion)
For each $n \ge 1$,
$$ J(2n) = 2J(n) - 1 \qquad \text{and} \qquad J(2n + 1) = 2J(n) + 1 , $$
with $J(1) = 1$.
:::

::: proof
By the two paragraphs above, one trip round the circle turns the game with $2n$ people into the game with $n$ people under the renaming $k \mapsto 2k - 1$. It turns the game with $2n + 1$ people into the game with $n$ people under the renaming $k \mapsto 2k + 1$. The survivor of the small game is $J(n)$, so the survivor of the large game is $2J(n) - 1$ or $2J(n) + 1$. With one person, that person survives.
:::

::: lean lem:atk-josephus-rec
:::

::: proposition prop:atk-josephus (The survivor)
If $n = 2^m + l$ with $m \ge 0$ and $0 \le l < 2^m$, then $J(n) = 2l + 1$.
:::

::: proof
We use induction on $m$. For $m = 0$ we have $n = 1$, $l = 0$ and $J(1) = 1$. Let $m \ge 1$ and assume the statement for $m - 1$. If $l$ is even, then $n = 2k$ with $k = 2^{m-1} + l/2$ and $0 \le l/2 < 2^{m-1}$. By @lem:atk-josephus-rec and the induction hypothesis,
$$ J(n) = 2J(k) - 1 = 2\left(2 \cdot \tfrac{l}{2} + 1\right) - 1 = 2l + 1 . $$
If $l$ is odd, then $n = 2k + 1$ with $k = 2^{m-1} + (l - 1)/2$ and $0 \le (l - 1)/2 < 2^{m-1}$, and
$$ J(n) = 2J(k) + 1 = 2\left(2 \cdot \tfrac{l - 1}{2} + 1\right) + 1 = 2l + 1 . $$
:::

::: lean prop:atk-josephus
:::

The proof follows the shape of the problem: one trip round the circle halves it. Our induction runs on $m$, the number of binary digits of $n$ less one, since halving $n$ removes one binary digit. The exercises show that $J(n)$ has a neat description in base 2.

## The balance problem

The next problem was Problem 4 of the International Mathematical Olympiad of 2011, held in Amsterdam [@imo2011].

::: example ex:atk-balance-problem (IMO 2011, Problem 4)
Let $n \ge 1$. We have a balance and $n$ weights of $1, 2, 4, \dots, 2^{n-1}$ units. We place the weights on the balance one at a time: at each step we choose one of the weights not yet placed and put it on the left pan or on the right pan. The right pan must never be heavier than the left pan. In how many ways can we place all the weights?
:::

**Read the problem.** A way of placing is an order of the $n$ weights together with a pan for each weight, and two ways differ if the order or a pan differs. The condition must hold after every step, not only at the end. The answer is a number $f(n)$ for each $n$, so we want a formula.

**Small cases.** For $n = 1$ the one weight must go on the left: $f(1) = 1$. For $n = 2$, draw all the choices as a tree, as in @fig:atk-balance-tree. If the weight 2 comes first, it must go on the left, and then the weight 1 can go on either pan, since $2 > 1$. If the weight 1 comes first, it must go on the left, and then the weight 2 must also go on the left, since $2 > 1$. So $f(2) = 3$.

::: figure fig:atk-balance-tree {fig=d11-atk-balance-tree}
All placements of the weights 1 and 2. Each level of the tree is one step. A step that makes the right pan heavier ends its branch with a cross. Three branches reach the end, so $f(2) = 3$.
:::

For $n = 3$ the tree is too big to draw comfortably, and here a program helps. The program `Balance` in `examples/D11/smallcases` tries every order and every pan, and stops a branch as soon as the right pan is heavier.

```go file=examples/D11/smallcases/smallcases.go region=balance
used := make([]bool, n)
var count func(placed, left, right int) int
count = func(placed, left, right int) int {
    if placed == n {
        return 1 // every weight is on the balance: one more way
    }
    ways := 0
    for i := 0; i < n; i++ {
        if used[i] {
            continue
        }
        used[i] = true
        w := 1 << i
        ways += count(placed+1, left+w, right) // weight i on the left pan
        if right+w <= left {
            ways += count(placed+1, left, right+w) // weight i on the right pan, if it may go there
        }
        used[i] = false
    }
    return ways
}
return count(0, 0, 0)
```

It gives the table of @fig:atk-table.

::: figure fig:atk-table {fig=d11-atk-table}
The number $f(n)$ of ways to place the weights $1, 2, \dots, 2^{n-1}$, found by the program for $n \le 6$. Each entry is the one before times an odd number, and the odd numbers come in order: 3, 5, 7, 9, 11.
:::

**The guess.** The numbers $1, 3, 15, 105, 945$ grow fast, so look at the ratios: $3, 5, 7, 9$. The guess is
$$ f(n) = 1 \cdot 3 \cdot 5 \cdots (2n - 1) , $$
the product of the first $n$ odd numbers. The ratio $f(n)/f(n-1) = 2n - 1$ suggests how a proof could go: from a placement of $n - 1$ weights we should get exactly $2n - 1$ placements of $n$ weights. So we look for a weight to add, and $2n - 1$ ways to add it.

**The structure.** Before we add a weight we need to understand the condition better. The weights are powers of 2, and a power of 2 is larger than all smaller powers of 2 together: $2^k > 2^{k-1} + \dots + 2 + 1 = 2^k - 1$. So the heaviest weight on the balance decides which pan is heavier.

::: lemma lem:atk-heaviest (The heaviest weight decides)
At any moment after the first step, the right pan is not heavier than the left pan if and only if the heaviest weight on the balance lies on the left pan.
:::

::: proof
Let $2^k$ be the heaviest weight on the balance. The other weights on the balance are distinct powers of 2 smaller than $2^k$, so together they weigh at most $2^{k-1} + \dots + 1 = 2^k - 1 < 2^k$. If $2^k$ is on the left, the left pan weighs at least $2^k$ and the right pan less than $2^k$, so the right pan is lighter. If $2^k$ is on the right, the same argument shows that the left pan is lighter.
:::

So the rule of the problem is: at every moment, the heaviest weight placed so far is on the left.

**Which weight to add?** The heaviest weight is a poor choice. Once it is down, it is the heaviest weight on the balance for the rest of the process, so it changes the rule for every weight after it. The lightest weight, 1, is the opposite. It is never the heaviest weight on the balance, except when it is placed first, so it changes nothing for the other weights. This is the weight to add.

::: proposition prop:atk-balance (The balance problem)
The number of ways to place the weights $1, 2, 4, \dots, 2^{n-1}$ is
$$ f(n) = 1 \cdot 3 \cdot 5 \cdots (2n - 1) . $$
:::

::: proof
First we compare two problems. Placing the weights $2, 4, \dots, 2^{n-1}$ is the same as placing $1, 2, \dots, 2^{n-2}$: halve every weight, and the comparisons do not change. So there are $f(n - 1)$ ways to place the $n - 1$ heavier weights.

Take a valid placement of all $n$ weights and delete the step that places the weight 1. What remains is a placement of the weights $2, 4, \dots, 2^{n-1}$. It is valid: at each moment the heaviest weight on the balance, other than the weight 1, is the same as before, and by @lem:atk-heaviest it was on the left. (At the moment when the weight 1 was the only weight on the balance, the shorter placement has nothing on the balance, and there is nothing to check.)

Conversely, take a valid placement of the $n - 1$ heavier weights. Its steps are a list of $n - 1$ placements, and we can insert the weight 1 in $n$ positions: before the first step, between two steps, or after the last. If we insert it first, it is the heaviest weight on the balance, so by @lem:atk-heaviest it must go on the left: 1 way. If we insert it at one of the other $n - 1$ positions, a heavier weight is already on the balance. The heaviest weight is then the same as without the weight 1, and the weight 1 may go on either pan: 2 ways. The other steps stay valid, since the weight 1 is never the heaviest weight after a heavier one is down.

These two maps are inverse to each other. So each valid placement of the heavier weights gives exactly $1 + 2(n - 1) = 2n - 1$ valid placements of all the weights, and every valid placement of all the weights arises once. Hence $f(n) = (2n - 1) f(n - 1)$ for $n \ge 2$, and with $f(1) = 1$ induction gives the formula.
:::

The proof explains the table: the factor $2n - 1$ is the number of places for the lightest weight, counted with its pans. The table gave the ratio, the ratio asked for a weight to add in $2n - 1$ ways, and the lemma said which weight.

## The same pattern elsewhere

D1 Chapter 6 counted the regions cut out by $n$ lines in general position in the same way (@prop:lines-regions): a table, a guess, and a proof that adds the last line. Section 5 does the same for the circle, where the object to add is a chord.

::: pitfall pit:atk-induction-wrong-object
An induction must add the right object, and in the right way. A proof that starts from a configuration of size $n - 1$, adds one object and gets "every" configuration of size $n$ must check that every configuration of size $n$ arises this way. In the balance problem this is the step "delete the weight 1": it shows that every placement of $n$ weights comes from a placement of $n - 1$ weights. A proof that only builds new placements from old ones counts some of them, and may miss others.
:::

::: check chk:atk-guess-to-proof
1. Use @lem:atk-josephus-rec to compute $J(20)$ from $J(10) = 5$, and $J(21)$.
2. The placement "4 left, then 2 right" of the weights 2 and 4 is valid. List the 5 placements of the weights 1, 2 and 4 that the proof of @prop:atk-balance builds from it, and check that each of them is valid.
3. In how many valid placements of $1, 2, 4$ is the weight 1 placed first?
:::
