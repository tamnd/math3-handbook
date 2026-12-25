---
title: Summary
---

- The periodization $f_{\mathrm{per}}(x) = \sum_n f(x + n)$ of $f \in L^1(\mathbb{R})$ (@def:psum-periodization) has the Fourier coefficients $\hat f(k)$ (@prop:psum-periodization-coefficients). The heat kernel on the circle is a periodized Gaussian, so it is positive (@prop:psum-heat-positive).
- The Poisson summation formula $\sum_n f(n) = \sum_k \hat f(k)$ holds when $f$ is continuous and $f$ and $\hat f$ decay faster than $\frac{1}{|x|}$ by a power (@thm:psum-poisson). It gives $\sum_n \frac{1}{1 + n^2} = \pi \coth \pi$ (@prop:psum-coth), and it can fail without the decay (@ex:psum-failure).
- For a lattice $L$ with the dual lattice $L^*$ (@def:psum-lattice-dual), $\sum_{v \in L} f(v) = \frac{1}{\operatorname{vol}(L)} \sum_{w \in L^*} \hat f(w)$ (@thm:psum-lattice).
- The theta function satisfies $\vartheta(\frac1t) = \sqrt t \, \vartheta(t)$ (@thm:psum-theta), also with two complex variables (@prop:psum-theta-two). So at most seven terms compute it (@alg:psum-theta).
- The quadratic Gauss sum is $G(N) = \frac{(1 + i)(1 + i^{-N})}{2} \sqrt N$ (@prop:psum-gauss-sum).
- A function that is band-limited to $[-\frac W2, \frac W2]$ (@def:psum-band-limited) is the sum of $f(\frac nW) \operatorname{sinc}(Wx - n)$ (@thm:psum-sampling). A lower rate folds the frequencies $\xi + kW$ together (@cor:psum-aliasing).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $f_{\mathrm{per}}$ | the periodization of $f$, the sum of $f(x + n)$ over the integers $n$ | @sec:psum-periodization |
| $\operatorname{vol}(L)$ | the volume of a cell of a lattice $L$ | @sec:psum-formula |
| $L^*$ | the dual lattice of $L$, the vectors $w$ with $w \cdot v$ an integer for all $v$ in $L$ | @sec:psum-formula |
| $\vartheta(t)$ | the theta function, the sum of $e^{-\pi n^2 t}$ over the integers $n$ | @sec:psum-theta |
| $G(N)$ | the quadratic Gauss sum, the sum of $e^{2\pi i n^2/N}$ over $n \bmod N$ | @sec:psum-zeta |
| $\operatorname{sinc}(u)$ | the function $\sin(\pi u)/(\pi u)$, with the value 1 at 0 | @sec:psum-sampling |
