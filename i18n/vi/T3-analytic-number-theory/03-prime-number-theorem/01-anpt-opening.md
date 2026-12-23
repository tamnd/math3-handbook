---
title: "Bảng số của Gauss"
source: content/T3-analytic-number-theory/03-prime-number-theorem/01-anpt-opening.md
source_hash: "f2d205cf"
translator: agent
reviewed_by: ""
---

Ở gần $10^5$, các số nguyên tố dày đến đâu? Hãy đếm chúng trong khoảng $(100\,000, 110\,000]$: có 861 số. Vậy ở đó cứ khoảng $11.6$ số thì có một số nguyên tố, và $\log 10^5 = 11.51$. Gauss đã đếm như vậy từ các bảng số nguyên tố. Ông lấy $\frac{1}{\log t}$ làm mật độ của các số nguyên tố tại $t$, rồi cộng dồn mật độ đó.

::: definition def:anpt-li (Tích phân lôgarit)
Với $x \ge 2$, **tích phân lôgarit** là
$$ \operatorname{li}(x) = \int_2^x \frac{dt}{\log t} . $$ {#eq:anpt-li}
:::

::: pitfall pit:anpt-two-li
Một số cuốn sách và nhiều chương trình bắt đầu tích phân từ 0. Hàm dưới dấu tích phân không bị chặn ở gần $t = 1$, nên họ bỏ đi một khoảng $(1 - \varepsilon, 1 + \varepsilon)$ rồi cho $\varepsilon \to 0$. Giá trị của họ lớn hơn giá trị của chúng ta một hằng số $1.0452$ với mọi $x \ge 2$. Điều này không làm thay đổi giới hạn nào, nhưng làm thay đổi một bảng số.
:::

## Bảng số

| $x$ | $\pi(x)$ | $\frac{x}{\log x}$ | $\operatorname{li}(x)$ | $\pi(x) - \frac{x}{\log x}$ | $\pi(x) - \operatorname{li}(x)$ |
| --- | --- | --- | --- | --- | --- |
| $10$ | 4 | 4.3 | 5.1 | $-0.3$ | $-1.1$ |
| $10^2$ | 25 | 21.7 | 29.1 | 3.3 | $-4.1$ |
| $10^3$ | 168 | 144.8 | 176.6 | 23.2 | $-8.6$ |
| $10^4$ | 1 229 | 1 085.7 | 1 245.1 | 143.3 | $-16.1$ |
| $10^5$ | 9 592 | 8 685.9 | 9 628.8 | 906.1 | $-36.8$ |
| $10^6$ | 78 498 | 72 382.4 | 78 626.5 | 6 115.6 | $-128.5$ |

Tại $10^6$, giá trị $\frac{x}{\log x}$ sai 6116, còn tích phân sai 129. Lý do là trong $\frac{x}{\log x}$, mọi $t \le x$ đều nhận mật độ $\frac{1}{\log x}$ của đầu bên phải, nhưng những $t$ nhỏ hơn có mật độ lớn hơn.

Sai số thứ nhất tăng từ dòng này sang dòng khác, và tại $10^6$ nó bằng khoảng 8 phần trăm của $\pi(x)$. Vậy $\pi(x) \sim \frac{x}{\log x}$ có còn đúng không? Hãy nhìn các thương trong @fig:anpt-ratio.

::: figure fig:anpt-ratio {fig=t3-anpt-ratio width=0.95}
Các thương $\frac{\pi(x) \log x}{x}$ (nét liền) và $\frac{\pi(x)}{\operatorname{li}(x)}$ (nét đứt) với $10 \le x \le 10^6$. Trục ngang theo thang lôgarit.
:::

Thương thứ nhất đạt giá trị lớn nhất $1.2551$ tại $x = 113$, và tại $10^6$ nó vẫn bằng $1.0845$. Tại đó thương thứ hai là $0.9984$. Cả hai có thể tiến tới 1, trong đó thương thứ nhất tiến chậm. Một bảng số không chứng minh được một giới hạn.

## Điều cần chứng minh

Các cận Chebyshev cho ta cấp độ lớn. Theo @thm:cheb-bounds, có các hằng số $0 < c < C$ sao cho $c \le \frac{\pi(x) \log x}{x} \le C$ với $x \ge 2$. Chebyshev có các hằng số gần 1: với $x$ lớn, $0.92129 < \frac{\psi(x)}{x} < 1.10555$ (@rem:cheb-chebyshev-constants). Nhưng các cận loại này, dù tốt đến đâu, cũng không nói rằng có giới hạn. Hàm $A(x) = x + \frac{x}{10} \sin(\log x)$ tăng, và $\frac{A(x)}{x}$ nằm giữa $0.9$ và $1.1$. Nhưng thương này dao động mãi.

Vậy ta phải chứng tỏ rằng $\frac{\psi(x)}{x}$ không dao động. Một dao động dạng $\frac{x}{10} \sin(\log x)$ sẽ đến từ một số hạng $x^{1 + i}$. Trong @sec:anpt-line ta thấy rằng một số hạng như vậy ứng với một không điểm của $\zeta(s)$ trên đường $\sigma = 1$, và không có không điểm nào như vậy.

::: check chk:anpt-opening
1. Dùng mật độ $\frac{1}{\log t}$ để dự đoán số các số nguyên tố nằm giữa $10^8$ và $10^8 + 1000$.
2. Trong hai xấp xỉ của $\pi(x)$, xấp xỉ nào tốt hơn tại $x = 10$? Thứ tự thay đổi ở dòng nào của bảng?
3. Một người bạn nói rằng $\pi(x) \log x / x$ lớn hơn 1 tại mỗi lũy thừa của 10 từ 100 đến $10^6$, nên giới hạn của nó lớn hơn 1. Sai ở đâu?
:::
