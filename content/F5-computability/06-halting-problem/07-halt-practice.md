---
title: Halting in practice
---

Programmers meet the halting problem every day, in a weaker form. A compiler would like to warn about a loop that never ends, and a proof assistant must know that a recursive definition defines a total function. @thm:halt-halting says that neither can be done exactly for all programs. What tools do instead is answer for some programs and refuse or leave open the others.

## Rules of shape

The first way is a rule about the shape of the code, which the tool checks without running it. Go rejects a function with a result whose body can reach its end without a `return`. The language specification decides this by the shape of the statements alone: a `for` loop with no condition and no `break` counts as an end, and an `if` that returns in both branches counts too. The rule is safe, since a function it accepts never falls off its end, and it is incomplete. It rejects `for i := 0; i < 1; i++ { return i }` at the end of a body, although that loop always returns, since the reason lies in the values and not in the shape. No rule could be safe and complete at once. It would decide whether the end of a body can be reached, and with it the halting problem: put any program before the end.

## Termination checkers

The second way is a proof. Lean accepts a recursive definition when the recursion is structural, each call made on a part of the argument, or when the definition names a measure with `termination_by` that decreases at each call. The decrease must be proved, by Lean's automation or by the user with `decreasing_by`. A definition for which no proof is given can be marked `partial def`. Lean then compiles it and runs it, but it treats the function as an opaque constant: no theorem can unfold it, since the equation $f(n) = f(n) + 1$ of a function that never halts would prove $0 = 1$.

Termination provers such as AProVE look for such a measure on their own [@giesl2017]. Given a program in Java, C, Haskell or Prolog, they translate it into a system of rules and search for orders and ranking functions that make every loop decrease. The answer is "yes" with a proof, "no" with a run that does not end, or "maybe". By @thm:halt-halting the third answer cannot be removed, and a better prover is one that gives it less often.

## One program, one open problem

The halting problem is about all programs. A single program can be as hard. Take the Collatz map, which sends an even $n$ to $n / 2$ and an odd $n$ to $3n + 1$, and the program that iterates it from $n$ until it reaches $1$. Whether this program halts on every $n \ge 1$ is the Collatz problem, open since the 1930s [@lagarias1985]. The halting set of this one program is either $\{ n : n \ge 1 \}$ or not, and no one knows which.

::: figure fig:halt-collatz {fig=f5-halt-collatz width=0.9}
The number of steps of the Collatz map from $n$ to $1$, for $n = 1, \dots, 1000$. Each point is one run that halts. The largest number of steps is $178$, at $n = 871$. The run from $27$ takes $111$ steps and climbs to $9232$ on its way.
:::

@fig:halt-collatz shows the runs for $n \le 1000$. All of them halt, and computers have checked far larger $n$. But a check of finitely many inputs proves nothing about the rest, as the busy beaver shows: some programs halt only after more steps than any computable function of their size. Conway showed that the problems of the same kind, with $n$ mapped by a rule that depends on $n$ modulo a fixed number, are undecidable as a class [@lagarias1985]. So there is no general method, and each map is a problem of its own.

::: check chk:halt-practice
1. Follow the Collatz map from $n = 6$ to $1$. How many steps does it take?
2. A function `f(n)` in Go loops while `n > 0` and sets `n = n - 1` in the body, then returns `0`. Does it halt on every input? Name a measure that a termination checker could use.
3. Why can a proof assistant not accept every definition that the user claims to terminate, without a proof?
:::
