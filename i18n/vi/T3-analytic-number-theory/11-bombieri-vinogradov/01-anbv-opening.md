---
title: "Giả thuyết trên trung bình"
source: content/T3-analytic-number-theory/11-bombieri-vinogradov/01-anbv-opening.md
source_hash: "f761224b"
translator: agent
reviewed_by: ""
---

Ta bắt đầu với $x = 100$. Có 25 số nguyên tố không vượt quá 100, và $\operatorname{li}(100) = 29.08$.

| $q$ | Số các số nguyên tố trong các lớp nguyên tố cùng nhau với $q$ | $\frac{\operatorname{li}(100)}{\varphi(q)}$ | Sai số lớn nhất |
| --- | --- | --- | --- |
| 1 | 25 | 29.08 | 4.08 |
| 2 | 24 | 29.08 | 5.08 |
| 3 | 11, 13 | 14.54 | 3.54 |
| 4 | 11, 13 | 14.54 | 3.54 |
| 5 | 5, 7, 7, 5 | 7.27 | 2.27 |

Các sai số lớn nhất của năm môđun này có tổng là 18.51. Tổng này bằng phần lớn của 25 số nguyên tố, nên $x = 100$ còn quá nhỏ để cho thấy điều gì.

## Cùng bảng đó cho một triệu

Bây giờ cho $x = 10^6$. Với mỗi $q \le Q$, ta lấy sai số lớn nhất trên các lớp, rồi cộng các số này lại.

| $Q$ | Tổng của các sai số lớn nhất với $q \le Q$ | Tỉ lệ so với $\pi(x) = 78498$ |
| --- | --- | --- |
| 10 | 875 | 1.1 phần trăm |
| 100 | 4612 | 5.9 phần trăm |
| 316 | 11237 | 14.3 phần trăm |
| 1000 | 27510 | 35.0 phần trăm |

Một nghìn môđun cộng lại có sai số bằng khoảng một phần ba số các số nguyên tố.

Các mốc trong @fig:anbv-opening có một lý do. Sai số trong một lớp là một trung bình theo $\varphi(q)$ đặc trưng, và dưới giả thuyết, một đặc trưng đóng góp khoảng $\frac{\sqrt x}{\varphi(q)}$. Với $q > 90$, mọi chấm đều nằm phía trên các mốc, vì đóng góp của nhiều đặc trưng cộng dồn lại. Nếu chúng cộng lại như các số ngẫu nhiên, thì sai số trong một lớp có độ lớn không quá khoảng $\sqrt{\pi(x) / \varphi(q)}$. Số này là 44 với $q = 100$.

## Một môđun và nhiều môđun

Với $y \ge 1$ và $\gcd(a, q) = 1$, đặt
$$ E(y; q, a) = \psi(y; q, a) - \frac{y}{\varphi(q)} , \qquad E^*(x, q) = \max_{1 \le y \le x} \ \max_{\gcd(a, q) = 1} |E(y; q, a)| . $$ {#eq:anbv-error}
Ở đây $y$ là số thực, và giá trị lớn nhất theo $y$ có nghĩa là cận trên nhỏ nhất. Ta cho lũy thừa nguyên tố $p^j$ trọng số $\log p$, như trong Chương 8, vì $\psi$ hợp với các đặc trưng. Mục 11.5 trở lại với $\pi$.

Ta biết gì về $E^*(x, q)$ với một môđun? Định lý Siegel-Walfisz cho một cận tốt, nhưng chỉ với $q \le (\log x)^A$. Với $x = 10^{20}$ và $A = 2$, miền này kết thúc ở $q = 2120$, còn $\sqrt x$ là $10^{10}$. Giả thuyết Riemann tổng quát cho $E(y; q, a) = O(\sqrt y \log^2 y)$ với mọi $q \le y$ (@cor:anxf-grh-progressions). Với $q > y$, một lớp chứa nhiều nhất một số $n \le y$, và $\frac{y}{\varphi(q)} \le \frac{q}{\varphi(q)} = O(\log 2q)$. Khi đó
$$ \sum_{q \le Q} E^*(x, q) = O\big( Q \sqrt x \, \log^2 x \big) \qquad (1 \le Q \le x, \ x \ge 2) . $$ {#eq:anbv-under-grh}
Tổng này nhỏ hơn $\frac{x}{(\log x)^A}$ với $Q$ tới $\sqrt x$ chia cho một lũy thừa của $\log x$.

**Mục tiêu** là kết luận cuối này mà không cần giả thuyết. Với mỗi $A > 0$, ta tìm một $B$ sao cho
$$ \sum_{q \le Q} E^*(x, q) = O_A\Big( \frac{x}{(\log x)^A} \Big) \qquad \text{với } Q = \frac{\sqrt x}{(\log x)^B} . $$ {#eq:anbv-goal}
Khi đó một môđun $q$ riêng lẻ gần $Q$ vẫn có thể có sai số lớn, nhưng chỉ ít môđun có thể như vậy.

## Ai chỉ cần tổng này?

Số $d$ là ước của $p - 1$ thường xuyên đến mức nào? Với $p \le x$, câu trả lời là $\pi(x; d, 1)$. Vậy một câu hỏi về mọi ước của mọi số $p - 1$ dẫn tới tổng của $\pi(x; d, 1)$ theo $d$, và các sai số với các $d$ khác nhau được cộng lại (Mục 11.7). Một cái sàng cho các số $p + 2$ loại các bội của nhiều số $d$, và sai số của nó cũng là một tổng theo $d$.

::: check chk:anbv-opening
1. Tìm sai số lớn nhất với $x = 100$ và $q = 6$.
2. Đặt $e(a) = \pi(x; q, a) - \frac{\operatorname{li}(x)}{\varphi(q)}$. Chứng tỏ rằng các số $e(a)$ trên các lớp nguyên tố cùng nhau với $q$ có tổng bằng $\pi(x) - \operatorname{li}(x) - \#\{ p \le x : p \mid q \}$.
:::
