---
title: "Tốc độ hội tụ"
source: content/P5-information-theory/04-equipartition/04-aepr-speed.md
source_hash: "02397115"
translator: agent
reviewed_by: ""
---

Với đồng xu có xác suất $0.1$ và $n = 1000$, tập từ nhỏ nhất có xác suất $0.99$ cần $531.5$ bit, còn $nH = 469.0$. Hiệu $62.5$ bit không phải là nhỏ. @thm:aepr-source-coding chỉ nói rằng hiệu này không vượt quá $300.7$. Chính xác thì hiệu này lớn bao nhiêu, và nó phụ thuộc như thế nào vào $n$ và vào xác suất lỗi?

Định lý giới hạn trung tâm trả lời câu hỏi này. Số mũ $\log \frac1{p(X^n)}$ là một tổng của $n$ số hạng độc lập có trung bình $H$ và phương sai $V$. Vậy số mũ này gần với một biến chuẩn có trung bình $nH$ và độ lệch chuẩn $\sqrt{nV}$, bằng $30.1$ với đồng xu này. Để bắt được phần $0.99$ của xác suất, ta lấy các số mũ cho đến mức cao hơn trung bình $2.33$ lần độ lệch chuẩn, tức là thêm khoảng $70$ bit. Kết quả là khoảng $469 + 70 = 539$ bit, gần với giá trị đúng hơn nhiều.

Gọi $\Phi$ là hàm phân phối của phân phối chuẩn tắc, và gọi
$$ Q(t) = 1 - \Phi(t) = \int_t^\infty \frac1{\sqrt{2\pi}} e^{-u^2/2} \, du $$ {#eq:aepr-q}
là xác suất để một biến chuẩn tắc vượt quá $t$. Hàm $Q$ liên tục, giảm ngặt, và nhận mỗi giá trị trong $(0, 1)$ đúng một lần. Vậy hàm này có hàm ngược. Với $0 < \delta < 1$, số $Q^{-1}(\delta)$ là điểm mà một biến chuẩn tắc vượt quá với xác suất $\delta$. Chẳng hạn $Q^{-1}(0.1) = 1.282$, $Q^{-1}(0.01) = 2.326$, $Q^{-1}(0.5) = 0$ và $Q^{-1}(0.9) = -1.282$.

::: theorem thm:aepr-second-order (Dạng bậc hai của định lý mã hóa nguồn) {lean="none: chưa có trong Mathlib"}
Cho $p$ là một phân phối trên $\mathcal{X}$ với $H = H(p)$ và $V = V(p) > 0$, và cho $0 < \delta < 1$. Khi đó
$$ \lim_{n \to \infty} \frac{\log N_n(\delta) - nH}{\sqrt n} = \sqrt V \, Q^{-1}(\delta) . $$ {#eq:aepr-second-order}
Nói cách khác, $\log N_n(\delta) = nH + \sqrt{nV} \, Q^{-1}(\delta) + r_n$ với $\frac{r_n}{\sqrt n} \to 0$.
:::

::: proof
Đặt $L = \log \frac1{p(X^n)}$ và $Z_n = \frac{L - nH}{\sqrt{nV}}$. Với xác suất một, $L$ là một tổng của $n$ số hạng độc lập bị chặn, có cùng phân phối, với trung bình $H$ và phương sai $V > 0$. Một biến bị chặn có hàm sinh mômen hữu hạn, nên áp dụng được định lý giới hạn trung tâm (@thm:clt-mgf). Định lý này nói rằng $\mathbb{P}(Z_n \le t) \to \Phi(t)$, và sự hội tụ này đều theo $t$. Vì $\Phi$ liên tục, nên ta cũng có $\mathbb{P}(Z_n < t) \to \Phi(t)$. Cố định một số $\eta > 0$ và viết $t_0 = Q^{-1}(\delta)$.

*Nửa trên.* Gọi $A$ là tập các từ có $p(x^n) > 0$ và $\log \frac1{p(x^n)} \le nH + \sqrt{nV} \, (t_0 + \eta)$. Xác suất của tập này là $\mathbb{P}(Z_n \le t_0 + \eta)$, và tiến tới $\Phi(t_0 + \eta) = 1 - Q(t_0 + \eta)$. Giới hạn này lớn hơn $1 - Q(t_0) = 1 - \delta$. Vậy $p^n(A) \ge 1 - \delta$ với mọi $n$ đủ lớn. Mỗi từ của $A$ có xác suất ít nhất $2^{-nH - \sqrt{nV}(t_0 + \eta)}$. Do đó, với $n$ đủ lớn,
$$ \log N_n(\delta) \le \log \lvert A \rvert \le nH + \sqrt{nV} \, (t_0 + \eta) . $$ {#eq:aepr-upper-half}

*Nửa dưới.* Gọi $B$ là tập các từ có $p(x^n) > 0$ và $\log \frac1{p(x^n)} \ge nH + \sqrt{nV} \, (t_0 - \eta)$. Xác suất của tập này là $1 - \mathbb{P}(Z_n < t_0 - \eta)$, và tiến tới $Q(t_0 - \eta) > \delta$. Đặt $\kappa = \frac12 (Q(t_0 - \eta) - \delta) > 0$. Khi đó $p^n(B) \ge \delta + \kappa$ với mọi $n$ đủ lớn. Với một tập $A$ bất kỳ có $p^n(A) \ge 1 - \delta$, ta được
$$ p^n(A \cap B) \ge p^n(A) + p^n(B) - 1 \ge \kappa . $$
Mỗi từ của $B$ có xác suất không vượt quá $2^{-nH - \sqrt{nV}(t_0 - \eta)}$. Vậy $A$ có ít nhất $\kappa \, 2^{nH + \sqrt{nV}(t_0 - \eta)}$ từ, và với $n$ đủ lớn
$$ \log N_n(\delta) \ge nH + \sqrt{nV} \, (t_0 - \eta) - \log \frac1\kappa . $$ {#eq:aepr-lower-half}

Trừ $nH$ và chia cho $\sqrt n$. Số $\kappa$ không phụ thuộc vào $n$. Vậy với $n$ đủ lớn, thương trong @eq:aepr-second-order nằm giữa $\sqrt V (t_0 - 2\eta)$ và $\sqrt V (t_0 + \eta)$. Điều này đúng với mỗi $\eta > 0$, và từ đó suy ra giới hạn.
:::

Bảng tiếp theo so sánh các số chính xác với hai xấp xỉ, cho đồng xu có xác suất $0.1$. Các số chính xác lấy từ chương trình của @sec:aepr-typical.

| $n$ | $nH$ | $\delta = 0.01$: chính xác | $nH + \sqrt{nV} \, Q^{-1}$ | $\delta = 0.1$: chính xác | $nH + \sqrt{nV} \, Q^{-1}$ |
| --- | --- | --- | --- | --- | --- |
| $100$ | $46.9$ | $62.9$ | $69.0$ | $54.7$ | $59.1$ |
| $500$ | $234.5$ | $277.0$ | $284.0$ | $256.1$ | $261.7$ |
| $1000$ | $469.0$ | $531.5$ | $539.0$ | $501.1$ | $507.5$ |
| $5000$ | $2345.0$ | $2493.0$ | $2501.4$ | $2423.5$ | $2431.2$ |

Sai số còn lại là $6.2$, $7.0$, $7.4$ và $8.4$ bit với $\delta = 0.01$. Sai số này tăng, nhưng chậm hơn $\sqrt n$ nhiều. @fig:aepr-speed cho thấy cùng các số đó tính trên mỗi chữ cái. Xấp xỉ thứ nhất là đường nằm ngang ở độ cao $H$, còn xấp xỉ thứ hai đi theo đường cong chính xác.

::: figure fig:aepr-speed {fig=p5-aepr-speed width=1.0}
Số bit cho mỗi chữ cái, $\frac1n \log N_n(0.01)$, với đồng xu có xác suất $0.1$ và $n$ từ $50$ đến $2000$. Các điểm: giá trị chính xác. Đường cong nét liền: $H + \sqrt{V/n} \, Q^{-1}(0.01)$. Đường nét đứt: entropy $H = 0.469$. Trục tung bắt đầu từ $0.4$.
:::

## Công thức nói gì

Dấu của số hạng hiệu chỉnh phụ thuộc vào xác suất lỗi. Với $\delta < \frac12$, ta cần nhiều hơn $nH$ bit. Với $\delta = \frac12$, số hạng cỡ $\sqrt n$ bằng $0$. Với $\delta > \frac12$, ít hơn $nH$ bit đã đủ. Chẳng hạn, $N_{1000}(0.9)$ là $2^{424.3}$, còn công thức cho $430.5$.

Công thức cũng cho biết cách chọn độ dài của một khối. Giả sử ta chấp nhận nhiều hơn entropy $5$ phần trăm, và xác suất lỗi $0.001$. Với đồng xu có xác suất $0.1$, ta cần $\sqrt{V/n} \, Q^{-1}(0.001) \le 0.05 \, H$. Vì $Q^{-1}(0.001) = 3.090$, điều kiện này là
$$ n \ge \Bigl( \frac{3.090 \cdot 0.951}{0.05 \cdot 0.469} \Bigr)^2 \approx 15{,}700 . $$ {#eq:aepr-blocklength}
Các khối gồm vài trăm chữ cái sẽ không đủ. Với cả một tệp gồm $10^6$ lần tung, số hạng hiệu chỉnh chỉ là $2939$ bit bên cạnh $468996$ bit, tức là $0.6$ phần trăm. Đây là lý do vì sao $H$ là con số thích hợp cho các tệp dài, còn $V$ quan trọng với các thông điệp ngắn.

::: remark rem:aepr-zero-variance (Khi $V = 0$)
Phương sai bằng $0$ khi và chỉ khi $\log \frac1{p(x)}$ chỉ nhận một giá trị trên giá của $p$. Vậy $V(p) = 0$ khi và chỉ khi $p$ là phân phối đều trên giá của nó. Khi đó không có sự phân tán nào. Nếu giá có $k$ chữ cái, thì tất cả $k^n$ từ có thể xảy ra có cùng xác suất $k^{-n}$, và $N_n(\delta) = \lceil (1 - \delta) k^n \rceil$. Trong trường hợp này, với $\delta$ cố định, số hạng hiệu chỉnh luôn bị chặn. @exr:aepr-zero-variance so sánh trường hợp này với định lý.
:::

Số $V$ nhỏ nếu phân phối gần như đều trên giá của nó, và cũng nhỏ nếu một chữ cái chiếm hầu như toàn bộ xác suất. Với các đồng xu, $V$ lớn nhất ở gần các xác suất $0.08$ và $0.92$, với giá trị $0.914$. Một nguồn có $V$ nhỏ thì dễ nén theo các khối ngắn.

::: check chk:aepr-speed
1. Công thức cho số hạng hiệu chỉnh bằng bao nhiêu với phân phối $(\frac12, \frac14, \frac18, \frac18)$ có $V = 0.6875$, với $n = 1000$ và $\delta = 0.01$?
2. Hai nguồn có cùng entropy, nhưng nguồn thứ hai có phương sai thông tin lớn hơn. Nguồn nào cần nhiều bit hơn với $\delta = 0.01$ và $n$ lớn? Nguồn nào cần nhiều bit hơn với $\delta = 0.99$?
3. Chứng minh dùng $V > 0$ ở chỗ nào?
:::
