---
title: Erasures and the limits of unique decoding
---

Sometimes the receiver knows that a letter is bad, for example because an inner decoder reports a failure. Such an erasure costs only half as much as an error.

::: proposition prop:bwd-erasures (Errors and erasures)
Let a codeword of $\operatorname{RS}_q[n, k]$ be sent, let $s$ letters be erased, and let $e$ of the other letters be wrong. If $2e + s \le n - k$, then @alg:bwd-welch, applied to the $n - s$ letters that are left and their points, returns the message.
:::

::: proof
Without the erased positions the sent word is a codeword of $\operatorname{RS}_q[n - s, k]$ with the remaining points. We have $n - s \ge k + 2e \ge k$, so this is a Reed-Solomon code. The $n - s$ letters contain $e \le (n - s - k)/2$ errors, and @thm:bwd-welch applies.
:::

::: lean prop:bwd-erasures
:::

::: algorithm alg:bwd-erasures (Errors and erasures)
1. input: points, $k$, a word $y$ and the set of the erased positions
2. delete the erased positions from the points and from $y$; if fewer than $k$ letters are left, report a failure
3. run @alg:bwd-welch on the rest, and compute the $n$ values of the polynomial that it returns
:::

::: lean alg:bwd-erasures
:::

This agrees with the count for any code (@prop:chan-erasures). For $s = n - k$ no error is allowed, and the algorithm is interpolation through $k$ letters (@fig:bwd-erasures).

::: figure fig:bwd-erasures {fig=d5-bwd-erasures width=0.7}
The pairs of $s$ erasures and $e$ errors that a Reed-Solomon code with $n - k = 16$ corrects. They are the points on and below the line $2e + s = 16$.
:::

The shorter code is in general not cyclic. To keep the decoders with syndromes, one can use the syndromes of a GRS code (Section 8.3), or multiply $S$ by a polynomial for the erased locations (@exr:bwd-erasure-locator).

## BCH codes

The zeros of a BCH code over $\mathbb{F}_q$ lie in an extension field, and so do its syndromes.

::: proposition prop:bwd-bch-decode (Decoding BCH codes) {lean="none: rests on thm:bwd-pgz, thm:bwd-sugiyama and thm:bwd-massey"}
Let $C$ be the BCH code of length $n$ over $\mathbb{F}_q$ with the designed distance $\delta \ge 3$ and the start $b = 1$, let $\alpha$ be the element of order $n$ in its definition, and let $t = \lfloor (\delta - 1)/2 \rfloor$. If $y = c + e$ with $c \in C$ and $\operatorname{wt}(e) \le t$, then the decoders of Sections 8.4 to 8.6 find $e$ from $S_j = y(\alpha^j)$, $1 \le j \le 2t$.
:::

::: proof
Let $F$ be the extension field that contains $\alpha$. Since $2t \le \delta - 1$, the numbers $1, \dots, 2t$ lie in the defining set. So $c(\alpha^j) = 0$, and $S_j = e(\alpha^j) = \sum_l Y_l X_l^j$ with distinct $X_l = \alpha^{i_l} \in F$ and nonzero $Y_l \in \mathbb{F}_q$. Sections 8.3 to 8.6 used the code only through this formula, with $F$ as the field. So they give $\Lambda$, and Forney's formula gives the values.
:::

For $q = 2$ all error values are 1, so the zeros of $\Lambda$ are enough, and the evaluator is not needed. Also $S_{2j} = S_j^2$ (@prop:ffc-conjugate-spectrum), so only the syndromes with an odd index need to be computed.

::: example ex:bwd-bch (Three wrong bits)
The binary BCH code $[15, 5, 7]$ of @ex:rsb-fifteen has $t = 3$. Let $\alpha^4 = \alpha + 1$, and let the bits 2, 5 and 11 be wrong. The syndromes $S_1, \dots, S_6$ are $\alpha^6, \alpha^{12}, \alpha^8, \alpha^9, \alpha^{10}, \alpha$. Here $S_6 = S_3^2 = \alpha^{16} = \alpha$. The Berlekamp-Massey algorithm finds $L = 3$ and
$$ \Lambda = 1 + \alpha^6 x + \alpha^2 x^2 + \alpha^3 x^3 = (1 + \alpha^2 x)(1 + \alpha^5 x)(1 + \alpha^{11} x) . $$
:::

With more than $t$ errors a decoder can still produce letters. The program checks that they lie in $\mathbb{F}_q$ and that the new word has all zeros $\alpha^1, \dots, \alpha^{\delta - 1}$. If not, it reports a failure. For the 1365 patterns of 4 errors in @ex:bwd-bch it returns a wrong codeword 525 times and a failure 840 times.

## Beyond half the distance

With more than $(n - k)/2$ errors two codewords can be equally near to $y$. Chapter 13 returns a short list of all codewords within a larger radius, and starts from the equations of Section 8.2. Another way uses the reliability of each letter. Forney's generalized minimum distance decoding [@forney1966gmd] erases the least reliable letters and decodes, and repeats this with more erasures.

This chapter did not cover decoders with fewer than about $t^2$ operations, which use fast multiplication of polynomials. It did not cover circuits either.

::: check chk:bwd-erasures
1. How many errors does $\operatorname{RS}_{256}[255, 223]$ correct if 10 letters are erased?
2. A binary BCH code has $\delta = 6$. How many errors do the decoders correct, and how many syndromes do they use?
3. Where does the proof of @prop:bwd-erasures use $e$ and $s$ separately?
:::
