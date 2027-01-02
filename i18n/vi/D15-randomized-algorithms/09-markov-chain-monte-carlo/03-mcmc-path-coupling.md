---
title: "Ghép cặp theo đường"
source: content/D15-randomized-algorithms/09-markov-chain-monte-carlo/03-mcmc-path-coupling.md
source_hash: "aa5dd5e3"
translator: agent
reviewed_by: ""
---

Cận ghép cặp của P4 (@thm:mixt-coupling-bound) đòi hỏi một phép ghép cặp của xích từ mỗi cặp trạng thái $x, y$. Với các cách tô màu có nhiều đỉnh, khó viết một phép ghép cặp như vậy cho hai cách tô màu khác nhau ở mọi nơi. **Ghép cặp theo đường**, do Bubley và Dyer đưa ra [@bubleydyer1997], đòi hỏi ít hơn. Chỉ cần ghép cặp một bước từ hai trạng thái láng giềng, nếu tính trung bình khoảng cách giữa các trạng thái giảm đi.

Cho $H$ là một đồ thị liên thông có tập đỉnh $S$, và cho $\rho(x, y)$ là độ dài của một đường đi ngắn nhất từ $x$ tới $y$ trong $H$. Đây là mêtric đường đi của $H$. Nó thỏa mãn bất đẳng thức tam giác, và $\rho(x, y) \ge 1$ với $x \ne y$. Trong các ví dụ, $S$ là một tập các vectơ trong $A^V$, và $xy$ là một cạnh của $H$ nếu $x$ và $y$ khác nhau tại đúng một vị trí. Khi đó $\rho$ là khoảng cách Hamming, tức số vị trí mà tại đó $x$ và $y$ khác nhau.

::: theorem thm:mcmc-path-coupling (Ghép cặp theo đường) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
Cho $P$ là một ma trận chuyển trên một tập hữu hạn $S$. Cho $\Omega \subseteq S$ là một tập đóng có ít nhất hai trạng thái, sao cho $P$ tối giản trên $\Omega$ với phân phối dừng $\pi$ ở đó. Cho $H$ là một đồ thị liên thông trên $S$ với mêtric đường đi $\rho$, và $D = \max_{x, y \in \Omega} \rho(x, y)$. Cho $0 < \alpha \le 1$. Giả sử rằng với mỗi cạnh $xy$ của $H$ có một phép ghép cặp $(X_1, Y_1)$ của $P(x, \cdot)$ và $P(y, \cdot)$ với
$$
\mathbb{E} \rho(X_1, Y_1) \le 1 - \alpha .
$$
Khi đó xích trên $\Omega$ thỏa mãn $d(t) \le D (1 - \alpha)^t \le D e^{-\alpha t}$ với mọi $t \ge 0$, và
$$
t_{\mathrm{mix}}(\varepsilon)
    \le \Big\lceil \frac{\ln(D/\varepsilon)}{\alpha} \Big\rceil .
$$
:::

Giả thiết nói về một bước từ hai đầu của một cạnh. Các cạnh có thể nối các trạng thái nằm ngoài $\Omega$, và @exr:mcmc-outside cho thấy sự tự do này là cần thiết cho các cách tô màu.

::: proof
*Bước 1: dán các phép ghép cặp dọc theo một đường đi.* Cho $x, y \in S$ với $r = \rho(x, y) \ge 1$, và cho $x = z_0, z_1, \dots, z_r = y$ là một đường đi ngắn nhất trong $H$. Với $1 \le i \le r$, cho $\mu_i$ là phân phối trên $S \times S$ của phép ghép cặp cho cạnh $z_{i-1} z_i$. Vậy $\mu_i$ có các phân phối biên $P(z_{i-1}, \cdot)$ và $P(z_i, \cdot)$. Đặt $f_1 = \mu_1$ và, với $2 \le k \le r$,
$$
f_k(w_0, \dots, w_k)
    = f_{k-1}(w_0, \dots, w_{k-1}) \,
    \frac{\mu_k(w_{k-1}, w_k)}{P(z_{k-1}, w_{k-1})},
$$
với $f_k = 0$ tại những chỗ mẫu số bằng $0$. Chúng ta chứng minh bằng quy nạp theo $k$ rằng $f_k \ge 0$, rằng tổng của $f_k$ theo $w_k$ bằng $f_{k-1}$, và rằng tổng của $f_k$ theo $w_0, \dots, w_{k-1}$ bằng $P(z_k, w_k)$. Với $k = 1$, khẳng định cuối cùng đúng vì $\mu_1$ có phân phối biên thứ hai $P(z_1, \cdot)$.

Cho $k \ge 2$. Nếu $P(z_{k-1}, w_{k-1}) = 0$, thì $f_k = 0$, và $f_{k-1} = 0$ tại $w_{k-1}$ này, vì $f_{k-1} \ge 0$ có tổng $P(z_{k-1}, w_{k-1}) = 0$ theo $w_0, \dots, w_{k-2}$. Nếu $P(z_{k-1}, w_{k-1}) > 0$, thì tổng của $\mu_k(w_{k-1}, w_k)$ theo $w_k$ bằng $P(z_{k-1}, w_{k-1})$, tức phân phối biên thứ nhất, nên tổng của $f_k$ theo $w_k$ bằng $f_{k-1}$. Tiếp theo, hãy lấy tổng trước theo $w_0, \dots, w_{k-2}$ rồi theo $w_{k-1}$. Tổng thứ nhất cho $P(z_{k-1}, w_{k-1})$, nên
$$
\sum_{w_0, \dots, w_{k-1}} f_k
    = \sum_{w_{k-1} \,:\, P(z_{k-1}, w_{k-1}) > 0} \mu_k(w_{k-1}, w_k)
    = P(z_k, w_k).
$$
Ở đây ta có thể bỏ điều kiện trên $w_{k-1}$, vì $\mu_k(w, \cdot) = 0$ tại những chỗ $P(z_{k-1}, w) = 0$.

Vậy $f_r$ là phân phối của một vectơ $(W_0, \dots, W_r)$. Cố định $i \ge 2$. Lấy tổng $f_r$ theo $w_r, \dots, w_{i+1}$ thì được $f_i$. Lấy tổng $f_i$ theo $w_0, \dots, w_{i-2}$ thì được $P(z_{i-1}, w_{i-1}) \, \mu_i(w_{i-1}, w_i) / P(z_{i-1}, w_{i-1})$. Vậy cặp $(W_{i-1}, W_i)$ có phân phối $\mu_i$, kể cả tại những chỗ mẫu số bằng $0$, vì cả hai vế đều bằng $0$ ở đó. Với $i = 1$, điều này là rõ ràng (@fig:mcmc-path). Vậy $W_0$ có phân phối $P(x, \cdot)$, $W_r$ có phân phối $P(y, \cdot)$, và theo bất đẳng thức tam giác
$$
\mathbb{E} \rho(W_0, W_r)
    \le \sum_{i = 1}^{r} \mathbb{E} \rho(W_{i-1}, W_i) \le r (1 - \alpha)
    = (1 - \alpha) \rho(x, y).
$$
Với $x = y$, đặt $W_0 = W_r$ với phân phối $P(x, \cdot)$. Trong mỗi trường hợp, cho $\kappa_{x, y}$ là phân phối của $(W_0, W_r)$.

*Bước 2: một xích ghép cặp.* Cho $(X_t, Y_t)$ là xích Markov trên $S \times S$ đi từ $(x', y')$ theo phân phối $\kappa_{x', y'}$, xuất phát từ $X_0 = x$ và $Y_0 = y$. Khi biết quá khứ, $X_{t+1}$ có phân phối $P(X_t, \cdot)$, tức phân phối biên thứ nhất của $\kappa_{X_t, Y_t}$. Vậy $(X_t)$ là một xích với ma trận $P$, và $(Y_t)$ cũng vậy. Nếu $X_t = Y_t$, thì $X_{t+1} = Y_{t+1}$. Theo Bước 1,
$$
\mathbb{E}[\rho(X_{t+1}, Y_{t+1}) \mid X_t, Y_t]
    \le (1 - \alpha) \rho(X_t, Y_t).
$$

*Bước 3: sự co lại.* Lấy kỳ vọng và dùng quy nạp theo $t$. Điều này cho $\mathbb{E} \rho(X_t, Y_t) \le (1 - \alpha)^t \rho(x, y)$.

*Bước 4: cận.* Cho $x, y \in \Omega$. Vì $\Omega$ đóng, cả hai xích ở lại trong $\Omega$, nên $(X_t, Y_t)$ là một phép ghép cặp của xích trên $\Omega$ từ $x$ và $y$. Hai xích trùng nhau kể từ lần gặp đầu tiên của chúng, nên $T_{x, y} > t$ khi và chỉ khi $X_t \ne Y_t$. Vì $\rho \ge 1$ ngoài đường chéo,
$$
\mathbb{P}(T_{x, y} > t) = \mathbb{P}(X_t \ne Y_t)
    \le \mathbb{E} \rho(X_t, Y_t) \le D (1 - \alpha)^t .
$$
Cận ghép cặp (@thm:mixt-coupling-bound) cho $d(t) \le D (1 - \alpha)^t$, và $1 - \alpha \le e^{-\alpha}$ cho cận thứ hai. Nếu $t \ge \ln(D/\varepsilon)/\alpha$, thì $D e^{-\alpha t} \le \varepsilon$.
:::

::: figure fig:mcmc-path {fig=d15-mcmc-path width=0.85}
Bước 1 của chứng minh @thm:mcmc-path-coupling. Hàng dưới là một đường đi ngắn nhất $z_0, \dots, z_r$ từ $x$ tới $y$ trong $H$. Hàng trên là một bước của phép ghép cặp được dán: $W_i$ có phân phối $P(z_i, \cdot)$, và mỗi cặp $W_{i-1}, W_i$ có khoảng cách trung bình không quá $1 - \alpha$.
:::

Bước đi lười trên siêu lập phương $\{0, 1\}^n$ cho thấy định lý hoạt động như thế nào. Cho $x$ và $y$ chỉ khác nhau tại tọa độ $i$, và cho cả hai bước đi chọn cùng một tọa độ và đặt cùng một bit ngẫu nhiên vào đó. Nếu chúng chọn $i$, với xác suất $\frac1n$, thì chúng trùng nhau. Nếu không, chúng vẫn chỉ khác nhau tại $i$. Vậy $\mathbb{E} \rho(X_1, Y_1) = 1 - \frac1n$, và với $\alpha = \frac1n$ và $D = n$, định lý cho $d(t) \le n (1 - \frac1n)^t$. Đây là cận của P4 (@prop:mixt-hypercube), nhưng bây giờ nó chỉ đến từ một phép kiểm tra trên các láng giềng.

::: check chk:mcmc-path-coupling

1. Vì sao chứng minh cần một đường đi ngắn nhất từ $x$ tới $y$, chứ không phải một đường đi bất kỳ?
2. Trong Bước 4, vì sao $\mathbb{P}(X_t \ne Y_t) \le \mathbb{E} \rho(X_t, Y_t)$?
:::
