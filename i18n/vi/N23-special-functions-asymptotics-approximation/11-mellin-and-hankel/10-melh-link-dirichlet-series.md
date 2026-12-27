---
title: "Liên kết: chuỗi Dirichlet và các tổng"
source: content/N23-special-functions-asymptotics-approximation/11-mellin-and-hankel/10-melh-link-dirichlet-series.md
source_hash: "64f23efa"
translator: agent
reviewed_by: ""
---

Lý thuyết số giải tích đọc ra độ lớn của một tổng $\sum_{n \le x} a_n$ từ các cực điểm của chuỗi $\sum a_n n^{-s}$. Ta so sánh cách đọc ấy với các tổng điều hòa của chương này.

## Công thức Perron như một phép nghịch đảo {#sec:melh-link-perron link=T3}

Cho $a_n \in \mathbb{C}$, và giả sử $\Lambda(s) = \sum_{n \ge 1} a_n n^{-s}$ hội tụ tuyệt đối với $\operatorname{Re} s = c > 0$. Gọi $g$ là hàm chỉ thị của $(0, 1)$, nên $g^*(s) = \frac1s$ với $\operatorname{Re} s > 0$. Tổng điều hòa là
$$ G(u) = \sum_{n=1}^\infty a_n \, g(nu) = \sum_{n < 1/u} a_n , \qquad G^*(s) = \frac{\Lambda(s)}{s} , $$ {#eq:melh-cutoff-sum}
theo @thm:melh-harmonic. Với $x = \frac1u$, công thức của @thm:melh-inversion sẽ có dạng
$$ \sum_{n < x} a_n = \frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} \Lambda(s) \, \frac{x^s}{s} \, ds . $$ {#eq:melh-perron}
Đây là [[perron-formula|công thức Perron]]. Nhưng $G$ có các bước nhảy, và $\frac{1}{s}$ không khả tích trên đường thẳng, nên không thể áp dụng @thm:melh-inversion. Công thức cần ba thay đổi, mà T3 chứng minh bằng nhân của @lem:anxf-perron-kernel. Tích phân là giới hạn của các tích phân từ $c - iT$ đến $c + iT$. Nếu $x$ là số nguyên thì số hạng cuối cùng được tính với thừa số $\frac12$. Và với $T$ hữu hạn, có một sai số với một cận tường minh (@thm:anxf-perron).

| | chương này | lý thuyết số |
| --- | --- | --- |
| trọng số | $g(nu)$ với $g$ trơn | $n < x$ |
| biến đổi của trọng số | giảm nhanh trên các đường thẳng đứng | $\frac1s$ |
| phép nghịch đảo | hội tụ tuyệt đối | giới hạn khi $T \to \infty$ |
| tham số | $u \to 0+$ | $x = \frac1u \to \infty$ |

*Trọng số trơn.* Cách thông thường để tránh sự giảm chậm là thay $g$ bằng một hàm trơn $w$ có giá compact. T3 có phát biểu riêng về [[mellin-inversion-holomorphic|phép nghịch đảo của biến đổi Mellin]] cho những hàm $w$ như vậy, với $w$ thuộc lớp $C^2$ (@prop:anxf-mellin-inversion). Ở đó biến đổi giảm như $|s|^{-2}$. @thm:melh-inversion đòi hỏi ít hơn, cụ thể là một hàm liên tục có biến đổi khả tích. Hai định nghĩa của biến đổi trùng nhau. Tổng $\sum a_n w(\frac nx)$ là tổng điều hòa của $w$ tại $u = \frac1x$.

*Các cực điểm.* Cho $a_n = d(n)$, nên $\Lambda = \zeta^2$. Cực điểm kép của $\zeta(s)^2 \, \frac{x^s}{s}$ tại $s = 1$ có thặng dư $x \ln x + (2\gamma - 1) x$, đó là số hạng chính của $\sum_{n \le x} d(n)$. Với trọng số $e^{-n/x}$ thay cho phép cắt, thặng dư là $x \ln x + \gamma x$, theo @prop:melh-divisors. Các số hạng thứ nhất trùng nhau. Các số hạng thứ hai thì không, vì $\Gamma(s)$ và $\frac1s$ có đạo hàm khác nhau tại $s = 1$.

Cho $a_n$ là hàm von Mangoldt, hàm này bằng $\ln p$ nếu $n$ là một lũy thừa $p^k$ của một số nguyên tố $p$ với $k \ge 1$, và bằng 0 trong các trường hợp khác. Chuỗi Dirichlet của hàm này là $-\frac{\zeta'(s)}{\zeta(s)}$. Chuỗi ấy, sau khi thác triển, có một cực điểm tại mỗi không điểm $\rho$ của $\zeta$. Khi đường thẳng dời về bên trái, mỗi không điểm cho một số hạng $-\frac{x^\rho}{\rho}$. Có vô hạn không điểm trong dải $0 < \operatorname{Re} s < 1$. Tổng theo các không điểm này chỉ hội tụ có điều kiện, và ta cần các đường ngang không đến gần các không điểm. Đối với tổng nhị phân của @ex:melh-binary, ta đã chọn trực tiếp những đường như vậy. Trong T3, việc chọn này là một phần của chứng minh.

Không phần nào về sau phụ thuộc vào mục này.

::: check chk:melh-link-dirichlet-series
1. Dùng @eq:melh-perron một cách hình thức với $a_n = 1$ và $c > 1$. Các cực điểm tại $s = 1$ và $s = 0$ cho những số hạng nào, và trung bình của sai số trên một chu kỳ là gì?
2. Đặt $g(x) = 1 - x$ với $0 < x < 1$ và $g(x) = 0$ với $x \ge 1$. Tính $g^*$. Có thể áp dụng @thm:melh-inversion cho $\sum_n a_n g(nu)$ không, nếu $\Lambda$ hội tụ tuyệt đối trên đường thẳng ấy?
:::
