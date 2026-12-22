---
title: What is left
---

The Park-Pham theorem settles the conjecture of Kahn and Kalai, but it leaves questions open. This section names some of them and the results that the chapter did not prove.

## The value of the constant

@thm:kkc-park-pham gives the conjecture with $K = 46.2$, and the proof makes no attempt to make this constant small. The $2 \times 2$ grid gives a lower bound. There $\ell = 2$ and $p_c/q > 1.297$, by the table of @sec:kkc-expectation, and the conjecture needs $p_c/q \le K \ln 2$. So $K > 1.87$.

For large $\ell$, @prop:kkc-log-gap shows that the logarithm cannot be removed. For the rows of the $n \times n$ grid it gives
$$ \frac{p_c(\mathcal{F}_n)}{q(\mathcal{F}_n) \ln \ell(\mathcal{F}_n)} > \frac{n L}{(n + L) \ln n} , \qquad L = \ln \frac{n}{\ln 2} , $$
and the right side tends to $1$ as $n \to \infty$. So no bound of the form $p_c \le K q \, g(\ell)$ holds with a function $g$ such that $g(\ell)/\ln \ell \to 0$. The best value of $K$, for all $\ell$ or for large $\ell$, is not settled in the sources of this chapter.

## Talagrand's questions

Talagrand studied random subsets $X_p$ through *selector processes* [@talagrand2006]. A selector process takes the total weight of the points of $X_p$, for each weight function in a class, and asks for the largest of these totals. He stated several conjectures on them in the language of covers [@talagrand2010]. Each conjecture says that if a family is small in a weak sense, then a cover shows it in an explicit way. The fractional expectation threshold of @sec:kkc-conjecture came from this work.

Park and Pham proved one of these conjectures on selector processes, with a method close to the fragments of @sec:kkc-park-pham [@parkpham2024b]. Another of Talagrand's conjectures says that there is a constant $K'$ with $q_f(\mathcal{F}) \le K' q(\mathcal{F})$ for each nontrivial up-set $\mathcal{F}$. A preprint of OpenAI, dated September 23, 2026, claims a proof, with a formal proof in Lean [@openai2026]. It is not refereed at the time of writing, and this chapter does not use it. If the conjecture holds, the two forms of the theorem are the same up to constants.

## Sharp thresholds

The thresholds of this chapter locate $p_c$ up to a constant factor or a factor $\ln \ell$. They say nothing on the width of the window in which $\mu_p(\mathcal{F})$ rises from $\varepsilon$ to $1 - \varepsilon$. The threshold is *sharp* when this window is small compared with $p_c$. Hamilton cycles in $G(n, p)$ have a sharp threshold. The property of containing a triangle does not.

Friedgut gave a criterion for this [@friedgut1999]. Roughly, a monotone graph property has a sharp threshold unless it is close to a local property, such as the property of containing one of a few fixed small subgraphs. His theorem uses influences and Fourier analysis on the cube $\{0, 1\}^X$. It does not follow from the methods of this chapter.

## What the chapter did not cover

The chapter stated @prop:kkc-jkv, @prop:kkc-montgomery and @thm:kkc-alwz without proof, and it only named the later sunflower bounds and the theorem on selector processes.

The volume D7 Extremal Combinatorics continues the study of sunflowers and of set systems with forbidden patterns. The volume D18 Random Graphs treats the thresholds of $G(n, p)$ in detail, with the sharp threshold of Hamilton cycles and the phase transition.
