---
title: "Các chữ số của hầu mọi số"
source: content/N16-ergodic-theory/06-continued-fraction-digits/05-gkm-statistics.md
source_hash: "d48559e9"
translator: agent
reviewed_by: ""
---

Bây giờ định lý ergodic cho hết luật này đến luật khác. Ta viết $c_k = \mu(I(k))$ cho độ đo của tập các điểm có chữ số đầu tiên $k$. Theo @eq:gkm-gauss-measure ta có
$$ c_k = \log_2 \frac{1 + \frac1k}{1 + \frac{1}{k+1}} = \log_2 \Big( 1 + \frac{1}{k(k + 2)} \Big) . $$ {#eq:gkm-law}

::: corollary cor:gkm-frequencies (Tần suất của các chữ số và các từ)
Với hầu mọi $x$, điều sau đúng đồng thời cho mọi từ $w$ có độ dài $r \ge 1$ tùy ý. Tỉ lệ của các vị trí $j \le n$ với $(a_j, \dots, a_{j+r-1}) = w$ dần tới $\mu(I(w))$ khi $n \to \infty$. Nói riêng, chữ số $k$ có tần suất $c_k$.
:::

::: proof
Các chữ số từ vị trí $j$ trở đi bắt đầu bằng $w$ khi và chỉ khi $G^{j-1}x \in I(w)$. Vậy tỉ lệ này là một trung bình của hàm bị chặn $1_{I(w)}$ dọc theo quỹ đạo. Nó hội tụ bên ngoài một tập có độ đo không $Z_w$ theo @cor:bkh-time-space và @thm:gkm-ergodic. Tập các từ là đếm được, nên hợp của các $Z_w$ là một tập có độ đo không.
:::

::: example ex:gkm-shares (Số pi và luật Gauss)
Luật Gauss và các tỉ lệ trong $1000$ chữ số đầu tiên của $\pi$ là:

| $k$ | $1$ | $2$ | $3$ | $4$ | $5$ | $\ge 10$ |
| --- | --- | --- | --- | --- | --- | --- |
| $c_k$ | 0.4150 | 0.1699 | 0.0931 | 0.0589 | 0.0406 | 0.1375 |
| $\pi$ | 0.413 | 0.178 | 0.082 | 0.065 | 0.040 | 0.140 |

Cặp $(1, 1)$ có tần suất $\mu(I(1, 1)) = \log_2 \frac{10}{9} = 0.1520$ (@exr:gkm-pair), và $c_1^2 = 0.1723$. Vậy các chữ số đứng cạnh nhau không độc lập.
:::

## Trung bình của các chữ số

::: theorem thm:gkm-khinchin (Hằng số Khinchin)
Với hầu mọi $x$, trung bình nhân của $n$ chữ số đầu tiên hội tụ, và
$$ (a_1 a_2 \cdots a_n)^{1/n} \to K_0 = \prod_{k=1}^\infty \Big( 1 + \frac{1}{k(k+2)} \Big)^{\log_2 k} = 2.685452\dots $$ {#eq:gkm-khinchin}
Số $K_0$ là **hằng số Khinchin**.
:::

::: proof
Lôgarit của vế trái là trung bình của $f(x) = \log a_1(x)$ dọc theo quỹ đạo của $x$. Ta có $f \ge 0$, và $\int f \, d\mu = \sum_k c_k \log k \le \frac{1}{\log 2} \sum_k \frac{\log k}{k^2} < \infty$. Vậy $f$ khả tích, và các trung bình dần tới $\int f \, d\mu = \log K_0$ với hầu mọi $x$.
:::

Trung bình cộng thì khác. Ở đây $f = a_1$, và $\sum_k k \, c_k = \infty$, vì $k^2 c_k \to \frac{1}{\log 2}$. Vậy @thm:bkh-birkhoff không áp dụng được cho $a_1$, nhưng nó áp dụng được cho $\min(a_1, K)$ với mỗi $K$. Điều này cho thấy trung bình cộng dần tới $\infty$ với hầu mọi $x$ (@exr:gkm-arithmetic). Với $1000$ chữ số đầu tiên của $\pi$, trung bình nhân là $2.663$ và trung bình cộng là $28.1$. Chữ số $a_{431} = 20776$ góp $20.8$ vào con số $28.1$ ấy.

## Sự tăng của các mẫu số

Số $\log q_n$ không phải là một tổng của một hàm dọc theo quỹ đạo. Nhưng $\frac{1}{q_n(x)}$ gần với tích $x \cdot Gx \cdots G^{n-1}x$.

::: lemma lem:gkm-levy-sum (Mẫu số dưới dạng một tích)
Với mỗi $x \in X$ và mỗi $n \ge 1$ ta có $\Big\lvert \log q_n(x) + \sum_{j=0}^{n-1} \log G^j x \Big\rvert \le 2$.
:::

::: proof
Theo phần 3 của @prop:gkm-convergents $\frac{p_k(z)}{q_k(z)} = \frac{q_{k-1}(Gz)}{q_k(z)}$ với $z \in X$ và $k \ge 1$. Dùng điều này với $z = G^j x$ và $k = n - j$. Các nhân tử liên tiếp của tích triệt tiêu nhau, và với $q_0 = 1$ ta có
$$ \prod_{j=0}^{n-1} \frac{p_{n-j}(G^j x)}{q_{n-j}(G^j x)} = \prod_{j=0}^{n-1} \frac{q_{n-j-1}(G^{j+1} x)}{q_{n-j}(G^j x)} = \frac{1}{q_n(x)} . $$
Bây giờ thay mỗi nhân tử $\frac{p_k(z)}{q_k(z)}$ bằng $z$. Theo @eq:gkm-error và các cận của @prop:gkm-convergents ta có
$$ \Big\lvert \frac{z \, q_k(z)}{p_k(z)} - 1 \Big\rvert < \frac{q_k}{p_k} \cdot \frac{1}{q_k q_{k+1}} \le \frac{1}{F_k F_{k+2}} \le \frac12 . $$
Với $\lvert u - 1 \rvert \le \frac12$ ta có $\lvert \log u \rvert \le 2 \lvert u - 1 \rvert$. Vậy lôgarit của nhân tử này và lôgarit của $z$ khác nhau nhiều nhất $\frac{2}{F_k F_{k+2}}$. Vì $F_{k+2} - F_k = F_{k+1}$, số này bằng $\frac{2}{F_k F_{k+1}} - \frac{2}{F_{k+1} F_{k+2}}$, và tổng trên $k \ge 1$ là $2$.
:::

::: theorem thm:gkm-levy (Hằng số Lévy)
Với hầu mọi $x$ ta có
$$ \frac1n \log q_n(x) \to \frac{\pi^2}{12 \log 2} = 1.186569\dots \qquad \text{và} \qquad \frac1n \log m(I_n(x)) \to -\frac{\pi^2}{6 \log 2} . $$ {#eq:gkm-levy}
Giới hạn thứ nhất là **hằng số Lévy**.
:::

::: proof
Theo @lem:gkm-levy-sum giới hạn thứ nhất là giới hạn của các trung bình của $f(x) = -\log x \ge 0$ dọc theo quỹ đạo. Tích phân của hàm này là $\frac{1}{\log 2} \int_0^1 \frac{-\log x}{1 + x} dx$. Tích phân từng phần trên $[\varepsilon, 1]$ (@thm:integration-by-parts) và cho $\varepsilon \to 0$. Số hạng biên $\log \varepsilon \log(1 + \varepsilon)$ dần tới $0$, nên
$$ \int_0^1 \frac{-\log x}{1 + x} \, dx = \int_0^1 \frac{\log(1 + x)}{x} \, dx = \int_0^1 \sum_{k \ge 1} \frac{(-1)^{k+1} x^{k-1}}{k} \, dx = \sum_{k \ge 1} \frac{(-1)^{k+1}}{k^2} . $$
Ở bước cuối cùng, tổng riêng đến $k$ của chuỗi đan dấu có sai số nhiều nhất $\frac{x^k}{k+1}$, và tích phân của sai số này dần tới $0$. Các số hạng có $k$ chẵn của $\sum \frac{1}{k^2} = \frac{\pi^2}{6}$ (@prop:hilb-basel) có tổng $\frac14 \cdot \frac{\pi^2}{6}$. Vậy chuỗi cuối cùng là $\frac{\pi^2}{6} - 2 \cdot \frac{\pi^2}{24} = \frac{\pi^2}{12}$. Do đó $f$ khả tích, và @thm:bkh-birkhoff cho giới hạn thứ nhất. Giới hạn thứ hai suy ra từ @eq:gkm-length.
:::

Với $\pi$ và $n = 1000$ thương này là $1.1778$ (@fig:gkm-levy).

::: figure fig:gkm-levy {fig=n16-gkm-levy width=0.85}
Thương $\frac1n \log q_n$ với $\pi$ (nét đậm), với $e$ (nét đứt) và với mười số ngẫu nhiên (nét mảnh). Đường nằm ngang là hằng số Lévy.
:::

## Một chữ số thập phân đáng giá bao nhiêu

Giả sử bạn biết $n$ chữ số thập phân của $x$. Chúng đặt $x$ vào một khoảng $J_n(x) = \big[ \frac{j}{10^n}, \frac{j+1}{10^n} \big)$. Gọi $d_n(x)$ là số các chữ số của liên phân số mà chúng xác định: số $d$ lớn nhất với $J_n(x) \cap X \subseteq I_d(x)$.

::: theorem thm:gkm-lochs (Định lý Lochs)
Với hầu mọi $x$ ta có
$$ \frac{d_n(x)}{n} \to \frac{6 \log 2 \log 10}{\pi^2} = 0.970270\dots $$ {#eq:gkm-lochs}
:::

::: proof
Đặt $\eta = \frac{\pi^2}{6 \log 2}$ và cho $x \in X$ thỏa mãn @eq:gkm-levy. Với mỗi $d$, điểm $x$ nằm bên trong $I_d(x)$, và $J_n(x)$ co lại về $x$. Vậy $d_n(x) \to \infty$.

*Cận trên.* Với $d = d_n(x)$ ta có $10^{-n} = m(J_n(x)) \le m(I_d(x))$. Vậy $\frac{n \log 10}{d} \ge -\frac1d \log m(I_d(x)) \to \eta$, và $\limsup \frac{d_n}{n} \le \frac{\log 10}{\eta}$.

*Cận dưới.* Ngay cả một khoảng ngắn $J_n(x)$ cũng có thể vượt qua một đầu mút của $I_d(x)$. Điều này hiếm khi xảy ra. Cố định $0 < \delta < 1$ và đặt $r = r_n = \lfloor (1 - \delta) \frac{n \log 10}{\eta} \rfloor$. Theo @eq:gkm-levy hầu mọi $x$ thỏa mãn, với mọi $n$ đủ lớn,
$$ m(I_r(x)) \ge e^{-(1 + \delta) \eta r} \ge 10^{-(1 - \delta^2) n} . $$ {#eq:gkm-lochs-long}
Gọi $E_n$ là tập các $x \in X$ có @eq:gkm-lochs-long và $d_n(x) < r$. Sai khác các điểm hữu tỉ, nó là một hợp đếm được các khoảng. Lý do là $d_n$ và $I_r$ không đổi trên giao của một khoảng $J_n$ với một khoảng hạng $r$. Với một $x$ như vậy, khoảng $J_n(x)$ không nằm trong $I_r(x)$, kể cả khi bỏ qua các điểm hữu tỉ, nên nó chứa một đầu mút của $I_r(x)$. Vậy $x$ cách một đầu mút không quá $10^{-n}$. Trong một khoảng $I$ hạng $r$, tập các điểm này có độ đo nhiều nhất $2 \cdot 10^{-n} \le 2 \cdot 10^{-\delta^2 n} m(I)$. Cộng theo các khoảng: $m(E_n) \le 2 \cdot 10^{-\delta^2 n}$. Tổng theo $n$ là hữu hạn. Theo @prop:mct-borel-cantelli hầu mọi $x$ chỉ thuộc hữu hạn tập $E_n$, và do đó $d_n(x) \ge r_n$ với mọi $n$ đủ lớn. Điều này cho $\liminf \frac{d_n}{n} \ge (1 - \delta) \frac{\log 10}{\eta}$ với hầu mọi $x$. Lấy $\delta = \frac12, \frac13, \frac14, \dots$
:::

Với $\pi$, $1000$ chữ số thập phân đầu tiên xác định $968$ chữ số (@fig:gkm-lochs).

::: figure fig:gkm-lochs {fig=n16-gkm-lochs width=0.75}
Hiệu $d_n - 0.9703 \, n$ với $\pi$ theo số $n$ các chữ số thập phân đã biết. Đường này tụt xuống tại các chữ số lớn, vì cần nhiều chữ số thập phân để xác định chúng. Đoạn đen đậm là chỗ tụt tại $a_{431} = 20776$.
:::

::: check chk:gkm-statistics
1. Các chữ số không vượt quá $2$ chiếm tỉ lệ bao nhiêu trong các chữ số của hầu mọi $x$?
2. Bạn cần khoảng bao nhiêu chữ số thập phân của một $x$ ngẫu nhiên để có $1000$ chữ số của liên phân số?
:::
