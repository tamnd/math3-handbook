---
title: Codes up to Γ₀
---

In Chapter 3 each ordinal below $\varepsilon_0$ became a finite expression with the one sign $\omega^a$. A program compares two such expressions, and a theory of arithmetic can speak about them. With the functions $\varphi_{\alpha}$ in place of the power of $\omega$ we want the same for all ordinals below $\Gamma_0$.

There is a new difficulty. The ordinal $\varepsilon_0$ is $\varphi_1(0)$, but it is also $\varphi_0(\varepsilon_0)$ and $\varphi_0(\varphi_0(\varepsilon_0))$. If each ordinal shall have *one* expression, then we have to forbid the others.

## The normal form

::: theorem thm:pdic-normal-form (Normal form below $\Gamma_0$) {lean="none: planned in math3-lean from Ordinal.invVeblen₁ and Ordinal.invVeblen₂ of Mathlib"}
Each ordinal $\gamma$ with $0 < \gamma < \Gamma_0$ can be written in exactly one way as
$$ \gamma = \varphi_{\alpha_1}(\beta_1) + \varphi_{\alpha_2}(\beta_2) + \dots + \varphi_{\alpha_n}(\beta_n) $$ {#eq:pdic-normal-form}
with $n \ge 1$, with values that do not go up from left to right, and with $\alpha_i < \varphi_{\alpha_i}(\beta_i)$ and $\beta_i < \varphi_{\alpha_i}(\beta_i)$ for all $i$.
:::

::: proof

1. *One term is enough.* The normal form of Cantor writes $\gamma$ in one way as a sum of powers of $\omega$ that do not go up (@thm:oar-cantor-normal-form, with equal terms written side by side). Each value $\varphi_{\alpha}(\beta)$ is a power of $\omega$. So we have to show: each power $\pi$ of $\omega$ with $\pi < \Gamma_0$ is in exactly one way $\varphi_{\alpha}(\beta)$ with $\alpha, \beta < \pi$.
2. *There is a way.* We have $\pi \le \varphi_{\pi}(0)$, and they are not equal, since $\pi < \Gamma_0$. So $\pi < \varphi_{\pi}(0) \le \varphi_{\pi}(\pi)$. Hence there is a least $\alpha$ with $\varphi_{\alpha}(\pi) \ne \pi$. All $\varphi_{\gamma}$ with $\gamma < \alpha$ do not move $\pi$, so $\pi$ is a value of $\varphi_{\alpha}$ (for $\alpha = 0$, because $\pi$ is a power of $\omega$). Let $\pi = \varphi_{\alpha}(\beta)$. Then $\beta \le \pi$, and $\beta \ne \pi$ by the choice of $\alpha$. In the same way $\alpha \le \varphi_{\alpha}(0) \le \pi$, and $\alpha = \pi$ would give $\varphi_{\pi}(0) = \pi$.
3. *There is only one.* Let $\pi = \varphi_{\alpha}(\beta) = \varphi_{\gamma}(\delta)$ with $\beta, \delta < \pi$. If $\alpha < \gamma$, then @prop:pdic-compare gives $\beta = \varphi_{\gamma}(\delta) = \pi$, which is false. By symmetry $\gamma < \alpha$ is false too. So $\alpha = \gamma$, and then $\beta = \delta$.
:::

The condition on $\alpha_i$ is always true below $\Gamma_0$, as step 2 shows. The condition on $\beta_i$ is the one that forbids $\varphi_0(\varepsilon_0)$. We can see from the normal form of $\beta$ whether it holds: for $\alpha, \beta < \Gamma_0$ we have $\varphi_{\alpha}(\beta) = \beta$ exactly if the normal form of $\beta$ is one single term $\varphi_{\gamma}(\delta)$ with $\gamma > \alpha$.

Here is the reason. If $\beta$ has this form, then $\varphi_{\alpha}$ does not move it. Now let $\varphi_{\alpha}(\beta) = \beta$. Then $\beta$ is a power of $\omega$, so its normal form is one term $\varphi_{\gamma}(\delta)$ with $\delta < \beta$. From $\varphi_{\alpha}(\beta) = \varphi_{\gamma}(\delta)$ we get $\beta = \delta$ if $\gamma = \alpha$, and also if $\gamma < \alpha$, by case 3 of @prop:pdic-compare. Both are false, so $\gamma > \alpha$.

## Codes

Now we forget the ordinals and keep the expressions. The next definition and the order of the codes belong together. Both go by recursion on the *size*, that is, the number of signs $\varphi$.

::: definition def:pdic-code (Codes below $\Gamma_0$) {lean="none: planned in math3-lean with an own type of codes"}

1. A *term* $\varphi_a(b)$ is a pair of two codes $a$ and $b$ such that $b$ is not one single term $\varphi_c(d)$ with $a < c$.
2. A *code* is a finite sum of terms that do not go up from left to right. The empty sum is $0$.

The order $<$ of the codes is the one of @alg:pdic-compare.
:::

::: algorithm alg:pdic-compare (Compare two codes) {lean="none: planned in math3-lean with an own type of codes"}
Input: codes $a$ and $b$. Output: $<$, $=$ or $>$.

1. Compare the first terms of $a$ and $b$ by step 3, then the second terms, and so on. At the first place where the terms differ, return the answer for this place.
2. If there is no such place, return the answer of the comparison of the numbers of terms.
3. To compare two terms $\varphi_c(d)$ and $\varphi_e(f)$, compare $c$ with $e$. If $c = e$, compare $d$ with $f$. If $c < e$, compare $d$ with the code $\varphi_e(f)$. If $c > e$, compare the code $\varphi_c(d)$ with $f$. Return the answer.
:::

Step 3 is @prop:pdic-compare, and steps 1 and 2 compare normal forms of Cantor (@prop:oar-normal-compare). So if we read a code as an ordinal, the algorithm gives the right answer. By @thm:pdic-normal-form each ordinal below $\Gamma_0$ has exactly one code.

*Does the algorithm end?* Count the signs $\varphi$ in the two things that we compare. Step 1 passes from two sums to two of their terms, and the count does not grow. Step 3 first compares $c$ with $e$, and the two outer signs are gone. In the case $c = e$ the same is true for $d$ and $f$. In the case $c < e$ we compare $d$ with $\varphi_e(f)$, so $\varphi_c$ and all of $c$ are gone on the left. In the case $c > e$ the same happens on the right. So each step 3 leads to comparisons with a smaller count.

::: example ex:pdic-codes (Some codes)
We write $1$ for $\varphi_0(0)$, and $n$ for a sum of $n$ terms $1$. So $\omega$ is $\varphi_0(1)$, and $\varepsilon_0$ is $\varphi_1(0)$.

1. The ordinal $\varphi_1(\varphi_2(0))$ has the code $\varphi_2(0)$. The expression $\varphi_1(\varphi_2(0))$ is not a term, since its argument is a single term with the larger index $2$.
2. But $\varphi_1(\varphi_2(0) + 1)$ is a term, because the argument is a sum of two terms.
3. The ordinals $\alpha_1 = \omega^{\varepsilon_0 + 1}$ and $\alpha_2 = \omega^{\alpha_1}$ of @ex:pdic-epsilon-one have the codes $\varphi_0(\varphi_1(0) + 1)$ and $\varphi_0(\varphi_0(\varphi_1(0) + 1))$.
4. To compare $\varphi_1(\varphi_2(0) + 1)$ with $\varphi_2(1)$ the algorithm compares the indices $1 < 2$. Then it compares $\varphi_2(0) + 1$ with $\varphi_2(1)$. The first terms have the same index $2$ and the arguments $0 < 1$, so the answer is $<$, as in @ex:pdic-compare-two. @fig:pdic-codes has the first of these two with a second term.
:::

::: figure fig:pdic-codes {fig=f13-pdic-codes width=0.92}
The code $\varphi_1(\varphi_2(0) + 1) + \omega$ as a tree. A round node is a code, and the squares below it are its terms from left to right. Each square has two branches, to its index on the left and to its argument on the right. The code has eight squares, so its size is 8.
:::

The codes of Chapter 3 are still there. Write $\varphi_0(a)$ for each $\omega^a$. No index is larger than $0$, so nothing is forbidden, and the comparison is the old one, since step 3 always has $c = e$.

In Go a code is a list of terms, and a term has two codes as its fields. The program follows the algorithm line by line. Here `single(t)` is the code with the one term `t`.

```go file=examples/F13/veblen/code.go region=compare
// Compare returns -1, 0 or 1 if a is smaller than b, equal to b or larger than b (alg:pdic-compare).
func Compare(a, b Code) int {
    for i := 0; i < len(a.terms) && i < len(b.terms); i++ {
        if c := compareTerms(a.terms[i], b.terms[i]); c != 0 {
            return c // the first terms that differ decide
        }
    }
    return cmp.Compare(len(a.terms), len(b.terms))
}

// compareTerms compares two values with the three cases of prop:pdic-compare.
func compareTerms(s, t Term) int {
    switch c := Compare(s.Index, t.Index); {
    case c < 0:
        return Compare(s.Arg, single(t))
    case c > 0:
        return Compare(single(s), t.Arg)
    default:
        return Compare(s.Arg, t.Arg)
    }
}
```

## What a weak theory knows about them

Number the codes in the usual way, so that each part of a code has a smaller number than the code. Whether a number is the number of a code, and whether $a < b$, is then found by recursion over smaller cases. So both questions are primitive recursive, as for the codes of Chapter 3 (@alg:onot-compare).

A weak theory can therefore speak about each ordinal below $\Gamma_0$. It is a finite object with a rule for comparison. That the order is linear is a statement about finite objects too. But that it is a *well-order*, that no infinite sequence of codes falls, is a statement of another kind. For us it follows from @thm:pdic-normal-form, since ordinals are well-ordered. How much does a theory need to prove it? The next section gives an exact answer for one single step, from an order $X$ to $\omega^X$.

::: check chk:pdic-codes

1. Find the codes of $\varphi_0(\varphi_1(3))$, $\varepsilon_0^2$ and $\varphi_2(\varphi_1(5))$.
2. Which rule of @def:pdic-code do the expressions $\varphi_0(\varphi_1(0))$ and $\varphi_0(0) + \varphi_0(1)$ break?
3. Compare $\varphi_1(\varphi_0(\varphi_2(0) + 1))$ with $\varphi_2(1)$ by the algorithm.
:::
