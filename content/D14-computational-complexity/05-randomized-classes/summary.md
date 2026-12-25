---
title: Summary
---

- If $AB \neq C$, then a uniform $r \in \{0, 1\}^n$ gives $A(Br) \neq Cr$ with probability at least $\frac12$ (@prop:bppr-freivalds).
- $\mathrm{ZPP} = \mathrm{RP} \cap \mathrm{coRP}$. These are also the sets that a machine without errors decides in polynomial expected time (@prop:bppr-zpp). $\mathrm{NP}$ and $\mathrm{BPP}$ are contained in $\mathrm{PP}$, and $\mathrm{PP} \subseteq \mathrm{PSPACE}$ (@prop:bppr-pp).
- Let $c, d \geq 1$. If the error on inputs of length $n \geq 2$ is at most $\frac12 - n^{-c}$, then the majority of $n^{2c + d}$ independent runs is wrong with probability less than $2^{-n^d}$ (@thm:bppr-amplification).
- $\mathrm{PIT} \in \mathrm{coRP}$: a random point and a random modulus find a nonzero polynomial (@thm:bppr-pit).
- $\mathrm{BPP} \subseteq \Sigma_2^p \cap \Pi_2^p$ (@thm:bppr-sigma-two). So $\mathrm{P} = \mathrm{NP}$ implies $\mathrm{BPP} = \mathrm{P}$ (@cor:bppr-p-np).
- In a $d$-regular graph with $n$ vertices, a walk of $t$ steps is at each vertex with a probability that differs from $\frac1n$ by at most $(\lambda(G)/d)^t$ (@lem:bppr-converge). If the graph is connected and has a loop, then $\lambda(G)/d \leq 1 - \frac{1}{dn^2}$ (@lem:bppr-walk-gap).
- $\mathrm{UPATH} \in \mathrm{RL}$ (@thm:bppr-walk), and $\mathrm{UPATH} \in \mathrm{L}$ by Reingold's theorem, which we did not prove (@thm:bppr-reingold).
- Let $G$ be $d$-regular with $n$ vertices and $\lambda = \lambda(G)$. Then $e(S, T)$ differs from $\frac{d |S| |T|}{n}$ by at most $\lambda \sqrt{|S| \, |T|}$ (@lem:bppr-mixing). If $0 < |S| \leq \frac n2$, then at least $\frac{d - \lambda}{2} |S|$ edges leave $S$ (@cor:bppr-edge-expansion).
- The Gabber-Galil graph $G_n$ is $8$-regular with $n^2$ vertices, and $\lambda(G_n) \leq 5 \sqrt 2$ for each $n \geq 1$ (@thm:bppr-gabber-galil). So for each $N \geq 1$ there is a $32$-regular graph with $N$ vertices and $\lambda \leq 24 + 5 \sqrt 2$, computable in time polynomial in $N$ (@cor:bppr-expander-every-size).
- A set in $\mathrm{BPP}$ or $\mathrm{PP}$ with a machine that tosses at most $c \log n + c$ coins, for an integer $c \geq 1$, is in $\mathrm{P}$ (@prop:bppr-log-coins).
- A test for $\mathrm{PIT}$ in $\mathrm{NTIME}(2^{n^\varepsilon})$ for each $\varepsilon > 0$ would give a lower bound for circuits that is not known (@thm:bppr-kabanets-impagliazzo).
- Let $G$ be connected and $d$-regular with $n \geq 2$ vertices and at least one loop, and let $0 < \varepsilon < \frac12$. Then $t_{\mathrm{mix}}(\varepsilon) \leq \bigl\lceil d n^2 \ln \frac{\sqrt n}{2 \varepsilon} \bigr\rceil$ (@prop:bppr-mixing-time).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Pr[M(x) \text{ accepts}]$ | the fraction of the coin words with which $M$ accepts $x$ | @sec:bppr-classes |
| $\mathrm{RP}$, $\mathrm{coRP}$ | the sets for which a machine with coins in polynomial time accepts each member with probability at least $\frac12$ and nothing else, and the complements of the sets in $\mathrm{RP}$ | @sec:bppr-classes |
| $\mathrm{BPP}$, $\mathrm{ZPP}$ | errors of at most $\frac13$, no errors but the answer "?" | @sec:bppr-classes |
| $\mathrm{PP}$ | the sets of the words that a machine with coins accepts in polynomial time with probability more than $\frac12$ | @sec:bppr-classes |
| $\mathrm{prBPP}$ | the promise problems with a machine as for $\mathrm{BPP}$ | @sec:bppr-amplify |
| $\mathrm{PIT}$ | the arithmetic circuits that compute the zero polynomial | @sec:bppr-identity |
| $S \oplus u$ | the words $r \oplus u$ for $r \in S$ | @sec:bppr-sigma-two |
| $\lambda(G)$ | the largest absolute value of an eigenvalue of $G$ other than the first | @sec:bppr-walks |
| $\mathrm{RL}$, $\mathrm{UPATH}$ | $\mathrm{RP}$ with logarithmic space, and the path problem in an undirected graph | @sec:bppr-walks |
| $e(S, T)$ | the number of edges from $S$ to $T$ | @sec:bppr-expanders |
| $G_n$ | the Gabber-Galil graph on the pairs modulo $n$ | @sec:bppr-gabber-galil |
