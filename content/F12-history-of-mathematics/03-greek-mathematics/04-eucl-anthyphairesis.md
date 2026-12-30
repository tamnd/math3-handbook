---
title: Anthyphairesis
---

Book VII of the Elements finds the greatest common measure of two numbers by taking the less from the greater, in turn, until one number measures the one before it (VII.1-2) [@heath1908, vol. II, pp. 296-298]. Book X does the same with two magnitudes (X.2-3) [@heath1908, vol. III, p. 17]. Modern writers call this process **anthyphairesis**, a Greek word for taking away in turn. For numbers it is Euclid's algorithm of F1 (@alg:euclid).

## The process

Let $a > b$ be two magnitudes of one kind that satisfy the axiom of Archimedes (@def:hax-archimedes). Some multiple of $b$ exceeds $a$, so there is a largest whole number $q_1 \ge 1$ with $q_1 b \le a$. Take $q_1$ copies of $b$ from $a$. The rest $r_1 = a - q_1 b$ is less than $b$. If $r_1 = 0$, the process ends. If not, do the same with $b$ and $r_1$, then with $r_1$ and the next rest $r_2$, and so on. The *anthyphairesis* of $a$ and $b$ is the list of numbers $q_1, q_2, q_3, \ldots$. It is finite if some rest is $0$, and infinite if not.

The program in examples/F12/anthyphairesis makes the steps for two whole numbers.

```go file=examples/F12/anthyphairesis/anthyphairesis.go region=numbers
for {
    quotients = append(quotients, a/b) // how often b fits into a
    r := a % b                         // what is left of a
    if r == 0 {
        return quotients, b, nil // b measures a: the last remainder is the common measure
    }
    a, b = b, r // go on with the less number and the remainder
}
```

For 21 and 13 it gives the list $1, 1, 1, 1, 1, 2$, with the last rest 1 (@exr:eucl-21-13).

::: proposition prop:eucl-x2 (Elements X.2 and X.3) {lean="none: Euclid's magnitudes are no Mathlib structure, and for numbers the fact is Nat.gcd"}
Let $a > b$ be magnitudes of one kind that satisfy the axiom of Archimedes. Then $a$ and $b$ are commensurable if and only if their anthyphairesis is finite. If it is finite, the last rest that is not $0$ measures both $a$ and $b$. In particular, the anthyphairesis of two whole numbers is always finite.
:::

::: proof
Put $r_{-1} = a$ and $r_0 = b$, so that each step reads $r_{j-2} = q_j r_{j-1} + r_j$. Suppose first that a magnitude $u$ measures $a$ and $b$, with $a = Au$ and $b = Bu$ for whole numbers $A$ and $B$. If $u$ measures $r_{j-2}$ and $r_{j-1}$, then it measures $r_j = r_{j-2} - q_j r_{j-1}$. So by induction $u$ measures each rest. While the rests are not $0$, write $r_k = R_k u$. The numbers $B > R_1 > R_2 > \cdots$ are positive whole numbers and they decrease strictly, so there are at most $B$ of them. So some rest is $0$, and the anthyphairesis is finite.

Suppose now that the anthyphairesis is finite, with $r_k = 0$ and $r_{k-1} \ne 0$. The last step says $r_{k-2} = q_k r_{k-1}$, so $r_{k-1}$ measures $r_{k-2}$. If $r_{k-1}$ measures $r_{j-1}$ and $r_j$, then it measures $r_{j-2} = q_j r_{j-1} + r_j$. Going back step by step, $r_{k-1}$ measures $b$ and $a$. So $a$ and $b$ are commensurable.

For two whole numbers, the unit 1 measures both, so the first part shows that the process ends.
:::

For two numbers the last rest is their greatest common divisor (@exr:eucl-last-rest), as @thm:euclid-algorithm proves in F1. Euclid states X.2 in the form that matters here: if the process never ends, the magnitudes are incommensurable.

## The side and the diagonal again

Take a rectangle with sides $\sqrt 2$ and $1$, as in @fig:eucl-anthyphairesis. One square of side 1 fits, and the rest has width $\sqrt 2 - 1$. Two squares of that side fit into the side 1, since $2(\sqrt 2 - 1) < 1 < 3(\sqrt 2 - 1)$. The rest is
$$ 1 - 2(\sqrt 2 - 1) = 3 - 2\sqrt 2 = (\sqrt 2 - 1)^2. $$ {#eq:eucl-rest}
So the pair $(1, \sqrt 2 - 1)$ has become $(\sqrt 2 - 1, (\sqrt 2 - 1)^2)$, the same pair shrunk by the factor $\sqrt 2 - 1$. The next step is the same step at a smaller scale, and it again takes two squares. The anthyphairesis of $\sqrt 2$ and $1$ is $1, 2, 2, 2, \ldots$, without end. By @prop:eucl-x2 this gives a third proof of @thm:eucl-side-diagonal. It is the descent of @sec:eucl-incommensurable written as a strip. There the new side $d - s$ was the first rest. The new diagonal $2s - d = s - (d - s)$ is what is left of $s$ after one square of side $d - s$.

::: figure fig:eucl-anthyphairesis {fig=f12-eucl-anthyphairesis width=0.7}
The anthyphairesis of $\sqrt 2$ and $1$ drawn as a strip. Each square of the first three steps carries its step number. Step 1 cuts one square of side 1, and steps 2, 3 and 4 each cut two squares, every time smaller by the factor $\sqrt 2 - 1$.
:::

The program also computes the anthyphairesis of numbers of the form $(p + q\sqrt n)/r$ in exact arithmetic. Its test runs $\sqrt 2$ and $1$ for 20 steps and finds $1$ followed by nineteen 2s.

## Side and diagonal numbers

Undo the steps, starting from the pair $(1, 1)$. A square of side $a$ and diagonal $d$ comes from the square of side $a + d$ and diagonal $2a + d$, as in @sec:eucl-incommensurable. Theon of Smyrna gives this rule for numbers, as Heath reports [@heath1921v1, p. 92]. The **side and diagonal numbers** are the pairs that the rule makes:
$$ a_1 = d_1 = 1, \qquad a_{n+1} = a_n + d_n, \qquad d_{n+1} = 2a_n + d_n. $$ {#eq:eucl-side-diagonal}
The first pairs are $(1, 1)$, $(2, 3)$, $(5, 7)$, $(12, 17)$, $(29, 41)$ and $(70, 99)$. Theon notes that $d^2 = 2a^2 \pm 1$ for each pair (p. 92).

::: proposition prop:eucl-side-diagonal-numbers (Side and diagonal numbers) {lean="none: a short induction on integers, which the chapter proves in full"}
For every $n \ge 1$ the numbers of @eq:eucl-side-diagonal satisfy $d_n^2 - 2a_n^2 = (-1)^n$, and $d_n/a_n$ tends to $\sqrt 2$.
:::

::: proof
For $n = 1$ we have $1 - 2 = -1$. For every $a$ and $d$,
$$ (2a + d)^2 - 2(a + d)^2 = 4a^2 + 4ad + d^2 - 2a^2 - 4ad - 2d^2 = -(d^2 - 2a^2). $$
So $d_{n+1}^2 - 2a_{n+1}^2 = -(d_n^2 - 2a_n^2)$, and the sign changes in each step. By induction, $d_n^2 - 2a_n^2 = (-1)^n$.

All $a_n$ and $d_n$ are positive, so $a_{n+1} = a_n + d_n \ge a_n + 1$, and $a_n \ge n$. Now
$$ \left| \frac{d_n}{a_n} - \sqrt 2 \right| = \frac{|d_n^2 - 2a_n^2|}{a_n (d_n + \sqrt 2\, a_n)} = \frac{1}{a_n (d_n + \sqrt 2\, a_n)} \le \frac{1}{a_n} \le \frac{1}{n}, $$
because $d_n + \sqrt 2\, a_n \ge 1$. So $d_n/a_n \to \sqrt 2$.
:::

The fractions $d_n/a_n$ lie on the two sides of $\sqrt 2$ in turn: $1 < \sqrt 2 < 3/2$, $7/5 < \sqrt 2 < 17/12$, and so on. The value $1;24,51,10$ of @sec:meso-ybc7289 lies between $239/169$ and $\sqrt 2$. @exr:eucl-sharper asks for a sharper bound than the one in the proof.

## Ratios as anthyphairesis, a reconstruction

Aristotle's Topics mentions a proof in which "the same ratio" was defined by anthyphairesis. Heath quotes the passage at 158b29: the areas and the lines have the same *antanairesis*, and this is the definition of the same ratio [@heath1908, vol. II, p. 120]. Alexander of Aphrodisias calls it the definition of proportion that the ancients used. On this reading, $a : b = c : d$ meant that the anthyphairesis of $a$ and $b$ is the same list as that of $c$ and $d$. The definition works for incommensurable pairs, where the lists are infinite. Heiberg took Euclid's Definition 5 for Euclid's own paraphrase of this one. Heath disagrees: for him Definition 5, like the theory, is due to Eudoxus (pp. 120-121). So the passage tells us that such a definition existed. How much of Greek geometry before Eudoxus used it is a reconstruction, which this book does not try to settle.

::: check chk:eucl-anthyphairesis

1. Find the anthyphairesis of 12 and 5, and the last rest.
2. Check @eq:eucl-rest.
3. Find $a_7$ and $d_7$, and check that $d_7^2 - 2a_7^2 = -1$.
:::
