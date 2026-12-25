---
title: "Các giá trị trung bình ở bên phải đường tới hạn"
source: content/T3-analytic-number-theory/02-zeta-critical-strip/07-anzf-mean-square.md
source_hash: "c241374f"
translator: agent
reviewed_by: ""
---

Độ lớn thường gặp của $\zeta(\sigma + it)$ dễ tìm hơn độ lớn cực đại. Bảng cho trung bình của $|\zeta(\sigma + it)|^2$ trên $1 \le t \le T$.

| $\sigma$ | $T = 10$ | $T = 100$ | $T = 1000$ | $\zeta(2\sigma)$ |
|---|---|---|---|---|
| $2$ | $0.988$ | $1.073$ | $1.082$ | $1.0823$ |
| $1$ | $0.965$ | $1.508$ | $1.623$ | $1.6449$ |
| $\frac34$ | $0.963$ | $1.954$ | $2.384$ | $2.6124$ |
| $\frac12$ | $0.971$ | $2.974$ | $5.216$ | không có |

Trong ba hàng đầu, trung bình tiến tới $\zeta(2\sigma)$, và tiến chậm hơn khi $\sigma$ nhỏ. Trong hàng cuối, nó tăng. $\zeta(2\sigma) = \sum n^{-2\sigma}$ từ đâu ra? Đó là một tổng các bình phương. Các sóng $n^{-it}$ với các $n$ khác nhau có tính chất như các vectơ trực giao, và định lý Pythagoras cho tổng bình phương của các hệ số.

::: proposition prop:anzf-mean-dirichlet (Trung bình bình phương của một chuỗi Dirichlet)
Cho $\sum_n |a_n| n^{-\sigma} < \infty$, và đặt $F(t) = \sum_n a_n n^{-\sigma - it}$. Khi đó
$$ \lim_{T \to \infty} \frac1T \int_1^T |F(t)|^2 \, dt = \sum_{n = 1}^\infty |a_n|^2 n^{-2\sigma} . $$ {#eq:anzf-mean-dirichlet}
:::

::: proof
Chuỗi kép $F(t) \overline{F(t)} = \sum_{m, n} a_m \overline{a_n} (mn)^{-\sigma} \big( \frac nm \big)^{it}$ hội tụ tuyệt đối và đều theo $t$, nên ta có thể lấy tích phân từng số hạng. Với $m = n$, trung bình của sóng tiến tới $1$. Với $m \neq n$, tích phân của $(\frac nm)^{it}$ có giá trị tuyệt đối không vượt quá $\frac{2}{|\log(n/m)|}$, nên trung bình tiến tới $0$. Mọi trung bình đều có giá trị tuyệt đối không vượt quá $1$. Theo tiêu chuẩn M đối với biến $T$, có thể lấy giới hạn từng số hạng.
:::

Điều này chứng minh hàng thứ nhất, và cả trường hợp $\sigma > 1$ bất kỳ. Với $\sigma \le 1$, chuỗi không hội tụ tuyệt đối. Thay vào đó ta lấy tổng hữu hạn của @lem:anzf-approximation và ước lượng các số hạng với $m \neq n$.

::: lemma lem:anzf-off-diagonal (Các số hạng ngoài đường chéo)
Cho $\frac12 < \sigma \le 1$ và $X \ge 2$. Khi đó
$$ D(X) = \sum_{1 \le m < n \le X} \frac{1}{(mn)^\sigma \log(n/m)} = O\big( X^{2 - 2\sigma} \log^2 X \big) $$
với một hằng số tuyệt đối.
:::

::: proof
*Các số hạng với $m < \frac n2$.* Ở đây $\log\frac nm > \log 2$. Với $n \le X$ ta có $n^{-\sigma} = n^{1 - \sigma} \cdot \frac1n \le \frac{X^{1 - \sigma}}{n}$. Vậy tổng của các số hạng này không vượt quá $\frac{1}{\log 2} \big( \sum_{n \le X} n^{-\sigma} \big)^2 \le \frac{1}{\log 2} X^{2 - 2\sigma} (1 + \log X)^2$.

*Các số hạng với $\frac n2 \le m < n$.* Đặt $m = n - r$ với $1 \le r \le \frac n2$. Khi đó $\log\frac nm = -\log(1 - \frac rn) \ge \frac rn$, và $m^{-\sigma} \le 2 n^{-\sigma}$. Vậy tổng của các số hạng này không vượt quá
$$ \sum_{n \le X} \frac{2}{n^{2\sigma}} \sum_{r \le n} \frac nr \le 2 (1 + \log X) \sum_{n \le X} \frac{n^{2 - 2\sigma}}{n} \le 2 X^{2 - 2\sigma} (1 + \log X)^2 . $$
:::

::: theorem thm:anzf-mean-square (Trung bình bình phương ở bên phải đường tới hạn)
Với mỗi $\sigma > \frac12$ cố định,
$$ \lim_{T \to \infty} \frac1T \int_1^T |\zeta(\sigma + it)|^2 \, dt = \zeta(2\sigma) . $$ {#eq:anzf-mean-square}
:::

::: proof
Cho $\frac12 < \sigma \le 1$. Mọi hằng số có thể phụ thuộc vào $\sigma$. Ta tính tích phân trên $[T, 2T]$ với $T \ge 2$, rồi cộng các tích phân trên những khoảng như vậy.

*Một khoảng.* Với $T \le t \le 2T$, dùng @lem:anzf-approximation với $x = T$. Số hạng $\frac{T^{1 - s}}{s - 1}$ có độ lớn không vượt quá $\frac{T^{1 - \sigma}}{T}$. Vậy $\zeta(\sigma + it) = P(t) + E(t)$ với $P(t) = \sum_{n \le T} n^{-\sigma - it}$ và $E(t) = O(T^{-\sigma})$. Khai triển $|P|^2 = P \overline{P}$ rồi lấy tích phân. Các số hạng với $m = n$ cho $T \sum_{n \le T} n^{-2\sigma} = T \zeta(2\sigma) + O(T^{2 - 2\sigma})$. Các số hạng với $m \neq n$ cho tổng có giá trị tuyệt đối không vượt quá $4 D(T)$, vì mỗi tích phân của $(\frac nm)^{it}$ có giá trị tuyệt đối không vượt quá $\frac{2}{\log(n/m)}$ với $m < n$. Theo @lem:anzf-off-diagonal và $2 - 2\sigma < 1$,
$$ \int_T^{2T} |P(t)|^2 \, dt = T \zeta(2\sigma) + O\big( T^{2 - 2\sigma} \log^2 T \big) = T \zeta(2\sigma) + o(T) . $$
Hơn nữa $\int_T^{2T} |E|^2 = O(T^{1 - 2\sigma})$. Theo bất đẳng thức Cauchy-Schwarz, các số hạng chéo không vượt quá $2 \big( \int |P|^2 \int |E|^2 \big)^{1/2} = O(T^{1 - \sigma})$. Vậy $\int_T^{2T} |\zeta(\sigma + it)|^2 \, dt = T \zeta(2\sigma) + o(T)$.

*Mọi khoảng.* Cho $\varepsilon > 0$, và chọn $U_0$ sao cho sai số trên $[U, 2U]$ không vượt quá $\varepsilon U$ với $U \ge U_0$. Chia $[1, T]$ thành $[\frac T2, T], [\frac T4, \frac T2], \dots$ chừng nào đầu mút trái $U$ còn ít nhất là $U_0$. Tổng các độ dài là $T + O_\varepsilon(1)$, tổng các sai số không vượt quá $\varepsilon T$, và phần còn lại của tích phân là $O_\varepsilon(1)$. Vậy với $T$ lớn, trung bình lệch so với $\zeta(2\sigma)$ không quá $2\varepsilon$. Với $\sigma > 1$, dùng @prop:anzf-mean-dirichlet với $a_n = 1$.
:::

Vậy các giá trị lớn là hiếm. Tập các $t \in [1, T]$ với $|\zeta(\sigma + it)| \ge V$ có độ dài không vượt quá $\big( \zeta(2\sigma) + o(1) \big) \frac{T}{V^2}$. Với $\sigma = \frac12$, chứng minh hỏng ở hai chỗ: $\sum n^{-2\sigma}$ tăng như $\log T$, và cận cho $D(T)$ lớn hơn $T$. Mục 10.6 chứng minh bằng một công cụ tinh hơn rằng tích phân trên $[1, T]$ tiệm cận với $T \log T$.

::: check chk:anzf-mean-square
1. Với $T$ lớn, trung bình của $|\zeta(2 + it)|^2$ viết theo $\pi$ là gì?
2. Trong chứng minh, vì sao $x = T$ đủ lớn cho mọi $t \le 2T$?
3. Với $a_n$ nào thì @prop:anzf-mean-dirichlet cho trung bình của $1/|\zeta(2 + it)|^2$?
:::
