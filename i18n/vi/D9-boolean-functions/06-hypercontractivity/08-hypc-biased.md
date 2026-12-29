---
title: "Các bit không cân đối"
source: content/D9-boolean-functions/06-hypercontractivity/08-hypc-biased.md
source_hash: "f8b43687"
translator: agent
reviewed_by: ""
---

Chương 8 cho mỗi bit giá trị $1$ với một xác suất $p$ không nhất thiết bằng $\frac{1}{2}$. Mục này chứng minh bổ đề Bonami và một cận siêu co cho các bit như vậy, với các hằng số phụ thuộc vào xác suất nhỏ nhất của một giá trị.

Bắt đầu với một bit. Cho $b \in \{0, 1\}$ có $\Pr[b = 1] = p = 0.01$, và cho $X = (b - p)/\sqrt{p (1 - p)}$. Khi đó $X$ có trung bình $0$ và phương sai $1$. Nó nhận giá trị $\sqrt{99} \approx 9.950$ với xác suất $0.01$ và giá trị $-1/\sqrt{99} \approx -0.1005$ với xác suất $0.99$. Một phép tính ngắn cho
$$ \mathbb{E}[X^3] = \frac{1 - 2p}{\sqrt{p (1 - p)}} \approx 9.849 , \qquad \mathbb{E}[X^4] = \frac{1 - 3p + 3p^2}{p (1 - p)} = \frac{9703}{99} \approx 98.01 . $$
Với một bit cân đối, hai số này là $0$ và $1$. Hàm $X$ có bậc $1$ và tỉ số $\mathbb{E}[X^4]/\mathbb{E}[X^2]^2 \approx 98$, nên không có hằng số nào dùng chung được cho mọi $p$.

## Đa thức của các biến độc lập

Cho $X_1, \dots, X_n$ là các biến ngẫu nhiên thực độc lập, mỗi biến có trung bình $0$ và phương sai $1$. Với $S \subseteq [n]$, viết $X^S = \prod_{i \in S} X_i$. Một *đa thức đa tuyến tính* của $X_1, \dots, X_n$ là một tổng $F = \sum_S c_S X^S$ với các số thực $c_S$, và bậc của nó là $\lvert S \rvert$ lớn nhất với $c_S \ne 0$. Do tính độc lập, $\mathbb{E}[X^S X^T] = \prod_{i \in S \cap T} \mathbb{E}[X_i^2] \prod_{i \in S \triangle T} \mathbb{E}[X_i]$, số này bằng $1$ khi $S = T$ và bằng $0$ trong các trường hợp khác. Vậy $\mathbb{E}[F^2] = \sum_S c_S^2$, như trong đẳng thức Parseval. Với các dấu có phân phối đều $X_i = x_i$, đây là tất cả các hàm trên hình lập phương.

Cho $X$ nhận hữu hạn giá trị, mỗi giá trị với xác suất ít nhất $\lambda > 0$, và cho $X$ có trung bình $0$ và phương sai $1$. Với mỗi giá trị $x$ của $X$, $\lambda x^2 \le \Pr[X = x] \, x^2 \le \mathbb{E}[X^2] = 1$, nên $X^2 \le 1/\lambda$. Do đó $X^4 \le X^2/\lambda$ và $\lvert X \rvert^3 \le X^2/\sqrt{\lambda}$, và
$$ \mathbb{E}[X^4] \le \frac{1}{\lambda} , \qquad \lvert \mathbb{E}[X^3] \rvert \le \frac{1}{\sqrt{\lambda}} . $$ {#eq:hypc-biased-moments}
Biến $X$ không phải là hằng số, nên nó có ít nhất hai giá trị, và $\lambda \le \frac{1}{2}$. Với bit có $p = 0.01$, ta có $\lambda = 0.01$, và các cận $100$ và $10$ gần các giá trị thật $98.01$ và $9.849$.

::: proposition prop:hypc-biased (Bổ đề Bonami cho các biến khác) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Cho $X_1, \dots, X_n$ là các biến ngẫu nhiên thực độc lập có trung bình $0$ và phương sai $1$, và cho $F$ là một đa thức đa tuyến tính thực của các biến đó, có bậc không quá $k$.

1. Nếu mỗi $X_i$ nhận hữu hạn giá trị, mỗi giá trị với xác suất ít nhất $\lambda$, thì $\mathbb{E}[F^4] \le (9/\lambda)^k \, \mathbb{E}[F^2]^2$.
2. Nếu mỗi $X_i$ có $\mathbb{E}[X_i^3] = 0$ và $\mathbb{E}[X_i^4] \le 9$, thì $\mathbb{E}[F^4] \le 9^k \, \mathbb{E}[F^2]^2$.
:::

::: proof
Cho $C > 0$, và viết $m_i = \mathbb{E}[X_i^3]$ và $M_i = \mathbb{E}[X_i^4]$. Ta chỉ ra rằng $\mathbb{E}[F^4] \le C^k \, \mathbb{E}[F^2]^2$ với mọi $F$ có bậc không quá $k$ nếu mỗi $i$ thỏa
$$ \frac{6}{\sqrt{C}} + \frac{2 \lvert m_i \rvert}{C^{3/4}} \le 2 \qquad \text{và} \qquad \frac{M_i}{C} + \frac{2 \lvert m_i \rvert}{C^{3/4}} \le 1 . $$ {#eq:hypc-biased-conditions}
Mọi mômen ở dưới đều hữu hạn, vì mỗi $X_i$ có mômen bậc bốn hữu hạn. Chứng minh dùng quy nạp theo $n$. Với $n = 0$, $F$ là một hằng số $c$ và $\mathbb{E}[F^4] = c^4 = \mathbb{E}[F^2]^2$. Với $n \ge 1$, viết $F = g + X_n h$, trong đó $g$ và $h$ là các đa thức đa tuyến tính của $X_1, \dots, X_{n-1}$ có bậc không quá $k$ và không quá $k - 1$. Nếu $k = 0$ thì $h = 0$ và $F = g$. Cho $G = \mathbb{E}[g^2]$ và $H = \mathbb{E}[h^2]$. Biến $X_n$ độc lập với $g$ và $h$, và $\mathbb{E}[X_n] = 0$, nên $\mathbb{E}[F^2] = G + H$ và
$$ \mathbb{E}[F^4] = \mathbb{E}[g^4] + 6 \, \mathbb{E}[g^2 h^2] + 4 m_n \, \mathbb{E}[g h^3] + M_n \, \mathbb{E}[h^4] . $$
Theo giả thiết quy nạp, $\mathbb{E}[g^4] \le C^k G^2$ và $\mathbb{E}[h^4] \le C^{k-1} H^2$. Bất đẳng thức Cauchy-Schwarz cho $\mathbb{E}[g^2 h^2] \le C^{k - 1/2} G H$. Bất đẳng thức Hölder với các số mũ $4$ và $\frac{4}{3}$ cho $\lvert \mathbb{E}[g h^3] \rvert \le \mathbb{E}[g^4]^{1/4} \, \mathbb{E}[h^4]^{3/4} \le C^{k - 3/4} G^{1/2} H^{3/2}$. Vì $G^{1/2} H^{3/2} = \sqrt{G H} \cdot H \le \frac{1}{2} (G H + H^2)$,
$$ \frac{\mathbb{E}[F^4]}{C^k} \le G^2 + \Big( \frac{6}{\sqrt{C}} + \frac{2 \lvert m_n \rvert}{C^{3/4}} \Big) G H + \Big( \frac{M_n}{C} + \frac{2 \lvert m_n \rvert}{C^{3/4}} \Big) H^2 \le (G + H)^2 , $$
theo @eq:hypc-biased-conditions. Phép quy nạp hoàn tất.

*Phần 2.* Lấy $C = 9$. Với $m_i = 0$ và $M_i \le 9$, các điều kiện trở thành $2 \le 2$ và $M_i/9 \le 1$.

*Phần 1.* Lấy $C = 9/\lambda$. Theo @eq:hypc-biased-moments, $2 \lvert m_i \rvert / C^{3/4} \le 2 \lambda^{1/4}/9^{3/4} \le 0.3237$, vì $\lambda \le \frac{1}{2}$. Ngoài ra $6/\sqrt{C} = 2 \sqrt{\lambda} \le \sqrt{2} \le 1.4143$ và $M_i/C \le \frac{1}{9}$. Các tổng không vượt quá $1.7380 \le 2$ và $0.4349 \le 1$.
:::

Với các bit cân đối, phần 2 cho lại @lem:hypc-bonami, với cùng chứng minh. Phần 2 cũng áp dụng được cho một biến Gauss chuẩn tắc, với $\mathbb{E}[X^4] = 3$, và một biến có phân phối đều trên $[-\sqrt{3}, \sqrt{3}]$, với $\mathbb{E}[X^4] = \frac{9}{5}$. Chương 9 dùng nó ở dạng này. Với các bit cân đối, phần 1 cho $18^k$, nên ở đó nó kém hơn phần 2. Phần 1 có ích khi $\lambda$ nhỏ.

## Nhiễu trên các bit lệch

Với một đa thức đa tuyến tính $F = \sum_S c_S X^S$ và $\rho \in \mathbb{R}$, cho $T_\rho F = \sum_S \rho^{\lvert S \rvert} c_S X^S$. Với các dấu có phân phối đều, đây là toán tử nhiễu của @def:nstb-noise-operator. Nếu mỗi $X_i$ nhận hai giá trị, thì mỗi hàm của $X_1, \dots, X_n$ là một đa thức đa tuyến tính, vì mỗi hàm của một biến như vậy có dạng $a + b X_i$.

::: proposition prop:hypc-biased-noise (Tính siêu co cho các biến khác) {lean="none: planned for Math3/D9/Ch06Hyper.lean, which is not written yet"}
Cho $X_1, \dots, X_n$ là các biến ngẫu nhiên thực độc lập có trung bình $0$ và phương sai $1$, mỗi biến có hữu hạn giá trị, mỗi giá trị với xác suất ít nhất $\lambda$. Cho $0 \le \rho \le \lambda^{1/4}/2$. Khi đó mỗi đa thức đa tuyến tính thực $F$ của $X_1, \dots, X_n$ thỏa
$$ \lVert T_\rho F \rVert_4 \le \lVert F \rVert_2 . $$
Ngoài ra $\lVert T_\rho F \rVert_2 \le \lVert F \rVert_{4/3}$.
:::

::: proof
Quy nạp theo $n$. Với $n = 0$, cả hai vế bằng $\lvert F \rvert$. Với $n \ge 1$, viết $F = g + X_n h$ như trước, khi đó $T_\rho F = u + \rho X_n v$ với $u = T_\rho g$ và $v = T_\rho h$. Theo giả thiết quy nạp, $\mathbb{E}[u^4] \le G^2$ và $\mathbb{E}[v^4] \le H^2$, với $G = \mathbb{E}[g^2]$ và $H = \mathbb{E}[h^2]$. Như trong chứng minh trước, với $m = \mathbb{E}[X_n^3]$ và $M = \mathbb{E}[X_n^4]$,
$$ \mathbb{E}[(T_\rho F)^4] \le G^2 + \big( 6 \rho^2 + 2 \rho^3 \lvert m \rvert \big) G H + \big( \rho^4 M + 2 \rho^3 \lvert m \rvert \big) H^2 . $$
Theo @eq:hypc-biased-moments và $\rho \le \lambda^{1/4}/2$, ta được $6 \rho^2 \le \frac{3}{2} \sqrt{\lambda} \le 1.0607$, $2 \rho^3 \lvert m \rvert \le \frac{1}{4} \lambda^{3/4} \lambda^{-1/2} \le 0.2103$ và $\rho^4 M \le \frac{1}{16}$. Hai biểu thức trong ngoặc không vượt quá $1.2710 \le 2$ và $0.2728 \le 1$. Vậy $\mathbb{E}[(T_\rho F)^4] \le (G + H)^2 = \lVert F \rVert_2^4$.

Với cận thứ hai, cho $T_\rho F \ne 0$. Các tích $X^S$ là trực chuẩn, nên $\lVert T_\rho F \rVert_2^2 = \mathbb{E}[F \cdot T_\rho T_\rho F]$. Theo bất đẳng thức Hölder và cận thứ nhất, số này không vượt quá $\lVert F \rVert_{4/3} \lVert T_\rho T_\rho F \rVert_4 \le \lVert F \rVert_{4/3} \lVert T_\rho F \rVert_2$. Chia cho $\lVert T_\rho F \rVert_2$.
:::

Giá trị $\lambda^{1/4}/2$ không phải là giá trị tốt nhất. Cho $0 < \lambda < \frac{1}{2}$ và $q > 2$. Xét mọi $X$ có trung bình $0$ và hữu hạn giá trị, mỗi giá trị với xác suất ít nhất $\lambda$. Sách của O'Donnell phát biểu $\rho$ lớn nhất mà với nó $\lVert a + \rho b X \rVert_q \le \lVert a + b X \rVert_2$ đúng với mọi $X$ như vậy và mọi số thực $a, b$ [@odonnell2014, Theorem 10.18]. Đó là $\rho = \sqrt{\sinh(u/q)/\sinh(u/q')}$ với $e^{-u} = \lambda/(1 - \lambda)$. Ngay cả khi chỉ xét các $X$ có hai giá trị, cũng không thể lấy $\rho$ lớn hơn. Sách ghi công kết quả này cho Latała và Oleszkiewicz với trường hợp hai giá trị và cho Wolff với trường hợp tổng quát, và Bài tập 10.3 của sách chuyển một cận như vậy sang $n$ biến. Với $q = 4$ và $\lambda = 0.01$, công thức này cho $\rho \approx 0.3008$, so với $0.1581$ ở đây. Khi $\lambda \to \frac{1}{2}$, nó dần tới $1/\sqrt{3}$, giá trị của @thm:hypc-two-four. Khi $\lambda \to 0$, nó gần $\lambda^{1/4}$. Vậy giá trị đơn giản của @prop:hypc-biased-noise có cấp đúng, và cấp này là điều Chương 8 cần.

Bây giờ chương này đã có các công cụ của nó: các cận cho các chuẩn của các hàm thực bậc thấp, và của $T_\rho f$. Các cận này chưa nói gì về độ ảnh hưởng của một hàm Boole $f$. Chương 7 áp dụng chúng cho các đạo hàm $D_i f$ và chứng minh các định lý của Kahn, Kalai và Linial và của Friedgut.

::: check chk:hypc-biased

1. Tính $\mathbb{E}[X^3]$ và $\mathbb{E}[X^4]$ với bit đã chuẩn hóa $X$ ở đầu mục này, khi $p = 0.1$. Phần 2 của @prop:hypc-biased có áp dụng được cho nó không?
2. Chứng minh của @prop:hypc-biased dùng $\mathbb{E}[X_n] = 0$ ở đâu?
3. @prop:hypc-biased-noise cho $\rho$ nào với $\lambda = 0.01$, và nó cho cận nào cho $\mathbb{E}[F^4]$ với $F$ bậc $k$?
:::
