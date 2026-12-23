---
title: "Một câu hỏi về một điểm"
source: content/T3-analytic-number-theory/05-primes-in-progressions/02-anpr-reduction.md
source_hash: "ba92c3d3"
translator: agent
reviewed_by: ""
---

Gọi $\chi$ là đặc trưng modulo 5 với $\chi(2) = i$. Bốn đặc trưng modulo 5 là $\chi_0$, $\chi$, $\chi_5 = \chi^2$ và $\bar\chi$. Hàm $\frac14 ( \chi_0 - i \chi - \chi_5 + i \bar\chi )$ bằng 1 với $n \equiv 2$ và bằng 0 với mọi $n$ khác. Vậy tổng của $p^{-s}$ theo các số nguyên tố $p \equiv 2 \pmod 5$ là một tổ hợp của bốn tổng $\sum_p \chi(p) p^{-s}$. Bây giờ ta so sánh một tổng như vậy với $\log L(s, \chi)$.

## Lôgarit

Một số phức có nhiều lôgarit. Vì thế ta không lấy lôgarit của giá trị $L(s, \chi)$, mà định nghĩa một lôgarit bằng một chuỗi.

::: lemma lem:anpr-log-l (Lôgarit của một hàm L)
Cho $\chi$ là một đặc trưng modulo $q$ và $\sigma > 1$. Đặt
$$ \log L(s, \chi) = \sum_p \sum_{k = 1}^\infty \frac{\chi(p)^k}{k \, p^{ks}} . $$ {#eq:anpr-log-l}

1. Chuỗi kép hội tụ tuyệt đối, và $e^{\log L(s, \chi)} = L(s, \chi)$.
2. Ta có $\log L(s, \chi) = \sum_p \chi(p) p^{-s} + R(s, \chi)$ với $|R(s, \chi)| \le \frac12$.
:::

::: proof
Tổng các giá trị tuyệt đối không vượt quá $\sum_p \sum_k p^{-k\sigma} \le \sum_{n \ge 2} n^{-\sigma}$, vì các số $p^k$ khác nhau từng đôi một. Tổng này hữu hạn. Với một số nguyên tố, đặt $z = \chi(p) p^{-s}$. Khi đó $|z| < 1$ và $e^{\sum_k z^k / k} = \frac{1}{1 - z}$. Hàm mũ liên tục, nên $e^{\log L(s, \chi)}$ là giới hạn của các tích của $(1 - \chi(p) p^{-s})^{-1}$ theo các số nguyên tố $p \le y$. Theo @prop:anch-l-basic, giới hạn này là $L(s, \chi)$.

Với phần 2, tổng các số hạng có $k \ge 2$ thỏa mãn
$$ |R(s, \chi)| \le \sum_p \sum_{k \ge 2} \frac{1}{2 p^k} = \frac12 \sum_p \frac{1}{p (p - 1)} \le \frac12 \sum_{n \ge 2} \frac{1}{n (n - 1)} = \frac12 . $$
:::

Bảng sau cho các phần thực ứng với những đặc trưng modulo 5, và @fig:anpr-log-l vẽ các đường cong. Các giá trị với $\bar\chi$ là liên hợp của các giá trị với $\chi$.

| $s$ | $\log\frac{1}{s - 1}$ | $\log L(s, \chi_0)$ | $\operatorname{Re} \log L(s, \chi)$ | $\log L(s, \chi_5)$ |
| --- | --- | --- | --- | --- |
| $1.1$ | $2.303$ | $2.173$ | $-0.103$ | $-0.765$ |
| $1.01$ | $4.605$ | $4.392$ | $-0.117$ | $-0.835$ |
| $1.001$ | $6.908$ | $6.686$ | $-0.118$ | $-0.842$ |

Chỉ có cột của $\chi_0$ tăng lên. Cột này chỉ khác $\log \frac{1}{s - 1}$ một lượng bị chặn.

::: figure fig:anpr-log-l {fig=t3-anpr-log-l width=0.85}
Phần thực của $\log L(s, \chi)$ với các đặc trưng modulo 5 và $1 < s \le 2$. Đường cong của $\chi_0$ (nét liền) tiến tới vô cực tại $s = 1$. Các đường cong của $\chi$ và $\bar\chi$ (nét đứt, cùng một phần thực) và của $\chi_5$ (chấm chấm) có giới hạn hữu hạn.
:::

## Phép rút gọn

::: proposition prop:anpr-reduction (Mọi thứ phụ thuộc vào điểm 1)
Cho $q \ge 1$, và giả sử $L(1, \chi) \ne 0$ với mọi đặc trưng $\chi \ne \chi_0$ modulo $q$. Khi đó với $\gcd(a, q) = 1$ và $1 < s \le 2$
$$ \sum_{p \equiv a \, (q)} \frac{1}{p^s} = \frac{1}{\varphi(q)} \log \frac{1}{s - 1} + O_q(1) . $$ {#eq:anpr-reduction}
Vậy lớp $a$ modulo $q$ chứa vô hạn số nguyên tố.
:::

::: proof
Theo @eq:anch-class-sum với $c_p = p^{-s}$ và theo phần 2 của @lem:anpr-log-l
$$ \sum_{p \equiv a \, (q)} \frac{1}{p^s} = \frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \sum_p \frac{\chi(p)}{p^s} = \frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \log L(s, \chi) + R , \qquad |R| \le \frac12 . $$

*Đặc trưng chính.* Ở đây $L(s, \chi_0) = \zeta(s) \prod_{p \mid q} (1 - p^{-s})$ là số dương, nên lôgarit @eq:anpr-log-l của nó là lôgarit thực. Hàm $(s - 1)\, \zeta(s)$ liên tục và dương trên $[1, 2]$, với giá trị 1 tại $s = 1$. Tích hữu hạn nằm giữa $\frac{\varphi(q)}{q}$ và 1. Vậy $\log L(s, \chi_0) = \log \frac{1}{s - 1} + O_q(1)$, và $\overline{\chi_0(a)} = 1$.

*Các đặc trưng khác.* Xét $\chi \ne \chi_0$. Theo @prop:anch-l-basic, $L(s, \chi)$ chỉnh hình với $\sigma > 0$ và khác không với $s > 1$. Theo giả thiết, hàm này cũng khác không tại $s = 1$. Vậy thương $\frac{L'(s, \chi)}{L(s, \chi)}$ liên tục trên $[1, 2]$ và bị chặn trên đó. Với $1 \le s \le 2$, đặt $G(s) = \log L(2, \chi) - \int_s^2 \frac{L'(u, \chi)}{L(u, \chi)} \, du$. Khi đó $e^{-G(s)} L(s, \chi)$ có đạo hàm bằng 0, và có giá trị 1 tại $s = 2$. Vậy $e^{G(s)} = L(s, \chi)$. Với $1 < s \le 2$, hiệu $\log L(s, \chi) - G(s)$ là một hàm liên tục với giá trị trong $2\pi i\, \mathbb{Z}$, và bằng 0 tại $s = 2$. Vậy hiệu này bằng 0 khắp nơi, và $\log L(s, \chi) = G(s)$ bị chặn với $1 < s \le 2$. Điều này chứng minh @eq:anpr-reduction.

Nếu lớp chỉ có hữu hạn số nguyên tố, thì vế trái bị chặn khi $s \to 1$. Nhưng vế phải tiến tới vô cực.
:::

Vậy định lý Dirichlet là một câu hỏi về $\varphi(q) - 1$ số. Không có thừa số nào trong tích Euler của $L(1, \chi)$ bằng 0. Nhưng tích này không hội tụ tuyệt đối tại $s = 1$, và một tích của các thừa số khác không vẫn có thể tiến tới 0.

::: check chk:anpr-reduction
1. Viết hàm bằng 1 với $n \equiv 1 \pmod 4$ và bằng 0 với $n$ khác qua hai đặc trưng modulo 4.
2. Trong @lem:anpr-log-l, vì sao cận $\frac12$ không phụ thuộc vào $q$?
3. Chứng minh của @prop:anpr-reduction dùng điều kiện $L(1, \chi)$ khác không ở đâu?
:::
