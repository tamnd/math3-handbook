---
title: Tóm tắt
source: content/D2-combinatorics/04-q-analogues/summary.md
source_hash: "112c8649"
translator: agent
reviewed_by: ""
---

- Một $q$-tương tự là một biểu thức theo $q$ cho một số cổ điển tại $q = 1$. $q$-số nguyên là $[n]_q = 1 + q + \dots + q^{n-1}$, và $q$-giai thừa $[n]_q! = [1]_q [2]_q \cdots [n]_q$ là đa thức nghịch thế của $S_n$.
- Hệ số nhị thức Gauss $\binom{n}{k}_q = [n]_q!/([k]_q! \, [n - k]_q!)$ đếm các từ của $W(n, k)$ theo số nghịch thế của chúng. Vậy nó là một đa thức với hệ số nguyên không âm.
- Nó thỏa mãn hai quy tắc $q$-Pascal $\binom{n}{k}_q = \binom{n-1}{k-1}_q + q^k \binom{n-1}{k}_q = \binom{n-1}{k}_q + q^{n-k} \binom{n-1}{k-1}_q$, và các hệ số của nó đối xứng và đơn đỉnh.
- Một từ là một đường đi trong một hộp, và các nghịch thế của nó là các ô phía trên đường đi. Vậy $\binom{n}{k}_q$ đếm các phân hoạch trong hộp $(n - k) \times k$ theo kích thước của chúng, và giới hạn của nó là $1/(q)_k$.
- Đẳng thức $q$-Vandermonde cắt một từ làm hai, và các nghịch thế cắt ngang cho lũy thừa của $q$.
- Trên trường $\mathbb{F}_p$, số ma trận khả nghịch $n \times n$ là $p^{\binom{n}{2}} (p - 1)^n [n]_p!$, và số không gian con số chiều $k$ của $\mathbb{F}_p^n$ là $\binom{n}{k}_p$.
- Các dạng bậc thang rút gọn với các cột trụ cố định có $p^{|\lambda|}$ phần tử, với $\lambda$ là phân hoạch của các cột trụ. Điều này chia các không gian con thành các ô, mỗi ô ứng với một phân hoạch trong hộp.
- Định lý $q$-nhị thức: $\prod_{i<n} (1 + q^i x) = \sum_k q^{\binom{k}{2}} \binom{n}{k}_q x^k$. Các giới hạn của nó là hai tích của Euler, đếm các phân hoạch theo số phần.
- Số xích tối đại các không gian con của $\mathbb{F}_p^n$ là $[n]_p!$, như số cách sắp thứ tự của $[n]$ là $n!$. Hệ số $q$-đa thức đếm các xích với các bước cho trước.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $[n]_q$ | $q$-số nguyên $1 + q + \dots + q^{n - 1}$ | @sec:qan-integers |
| $[n]_q!$ | $q$-giai thừa $[1]_q [2]_q \cdots [n]_q$ | @sec:qan-integers |
| $\binom{n}{k}_q$ | hệ số nhị thức Gauss | @sec:qan-gaussian-binomial |
| $\binom{n}{k_1, \dots, k_r}_q$ | hệ số $q$-đa thức | @sec:qan-chains |
