---
title: Summary
---

- A recursion tree has a node for each call, and the cost of a recurrence is the sum of its levels (@def:dac-recursion-tree). Merge sort counts the inversions of a sequence in $O(n \log n)$ steps (@prop:dac-inversions).
- The closest pair of $n$ points in the plane takes $O(n \log n)$ steps (@thm:dac-closest-pair). The combine step tests each point of the strip of width $2\delta$ against at most seven others (@prop:dac-strip).
- Let $\sum_i a_i b_i^p = 1$. If $g$ has polynomial growth, then $T(x) = \sum_i a_i T(b_i x) + g(x)$ gives $T(x) = \Theta(x^p (1 + \int_1^x g(u) u^{-p-1} \, du))$ (@thm:dac-akra-bazzi). The median of medians takes $\Theta(n)$ steps, and the master theorem is the case of one part.
- Karatsuba's method makes $3^k = n^{\log_2 3}$ digit products for $n = 2^k$ (@thm:dac-karatsuba). Toom's method reaches $n^{\log_3 5}$, and the transform leads to $O(n \log n)$ bit operations.
- A polynomial of degree less than $n$ is fixed by its values at $n$ points (@prop:dac-interpolation), and products by values cost $O(n)$.
- The squares of the $n$-th roots of unity are the $(n/2)$-th roots (@lem:dac-halving). The FFT computes the transform in $O(n \log n)$ operations (@thm:dac-fft), its inverse is a transform with $\omega^{-1}$ (@prop:dac-inverse-transform), and so polynomials multiply in $O(n \log n)$ operations (@thm:dac-convolution). Modulo $998244353$ with the root 3, the same algorithm multiplies exactly.
