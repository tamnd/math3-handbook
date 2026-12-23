---
title: "Đặc trưng"
source: content/T3-analytic-number-theory/10-large-sieve/05-anls-characters.md
source_hash: "ef49b3e2"
translator: agent
reviewed_by: ""
---

Các điểm $\frac aq$ thuộc về các lớp modulo $q$, và các đặc trưng cũng vậy. Một tổng Gauss chuyển bất đẳng thức từ phía này sang phía kia.

## Từ phân số tới đặc trưng

::: theorem thm:anls-multiplicative (Sàng lớn cho đặc trưng)
Với mọi số nguyên $Q \ge 1$ và mọi số phức $a_n$ ta có
$$ \sum_{q \le Q} \frac q{\varphi(q)} {\sum_{\chi \bmod q}}^{\!\!*} \, \Big| \sum_{n = M + 1}^{M + N} a_n \chi(n) \Big|^2 \le (N + Q^2) \sum_{n = M + 1}^{M + N} |a_n|^2 . $$ {#eq:anls-multiplicative}
:::

Đây là **sàng lớn cho đặc trưng**. Với $q = 1$, đặc trưng duy nhất là $\chi = 1$. Đặc trưng này là nguyên thủy, và số hạng của nó là $|\sum a_n|^2$. Với $q = 2$ thì không có đặc trưng nguyên thủy nào.

::: proof
Cho $\chi$ là một đặc trưng nguyên thủy modulo $q$, và $g(\overline\chi)$ là tổng Gauss. Theo @eq:anch-chi-expansion ta có
$$ \chi(n) = \frac1{g(\overline\chi)} \sum_{a \bmod q} \overline\chi(a) \, e\Big(\frac{an}q\Big) \quad\text{với mọi số nguyên } n . $$
Đẳng thức này cũng đúng với $\gcd(n, q) > 1$, khi cả hai vế bằng 0. Ở đây ta cần $\chi$ là nguyên thủy. Nhân với $a_n$ rồi lấy tổng:
$$ \sum_n a_n \chi(n) = \frac1{g(\overline\chi)} \sum_{a \bmod q} \overline\chi(a) \, S\Big(\frac aq\Big) . $$
Vì $|g(\overline\chi)|^2 = q$ (@thm:anch-gauss-sum), suy ra
$$ q \, {\sum_{\chi \bmod q}}^{\!\!*} \, \Big| \sum_n a_n \chi(n) \Big|^2 \le \sum_{\chi \bmod q} \Big| \sum_{a \bmod q} \overline\chi(a) \, S\Big(\frac aq\Big) \Big|^2 = \varphi(q) {\sum_{a \bmod q}}^{\!\!*} \, \Big| S\Big(\frac aq\Big) \Big|^2 . $$
Ở giữa, ta đã thêm các số hạng của những đặc trưng khác, và các số hạng này không âm. Bước cuối nhân bình phương ra và dùng tính trực giao của mọi đặc trưng modulo $q$ (@thm:anch-orthogonality). Chia cho $\varphi(q)$, lấy tổng theo $q \le Q$, và dùng @cor:anls-farey.
:::

::: example
Lấy $Q = 3$, $N = 3$ và $a_n = 1$. Các đặc trưng nguyên thủy là 1 và $\chi_3$, với $\sum \chi_3(n) = 1 - 1 + 0 = 0$. Vế trái là $3^2 = 9$. Với $a_1 = 1$, $a_2 = -1$, $a_3 = 0$, vế trái là $\frac32 \cdot 2^2 = 6$. Các vế phải là 36 và 24.
:::

## Bất đẳng thức nói gì

Số các đặc trưng nguyên thủy có môđun không vượt quá $Q$ vào khoảng một hằng số nhân với $Q^2$. Nếu $N \le Q^2$, thì định lý nói rằng trung bình của $\big|\sum a_n \chi(n)\big|^2$ không vượt quá một hằng số nhân với $\sum |a_n|^2$. Đây là độ lớn của một tổng với các dấu ngẫu nhiên. Với $a_n = \Lambda(n)$ và một đặc trưng riêng lẻ, ta chỉ biết một cận như vậy khi giả thiết giả thuyết Riemann tổng quát, sai khác các lôgarit. Khi $Q$ nhỏ hơn $\sqrt N$ nhiều, định lý quá yếu cho các số nguyên tố, và Chương 11 cần dạng song tuyến tính của Mục 10.8.

Bất đẳng thức này sai nếu lấy mọi đặc trưng cùng một lúc. Lấy $a_n = 1$ với $K$ số nguyên tố trong $(\sqrt N, N]$ và $a_n = 0$ trong trường hợp còn lại, và $Q = \sqrt N$. Mỗi đặc trưng chính modulo $q \le Q$ cho số hạng $K^2$, nên tổng cộng chúng cho ít nhất $QK^2$. Vế phải của @eq:anls-multiplicative là $2NK$. Số này nhỏ hơn khi $N$ lớn, vì $K$ vào khoảng $\frac N{\log N}$. Với một môđun $q$ và mọi đặc trưng của nó thì có một bất đẳng thức khác (@exr:anls-one-modulus).

::: check chk:anls-characters
1. Hãy viết vế trái của @eq:anls-multiplicative với $Q = 4$.
2. Chứng minh hỏng ở đâu với một đặc trưng chính modulo $q > 1$?
:::
