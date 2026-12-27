---
title: "Link: commutators and pseudodifferential operators"
---

This section connects the chapter with the harmonic analysis of N13. Nothing later depends on it.

## The symbol {#sec:siec-link-symbol link=N13}

On the line $S = iH$ (@prop:plem-line), and on the Fourier side $S$ is the multiplication by $\operatorname{sgn} \xi$. So the operator $A = aI + bS$ takes the function $e^{i\xi x}$, at least formally, to $(a(x) + b(x) \operatorname{sgn} \xi) \, e^{i\xi x}$. The function
$$ m_A(x, \xi) = a(x) + b(x) \operatorname{sgn} \xi $$ {#eq:siec-symbol}
is the *symbol* of $A$. For $\xi \to +\infty$ it is $a + b$, and for $\xi \to -\infty$ it is $a - b$. The condition $a^2 \ne b^2$ of @thm:siec-fredholm says that the symbol has no zero. The regularizer has the symbol
$$ m_B(x, \xi) = \frac{a(x) - b(x) \operatorname{sgn} \xi}{a(x)^2 - b(x)^2} = \frac{1}{m_A(x, \xi)} . $$ {#eq:siec-symbol-inverse}
So the rule of @sec:siec-regularizer is short: divide by the symbol, and get the inverse up to a compact operator.

On the circle we can see why the rule works. By @eq:plem-circle $A e^{ins} = m_A(s, n) \, e^{ins}$ with $m_A(s, n) = a + b$ for $n \ge 0$ and $a - b$ for $n < 0$. Let $a$ and $b$ be trigonometric polynomials of degree at most $d$, and let $B_0 = aI - bS$. If $n \ge d$, the function $A e^{ins}$ contains only frequencies $n + j \ge 0$ with $|j| \le d$. On all of them $S$ acts as 1. If $n < -d$, it acts as $-1$. In both cases
$$ B_0 A \, e^{ins} = (a^2 - b^2) \, e^{ins} . $$ {#eq:siec-symbol-product}
So $B_0A$ differs from $(a^2 - b^2)I$ only on the finitely many functions $e^{ins}$ with $-d \le n < d$. The difference has finite rank.

An operator of the form $\varphi \mapsto \sum_n m(s, n) \hat\varphi(n) e^{ins}$ with a smooth function $m$ that has some regularity in $n$ is called a *pseudodifferential operator*. The derivative has the symbol $in$, which grows like $|n|$, and one says that its order is 1. The operator $S$ has the order 0. The logarithmic operator has the symbol $\frac{1}{2|n|}$ and the order $-1$ (@eq:siec-log-circle). The factors $\frac1n$, 1 and $-(n + 1)$ of $L$, $T$ and $N$ show the same orders for the interval.

## Which commutators are compact? {#sec:siec-link-commutators link=N13}

The proof of @thm:siec-fredholm uses the continuity of $a$ and $b$ in one place only: the commutators have to be compact. N13 has the exact condition on the line. There $[a, S] = i[a, H]$ is the [[commutator-with-function|commutator with the function]] $a$. It is defined first for bounded functions with a bounded support.

::: theorem thm:siec-link-commutator (Commutators on the line, stated) {lean="none: stated, not proved here"}
Let $a \in L^1_{\mathrm{loc}}(\mathbb{R})$.

1. $[a, S]$ is bounded on $L^2(\mathbb{R})$ if and only if $a \in \mathrm{BMO}(\mathbb{R})$.
2. $[a, S]$ is compact on $L^2(\mathbb{R})$ if and only if $a \in \mathrm{VMO}(\mathbb{R})$, the closure of $C_c^\infty(\mathbb{R})$ in $\mathrm{BMO}(\mathbb{R})$.
:::

We do not prove it here. Part 1 is @thm:hbm-commutator and @prop:hbm-commutator-converse, and the sufficient condition in part 2 is @cor:hbm-compact. The bound for BMO is due to Coifman, Rochberg and Weiss [@coifmanrochbergweiss1976], and the converse in part 2 to Uchiyama [@uchiyama1978].

The space BMO of the functions of [[bmo-space|bounded mean oscillation]] contains $\log|x|$, which is not bounded. The space VMO of the functions of [[vmo-space|vanishing mean oscillation]] contains no function with a jump, but it contains some bounded functions that are not continuous.

::: example ex:siec-link-vmo (A coefficient without a limit)
Let $f(x) = \log\log\frac{1}{|x|}$ for $|x| < \frac1e$ and $f(x) = 0$ elsewhere, and let $b = \sin f$. As $x \to 0$, the function $b$ takes all values between $-1$ and 1 again and again. So $b$ is bounded, and no change of $b(0)$ makes it continuous.

But $b \in \mathrm{VMO}(\mathbb{R})$. Let $f_N = \min(f, N)$. Then $\sin f_N$ is continuous with compact support, so it is in $\mathrm{VMO}(\mathbb{R})$. The difference $\sin f - \sin f_N$ is a function of $\log\frac{1}{|x|}$. This function is 0 up to $e^N$, and afterwards its slope is at most $e^{-N}$. By @eq:hbm-lipschitz its seminorm in BMO is at most $2e^{-N} \lVert \log|x| \rVert_{\mathrm{BMO}}$, which tends to 0.

So $[b, S]$ is compact on $L^2(\mathbb{R})$. Let $A = 2I + bS$ and $B_0 = 2I - bS$. The function $4 - b^2$ is at least 3, and the computations in the proof of @thm:siec-fredholm show that $B_0A - (4 - b^2)I$ and $AB_0 - (4 - b^2)I$ are compact. With $e = \frac{1}{4 - b^2}$ the operators $eB_0A - I$ and $AB_0e - I$ are compact. Hence $A$ is a Fredholm operator.
:::

::: pitfall pit:siec-link-vmo (Two definitions of VMO)
Some books and the paper [@sarason1975] use the name VMO for a larger space. They ask only that the mean oscillation is small on short intervals. On the line this is not enough: $\sin x$ is in the larger space, and N13 shows after @cor:hbm-compact that $[\sin x, H]$ is not compact.
:::

If a bounded function $a$ has a jump, its mean oscillation on short intervals around the jump does not tend to 0. So $[a, S]$ is bounded and not compact, and the proof of @thm:siec-fredholm does not work for such coefficients.
