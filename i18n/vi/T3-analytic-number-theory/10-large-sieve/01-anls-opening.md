---
title: "Nhiều tổng cùng một lúc"
source: content/T3-analytic-number-theory/10-large-sieve/01-anls-opening.md
source_hash: "36b15aa5"
translator: agent
reviewed_by: ""
---

Cho $M$ là một số nguyên, $N \ge 1$, và cho $a_n$ là các số phức với $M < n \le M + N$. Trong chương này
$$ S(\alpha) = \sum_{n = M + 1}^{M + N} a_n \, e(n\alpha) . $$ {#eq:anls-sum}
Hàm $S$ có chu kỳ 1, nên $\alpha$ là một điểm trên một đường tròn có độ dài 1.

## Một điểm, mọi điểm, một vài điểm

Với một điểm, bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz) cho
$$ |S(\alpha)|^2 \le N \sum_n |a_n|^2 , $$ {#eq:anls-trivial}
với dấu bằng khi $a_n = e(-n\alpha)$. Với trung bình trên mọi điểm, ta nhân ra. Tích phân của $e((n - m)\alpha)$ trên $[0, 1]$ bằng 1 khi $n = m$ và bằng 0 trong trường hợp còn lại, nên
$$ \int_0^1 |S(\alpha)|^2 \, d\alpha = \sum_n |a_n|^2 . $$ {#eq:anls-parseval}
So với giá trị lớn nhất có thể có, trung bình này nhỏ hơn $N$ lần. Bây giờ hãy lấy $R$ điểm $\alpha_1, \dots, \alpha_R$. Ta tìm số nhỏ nhất $\Delta$ sao cho
$$ \sum_{r = 1}^R |S(\alpha_r)|^2 \le \Delta \sum_{n = M + 1}^{M + N} |a_n|^2 \quad\text{với mọi } a_n . $$ {#eq:anls-ls}
Một bất đẳng thức có dạng này là một **bất đẳng thức sàng lớn**. Cận tầm thường là $\Delta \le RN$.

::: example
Lấy $N = 4$ và các điểm $0$ và $\frac12$. Đặt $u = a_2 + a_4$ và $v = a_1 + a_3$. Khi đó $S(0) = u + v$ và $S(\frac12) = u - v$, và
$$ |S(0)|^2 + |S(\tfrac12)|^2 = 2|u|^2 + 2|v|^2 \le 4 \sum_n |a_n|^2 . $$
Hằng số tốt nhất là 4, còn hằng số tầm thường là 8.
:::

## Một trăm số hạng và 32 điểm

Bảng sau lấy 32 phân số của @fig:anls-opening và năm dãy với $N = 100$. Cột cuối là thương của $\sum_r |S(\alpha_r)|^2$ chia cho $\sum_n |a_n|^2$.

| Các hệ số $a_n$ với $1 \le n \le 100$ | $\sum_n \lvert a_n \rvert^2$ | Thương |
| --- | --- | --- |
| $a_n = 1$ | 100 | 100.40 |
| $a_n = \Lambda(n)$ | 321.49 | 82.68 |
| $a_n = 1$ khi $n$ là số nguyên tố, 0 trong trường hợp còn lại | 25 | 78.32 |
| $a_n = 1$ khi $n$ là số chính phương, 0 trong trường hợp còn lại | 10 | 62.00 |
| các dấu ngẫu nhiên $a_n = \pm 1$ | 100 | 33.92 |

Cận tầm thường cho thương là $32 \cdot 100 = 3200$. Hằng số tốt nhất cho các điểm này là 137.05 (Mục 10.9), và định lý của Mục 10.3 cho 189.

Đây là một lý do cho một cận cỡ này. Một tổng với $N$ số hạng thay đổi ít khi $\alpha$ dịch đi một đoạn nhỏ hơn $\frac1N$ nhiều. Vậy một giá trị lớn tại $\alpha_r$ làm cho $|S|^2$ lớn trên một khoảng có độ dài khoảng $\frac1N$ quanh $\alpha_r$. Nếu các khoảng này rời nhau, thì @eq:anls-parseval gợi ý rằng $\Delta$ vào khoảng $N$. Nếu các điểm có khoảng cách $\delta < \frac1N$, thì chỉ các khoảng có độ dài $\delta$ là rời nhau, và điều này gợi ý rằng $\Delta$ vào khoảng $\frac1\delta$. Kết quả là $\Delta = N + \frac1\delta$ luôn luôn đủ.

## Vì sao đó là một cái sàng?

Cho $\mathcal Z$ là một tập số nguyên trong khoảng $(M, M + N]$, và đặt $a_n = 1$ khi $n \in \mathcal Z$ và $a_n = 0$ trong trường hợp còn lại. Khi đó cả $S(0)$ và $\sum |a_n|^2$ đều là số phần tử $Z$. Nếu mọi phần tử của $\mathcal Z$ đều lẻ, thì $S(\frac12) = -Z$. Cũng như vậy, một tập bỏ trống một lớp modulo $p$ có $|S(\frac ap)| \ge \frac{Z}{p - 1}$ với một $a$ nào đó nguyên tố cùng nhau với $p$. Nếu nhiều số nguyên tố cùng đóng góp, thì @eq:anls-ls nói rằng $Z^2$ nhân với một số lớn thì không vượt quá $\Delta Z$. Vậy $Z$ nhỏ.

Linnik tìm ra điều này vào năm 1941 [@linnik1941]. Cái sàng của ông là *lớn* vì nó có thể loại nhiều lớp modulo mỗi số nguyên tố, chẳng hạn một nửa số lớp.

::: check chk:anls-opening
1. Cho $N = 2$ và lấy các điểm $0$ và $\frac12$. Hãy tìm hằng số tốt nhất $\Delta$.
2. Hãy lấy $N$ điểm $\frac rN$ với $1 \le r \le N$. Hãy chứng tỏ rằng $\sum_r |S(\frac rN)|^2 = N \sum_n |a_n|^2$.
:::
