---
title: Small cases and tables
---

When a problem has a parameter $n$, the cheapest thing to do is to solve it for $n = 1, 2, 3, \dots$ and write the answers in a table. The small cases teach you the problem: what the objects look like, which steps are forced, where the difficulty sits. The table may show a pattern, and a pattern is a guess for the general answer. This section shows the method on two problems. In the first the pattern is right. In the second it is wrong, and the way it fails teaches more than the success.

## The Josephus circle

::: example ex:atk-josephus (The Josephus circle)
People numbered $1, 2, \dots, n$ stand in a circle in this order. Going round the circle, we skip person 1, remove person 2, skip person 3, remove person 4, and so on. Every second person still standing leaves, and the count goes on round the circle until one person remains. Call the number of that person $J(n)$, the survivor. Find $J(n)$.
:::

The story behind the problem goes back to the historian Flavius Josephus, in the first century; the notes tell it. Read the problem first. The given: $n$ people and a fixed rule. The asked: one number for each $n$, so the answer is a formula or a rule that computes $J(n)$ from $n$, faster than playing the game.

For $n = 10$, the people leave in the order $2, 4, 6, 8, 10$ on the first trip round the circle. The next person standing after 10 is 1, who is skipped, and 3 leaves. Then 5 is skipped and 7 leaves, 9 is skipped and 1 leaves, 5 is skipped and 9 leaves. Person 5 remains, so $J(10) = 5$. The left half of @fig:atk-josephus shows the order.

::: figure fig:atk-josephus {fig=d11-atk-josephus}
Left: the circle of ten people, with the turn at which each person leaves written inside the circle; the survivor is 5. Right: the survivor $J(n)$ for $n$ from 1 to 40. The values climb by 2 and fall back to 1 at $n = 1, 2, 4, 8, 16, 32$.
:::

Playing the game for each $n$ up to 16 gives this table.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $J(n)$ | 1 | 1 | 3 | 1 | 3 | 5 | 7 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 1 |

Now look at the table, and write down everything you see, even the small things.

- Every value is odd. This has a reason: on the first trip round the circle all the even people leave before any odd person does.
- The value 1 comes back at $n = 1, 2, 4, 8, 16$, the powers of 2.
- Between two powers of 2 the values go up by 2 at each step: $1, 3, 5, 7$ from $n = 4$ to $n = 7$, and $1, 3, \dots, 15$ from $n = 8$ to $n = 15$.

The three remarks together give a guess. Write $n = 2^m + l$, where $2^m$ is the largest power of 2 that is at most $n$, so that $0 \le l < 2^m$. The value starts at 1 when $l = 0$ and goes up by 2 each time $l$ goes up by 1. So the guess is
$$ J(2^m + l) = 2l + 1 \qquad (m \ge 0, \ 0 \le l < 2^m). $$

Test the guess on a value that you did not use to make it. For $n = 100 = 64 + 36$ the guess gives $J(100) = 73$. A program that plays the game agrees, and it agrees for every $n$ up to 2000. Here is its main loop, from `examples/D11/smallcases`.

```go file=examples/D11/smallcases/smallcases.go region=josephus
next := make([]int, n+1) // next[p] is the person to the left of p in the circle
for p := 1; p < n; p++ {
    next[p] = p + 1
}
next[n] = 1
p := 1 // the person who is safe this turn
for k := 1; k < n; k++ {
    gone := next[p]
    next[p] = next[gone] // the person after p leaves the circle
    p = next[p]          // the next safe person
}
return p
```

The program keeps, for each person, the next person standing on the left, and removes a person by jumping over them. Its time grows like $n$, so it can check the guess far beyond the table. It cannot prove the guess, since there are infinitely many $n$. Section 3 proves it.

## How to make a table

A table is only as good as its entries. Five habits help.

1. **Compute each entry twice,** by hand and by a program, or by two hand counts. One wrong entry can hide a pattern or make a false one.
2. **Go far enough.** Four entries rarely show a pattern; eight to ten often do.
3. **Look at the table in several ways:** differences, ratios, the places where the values reset, factors, remainders modulo 2 or 3.
4. **Write the observations down,** even the small ones. The guess usually combines two or three of them.
5. **Test the guess on a new entry** that was not used to make it.

## A pattern that fails

Now go back to the circle of the opening figure. Put $n$ points on a circle and draw all the chords between them. We ask that no three chords pass through one point inside the disc; the points are then said to be in general position. Let $R(n)$ be the number of regions of the disc.

The opening figure gives the table $R(1), \dots, R(5) = 1, 2, 4, 8, 16$. Each value doubles the one before, and there seems to be a reason: one could imagine that each new point splits each old region into two. The guess is $R(n) = 2^{n-1}$. Test it on a new entry, $n = 6$. The left half of @fig:atk-circle-six shows six points in general position, and a careful count gives 31 regions, not 32.

::: figure fig:atk-circle-six {fig=d11-atk-circle-six}
Left: six points in general position, with the 15 points where two chords cross marked; the chords cut the disc into 31 regions. Right: the corners of a regular hexagon. The three long diagonals pass through the centre, so the hexagon is not in general position, and it has 30 regions.
:::

Counting 31 regions by hand is easy to get wrong, so count them in an organized way. Section 5 proves a rule that does this: the number of regions is 1, plus the number of chords, plus the number of crossing points. For six points in general position this gives $1 + 15 + 15 = 31$. The guess $2^{n-1}$ is dead. It dies faster than one might think: for 10 points it would give $512$, but the rule of Section 5 gives $R(10) = 256$.

::: example ex:atk-euler-primes (Primes from a polynomial)
Compute $p(n) = n^2 + n + 41$ for $n = 0, 1, 2, \dots$: the values are $41, 43, 47, 53, 61, 71, 83, \dots$, and each of them is prime. Euler noticed this polynomial. The table stays prime for forty values in a row, up to $p(39) = 1601$. But $p(40) = 40 \cdot 41 + 41 = 41^2$, which is not prime. Here the failure is no surprise once you look at the formula: $p(41) = 41 \cdot 43$ as well. A polynomial with integer coefficients that is not constant cannot give only primes, as one of the exercises shows.
:::

Such failures are common enough that R. Guy collected many of them in a paper with the title "The strong law of small numbers" [@guy1988]. His point: the small numbers are few, and each of them takes part in many patterns, so they agree with many patterns by chance. His list also contains patterns that do hold, and the reader is asked to tell them apart. The circle is among his examples.

::: pitfall pit:atk-trust-table
A table never proves anything about all $n$. Five values fit many rules: $1, 2, 4, 8, 16$ fits $2^{n-1}$, and it also fits $1 + \binom{n}{2} + \binom{n}{4}$, which is the right answer for the circle. The guess becomes a result only with a proof. Until then, call it a guess, also in your own notes.
:::

## The conditions matter

The right half of @fig:atk-circle-six shows another lesson. At the corners of a regular hexagon the three long diagonals meet at the centre, and the chords cut the disc into 30 regions, not 31. So the number of regions depends on where the points are, and the condition "no three chords through one point inside" is what makes the answer a function of $n$ only. When a problem gives a condition, ask what it is for.

::: check chk:atk-small-cases
1. Compute $J(16)$, $J(17)$, $J(31)$ and $J(32)$ from the guess, and check two of them by playing the game.
2. The circle with 3 points has 4 regions. Draw 4 points and count 8 regions. Draw 5 points in general position and count 16.
3. Count the divisors of $n!$ for $n = 1, 2, 3, 4, 5$. Guess the next count, and then compute the divisors of $6! = 720$.
:::
