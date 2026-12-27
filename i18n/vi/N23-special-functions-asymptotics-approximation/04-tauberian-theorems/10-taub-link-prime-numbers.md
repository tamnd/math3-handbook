---
title: "Liên kết: các số nguyên tố"
source: content/N23-special-functions-asymptotics-approximation/04-tauberian-theorems/10-taub-link-prime-numbers.md
source_hash: "7f4aa277"
translator: agent
reviewed_by: ""
---

Mục này so sánh các chứng minh của chương với các phương pháp mà T3 dùng cho các số nguyên tố.

## Định lý số nguyên tố qua tích phân chu tuyến {#sec:taub-link-contour link=T3}

T3 chứng minh định lý số nguyên tố bằng định lý Tauber của Newman (@thm:anpt-newman) [@newman1980]. Định lý này nói về một hàm $f$ bị chặn trên $[0, \infty)$ và khả tích Riemann trên mỗi đoạn bị chặn. Nếu biến đổi Laplace $\int_0^\infty f(t) e^{-zt} \, dt$ của hàm này thác triển được thành một hàm chỉnh hình ở gần mỗi điểm của đường thẳng $\operatorname{Re} z = 0$ thì $\int_0^\infty f(t) \, dt$ hội tụ. Chứng minh là một tích phân chu tuyến. Với $a_n \ge 0$, từ đó ta được giá trị trung bình của $a_n$ (@thm:anpt-tauberian).

Các giả thiết khác nhau ở hai điểm.

| | T3, theo phương pháp Newman | chương này |
| --- | --- | --- |
| độ lớn của $\sum_{n \le x} a_n$ | cận $O(x)$ là một giả thiết | cận này suy ra từ các giả thiết khác |
| trên đường thẳng $\operatorname{Re} s = 1$ | $F(s) - \frac{c}{s - 1}$ chỉnh hình ở gần đường thẳng | $F(s) - \frac{c}{s - 1}$ liên tục đến tận đường thẳng |

T3 phát biểu định lý ở dạng thứ hai như một sự kiện không chứng minh (@thm:anpt-wiener-ikehara). Cuốn đó chứng minh trường hợp $F(s) - \frac{c}{s - 1}$ và đạo hàm của hàm này liên tục đến tận đường thẳng (@prop:anpt-ikehara-smooth). @cor:taub-ikehara-dirichlet của chương này là một chứng minh đầy đủ của sự kiện đó.

Đối với các số nguyên tố, cả hai phương pháp đều dùng được, vì $\zeta$ chỉnh hình ở gần đường thẳng và @lem:taub-chebyshev cho cận cần thiết. Điều kiện về các không điểm là không thể tránh. Nếu $\psi(x) \sim x$ thì $\zeta(1 + i\tau) \ne 0$ với mọi $\tau \ne 0$ thực (@prop:anpt-converse). Vậy định lý số nguyên tố và khẳng định rằng $\zeta$ không có không điểm nào trên đường thẳng $\operatorname{Re} s = 1$ là tương đương. T3 cũng có sự tương đương của các dạng cho $\pi$, $\psi$ và số nguyên tố thứ $n$ (@prop:anpt-equivalents), và một đẳng thức của Selberg dẫn đến một chứng minh không dùng số phức (@thm:anpt-selberg).

Để có một số hạng sai số, người ta lấy tích phân của $-\frac{\zeta'(s)}{\zeta(s)} \frac{x^s}{s}$ dọc theo một đường thẳng và dời đường thẳng này sang trái. Cực điểm tại 1 cho số hạng chính $x$, và các không điểm của $\zeta$ quyết định ta có thể dời đường thẳng xa đến đâu. Đây là chủ đề của chương về các miền không chứa không điểm trong T3, với các cận @eq:anzr-kadiri và @eq:anzr-vinogradov-korobov. Phương pháp này cần các cận của $\frac{\zeta'}{\zeta}$ ở gần đường thẳng, chứ không chỉ sự liên tục của hàm này. Đổi lại, phương pháp cho một tốc độ.

::: check chk:taub-link-prime-numbers
1. Trong định lý Newman, lấy $f(t) = e^{-t} \psi(e^t) - 1$. Khẳng định nào về $\psi$ nói rằng $\int_0^\infty f(t) \, dt$ hội tụ?
2. Giả sử $\zeta$ có một không điểm tại $1 + i\tau$. Bước nào trong chứng minh của @lem:taub-kernel-transform sẽ không còn đúng?
:::
