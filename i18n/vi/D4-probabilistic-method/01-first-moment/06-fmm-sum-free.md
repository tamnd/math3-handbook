---
title: Tập con không chứa tổng
source: content/D4-probabilistic-method/01-first-moment/06-fmm-sum-free.md
source_hash: "4c1f8263"
translator: agent
reviewed_by: ""
---

Một tập $A$ gồm các số nguyên là [[sum-free-set|không chứa tổng]] nếu không có $x, y \in A$ với $x + y \in A$, trong đó cho phép $x = y$. Ta dùng định nghĩa của D1 (@def:sum-free) cho mọi tập số nguyên. D1 đã dùng các tập không chứa tổng cho định lý Schur, định lý nói rằng các số $1, \dots, N$ không thể chia thành $r$ tập không chứa tổng khi $N$ đủ lớn (@thm:schur). Cho $n$ số nguyên khác không, chúng phải chứa một tập con không chứa tổng lớn đến mức nào?

Các số $1, \dots, n$ chứa tập không chứa tổng gồm các số lớn hơn $n/2$, khoảng một nửa số đó. Với một tập bất kỳ, một số nhân ngẫu nhiên đưa nó vào một khoảng không chứa tổng modulo một số nguyên tố.

## Một phần ba ở giữa

Cho $p = 3k + 2$ là một số nguyên tố, và cho $C = \{k + 1, \dots, 2k + 1\}$, một tập gồm $k + 1$ thặng dư modulo $p$. Tổng của hai phần tử của $C$ nằm giữa $2k + 2$ và $4k + 2$. Modulo $p$, các số $2k + 2, \dots, 3k + 1$ vẫn lớn hơn $2k + 1$, số $3k + 2$ trở thành $0$, và các số $3k + 3, \dots, 4k + 2$ trở thành $1, \dots, k$. Không số nào trong chúng thuộc $C$. Vậy $C$ không chứa tổng modulo $p$: không có $x, y \in C$ với $x + y \equiv z \pmod p$ cho một $z \in C$ nào đó.

Tập $C$ chứa $k + 1$ trong $3k + 1$ thặng dư khác không, nhiều hơn một phần ba một chút.

## Định lý

::: theorem thm:fmm-sum-free (Erdős) {lean="none: the proof embeds the set in `ℤ/p` for a prime `p ≡ 2 (mod 3)` and averages; the proof is long"}
Mọi tập $B$ gồm $n$ số nguyên khác không đều chứa một tập con không chứa tổng có nhiều hơn $n/3$ phần tử.
:::

::: proof
Trước hết ta tìm một số nguyên tố $p \equiv 2 \pmod 3$ với $p > |b|$ với mọi $b \in B$. Cho $M = \max_{b \in B} |b|$ và $N = 3 \cdot M! - 1$. Khi đó $N > 1$, và không số nguyên tố $q \le M$ nào chia hết $N$, vì $q$ chia hết $M!$. Ngoài ra $3$ không chia hết $N$. Nếu mọi ước nguyên tố của $N$ đều $\equiv 1 \pmod 3$, thì $N \equiv 1 \pmod 3$; nhưng $N \equiv 2 \pmod 3$. Vậy có một ước nguyên tố $p$ của $N$ với $p \equiv 2 \pmod 3$ và $p > M$. Viết $p = 3k + 2$, và cho $C$ là một phần ba ở giữa như trên.

Chọn $x$ ngẫu nhiên đều từ $\{1, \dots, p - 1\}$. Cố định $b \in B$. Vì $0 < |b| < p$, thặng dư của $b$ khác không, và $x \mapsto xb$ là một song ánh trên các thặng dư khác không modulo $p$. Vậy thặng dư của $xb$ phân phối đều trên chúng, và
$$
\mathbb{P}(xb \bmod p \in C) = \frac{k + 1}{3k + 1} > \frac13.
$$
Cho $A_x = \{b \in B : xb \bmod p \in C\}$. Theo @eq:fmm-mean-count,
$$
\mathbb{E}|A_x| = \sum_{b \in B} \mathbb{P}(xb \bmod p \in C) = n \, \frac{k + 1}{3k + 1} > \frac{n}{3},
$$
và theo @prop:dp-first-moment, có một $x$ với $|A_x| \ge \mathbb{E}|A_x| > n/3$.

Tập $A_x$ không chứa tổng. Nếu $b, b', b'' \in A_x$ có $b + b' = b''$, thì $xb + xb' \equiv xb'' \pmod p$, với cả ba thặng dư đều thuộc $C$. Điều này không thể xảy ra, vì $C$ không chứa tổng modulo $p$.
:::

@fig:fmm-sum-free cho thấy chứng minh hoạt động trên sáu số.

::: figure fig:fmm-sum-free {fig=d4-fmm-sum-free width=0.95}
Một số nhân ngẫu nhiên cho $B = \{2, 3, 5, 7, 11, 13\}$ với $p = 17 = 3 \cdot 5 + 2$ và một phần ba ở giữa $C = \{6, \dots, 11\}$. (a) Các thặng dư $2b$ modulo 17 trên một đường tròn, với $C$ là một cung tô đậm. Ba trong số chúng, $6$, $10$ và $9$, rơi vào $C$; chúng đến từ tập không chứa tổng $\{3, 5, 13\}$. (b) Số các $b \in B$ với $xb \bmod 17 \in C$ cho mỗi $x = 1, \dots, 16$. Giá trị trung bình theo $x$, nét đứt, là $6 \cdot 6/16 = 2.25$, nằm trên mức chấm chấm $n/3 = 2$.
:::

Chứng minh làm việc modulo $p$ và quay về các số nguyên ở cuối. Một hệ thức $b + b' = b''$ giữa các số nguyên vẫn còn đúng khi rút gọn modulo $p$, nhưng một hệ thức modulo $p$ không nhất thiết đến từ một hệ thức giữa các số nguyên. Số nguyên tố làm cho $x \mapsto xb$ là một song ánh trên các thặng dư khác không, để mỗi $b$ rơi vào $C$ với cùng một xác suất.

## Hằng số $1/3$

Bourgain đã cải thiện cận thành $(n + 2)/3$ bằng giải tích Fourier, nhưng hằng số $1/3$ không thể nâng lên.

::: remark rem:fmm-sum-free-sharp
Với mọi $\varepsilon > 0$ và mọi $n$ lớn, có một tập gồm $n$ số nguyên dương mà tập con không chứa tổng lớn nhất của nó có ít hơn $(1/3 + \varepsilon) n$ phần tử [@eberhard2014]. Vậy $1/3$ là hằng số tốt nhất trong @thm:fmm-sum-free.
:::

::: check chk:fmm-sum-free
1. Tìm một tập con không chứa tổng của $\{1, 2, 3, 4\}$ có nhiều hơn $4/3$ phần tử.
2. Vì sao $C = \{2, 3\}$ không chứa tổng modulo 5?
3. Trong @fig:fmm-sum-free, những số nào của $B$ rơi vào $C$ khi $x = 1$?
:::
