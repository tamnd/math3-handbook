---
title: What is known
---

This section states sharper results without proof. Each statement gives its model and its hypotheses. In all of them $m = n$ balls go into $n$ bins and $n$ tends to infinity, and $d \ge 2$ is fixed except in the paragraph on one choice. "With high probability" means with probability $1 - o(1)$, unless a rate is given.

*More choices.* Let each ball choose $d$ bins as in @def:bins-two-choices and go into the least loaded of them. The proof of @thm:bins-two-choices works with $(\nu_i/n)^d$ in place of $(\nu_i/n)^2$. Then the layers satisfy $\beta_{i+1} = e\beta_i^d/n^{d-1}$, the ratio $e\beta_i/n$ is raised to the power $d$ at each step, and the number of steps is $\log_d\log n + O(1)$. Azar, Broder, Karlin and Upfal [@azaretal1999] proved the upper bound $\ln\ln n/\ln d + O(1)$ and a matching lower bound. In the form of [@mitzenmacherupfal2017], in the chapter on balanced allocations, the two statements read as follows. When ties are broken at random, the maximum load is at most $\ln\ln n/\ln d + O(1)$ with probability $1 - o(1/n)$, and it is at least $\ln\ln n/\ln d - O(1)$ with probability $1 - o(1/n)$. The proof of the upper bound does not use the tie rule, as in @thm:bins-two-choices, so the upper bound holds for every tie rule of @def:bins-two-choices. So the gain from $d = 2$ to larger $d$ is only a constant factor in $\ln\ln n$, while the gain from $d = 1$ to $d = 2$ is exponential. @exr:bins-abku-lower proves the lower bound for $d = 2$.

*The greedy rule is optimal among uniform rules.* Call a rule uniform if the $d$ choices of each ball are independent and uniform over all $n$ bins, as in @def:bins-two-choices. The rule may place each ball into any one of its chosen bins, perhaps not into the least loaded one. Azar, Broder, Karlin and Upfal proved that the rule of the least loaded bin is the best uniform rule in a strong sense. For every $z$, the probability that the maximum load exceeds $z$ is smallest for this rule [@mitzenmacherrichasitaraman2001, Section 2.2]. So for every uniform rule the maximum load is at least $\ln\ln n/\ln d - O(1)$ with high probability. With uniform choices, the tie rule changes nothing in the order $\ln\ln n/\ln d$.

*Choices that are not uniform.* The next rule and its analysis are due to Vöcking [@vocking2003]; see [@mitzenmacherrichasitaraman2001, Section 3.1.1]. Divide the $n$ bins into $d$ groups of $n/d$ bins each (assume $d$ divides $n$), numbered from left to right. Each ball makes its $i$-th choice uniformly from the group $i$, independently, and goes into a chosen bin with the least load. If several chosen bins have the least load, the ball goes into the leftmost of them. This is the rule Always-Go-Left. Each single choice of a ball is not uniform over all $n$ bins, so the result above does not apply. With this rule the maximum load is

$$ \frac{\ln\ln n}{d \ln \varphi_d} + O(1) $$ {#eq:bins-vocking}

with high probability. Here $\varphi_d$ is the unique root in $(1, 2)$ of $x^d = 1 + x + \dots + x^{d-1}$, the growth rate of the Fibonacci numbers of order $d$. For $d = 2$ it is the golden ratio. The table compares $d\ln\varphi_d$ with $\ln d$; a larger number gives a smaller load.

| $d$ | $\varphi_d$ | $d \ln \varphi_d$ | $\ln d$ |
| --- | --- | --- | --- |
| $2$ | $1.618034$ | $0.962424$ | $0.693147$ |
| $3$ | $1.839287$ | $1.828134$ | $1.098612$ |
| $4$ | $1.927562$ | $2.625024$ | $1.386294$ |

For $d = 2$ the gain over @thm:bins-two-choices is the factor $0.693147/0.962424 = 0.72$ in the leading term. In @sec:bins-two-choices, the run with halves and ties to the left that follows @ex:bins-million had the maximum load $3$, against $4$ for the run with two uniform choices in that example. Vöcking also proved a matching lower bound, in the form that the survey [@mitzenmacherrichasitaraman2001, Section 3.1.1] states, with the hypotheses of the model made explicit. Suppose that all balls use the same probability law on $\{1, \dots, n\}^d$, and that each ball chooses its $d$ bins by this law, independently of the other balls. Suppose also that each ball goes into one of its chosen bins by an arbitrary rule, which may depend on the current loads. Then the maximum load is at least $\ln\ln n/(d\ln\varphi_d) - O(1)$ with high probability. So Always-Go-Left is the best rule with $d$ choices up to an additive constant.

*One choice, exactly.* Raab and Steger [@raabsteger1998, Theorem 1] found the maximum load $M$ of @def:bins-model to the second term. For $m = n$ and $\alpha > 0$ let

$$ k_\alpha = \frac{\ln n}{\ln\ln n}\Bigl(1 + \alpha\,\frac{\ln\ln\ln n}{\ln\ln n}\Bigr) . $$ {#eq:bins-raab-steger}

Then $\mathbb{P}(M > k_\alpha) = o(1)$ for each $\alpha > 1$, and $\mathbb{P}(M > k_\alpha) = 1 - o(1)$ for each $\alpha$ with $0 < \alpha < 1$. So $M = (1 + o(1))\ln n/\ln\ln n$ with high probability, and the bounds of @sec:bins-max-load and @sec:bins-poisson have the right leading term up to the constant $3$. The same paper gives formulas of this kind for other ranges of $m$, up to $m$ much larger than $n\ln n$.

*What comes next.* In practice the balls are keys, and the bins are chosen by hash functions and not by true random choices. Chapter 3 asks how much randomness the hash functions need. It studies universal families of hash functions, and it uses two choices again in cuckoo hashing, where each key has two places in two tables and may move between them.
