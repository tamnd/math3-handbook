---
title: Computing
---

The proof of @thm:qelm-presburger is already a program. This section writes it down, runs it by hand and in Go, and asks how long it takes.

## Sums of threes and fives

::: example ex:qelm-combinations (Stamps of 3 and 5)
Which numbers $c$ have the form $3x + 5y$ with integers $x, y \geq 0$? We eliminate both quantifiers from
$$ \exists y \, \exists x \, (0 \leq x \wedge 0 \leq y \wedge 3x + 5y = c) . $$
For fixed $y$ the number $x = (c - 5y) / 3$ must be a nonnegative integer. So $\exists x$ gives $0 \leq y \wedge 5y \leq c \wedge D_3(c - 5y)$. Since $c - 5y$ and $c + y$ have the difference $6y$, the last part is equivalent to $D_3(c + y)$. Now $y$ has one lower bound, $-1 < y$, and one divisor, $3$. If there is a solution $y$, then there is one among $0, 1, 2$, as in @lem:qelm-test-points. The result is
$$ \bigl( 0 \leq c \wedge D_3(c) \bigr) \vee \bigl( 5 \leq c \wedge D_3(c + 1) \bigr) \vee \bigl( 10 \leq c \wedge D_3(c + 2) \bigr) . $$
The three parts have the remainders $0$, $2$ and $1$ of $c$ modulo $3$. So all $c \geq 0$ are possible, except $2$ and except $1$, $4$ and $7$.
:::

## The algorithm

::: algorithm alg:qelm-cooper (Cooper's elimination of one quantifier)
Input: a variable $x$ and a quantifier-free formula $\varphi$ of $\mathcal{L}_{\mathbb{Z}}$. Output: a quantifier-free formula that is equivalent to $\exists x \, \varphi$ modulo $T_{\mathbb{Z}}$.

1. Move the negations inward and remove them, except in front of $D_m$. Replace $=$ and $\neq$ by inequalities.
2. Let $l$ be the least common multiple of the coefficients of $x$. Multiply each atomic formula with $x$ such that $x$ has the coefficient $l$. Write $x$ for $lx$, and add $\wedge \, D_l(x)$.
3. Let $\Delta$ be the least common multiple of all $m$ in the parts $D_m(x + t)$ and $\neg D_m(x + t)$. Let $B$ be the set of the terms $t$ in the parts $t < x$. Make $\varphi_{-\infty}$.
4. For $r = 1, \dots, \Delta$ write down $\varphi_{-\infty}(r)$, and $\varphi(t + r)$ for each $t \in B$.
5. Return the disjunction of these $\Delta \cdot (1 + \lvert B \rvert)$ formulas.
:::

The result is correct: steps 1 and 2 give an equivalent formula by the proof of @thm:qelm-presburger, and steps 3 to 5 are @lem:qelm-test-points. The formula need not be a disjunction of conjunctions, since the lemma allows each formula that is built with $\wedge$ and $\vee$. This saves a step that can make a formula much longer.

::: figure fig:qelm-cooper {fig=f8-qelm-cooper width=0.95}
The test points for $\bigl( (2 < x \wedge x < 6) \vee 9 < x \bigr) \wedge D_4(x)$. Here $\Delta = 4$ and $B = \{2, 9\}$. The formula allows the $x$ in the thick segments that are multiples of $4$. The algorithm tests the four integers after $2$ and the four after $9$, and it finds $4$ and $12$. The picture leaves out the four tests of $\varphi_{-\infty}$, which is $\bot$ here. The right segment goes on without end.
:::

In @fig:qelm-cooper eight test points stand for infinitely many integers. In the package `presburger` a formula has only the atomic parts $0 < s$ and $D_m(s)$ and the negation of the second. The function `Normal` does step 2, `Points` finds $\Delta$ and $B$, and `Far` makes $\varphi_{-\infty}$. The rest is short.

```go file=examples/F8/presburger/qelm_cooper.go region=cooper
f = Normal(x, f)
delta, lower := Points(x, f)
far := Far(x, f)
var parts []Formula
for r := int64(1); r <= delta; r++ {
    parts = append(parts, far.Sub(x, Num(r)))
    for _, b := range lower {
        parts = append(parts, f.Sub(x, b.Plus(Num(r))))
    }
}
return Any(parts...)
```

For a sentence, start with the innermost quantifier and write $\forall x$ as $\neg \exists x \, \neg$. At the end no variable is left, and the truth value can be computed. The program confirms that $1, 2, 4, 7$ are the only numbers $c \geq 0$ that are missing in @ex:qelm-combinations. It decides the sentence that says this for all $c$, so this is more than a test of many cases.

## The time

One quantifier needs $\Delta \cdot (1 + \lvert B \rvert)$ copies of the formula, and $\Delta$ can be large. The formula with the parts $y_i < p_i x$ for the first $n$ primes $p_i$ has $\Delta = p_1 \cdots p_n \geq 2^n$ (@exr:qelm-steps). The next quantifier starts with this longer formula. A better program can save a lot, but there is a limit for all programs. Fischer and Rabin proved it for the natural numbers with $+$ and $=$ only.

::: theorem thm:qelm-fischer-rabin (Fischer and Rabin, stated)
There is a constant $c > 0$ with the following property. For each algorithm that decides which sentences are true in $(\mathbb{N}, +)$ there is an $n_0$ such that for each $n > n_0$ there is a sentence of length $n$ for which the algorithm needs more than $2^{2^{cn}}$ steps.
:::

The proof is in [@fischerrabin1974], and no proof of this book uses the theorem. Such an algorithm exists by @cor:qelm-pr-complete. The authors remark that the bound also holds for nondeterministic algorithms. For $(\mathbb{R}, +)$ they prove a bound $2^{cn}$. So a theory can be decidable and still be out of reach for long sentences. For the sentences with $+$ and $\cdot$ that are true in $\mathbb{N}$ there is no algorithm at all (@cor:inc-church).

::: check chk:qelm-computing

1. Apply the algorithm to $\exists x \, (y < 2x \wedge 2x < z)$. What are $l$, $\Delta$ and $B$, and what is the result?
2. Give a formula for which $\varphi_{-\infty}$ is needed, since $B$ is empty.
3. Could the algorithm use upper bounds in the place of lower bounds?
:::
