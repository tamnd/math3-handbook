---
title: "Vận tải"
source: content/P8-high-dimensional-probability/05-entropy-method/08-lsi-transport.md
source_hash: "2bea2086"
translator: agent
reviewed_by: ""
---

Sự tập trung cũng suy ra được từ một phép so sánh các phân phối. Cho $S$ là một không gian đo được với một mêtric $d$ đo được trên $S \times S$. Một ghép cặp của hai phân phối $\nu$ và $\mu$ trên $S$ là một phân phối $\pi$ trên $S \times S$ có các phân phối biên $\nu$ và $\mu$. Ta xem $\pi$ như một kế hoạch chuyển khối lượng của $\nu$ thành $\mu$, và $d(x, y)$ là chi phí để chuyển một đơn vị từ $x$ đến $y$. Chi phí nhỏ nhất là
$$ W_1(\nu, \mu) = \inf_\pi \int d(x, y) \, d\pi(x, y) . $$ {#eq:lsi-w1}
@fig:lsi-coupling cho thấy một kế hoạch có chi phí nhỏ nhất.

::: figure fig:lsi-coupling {fig=p8-lsi-coupling width=0.95 panels=2}
Hai phân phối trên các điểm $1, \ldots, 5$ với $d(x, y) = \lvert x - y \rvert$. Bên trái: các khối lượng của $\nu$ (cột bên trái trong mỗi cặp) và của $\mu$ (cột bên phải). Bên phải: một ghép cặp có chi phí nhỏ nhất $W_1(\nu, \mu) = 0.75$. Diện tích của hình tròn tại $(x, y)$ là khối lượng đi từ $x$ đến $y$, và khối lượng trên đường chéo (đường mảnh) ở yên tại chỗ.
:::

::: proposition prop:lsi-transport-concentration (Từ chi phí vận tải đến sự tập trung) {lean="none: chỉ dự định cho các tập hữu hạn"}
Cho $\mu$ là một độ đo xác suất trên $S$ và $v > 0$, và giả sử
$$ W_1(\nu, \mu)^2 \le 2v \, D(\nu \Vert \mu) \qquad \text{với mọi độ đo xác suất } \nu . $$ {#eq:lsi-transport}
Cho $f$ là một hàm đo được, $1$-Lipschitz và khả tích đối với $\mu$. Khi đó với $\lambda \in \mathbb{R}$ và $t \ge 0$
$$ \int e^{\lambda(f - \int f d\mu)} \, d\mu \le e^{\lambda^2 v/2} , \qquad \mu\Big( f \ge \int f \, d\mu + t \Big) \le e^{-t^2/(2v)} . $$ {#eq:lsi-transport-tail}
:::

Một cận như @eq:lsi-transport là một **bất đẳng thức chi phí vận tải**.

::: proof
Cho $\lambda > 0$, và trước hết giả sử $f$ bị chặn. Với một ghép cặp $\pi$, ta có $\int f \, d\nu - \int f \, d\mu = \int (f(x) - f(y)) \, d\pi \le \int d \, d\pi$. Lấy cận dưới đúng theo $\pi$ và dùng bất đẳng thức $2\sqrt{ab} \le a + b$, ta được
$$ \int f \, d\nu - \int f \, d\mu \le \sqrt{2v \, D(\nu \Vert \mu)} \le \frac{\lambda v}{2} + \frac{D(\nu \Vert \mu)}{\lambda} . $$
Vậy $\lambda \int f \, d\nu - D(\nu \Vert \mu) \le \lambda \int f \, d\mu + \frac{\lambda^2 v}{2}$ với mỗi $\nu$. Theo @thm:lsi-variational, cận trên đúng của vế trái là $\log \int e^{\lambda f} d\mu$. Đây là cận thứ nhất. Với một hàm $f$ bất kỳ, dùng các hàm bị chặn $\max(\min(f, k), -k)$, vốn là $1$-Lipschitz, rồi cho $k \to \infty$. Ta dùng định lý hội tụ bị trội để lấy giới hạn của kỳ vọng các hàm này, và dùng bổ đề Fatou đối với kỳ vọng của các hàm mũ. Với $\lambda < 0$, dùng $-f$. Cận đuôi là cận Chernoff với $\lambda = t/v$.
:::

Sergey Bobkov và Friedrich Götze đã chứng minh điều ngược lại trên một không gian mêtric khả li đầy đủ. Nếu cận thứ nhất trong @eq:lsi-transport-tail đúng với mọi hàm $1$-Lipschitz bị chặn $f$ thì @eq:lsi-transport đúng [@bobkovgotze1999].

Katalin Marton đã chứng minh các bất đẳng thức như vậy cho các phân phối tích. Mêtric ở đây đếm các tọa độ khác nhau, có trọng số.

::: theorem thm:lsi-marton (Bất đẳng thức Marton) {lean="none: không có trong Mathlib"}
Cho $S_1, \ldots, S_n$ là các không gian mêtric khả li với các tập Borel của chúng, $\mu = \mu_1 \otimes \cdots \otimes \mu_n$ là một tích các độ đo xác suất, và $c_1, \ldots, c_n > 0$. Với mêtric $d(x, y) = \sum c_i \mathbf{1}_{x_i \ne y_i}$ và mỗi độ đo xác suất $\nu$ trên tích,
$$ W_1(\nu, \mu)^2 \le \frac12 \sum_{i=1}^n c_i^2 \; D(\nu \Vert \mu) . $$ {#eq:lsi-marton}
:::

Chứng minh chuyển lần lượt từng tọa độ. Trong mỗi bước, ta giữ yên tại chỗ nhiều khối lượng nhất có thể, và bất đẳng thức Pinsker chặn phần còn lại.

::: proof
*Một tọa độ.* Cho $p \ge 0$ là một mật độ đối với một độ đo xác suất $\mu_i$, và đặt $a = \int (p - 1)^+ d\mu_i = \int (1 - p)^+ d\mu_i$. Khi đó $a = d_{TV}(p\mu_i, \mu_i)$: tập $\{p > 1\}$ cho giá trị $a$ trong @eq:lsi-tv, và không tập nào cho giá trị lớn hơn. Nếu $a > 0$, ta định nghĩa một phân phối trên $S_i \times S_i$ bởi
$$ \pi_p(B) = \int \mathbf{1}_B(x, x) \min(p(x), 1) \, d\mu_i(x) + \frac1a \iint \mathbf{1}_B(x, y) (p(x) - 1)^+ (1 - p(y))^+ \, d\mu_i(x) \, d\mu_i(y) . $$
Với $a = 0$, bỏ số hạng thứ hai. Phân phối biên thứ nhất có mật độ $\min(p, 1) + (p - 1)^+ = p$, và phân phối biên thứ hai có mật độ $\min(p, 1) + (1 - p)^+ = 1$. Khối lượng ở những điểm có $x \ne y$ không vượt quá $a$.

*Mọi tọa độ.* Giả sử $D(\nu \Vert \mu) < \infty$, gọi $h$ là mật độ của $\nu$, và gọi $h_k(x_1, \ldots, x_k)$ là kỳ vọng của $h$ theo các tọa độ còn lại đối với $\mu$. Đặt $p_k = h_k / h_{k-1}$ ở nơi $0 < h_{k-1} < \infty$, và $p_k = 1$ ở những nơi khác. Xem như một hàm của $x_k$, đây là một mật độ đối với $\mu_k$. Theo $\nu$, ta có $0 < h_{k-1} < \infty$ với xác suất $1$, và $p_k$ là mật độ của phân phối của $x_k$ theo $\nu$ khi cho trước $x_1, \ldots, x_{k-1}$. Ta dựng một cặp ngẫu nhiên $(X, Y)$ theo từng bước: khi cho trước $X_1, \ldots, X_{k-1}$ và $Y_1, \ldots, Y_{k-1}$, cặp $(X_k, Y_k)$ có phân phối $\pi_{p_k}$. Khi đó $X$ có phân phối $\nu$. Dù các tọa độ đã dựng trước đó nhận giá trị nào, $Y_k$ vẫn có phân phối $\mu_k$, nên $Y$ có phân phối $\mu$. Gọi $D_k$ là entropy tương đối của $p_k \mu_k$ đối với $\mu_k$; đây là một hàm của $X_1, \ldots, X_{k-1}$. Theo @thm:lsi-pinsker, $\mathbb{P}(X_k \ne Y_k) \le \mathbb{E} \sqrt{D_k/2}$, và bất đẳng thức Cauchy-Schwarz cho
$$ \mathbb{E} \, d(X, Y) \le \sum_{k=1}^n c_k \, \mathbb{E} \sqrt{D_k/2} \le \Big( \sum_{k=1}^n c_k^2 \Big)^{1/2} \Big( \frac12 \sum_{k=1}^n \mathbb{E} D_k \Big)^{1/2} . $$
Cuối cùng, $\log h(X) = \sum_k \log p_k(X_k)$, vì $h_0 = 1$ và $h_n = h$. Kỳ vọng của số hạng thứ $k$ là $\mathbb{E} D_k$, nên $\sum_k \mathbb{E} D_k = D(\nu \Vert \mu)$.
:::

Một hàm có các hiệu bị chặn bởi $c_i$ là $1$-Lipschitz đối với mêtric $d$. Vậy với các không gian mêtric khả li $S_i$ và $c_i > 0$, @prop:lsi-transport-concentration với $v = \frac14 \sum c_i^2$ chứng minh @thm:lsi-bounded-differences một lần nữa. Ghép cặp này cũng dùng được cho các biến phụ thuộc, nếu phân phối của $X_k$ ít phụ thuộc vào các biến đứng trước [@marton1996].

Với các không gian Euclid, bình phương khoảng cách là một chi phí tốt hơn. Gọi $W_2(\nu, \mu)^2$ là cận dưới đúng của $\int \lvert x - y \rvert^2 d\pi$ theo các ghép cặp $\pi$.

::: theorem thm:lsi-otto-villani (Định lý Otto và Villani) {lean="none: không có trong Mathlib; phát biểu được trích dẫn"}
Cho $\mu$ là một độ đo xác suất trên $\mathbb{R}^n$ có các mômen cấp hai hữu hạn và có mật độ $e^{-V}$. Giả sử $V$ khả vi liên tục hai lần, với các đạo hàm cấp hai bị chặn dưới. Nếu $\operatorname{Ent}_\mu(f^2) \le 2v \int \lvert \nabla f \rvert^2 d\mu$ với mọi hàm trơn $f$ bằng $0$ bên ngoài một hình cầu thì
$$ W_2(\nu, \mu)^2 \le 2v \, D(\nu \Vert \mu) \qquad \text{với mọi độ đo xác suất } \nu . $$ {#eq:lsi-otto-villani}
:::

Định lý này được lấy từ [@ottovillani2000]. Theo @thm:lsi-gauss, phân phối Gauss chuẩn tắc $\gamma^n$ thỏa mãn @eq:lsi-otto-villani với $v = 1$. Michel Talagrand đã chứng minh trường hợp này trước đó [@talagrand1996c]. Vì $W_1 \le W_2$, @prop:lsi-transport-concentration cho lại @thm:lsi-herbst.

::: check chk:lsi-transport
1. Hãy tính $W_1$ của hai phân phối, một phân phối tập trung tại điểm $x$ và một phân phối tập trung tại điểm $y$.
2. Vì sao $W_1 \le W_2$?
:::
