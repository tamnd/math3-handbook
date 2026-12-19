---
title: Chuỗi hàm
source: content/N6-measure/06-convergence-theorems/07-mct-series.md
source_hash: "19d06d88"
translator: agent
reviewed_by: ""
---

@prop:mct-series tích phân một chuỗi các hàm không âm từng số hạng, không cần điều kiện nào. Với một chuỗi có các số hạng mang cả hai dấu, hội tụ bị trội cho cùng quy tắc đó dưới một điều kiện.

::: corollary cor:mct-series-signed
Cho $g_1, g_2, \dots$ đo được với $\sum_k \int |g_k| \, d\mu < \infty$. Khi đó chuỗi $\sum_k g_k(x)$ hội tụ tuyệt đối với hầu hết $x$, tổng của nó khả tích, và
$$ \int \sum_{k=1}^{\infty} g_k \, d\mu = \sum_{k=1}^{\infty} \int g_k \, d\mu . $$
:::

::: proof
Cho $G = \sum_k |g_k|$. Theo @prop:mct-series, $\int G = \sum_k \int |g_k| < \infty$, nên $G$ khả tích và hữu hạn hầu khắp nơi (@prop:lint-finite-ae). Ở nơi $G(x) < \infty$, chuỗi hội tụ tuyệt đối. Các tổng riêng $\sum_{k \le n} g_k$ của nó có hàm bao $G$, nên @thm:mct-dominated cho phép ta đổi chỗ giới hạn và tích phân.
:::

## Giấc mơ của sinh viên năm hai

Một sinh viên nghĩ rằng $(a + b)^n = a^n + b^n$ là mắc lỗi. Một tổng trông giống cùng lỗi đó lại thực sự đúng:
$$ \int_0^1 x^{-x} \, dx = \sum_{n=1}^{\infty} n^{-n} = 1 + \frac14 + \frac1{27} + \frac1{256} + \cdots . $$
Nó được gọi là giấc mơ của sinh viên năm hai. @fig:mct-sophomore cho thấy cả hai vế.

::: figure fig:mct-sophomore {fig=n6-mct-sophomore width=0.95}
Trái: đồ thị của $x^{-x}$ trên $(0, 1]$. Nó bắt đầu tại $1$, đạt cực đại $e^{1/e} \approx 1.44$ tại $x = \frac1e$, và trở về $1$. Diện tích dưới nó là $1.29129$. Phải: các tổng riêng của $\sum_n n^{-n}$, cách diện tích này không quá $2 \cdot 10^{-6}$ sau sáu số hạng.
:::

::: proposition prop:mct-sophomore
$$ \int_0^1 x^{-x} \, dx = \sum_{n=1}^{\infty} \frac{1}{n^n} \approx 1.2912859971 . $$ {#eq:mct-sophomore}
:::

::: proof
Trên $(0, 1]$, $x^{-x} = e^{-x \ln x}$, và $-x \ln x \ge 0$. Chuỗi hàm mũ cho
$$ x^{-x} = \sum_{k=0}^{\infty} \frac{(-x \ln x)^k}{k!} , $$
một chuỗi các hàm liên tục không âm. Vậy @prop:mct-series cho
$$ \int_0^1 x^{-x} \, dx = \sum_{k=0}^{\infty} \frac{1}{k!} \int_0^1 (-x \ln x)^k \, dx . $$
Đặt $x = e^{-u}$, với $u$ đi từ $\infty$ về $0$ và $dx = -e^{-u} \, du$. Khi đó $-x \ln x = u e^{-u}$, và các tích phân là các tích phân Riemann suy rộng của các hàm liên tục không âm, nên chúng trùng với các tích phân Lebesgue (@thm:lint-improper). Với $v = (k + 1) u$ và hàm gamma,
$$ \int_0^1 (-x \ln x)^k \, dx = \int_0^\infty u^k e^{-(k + 1) u} \, du = \frac{\Gamma(k + 1)}{(k + 1)^{k + 1}} = \frac{k!}{(k + 1)^{k + 1}} . $$
Vậy tổng là $\sum_{k \ge 0} (k + 1)^{-(k + 1)} = \sum_{n \ge 1} n^{-n}$.
:::

Chuỗi hội tụ nhanh. Với $n > N$ ta có $n^{-n} \le (N + 1)^{-n}$, nên phần đuôi sau $N$ số hạng không vượt quá một tổng cấp số nhân:
$$ \sum_{n > N} \frac{1}{n^n} \le \sum_{n > N} \frac{1}{(N + 1)^n} = \frac{1}{N (N + 1)^N} . $$ {#eq:mct-sophomore-tail}

::: algorithm alg:mct-sophomore (Hai vế của giấc mơ của sinh viên năm hai)
1. cho số số hạng $N$ và số dải $M$
2. đặt $S = \sum_{n=1}^{N} n^{-n}$ và $T = \frac{1}{N (N + 1)^N}$
3. đặt $h = \frac1M$ và $Q = h \sum_{i=0}^{M - 1} x_i^{-x_i}$ với các trung điểm $x_i = (i + \frac12) h$
4. trả về $S$, chặn $T$ của $\sum_n n^{-n} - S$, và tổng trung điểm $Q$
:::

Các tổng riêng với $N = 1, \dots, 6$ là $1$, $1.25$, $1.287037$, $1.290943$, $1.291263$ và $1.291285$. Với $N = 12$ chặn $T$ nhỏ hơn $10^{-14}$. Các tổng trung điểm chậm hơn: sai số của chúng với $M = 10, 100, 1000$ xấp xỉ $2.0 \cdot 10^{-3}$, $2.9 \cdot 10^{-5}$ và $3.8 \cdot 10^{-7}$. Đạo hàm của $x^{-x}$ có một kỳ dị lôgarit tại $0$, nên sai số giảm khoảng $70$ lần với mỗi lần $M$ tăng $10$ lần, chứ không phải $100$ lần. Gói Go `limits` chạy các bước này, và các phép kiểm thử của nó kiểm tra cả hai vế với $1.2912859970626636$.

## Bổ đề thứ nhất của Borel và Cantelli

Tích phân một chuỗi các hàm chỉ thị cho một chứng minh ngắn của một kết quả của P1 (@thm:borel-cantelli-first). Với các tập $A_1, A_2, \dots$, tập $\limsup_n A_n$ là tập các điểm nằm trong vô hạn tập $A_n$.

::: proposition prop:mct-borel-cantelli
Cho $A_1, A_2, \dots \in \mathcal{A}$ với $\sum_n \mu(A_n) < \infty$. Khi đó $\mu(\limsup_n A_n) = 0$: hầu hết mọi điểm chỉ nằm trong hữu hạn tập $A_n$.
:::

::: proof
Cho $C = \sum_n \mathbf{1}_{A_n}$. Khi đó $C(x)$ đếm các tập $A_n$ chứa $x$, và $\limsup_n A_n = \{C = \infty\}$. Theo @prop:mct-series, $\int C \, d\mu = \sum_n \mu(A_n) < \infty$. Vậy $C < \infty$ hầu khắp nơi, theo @prop:lint-finite-ae.
:::

Chứng minh cho nhiều hơn những gì P1 đã cho: tích phân của số đếm, $\int C \, d\mu$, bằng $\sum_n \mu(A_n)$. Với một xác suất, đó là số trung bình các tập chứa một điểm. @fig:mct-borel-cantelli cho thấy số đếm với hai dãy cung đặt nối đuôi nhau quanh đường tròn $[0, 1)$.

::: figure fig:mct-borel-cantelli {fig=n6-mct-borel-cantelli width=0.95}
Số đếm $C_K(x) = \sum_{n \le K} \mathbf{1}_{A_n}(x)$ với $K = 5, 20, 60$, cho các cung $A_n$ đặt nối đuôi nhau quanh $[0, 1)$, cung đầu tiên bắt đầu từ $0$. Trái: các cung có độ dài $\frac{1}{n^2}$. Tổng độ dài của chúng là $\frac{\pi^2}{6} \approx 1.64$, nên chúng đi hết một vòng rồi dừng, và $C_K \le 2$ với mọi $K$. Phải: các cung có độ dài $\frac1n$. Tổng độ dài của chúng là vô hạn, nên chúng đi vòng quanh mãi, và $C_K$ tăng như $\ln K$ tại mọi điểm.
:::

::: check chk:mct-series
1. Dùng @cor:mct-series-signed để viết $\int_0^1 \sum_{k \ge 1} \frac{(-1)^k x^k}{k^2} \, dx$ thành một chuỗi.
2. Chặn @eq:mct-sophomore-tail cần bao nhiêu số hạng của $\sum n^{-n}$ để sai số nhỏ hơn $10^{-9}$?
3. Cho $A_n = [0, \frac1n]$ trong $[0, 1]$. $\sum_n m(A_n)$ có hữu hạn không? Tìm $\limsup_n A_n$ và độ đo của nó.
:::
