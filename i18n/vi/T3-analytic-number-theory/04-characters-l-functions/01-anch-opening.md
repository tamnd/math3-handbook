---
title: "Hai lớp modulo 4"
source: content/T3-analytic-number-theory/04-characters-l-functions/01-anch-opening.md
source_hash: "0d8d33ff"
translator: agent
reviewed_by: ""
---

| $x$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
|---|---|---|---|---|---|
| số nguyên tố dạng $4k + 1$ không vượt quá $x$ | 11 | 80 | 609 | 4 783 | 39 175 |
| số nguyên tố dạng $4k + 3$ không vượt quá $x$ | 13 | 87 | 619 | 4 808 | 39 322 |

Để so sánh hai lớp, ta đặt
$$ \chi(n) = \begin{cases} 1 & \text{nếu } n = 4k + 1 , \\ -1 & \text{nếu } n = 4k + 3 , \\ 0 & \text{nếu } n \text{ chẵn.} \end{cases} $$
Khi đó $\sum_{p \le x} \chi(p)$ bằng số thứ nhất trong bảng trừ số thứ hai.

## Vì sao hàm này tốt

Hàm này có chu kỳ $4$, và nó nhân tính hoàn toàn: $\chi(mn) = \chi(m) \chi(n)$ với mọi $m$ và $n$. Chẳng hạn, tích của hai số dạng $4k + 3$ có dạng $4k + 1$. Vậy @thm:ands-euler-product áp dụng được, và với $s > 1$
$$ L(s) = 1 - \frac{1}{3^s} + \frac{1}{5^s} - \frac{1}{7^s} + \cdots = \prod_{p = 4k + 1} \frac{1}{1 - p^{-s}} \prod_{p = 4k + 3} \frac{1}{1 + p^{-s}} . $$ {#eq:anch-l-four}
Với $|z| \le \frac12$ ta có $|\log(1 - z) + z| \le |z|^2$, nên
$$ \log L(s) = \sum_{p = 4k + 1} \frac{1}{p^s} - \sum_{p = 4k + 3} \frac{1}{p^s} + r(s) , \qquad |r(s)| \le \sum_p \frac{1}{p^2} < 1 . $$ {#eq:anch-log-l-four}

::: example ex:anch-two-classes (Cả hai lớp đều vô hạn)
Cho $s$ giảm về $1$. Chuỗi trong @eq:anch-l-four đan dấu và có các số hạng giảm dần, nên $\frac23 = 1 - \frac13 < L(s) < 1$ với mọi $s > 1$. Do đó $\log L(s)$ bị chặn, và hiệu của hai tổng trong @eq:anch-log-l-four cũng bị chặn. Nhưng tổng của hai tổng đó là $\sum_{p > 2} p^{-s}$. Nó tiến tới vô cực, vì $\sum_p \frac1p$ phân kỳ. Vậy cả hai tổng đều tiến tới vô cực, và mỗi lớp chứa vô hạn số nguyên tố.
:::

Đây là chứng minh của Dirichlet với $q = 4$. Điều duy nhất cần biết về $L$ là ở gần $s = 1$, giá trị của hàm này không gần $0$.

## Làm như vậy với một môđun khác

Lấy $q = 5$. Ta tìm các hàm $\chi$ có chu kỳ $5$ với $\chi(mn) = \chi(m) \chi(n)$, bằng $0$ tại $5$ và khác $0$ tại $1, 2, 3, 4$. Chọn $\chi(2) = z$. Khi đó $\chi(4) = z^2$. Vì $8 = 5 + 3$, ta có $\chi(3) = z^3$, và từ $16 = 15 + 1$ ta được $\chi(1) = z^4$. Nhưng $\chi(1) = \chi(1)^2$, nên $\chi(1) = 1$ và $z^4 = 1$. Có bốn cách chọn, $z = 1, i, -1, -i$:

| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---|---|---|---|---|
| $z = 1$ | $1$ | $1$ | $1$ | $1$ | $0$ |
| $z = i$ | $1$ | $i$ | $-i$ | $-1$ | $0$ |
| $z = -1$ | $1$ | $-1$ | $-1$ | $1$ | $0$ |
| $z = -i$ | $1$ | $-i$ | $i$ | $-1$ | $0$ |

Lấy trung bình của bốn hàng với các trọng số $1, -i, -1, i$, là các liên hợp của các số $z$. Tại $n = 2$, kết quả là $\frac14(1 + 1 + 1 + 1) = 1$. Tại $n = 1$, kết quả là $\frac14(1 - i - 1 + i) = 0$, và tại $3$, $4$, $5$ nó cũng bằng $0$. Vậy lớp của $2$ là một trung bình của các hàm nhân tính với giá trị phức. Có bao nhiêu hàm như vậy modulo $q$, và có phải mỗi lớp đều là một trung bình của chúng không?

::: check chk:anch-opening
1. Tìm mọi hàm loại này modulo $3$.
2. Những trọng số nào tách ra lớp của $4$ modulo $5$?
:::
