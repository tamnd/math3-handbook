---
title: Exercises
---

::: exercise exr:ptot-f-two-six {level=1}
Compute $F_2(6)$ from the definition, as a chain of seven applications of $F_1$. Then compute $F_{\omega + 1}(0)$ and $F_\omega(1)$.
:::

::: exercise exr:ptot-formulas {level=1}
Show $F_1(n) = 2n + 1$ from the definition. Then show by induction that $F_1^{(k)}(n) = 2^k (n + 1) - 1$ for all $k$, and conclude that $F_2(n) = 2^{n + 1}(n + 1) - 1$.
:::

::: exercise exr:ptot-hardy-small {level=1}
Write down the limit steps of the walk for $H_{\omega \cdot 2}(3)$, and say what happens between them. Which value comes out, and how many steps does the walk have?
:::

::: exercise exr:ptot-self-power {level=1}
Let $s(n) = n^n$, with $s(0) = 1$. Which is the smallest $\alpha$ such that $F_\alpha$ dominates $s$? From which $n$ on is $F_\alpha(n) > s(n)$? For which $n$ is $s(n) > F_2(n)$?
:::

::: exercise exr:ptot-tower {level=2}
Let $t(0) = 1$ and $t(n + 1) = 2^{t(n)}$.

1. Show that $F_3(n) > t(n)$ for all $n \ge 0$ except one, and find the exception. For the others show the stronger bound $F_3(n) \ge t(n + 1)$.
2. Show that $t(n) > F_2(n)$ for all $n \ge 4$.
:::

::: exercise exr:ptot-composition {level=2}

1. Let $f$ and $g$ be provably total functions of a theory $T$ that contains $\mathsf{PRA}$. Show that $x \mapsto f(g(x))$ is provably total in $T$.
2. Let $f$ be provably total in $\mathsf{PA}$. Show that the function $h$ with $h(0) = 1$ and $h(n + 1) = f(h(n))$ is provably total in $\mathsf{PA}$. For which formula do you use induction?
:::

::: exercise exr:ptot-two-programs {level=2}
The function $q(x) = x^2$ is provably total in $\mathsf{PRA}$. The program of @prop:ptot-other-program computes it, and $\mathsf{PA}$ does not trust this program because of proofs of $0 = 1$. Find another program for $q$ that $\mathsf{PA}$ does not prove total. It should not test any proofs.
:::

::: exercise exr:ptot-n-iterations {level=2}
Many books repeat $n$ times and not $n + 1$ times. Let
$$ G_0(n) = n + 1 , \qquad G_{k + 1}(n) = G_k^{(n)}(n) . $$

1. Find formulas for $G_1$ and $G_2$, and compute $G_3(0)$, $G_3(1)$ and $G_3(2)$. For which $k$ and $n \le 2$ do $G_k(n)$ and $F_k(n)$ differ, if $k \le 2$?
2. Show that $G_k(n + 1) = F_k(n) + 1$ for all $k$ and $n$. Compute $F_3(1)$ from this.
3. Continue the functions $G$ to $\omega$. Which fundamental sequence of $\omega$ do you need, so that the formula of part 2 is true for $\omega$ too?
:::

::: exercise exr:ptot-other-omega {level=2}
Let $h \colon \mathbb{N} \to \mathbb{N}$ be strictly increasing. Take $\omega[n] = h(n)$ as the fundamental sequence of $\omega$, and let $F^h(n) = F_{h(n)}(n)$ be the new function at the place $\omega$.

1. Show that $F^h$ is strictly increasing.
2. Let $f \colon \mathbb{N} \to \mathbb{N}$ be any function. Show that there is an $h$ with $F^h(n) > f(n)$ for all $n \ge 1$. What happens at $n = 0$?
3. Take for $f$ the function $F_{\varepsilon_0}$. Show that there is a computable $h$ for it. What does this say about sentences such as "the function grows like $F_\omega$"?
:::

::: exercise exr:ptot-hardy-increasing {level=2}

1. Write out the proof of parts 1 and 2 of @lem:ptot-hardy-monotone for a limit $\alpha$. Say for which codes you use the induction hypothesis.
2. Find all $n$ with $H_5(n) \le H_\omega(n)$ and all $n$ with $H_5(n) < H_\omega(n)$. Compare with part 3 of the lemma.
:::

::: exercise exr:ptot-walk-omega-two {level=2}
Let $g(x) = x + 1$.

1. Show that the longest controlled sequence from $\omega \cdot 2$ for $g$ and $n \ge 1$ has the length $3n + 2$.
2. Show that the longest one from $\omega \cdot 3$ has the length $7n - 6$ if $n \ge 3$.
3. Find the longest one from $\omega^2$ for $n = 5$ with the help of part 2.
:::

::: exercise exr:ptot-slow-function {level=2}
Let $f(x)$ be the least $y$ with $F_{\varepsilon_0}(y) > x$.

1. Compute $f(0)$ and $f(1)$. For how many $x$ is $f(x) = 1$? Show that $f$ is not bounded.
2. The first program that one writes for $f$ computes $F_{\varepsilon_0}(0), F_{\varepsilon_0}(1), \dots$ completely, one after another, until a value is larger than $x$. It prints the place of this value. Show that $\mathsf{PA}$ does not prove this program total.
:::

::: exercise exr:ptot-controlled-code {level=2 compute=true}
Write a program for the length of the longest controlled sequence with $g(x) = x + 1$, or use the function `Longest` of `examples/F13/fastgrowing`. Compute the lengths from all codes with a norm of at most 5, for $n = 0, 1, 2, 3$ and with the limit 5000. How many different lengths do you find for each $n$? Explain why all codes from 2 on have the same length for $n = 0$.
:::

::: exercise exr:ptot-lean-values {level=2 lean=true}
Define the functions $F_k$ for natural numbers $k$ in Lean, with $n + 1$ repetitions, and the functions $G_k$ of @exr:ptot-n-iterations. Let Lean check $F_2(5) = 383$ and $F_3(1) = 2047$. Then prove $F_1(n) = 2n + 1$ and $G_k(n + 1) = F_k(n) + 1$ for all $k$ and $n$.
:::

::: exercise exr:ptot-inverse {level=3}
Let $f$ be the function of @exr:ptot-slow-function. We show that $f$ is primitive recursive.

1. Fix a number $c$. For a code $a$ let $v(a)$ be the number that we get when we write $c$ in the place of each $\omega$ in $a$. Let $(a, m)$ go to $(a', m')$ by one step @eq:ptot-hardy-step, with $a \ne 0$ and $m + 1 < c$. Show that $v(a') < v(a)$.
2. Show that the relation "$F_{\varepsilon_0}(y) > x$" is primitive recursive.
3. Conclude that $f$ is primitive recursive. Is $f$ provably total in $\mathsf{PA}$? Compare with @exr:ptot-slow-function.
:::

::: exercise exr:ptot-each-value {level=3}
For each fixed $n$, $\mathsf{PA}$ proves that $F_{\varepsilon_0}(n)$ exists, that is, $\exists i \; \operatorname{cd}(\hat{\omega}^{e_n}, n, i) = 0$ with numerals for $n$ and $e_n$.

1. Give a proof that writes down the whole computation. Show that it has more than $F_{\varepsilon_0}(n) - n$ lines, if each step of the walk needs a line.
2. Give another proof, with a length that is a primitive recursive function of $n$.
3. $\mathsf{PA}$ proves that there is such a proof for each $n$. Which step to the sentence $\forall n \, \exists i \; \operatorname{cd}(\hat{\omega}^{e_n}, n, i) = 0$ is missing in $\mathsf{PA}$?
:::

::: exercise exr:ptot-pi-one {level=3}
Let $B = \forall z \, C(z)$ be a true sentence, where $C(z)$ is a formula of $\mathsf{PRA}$ without quantifiers. Let $T$ be $\mathsf{PA}$ with the axiom $B$.

1. Show that $T$ and $\mathsf{PA}$ have the same provably total functions. (Look for a program that searches for two things.)
2. Does $\mathsf{PA}$ with the axiom $\mathrm{Con}_{\mathsf{PA}}$ prove that $F_{\varepsilon_0}$ is total, for some program?
3. Give a program that $T$ proves total and $\mathsf{PA}$ does not, for $B = \mathrm{Con}_{\mathsf{PA}}$.
4. Where does the argument use that $B$ is true?
:::

::: exercise exr:ptot-one-program {level=3}
Fix a program $e$ and an input $x$. Let $A$ be the sentence $\exists s \, \mathrm{Run}(\bar{e}, \bar{x}, s)$ of $\mathsf{PRA}$. It says "$e$ stops on $x$". In $\mathsf{PA}$ it stands for its translation. For these two numbers the reflection principle says $\Box_{\mathsf{PA}} A \rightarrow A$, up to equivalence in $\mathsf{PRA}$. The theorem of Löb (@thm:ginc-lob) says: if $\mathsf{PA} \vdash \Box_{\mathsf{PA}} A \rightarrow A$, then $\mathsf{PA} \vdash A$.

1. Show that $\mathsf{PA}$ proves $\Box_{\mathsf{PA}} A \rightarrow A$ if and only if $e$ stops on $x$.
2. Conclude part 3 of @prop:ptot-beyond-consistency from part 1.
:::

::: exercise exr:ptot-totality-consistency {level=4 source=freund2021}
Let $T$ be $\mathsf{PA}$ with the axiom $\forall n \, \exists i \; \operatorname{cd}(\hat{\omega}^{e_n}, n, i) = 0$, which says that $F_{\varepsilon_0}$ is total. The goal is $T \vdash \mathrm{Rfn}_{\mathsf{PA}}$, and so $T \vdash \mathrm{Con}_{\mathsf{PA}}$. In this exercise each induction must be one of $\mathsf{PA}$. There is no induction on ordinals.

1. Show for limits $\lambda$ and all numbers $p$ and $k \le m$: $\lambda[m] \to_p \lambda[k]$.
2. Let $k \le m$ and $a \to_k b$, and let the walk of Hardy from $(a, m)$ reach the code 0 within $i$ steps with the value $y$. Show by induction on $i$: *the walk from $(b, k)$ reaches 0 within $i$ steps, and its value is at most $y$.*
3. Conclude that $T$ proves $D(a)$ for all codes $a$, with one proof. The formula $D$ is the one of @eq:ptot-ends.
4. Read the proof of @thm:ptot-controlled in $T$, for one fixed $g$ and a sequence of codes that a function sign $f$ describes. Which induction shows that the length is at most $H_{\hat{\alpha}}(q(n))$? You can use that $\mathsf{PA}$ proves @eq:ptot-choice-of-k for one fixed $g$ and a suitable $k$.
5. Apply this to the false path of part 3 of @prop:ptot-reflection.
:::
