---
title: What is known
---

The theorems of this chapter started a large field. This section names a few results, one short paragraph each, with a source. We prove none of them.

## Sharper inequalities

Talagrand conjectured a bound on the square root of the sensitivity $s(f, x)$ of @def:dsen-sensitivity. Eldan and Gross proved it [@eldangross2022]. There is an absolute constant $C > 0$ such that, for each Boolean $f$ that is not constant,

$$ \mathbb{E}_x \sqrt{s(f, x)} \ge C \operatorname{Var}(f) \Bigl( \ln \Bigl( 1 + \frac{1}{\sum_i \operatorname{Inf}_i[f]^2} \Bigr) \Bigr)^{1/2} . $$

By @thm:cauchy-schwarz-expectation and @eq:dsen-mean-sensitivity, the left side is at most $\sqrt{\mathbf{I}[f]}$. So the result gives $\mathbf{I}[f] \ge C^2 \operatorname{Var}(f)^2 \ln(1 + 1/\sum_i \operatorname{Inf}_i^2)$, and it says more, since a function can have a large $\mathbf{I}[f]$ that comes from few points. Their proof uses stochastic calculus and not hypercontractivity, by the abstract of the paper.

Eldan, Kindler, Lifshitz and Minzer give an elementary proof of the inequalities of Talagrand and of the result of Eldan and Gross [@eldankindlerlifshitzminzer2025]. They also make Friedgut's theorem stronger. If $\mathbb{E}_x[s(f, x)^p]$ is bounded for some $p$ with $\frac{1}{2} + \varepsilon \le p \le 1$, then $f$ is close to a junta. For $p = 1$ this is @thm:kkln-friedgut, by @eq:dsen-mean-sensitivity. For $p < 1$ the hypothesis is weaker, since $\mathbb{E}[s^p] \le (\mathbb{E}\, s)^p$.

## Other spaces

Bourgain, Kahn, Kalai, Katznelson and Linial proved a version of @thm:kkln-kkl for functions on general product spaces [@bourgainetal1992]. We have this from the notes of [@odonnell2014, Chapter 8]. The cube $[0, 1]^n$ with the uniform measure is one such space, and a Boolean function on it is the indicator of a set. Chapter 8 treats the case of biased bits.

Benjamini, Kalai and Schramm studied first passage percolation [@benjaminikalaischramm2003]. Each edge $e$ of $\mathbb{Z}^d$ gets the length $a$ or $b$ with probability $\frac{1}{2}$ each, independently, with $0 < a < b$. For $d > 1$ they prove that the distance from $0$ to $v$ has variance at most $C |v| / \ln |v|$ for $|v| > 2$, with $C$ depending on $a$, $b$ and $d$. Their proof uses a form of Talagrand's inequality for real functions on $\{a, b\}^J$, as in @thm:kkln-talagrand.

## Coalitions and tests

A coalition is a set of voters that votes together. @exr:kkln-coalition shows that in each balanced increasing rule some coalition of $O(n / \ln n)$ voters can make the outcome true with probability at least $0.99$. By [@odonnell2014, Section 9.6], Ajtai and Linial constructed a balanced increasing function that resists small coalitions. Each set of at most $\varepsilon n/(\ln n)^2$ voters changes its mean by at most $O(\varepsilon)$ [@ajtailinial1993]. So the order $n/\ln n$ is right up to a factor of order $\ln n$.

A tester for $k$-juntas reads $f$ at a few points of its choice. With high probability it accepts each $k$-junta and rejects each $f$ that is not $\varepsilon$-close to a $k$-junta. Blais gave an adaptive tester with $O(k \ln k + k/\varepsilon)$ queries [@blais2009]. The number of queries does not depend on $n$.

## Bounded functions of low degree

Let $f \colon \{-1, 1\}^n \to [-1, 1]$ have degree at most $d$. Aaronson and Ambainis conjectured that some variable has $\operatorname{Inf}_i[f] \ge \operatorname{poly}(\operatorname{Var}(f)/d)$. In O'Donnell's book the best known result is $\operatorname{poly}(\operatorname{Var}(f)/2^d)$, due to Dinur, Friedgut, Kindler and O'Donnell [@odonnell2014, Section 8.7]. The conjecture matters for quantum computation.

As of 2026-12-29, three preprints on arXiv address the conjecture. Turturean claims a proof with the bound $c \operatorname{Var}(f)^{5/2}/d^6$ for an absolute constant $c > 0$, and says that it was found with AI models and checked in Lean [@turturean2026]. Blanc, Docter, Strassle and Tan give an exposition of this proof [@blancdocterstrassletan2026]. Huffstutler, Miloschewsky and Podder give a short proof. It uses only a special case of one inequality of Turturean, which they prove again [@huffstutlermiloschewskypodder2026]. We have not checked these proofs.

## What is not known yet

The best constant in @thm:kkln-kkl is not known. By @sec:kkln-kkl, it lies between $\frac{1}{2}$ and $1$ for large $n$. Each result of this chapter assumes that the bits are fair. Chapter 8 takes bits with bias $p$, and there the influences control the sharp thresholds of properties of random graphs.

::: check chk:kkln-known

1. Why is the inequality of Eldan and Gross at least as strong as $\mathbf{I}[f] \ge C^2 \operatorname{Var}(f)^2 \ln(1 + 1/\sum_i \operatorname{Inf}_i^2)$?
2. For which $p$ is the hypothesis $\mathbb{E}[s(f, x)^p] \le K$ weakest, and why?
3. Which claim of this section depends on the date 2026-12-29?
:::
