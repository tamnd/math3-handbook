---
title: Encoding by division
---

The product $m(x) g(x)$ encodes a message $m$ but hides it. Division gives a codeword that contains the message.

## The message at the end

::: proposition prop:cycc-encoding (Encoding by division)
Let $C$ be a cyclic code of length $n$ and dimension $k \ge 1$ with the generator polynomial $g$ of degree $r = n - k$. Let $m = m_0 + \dots + m_{k-1} x^{k-1}$ be a message. Then
$$ c(x) = x^r m(x) - \bigl( x^r m(x) \bmod g(x) \bigr) $$
is the only codeword whose last $k$ letters are $m_0, \dots, m_{k-1}$.
:::

::: proof
Let $\rho = x^r m \bmod g$ (@thm:pring-division). Then $g$ divides $x^r m - \rho$, whose degree is less than $n$, so $c$ is a codeword. The polynomial $\rho$ is 0 or has degree less than $r$. So the positions $r, \dots, n - 1$ hold the message. The difference of two codewords with the same last $k$ letters has degree less than $r$ or is 0. Since $g$ divides it, it is 0.
:::

::: lean prop:cycc-encoding
:::

::: example ex:cycc-encode (A message of four bits)
Let $g = 1 + x + x^3$ and let the message be $1011$, so $m = 1 + x^2 + x^3$. Modulo $g$ we have $x^3 = 1 + x$, $x^5 = 1 + x + x^2$ and $x^6 = 1 + x^2$. So $x^3 m = x^3 + x^5 + x^6$ has the remainder 1, and the codeword is $1001011$.
:::

## The register

A [[linear-feedback-shift-register|linear feedback shift register]] that also reads the message computes the remainder. Its state is a polynomial $s$ of degree less than $r$.

::: algorithm alg:cycc-encode (Encoding with a shift register)
1. input: a monic $g$ of degree $r \ge 1$ that divides $x^n - 1$, and the message $m_0, \dots, m_{k-1}$ with $k = n - r$
2. $s_j \leftarrow 0$ for $j = 0, \dots, r - 1$
3. for $i = k - 1, \dots, 0$:
4. | $t \leftarrow m_i + s_{r-1}$
5. | $s_j \leftarrow s_{j-1} - t g_j$ for $j = r - 1, \dots, 1$, and $s_0 \leftarrow - t g_0$
6. return the codeword $(-s_0, \dots, -s_{r-1}, m_0, \dots, m_{k-1})$
:::

After the step $i$ the state is the remainder of $x^r (m_i + m_{i+1} x + \dots + m_{k-1} x^{k-1-i})$ modulo $g$. The next step replaces the sum $P$ by $xP + m_i$. Modulo $g$, with $x^r P \equiv s$,
$$ x^r (xP + m_i) \equiv x s + m_i x^r = s_0 x + \dots + s_{r-2} x^{r-1} + (s_{r-1} + m_i) x^r , $$
and $x^r \equiv - (g_0 + \dots + g_{r-1} x^{r-1})$. This is the rule of lines 4 and 5, so the algorithm is correct.

The function `Encode` in `examples/D5/cyclic` does the same. For $q = 2$ the circuit has $r$ cells and at most $r$ gates for XOR, and it takes one step for each message bit (@fig:cycc-encoder). With input 0 it is the register of A5 (@def:ffld-lfsr).

::: figure fig:cycc-encoder {fig=d5-cycc-encoder width=0.95}
The register for $g = 1 + x + x^3$ (left), and its states for the message $1011$ of @ex:cycc-encode (right). The bits enter from $m_3$ down to $m_0$. The last state $100$ gives the check bits.
:::

## The syndrome is a remainder

Let $1 \le r = \deg g$. The words $y$ with $y \bmod g = 0$ are the codewords, by @thm:cycc-generator. The map $y \mapsto y \bmod g$ is linear and onto the polynomials of degree less than $r$. In coordinates it is $y \mapsto H y^{\mathsf T}$, where column $i$ of $H$ holds the coefficients of $x^i \bmod g$. The first $r$ columns form the identity matrix, so $H$ is a parity check matrix, and $y \bmod g$ is the [[syndrome]] of $y$ (@def:lcod-syndrome).

So the receiver finds the syndrome by a division too. For $g = 1 + x + x^3$ the matrix $H$ is that of @eq:cycc-seven-h.

## Bursts of errors

A scratch on a disk changes letters that are close together.

::: definition def:cycc-burst (Burst of errors)
Let $e \ne 0$ be a word of length $n$, with its positions on a circle. The length of $e$ as a **burst of errors** is the least $b$ such that some $b$ consecutive positions $i, i + 1, \dots, i + b - 1$, read modulo $n$, contain all nonzero letters of $e$.
:::

::: lean def:cycc-burst
:::

When the positions pass from $n - 1$ to 0, we also call it a cyclic burst (@fig:cycc-burst).

::: figure fig:cycc-burst {fig=d5-cycc-burst width=0.6}
A word of length 15 with nonzero letters at the positions 13, 14 and 2. It is a burst of length 5, on the positions 13, 14, 0, 1, 2. The binary code with $g = 1 + x + x^4$ detects every burst of length at most 4.
:::

::: proposition prop:cycc-burst (Cyclic codes detect bursts) {lean="none: needs the cyclic shifts that move a burst to the front together with the degree of the generator polynomial; the proof is long"}
Let $C$ be a cyclic $[n, k]_q$ code. No nonzero codeword is a burst of length at most $n - k$. So $C$ detects every burst of errors of length at most $n - k$. If $1 \le k < n$, some codeword is a burst of length $n - k + 1$.
:::

::: proof
Let $e$ be a burst of length $b \le n - k$ that starts at position $i$. In $R_n$ we have $e = x^i f(x)$ for a polynomial $f \ne 0$ of degree at most $b - 1$. The class of $x$ is a unit, because $x \cdot x^{n-1} = 1$. If $e \in C$, then $f = x^{-i} e \in C$, and $g$ divides $f$ by @thm:cycc-generator. But $\deg f \le n - k - 1 < \deg g$, and $f \ne 0$. This is a contradiction. So $e \notin C$.

If $c \in C$ is sent, the received word $c + e$ is then not in $C$, and the receiver sees the error.

For $1 \le k < n$ the word $g$ has all its nonzero letters at the positions $0, \dots, n - k$. So its length as a burst is at most $n - k + 1$, and by the first part it is exactly this.
:::

How often is a longer burst missed? Let $r = n - k \ge 1$ and $k \ge 1$. Fix $r + 1$ consecutive positions, and look at the words with nonzero letters only there and at both ends. There are $(q - 1)^2 q^{r-1}$ of them. The codewords among them are the $q - 1$ multiples of one shift of $g$. So the missed fraction is $1/((q - 1) q^{r-1})$. For $q = 2$ and $r = 32$ this is $2^{-31}$.

## Cyclic redundancy checks

Networks, disks and file formats append $r$ check bits to a block, computed as the remainder of a division by a fixed $g$ of degree $r$. This is a cyclic redundancy check, or CRC. If $x$ has order $n$ modulo $g$, then the correct blocks of $L \le n$ letters form a cyclic code of length $n$, shortened at $n - L$ positions (@def:hgol-shortened). For $g(0) \ne 0$ and any $L$, $g$ does not divide $x^i f$ with $f \ne 0$ and $\deg f < r$. So every burst of length at most $r$ that does not pass the end is detected.

::: example ex:cycc-crc (A check with 32 bits)
The protocol iSCSI for disks on a network uses a $g$ of degree 32 with the coefficients $\texttt{11EDC6F41}$ in base 16, the highest power first. The test `TestCRC` shows that $x + 1$ divides $g$ and that $x$ has order $2^{31} - 1$ modulo $g$. So every odd number of errors is detected. In a block of at most $2^{31} - 1$ bits two errors are detected, since $g$ does not divide $x^i + x^j$.
:::

In practice the register often starts from a value other than 0, and the check bits are inverted. For a fixed length this adds one fixed word to all codewords, so the same errors are detected.

::: check chk:cycc-encoding
1. Encode the message $0001$ with $g = 1 + x + x^3$.
2. The word $1111011$ arrives, and $g = 1 + x + x^3$. Find its syndrome and the single error that explains it.
3. The word $e$ of length 7 has nonzero letters exactly at 0 and 3. What is its length as a burst?
:::
