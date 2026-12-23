---
title: "Vectơ dưới Gauss"
source: content/P8-high-dimensional-probability/02-random-vectors/05-rvd-sub-gaussian.md
source_hash: "35565f72"
translator: agent
reviewed_by: ""
---

Tính đẳng hướng cho mômen cấp hai của mọi hình chiếu. Bây giờ ta muốn kiểm soát cả các đuôi.

::: definition def:rvd-sub-gaussian (Vectơ dưới Gauss) {lean="none: Mathlib không có chuẩn dưới Gauss"}
Chuẩn dưới Gauss của một vectơ ngẫu nhiên $X$ trong $\mathbb{R}^n$ là
$$ \lVert X \rVert_{\psi_2} = \sup_{\lvert x \rvert = 1} \big\lVert \langle X, x \rangle \big\rVert_{\psi_2} . $$ {#eq:rvd-psi2}
Vectơ $X$ là một **vectơ dưới Gauss** nếu chuẩn này hữu hạn.
:::

Do tính thuần nhất, $\lVert \langle X, x \rangle \rVert_{\psi_2} \le \lVert X \rVert_{\psi_2} \lvert x \rvert$ với mọi $x$. Nếu mỗi tọa độ là dưới Gauss với chuẩn không quá $K$ thì bất đẳng thức tam giác (@prop:sgv-norm) và bất đẳng thức Cauchy-Schwarz cho
$$ \big\lVert \langle X, x \rangle \big\rVert_{\psi_2} \le \sum_{i=1}^n \lvert x_i \rvert \, \lVert X_i \rVert_{\psi_2} \le K \sqrt n \qquad (\lvert x \rvert = 1) , $$ {#eq:rvd-crude}
nên mọi vectơ bị chặn là dưới Gauss. Câu hỏi là chuẩn tăng thế nào theo $n$. Với vectơ Gauss, chuẩn không tăng: $\langle g, x \rangle$ có phân phối $N(0, 1)$ với mọi vectơ đơn vị $x$, nên $\lVert g \rVert_{\psi_2} = \sqrt{8/3}$ trong mọi số chiều. Trong trường hợp tổng quát, tính độc lập khử nhân tử $\sqrt n$.

::: proposition prop:rvd-product (Các tọa độ độc lập) {lean="none: Mathlib không có chuẩn dưới Gauss"}
Cho $X_1, \ldots, X_n$ độc lập và dưới Gauss với kỳ vọng $0$. Khi đó
$$ \max_i \lVert X_i \rVert_{\psi_2} \le \lVert (X_1, \ldots, X_n) \rVert_{\psi_2} \le C \max_i \lVert X_i \rVert_{\psi_2} . $$
:::

::: proof
Cận dưới dùng các vectơ đơn vị $x = e_i$. Với cận trên, gọi $K$ là giá trị lớn nhất và cho $\lvert x \rvert = 1$. Các biến $x_i X_i$ độc lập và có kỳ vọng $0$, nên @prop:sgv-sum cho $\lVert \sum x_i X_i \rVert_{\psi_2}^2 \le \frac{16}{3} \sum x_i^2 \lVert X_i \rVert_{\psi_2}^2 \le \frac{16}{3} K^2$. Vậy $C = 4/\sqrt3$ là đủ.
:::

Với hình lập phương của các dấu, $\lVert \varepsilon_i \rVert_{\psi_2} = 1/\sqrt{\log 2}$, nên chuẩn của nó không vượt quá $2.78$. Các tọa độ của một điểm trên mặt cầu không độc lập, vì các bình phương của chúng có tổng $1$. Với mặt cầu, phân phối Gauss giúp ta. Theo @lem:rvd-direction, độ dài của $g$ độc lập với hướng, và việc lấy kỳ vọng theo độ dài chỉ có thể làm một mômen mũ tăng lên.

::: theorem thm:rvd-sphere (Mặt cầu là dưới Gauss) {lean="none: Mathlib không có chuẩn dưới Gauss"}
Cho $\theta$ có phân phối đều trên $S^{n-1}$. Khi đó $\lVert \sqrt n \, \theta \rVert_{\psi_2} \le C$. Hằng số $C = \sqrt{8/3}$, là chuẩn của một vectơ Gauss chuẩn tắc, là đủ với mọi $n$. Vậy với mọi vectơ đơn vị $x$ và mọi $t \ge 0$,
$$ \mathbb{P}\big( \lvert \langle \theta, x \rangle \rvert \ge t \big) \le 2 e^{-3 n t^2 / 8} . $$ {#eq:rvd-sphere-tail}
:::

::: proof
Cho $x$ là một vectơ đơn vị. Đặt $r = \lvert g \rvert$ và $\theta = g / \lvert g \rvert$. Theo @lem:rvd-direction, $\theta$ có phân phối đều trên mặt cầu và độc lập với $r$. Đặt $s^2 = 8/3$. Biến $\langle g, x \rangle = r \langle \theta, x \rangle$ có phân phối $N(0, 1)$ và chuẩn $s$, nên theo @eq:sgv-attained và định lý Tonelli
$$ 2 \ge \mathbb{E} \exp\Big( \frac{r^2 \langle \theta, x \rangle^2}{s^2} \Big) = \int_{S^{n-1}} \mathbb{E} \exp\Big( \frac{r^2 \langle \xi, x \rangle^2}{s^2} \Big) \, d\sigma_{n-1}(\xi) . $$
Với $\xi$ cố định, hàm $u \mapsto \exp(u \langle \xi, x \rangle^2 / s^2)$ là lồi. Bất đẳng thức Jensen (@prop:lsp-jensen) với $u = r^2$ và $\mathbb{E}[r^2] = n$ chặn dưới kỳ vọng bên trong bởi $\exp(n \langle \xi, x \rangle^2 / s^2)$. Vậy
$$ 2 \ge \int_{S^{n-1}} \exp\Big( \frac{n \langle \xi, x \rangle^2}{s^2} \Big) \, d\sigma_{n-1}(\xi) = \mathbb{E} \exp\Big( \frac{\langle \sqrt n \, \theta, x \rangle^2}{s^2} \Big) , $$
tức là $\lVert \langle \sqrt n \, \theta, x \rangle \rVert_{\psi_2} \le s$. Bất đẳng thức Markov cho @eq:rvd-sphere-tail.
:::

Không có hằng số nào nhỏ hơn mà đúng cho mọi $n$ cùng một lúc. Theo @thm:rvd-maxwell, biến $Y_n = \langle \sqrt n \, \theta, x \rangle$ hội tụ theo phân phối đến một biến $Z$ có phân phối $N(0, 1)$. Giả sử $\lVert Y_n \rVert_{\psi_2} \le s$ với mọi $n$. Với mỗi $m$, hàm $\min(e^{y^2/s^2}, m)$ bị chặn và liên tục, nên kỳ vọng của nó với $Z$ là giới hạn của các kỳ vọng với $Y_n$, và không vượt quá $2$. Khi $m \to \infty$, định lý hội tụ đơn điệu (@thm:mct-monotone) cho $\mathbb{E} \, e^{Z^2/s^2} \le 2$, nên $s \ge \lVert Z \rVert_{\psi_2} = \sqrt{8/3}$.

Phân phối thứ tư của bộ sưu tập có một dáng điệu khác.

::: example ex:rvd-basis (Một vectơ ngẫu nhiên của cơ sở)
Đặt $X = \sqrt n \, e_J$. Với $x = e_1$, biến $\langle X, x \rangle$ là $\sqrt n$ với xác suất $\frac1n$ và là $0$ trong trường hợp còn lại. Kỳ vọng của $\exp(\langle X, x \rangle^2 / s^2)$ là $1 + \frac1n (e^{n/s^2} - 1)$, và bằng $2$ khi $e^{n/s^2} = n + 1$. Vậy
$$ \lVert X \rVert_{\psi_2} \ge \sqrt{\frac{n}{\log(n + 1)}} , $$ {#eq:rvd-basis-norm}
và @exr:rvd-basis-norm cho thấy đây là một đẳng thức. Với $n = 10000$, chuẩn là $33.0$. Không vectơ nào có độ dài $\sqrt n$ có chuẩn lớn hơn $\sqrt{n/\log 2} = 120$.
:::

Lý do là cơ sở có ít điểm. Cho $X$ đẳng hướng và có phân phối đều trên $N$ điểm của $\mathbb{R}^n$, và đặt $K = \lVert X \rVert_{\psi_2}$. Vì $\mathbb{E} \lvert X \rvert^2 = n$, có một điểm $a$ trong các điểm đó với $\lvert a \rvert \ge \sqrt n$. Hình chiếu lên hướng của $a$ cho $2 \ge \frac1N e^{\lvert a \rvert^2/K^2} \ge \frac1N e^{n/K^2}$, nên
$$ N \ge \tfrac12 \, e^{n/K^2} . $$ {#eq:rvd-few-points}
Vậy nếu chuẩn không vượt quá một hằng số thì số điểm phải tăng theo hàm mũ của $n$.

::: check chk:rvd-sub-gaussian
1. Cho $X = (X_1, X_1, \ldots, X_1)$ với một dấu ngẫu nhiên $X_1$. Giá trị $\lVert X \rVert_{\psi_2}$ là bao nhiêu?
2. Với những $t$ nào thì @eq:rvd-sphere-tail cho một xác suất không quá $10^{-6}$ trong số chiều $1000$?
3. Vectơ $\xi g$ của @ex:rvd-mixture có phải là dưới Gauss với một chuẩn không phụ thuộc vào $n$ không?
:::
