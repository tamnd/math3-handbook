---
title: "Các hệ ergodic"
source: content/N16-ergodic-theory/03-ergodic-theorems/06-bkh-ergodic.md
source_hash: "53c71770"
translator: agent
reviewed_by: ""
---

Trong một hệ ergodic, trung bình theo thời gian dọc theo hầu mọi quỹ đạo là trung bình theo không gian.

::: corollary cor:bkh-time-space (Trung bình theo thời gian và trung bình theo không gian)
Với một hệ $(X, \mathcal{B}, \mu, T)$, các điều sau tương đương.

1. Hệ là ergodic.
2. Với mỗi $f \in L^1(\mu)$ ta có $A_N f \to \int f \, d\mu$ hầu khắp nơi.
3. Với mọi $A, B \in \mathcal{B}$ ta có $\frac1N \sum_{n=0}^{N-1} \mu(T^{-n}A \cap B) \to \mu(A) \mu(B)$.
:::

::: proof
Nếu hệ là ergodic, thì khẳng định 2 suy ra từ @thm:bkh-birkhoff và phần 4 của @lem:bkh-invariant. Cho khẳng định 2 đúng, và lấy $f = 1_A$. Khi đó $1_B \cdot A_N 1_A \to 1_B \, \mu(A)$ hầu khắp nơi. Các hàm này bị chặn bởi $1$, và lấy tích phân ta được khẳng định 3. Cho khẳng định 3 đúng và cho $T^{-1}A = A$. Với $B = A$ ta được $\mu(A) = \mu(A)^2$.
:::

Với $f = 1_A$ khẳng định 2 nói rằng hầu mọi quỹ đạo dành một tỉ lệ $\mu(A)$ thời gian của nó ở trong $A$. Định lý Poincaré (@thm:prc-poincare) chỉ nói rằng quỹ đạo trở lại.

## Các số chuẩn tắc

Cho $b \ge 2$. Một số $x \in [0, 1)$ có các chữ số $d_n = \lfloor b \, T_b^{n-1} x \rfloor$ với $n \ge 1$, trong đó $T_b x = bx \bmod 1$.

::: definition def:bkh-normal (Số chuẩn tắc)
Số $x$ là một **số chuẩn tắc** trong cơ số $b$ nếu mỗi từ $w$ gồm $k \ge 1$ chữ số xuất hiện với tần suất $b^{-k}$:
$$ \lim_{N \to \infty} \frac1N \, \# \{ 1 \le n \le N : d_n d_{n+1} \cdots d_{n+k-1} = w \} = b^{-k} . $$ {#eq:bkh-normal}
:::

::: corollary cor:bkh-normal (Hầu mọi số là chuẩn tắc)
Cho $b \ge 2$. Hầu mọi $x \in [0, 1)$ là chuẩn tắc trong cơ số $b$.
:::

::: proof
Ánh xạ $T_b$ bảo toàn $m$. Nó là ergodic: hàm $(x_0, x_1, \dots) \mapsto \sum_i x_i b^{-i-1}$ khiến $([0, 1), m, T_b)$ là một nhân tử của phép dịch Bernoulli với vectơ $(\frac1b, \dots, \frac1b)$. Phép dịch này là ergodic (@prop:mps-bernoulli-ergodic), và mỗi nhân tử cũng vậy (@exr:mps-factor-ergodic).

Cho $w = w_1 \cdots w_k$ và $u = \sum_{i=1}^{k} w_i b^{-i}$. Các chữ số của $x$ bắt đầu bằng $w$ khi và chỉ khi $x$ nằm trong khoảng $J_w = [u, u + b^{-k})$. Vậy số lần trong @eq:bkh-normal là $S_N 1_{J_w}(x)$. Theo @cor:bkh-time-space giới hạn là $m(J_w) = b^{-k}$ bên ngoài một tập không $Z_w$. Có đếm được từ, và hợp của các tập $Z_w$ là một tập không.
:::

Không số hữu tỉ nào là chuẩn tắc trong bất kỳ cơ số nào. Các chữ số của nó có một chu kỳ $p$ kể từ một vị trí nào đó. Vậy nhiều nhất $p$ từ của mỗi độ dài $k$ có tần suất dương, và có $b^k > p$ từ nếu $k$ lớn. Định lý nói rằng hầu mọi số là chuẩn tắc mà không chỉ ra số nào. Bảng trong @sec:bkh-opening không cho thấy rằng $\sqrt2 - 1$ là chuẩn tắc trong cơ số $2$, thậm chí không cho thấy rằng chữ số $1$ có một tần suất.

## Các dãy độc lập và các dãy dừng

::: corollary cor:bkh-strong-law (Luật mạnh số lớn)
Cho $Y_0, Y_1, \dots$ là các biến ngẫu nhiên thực độc lập có cùng phân phối và $\mathbb{E}[\lvert Y_0 \rvert] < \infty$. Khi đó $\frac1N \sum_{n=0}^{N-1} Y_n \to \mathbb{E}[Y_0]$ hầu chắc chắn.
:::

::: proof
Cho $\mu$ là phân phối của dãy $(Y_n)$ trên không gian các dãy số thực $y = (y_0, y_1, \dots)$. Phép dịch $(\sigma y)_n = y_{n+1}$ bảo toàn $\mu$, vì $(Y_{n+1})$ có cùng phân phối như $(Y_n)$. Nếu $\sigma^{-1}A = A$, thì $A = \sigma^{-n}A$ chỉ phụ thuộc vào $y_n, y_{n+1}, \dots$, với mỗi $n$. Vậy $A$ là một biến cố đuôi và có độ đo $0$ hoặc $1$ (@thm:indep-kolmogorov-01). Hệ này là ergodic. Hàm $f(y) = y_0$ khả tích, và $S_N f(y) = y_0 + \dots + y_{N-1}$. Vậy các trung bình hội tụ tới $\int f \, d\mu = \mathbb{E}[Y_0]$ với $\mu$-hầu mọi $y$, tức là hầu chắc chắn.
:::

Chứng minh dùng tính độc lập và phân phối chung chỉ cho một điều: phân phối của cả dãy là bất biến và ergodic dưới phép dịch. Một dãy dừng là một dãy các biến ngẫu nhiên có phân phối trên không gian các dãy bất biến dưới phép dịch. Với mỗi dãy dừng có $\mathbb{E}[\lvert Y_0 \rvert] < \infty$, các trung bình hội tụ hầu chắc chắn, tới $\mathbb{E}[Y_0 \mid \mathcal{I}]$. Một ví dụ là một xích Markov bắt đầu với phân phối dừng của nó. Một dãy có $Y_n = Y_0$ với mọi $n$ cho thấy rằng giới hạn có thể là ngẫu nhiên.

Trung bình phải hữu hạn. Nếu $f \ge 0$ và $\int f \, d\mu = \infty$ trong một hệ ergodic, thì $A_N f \to \infty$ hầu khắp nơi (@exr:bkh-infinite). Chẳng hạn, các trung bình của $\frac1x$ dưới ánh xạ nhân đôi dần tới $\infty$. Dọc theo quỹ đạo chính xác (@alg:mps-exact-orbit) bắt đầu ngay cạnh $0.1$, chúng là $2.09$, $6.31$ và $260.65$ với $N = 10^2$, $10^4$ và $10^6$, và là $20.01$ với $N = 10^8$. Một điểm ở khoảng cách $8.3 \cdot 10^{-9}$ tới $0$, cùng các bước sau nó, mỗi bước nhân đôi khoảng cách, tạo nên phần lớn số thứ ba. Sự tăng tới $\infty$ diễn ra theo các bước nhảy.

## Ánh xạ logistic

::: example ex:bkh-logistic (Số mũ của ánh xạ logistic)
Cho $Tx = 4x(1 - x)$ với mật độ bất biến $\rho$ của @ex:mps-logistic. Hệ này là ergodic, vì nó là một bản sao của ánh xạ lều, và ánh xạ lều là ergodic (@chk:mps-ergodic). Vậy quỹ đạo của hầu mọi $x$ có mật độ $\rho$: tỉ lệ thời gian ở trong một khoảng $J$ là $\int_J \rho \, dm$. Một tập không của $\rho \, dm$ là một tập không của $m$, vì $\rho > 0$.

Quy tắc dây chuyền cho $\log \lvert (T^N)'(x) \rvert = S_N f(x)$ với $f(x) = \log \lvert 4 - 8x \rvert$. Vậy [[lyapunov-exponent|số mũ Lyapunov]] của $x$ là giới hạn của $A_N f(x)$. Ta không cần tích phân nào để tìm nó. Vì $1 - Tx = (1 - 2x)^2$ và $T^2x = 4 \, Tx \, (1 - Tx)$,
$$ \log \lvert 4 - 8x \rvert = \log 2 + \tfrac12 \log \frac{T^2 x}{Tx} = \log 2 + h(Tx) - h(x) , \qquad h(x) = \tfrac12 \log Tx . $$ {#eq:bkh-logistic}
Vậy $f - \log 2$ là một đối bờ, và $A_N f(x) = \log 2 + \frac1N \big( h(T^N x) - h(x) \big)$. Hàm $h$ khả tích theo $\rho \, dm$, vì $\int \lvert \log x \rvert \, \rho(x) \, dx < \infty$ và $T$ bảo toàn độ đo này. Do đó $\int f \rho \, dm = \log 2$, và số mũ là $\log 2 = 0.6931\ldots$ với hầu mọi $x$.
:::

@fig:bkh-logistic cho thấy điều này xảy ra nhanh đến đâu.

::: figure fig:bkh-logistic {fig=n16-bkh-logistic width=0.95}
Các trung bình của $\log \lvert 4 - 8x \rvert$ dọc theo mười quỹ đạo của ánh xạ logistic. Đường nét đứt là $\log 2$. Các bước nhảy xuống là những lần thăm gần $x = \frac12$, và các bước tiếp theo bù lại chúng.
:::

Hầu mọi điểm không phải là mỗi điểm. Tại điểm bất động $x = 0$ hàm này là $\log 4$ ở mọi thời điểm. Điểm bất động $x = \frac34$ có số mũ $\log 2$, nhưng quỹ đạo của nó không có mật độ $\rho$.

::: check chk:bkh-ergodic
1. Trong phép dịch Bernoulli của $(\frac12, \frac12)$, từ $11$ xuất hiện thường xuyên đến đâu trong hầu mọi dãy? Nó xuất hiện thường xuyên đến đâu ở các vị trí chẵn?
2. Hầu mọi quỹ đạo của ánh xạ logistic dành tỉ lệ thời gian nào ở trong $[0, \frac14)$?
3. Một số có các chữ số nhị phân là $01$ lặp lại có chuẩn tắc trong cơ số $4$ không?
:::
