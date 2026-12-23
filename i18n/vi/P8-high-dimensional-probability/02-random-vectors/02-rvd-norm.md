---
title: "Độ dài của một vectơ"
source: content/P8-high-dimensional-probability/02-random-vectors/02-rvd-norm.md
source_hash: "033d4b67"
translator: agent
reviewed_by: ""
---

Cho $X = (X_1, \ldots, X_n)$ có các tọa độ độc lập với $\mathbb{E}[X_i^2] = 1$. Như trước, $\mathbb{E} \lvert X \rvert^2 = n$. Nếu các mômen cấp bốn bị chặn thì bất đẳng thức Chebyshev đã cho một lớp vỏ có bề dày bị chặn, nhưng với các cận đuôi yếu. Các tọa độ dưới Gauss cho nhiều hơn.

::: theorem thm:rvd-norm (Độ dài của một vectơ ngẫu nhiên) {lean="none: Mathlib không có chuẩn dưới Gauss"}
Cho $X_1, \ldots, X_n$ là các biến ngẫu nhiên độc lập với $\mathbb{E}[X_i^2] = 1$ và $\lVert X_i \rVert_{\psi_2} \le K$ với mọi $i$. Khi đó
$$ \big\lVert \lvert X \rvert - \sqrt n \big\rVert_{\psi_2} \le C K^2 . $$ {#eq:rvd-norm}
Với mọi $t \ge 0$,
$$ \mathbb{P}\big( \big\lvert \lvert X \rvert - \sqrt n \big\rvert \ge t \big) \le 2 \exp\Big( - \frac{t^2}{25 K^4} \Big) . $$ {#eq:rvd-norm-tail}
:::

Các tọa độ không cần có cùng phân phối hay có kỳ vọng $0$. Bình phương $\lvert X \rvert^2$ là một tổng các biến độc lập có đuôi chỉ giảm như hàm mũ, nên bất đẳng thức Bernstein cho một cận với hai chế độ. Ở gần kỳ vọng, số mũ có bậc hai theo độ lệch của $\lvert X \rvert^2$, còn ở xa thì số mũ có bậc nhất. Phép lấy căn khắc phục chỗ yếu này: ở xa kỳ vọng, để độ dài lệch một lượng $t$ thì bình phương phải lệch một lượng cỡ $t^2$.

::: proof
Trước hết, $K \ge 1$. Theo @eq:sgv-attained và $e^x \ge 1 + x$, $2 \ge \mathbb{E} \exp(X_1^2/K^2) \ge 1 + 1/K^2$.

*Các số hạng.* Đặt $Y_i = X_i^2 - 1$. Các biến này độc lập và có kỳ vọng $0$. Theo @lem:sgv-product, $\lVert X_i^2 \rVert_{\psi_1} = \lVert X_i \rVert_{\psi_2}^2 \le K^2$, còn hằng số $1$ có chuẩn $1/\log 2 < 1.5$, vì $e^{1/s} \le 2$ khi $s \ge 1/\log 2$. Bất đẳng thức tam giác của chuẩn (@sec:sgv-psi1) và $K \ge 1$ cho $\lVert Y_i \rVert_{\psi_1} \le K^2 + 1.5 \le L$ với $L = \frac52 K^2$.

*Bất đẳng thức Bernstein.* Cho $u \ge 0$. Cận của @thm:sgv-bernstein cho $\sum Y_i$ tại $nu$ có $V \le n L^2$ và $M \le L$. Áp dụng cận này cho các $Y_i$ và cho các $-Y_i$, ta được
$$ \mathbb{P}\Big( \Big\lvert \frac{\lvert X \rvert^2}{n} - 1 \Big\rvert \ge u \Big) \le 2 \exp\Big( - n \min\Big( \frac{u^2}{4 L^2} , \frac{u}{2L} \Big) \Big) . $$ {#eq:rvd-square-tail}

*Từ bình phương đến độ dài.* Với $z \ge 0$ và $\delta \ge 0$, $\lvert z - 1 \rvert \ge \delta$ kéo theo $\lvert z^2 - 1 \rvert \ge \max(\delta, \delta^2)$. Thật vậy, $\lvert z^2 - 1 \rvert = \lvert z - 1 \rvert (z + 1)$, và $z + 1$ ít nhất là $1$ và ít nhất là $\lvert z - 1 \rvert$. Lấy $z = \lvert X \rvert / \sqrt n$ và $u = \max(\delta, \delta^2)$. Khi đó $u^2 \ge \delta^2$ và $u \ge \delta^2$, còn $4L^2 \ge 2L$ vì $L \ge 1$. Vậy giá trị nhỏ nhất trong @eq:rvd-square-tail ít nhất là $\delta^2 / (4L^2)$, và
$$ \mathbb{P}\big( \big\lvert \lvert X \rvert - \sqrt n \big\rvert \ge \delta \sqrt n \big) \le 2 \exp\Big( - \frac{n \delta^2}{4 L^2} \Big) = 2 \exp\Big( - \frac{n \delta^2}{25 K^4} \Big) . $$
Với $\delta = t / \sqrt n$, đây là @eq:rvd-norm-tail. Bước từ đuôi đến chuẩn trong @thm:sgv-equivalence, từ (1) đến (3), làm mất nhân tử $\sqrt3$. Vậy @eq:rvd-norm đúng với $C = 5 \sqrt3 < 9$.
:::

Cận này không chứa $n$. Trong trường hợp Gauss, $K = \sqrt{8/3}$, cận có cỡ đúng nhưng con số không đúng: độ lệch chuẩn nhỏ hơn $1$, còn $C K^2$ là $23$. Chương 5 chứng minh $\mathbb{P}(\lvert g \rvert \ge \mathbb{E} \lvert g \rvert + t) \le e^{-t^2/2}$, với số mũ tốt nhất. Trong @fig:rvd-shell, khi $n$ tăng, các mật độ dời sang phải và giữ nguyên bề rộng.

::: figure fig:rvd-shell {fig=p8-rvd-shell width=0.9}
Mật độ của $\lvert g \rvert$ với một vectơ Gauss chuẩn tắc trong số chiều $n = 1$, $3$, $10$, $30$ và $100$. Các chấm trên trục là các điểm $\sqrt n$.
:::

Định lý cũng cho thông tin về kỳ vọng và phương sai. Theo phần 3 của @prop:sgv-norm, biến $Z = \lvert X \rvert - \sqrt n$ có $\mathbb{E}[Z^2] \le \lVert Z \rVert_{\psi_2}^2$. Vậy với hằng số $C$ của định lý
$$ \sqrt n - C K^2 \le \mathbb{E} \lvert X \rvert \le (\mathbb{E} \lvert X \rvert^2)^{1/2} = \sqrt n , \qquad \operatorname{Var} \lvert X \rvert \le \mathbb{E}[Z^2] \le C^2 K^4 . $$ {#eq:rvd-norm-mean}

::: example ex:rvd-sparse (Vì sao cận phải phụ thuộc vào K)
Cho $X_i = 0$ với xác suất $1 - p$ và $X_i = \pm p^{-1/2}$, mỗi giá trị với xác suất $\frac p2$. Khi đó $\mathbb{E}[X_i^2] = 1$, và $\lvert X \rvert^2 = N/p$, trong đó $N$ là số tọa độ khác $0$. Với $p = \frac1n$, độ dài là $0$ với xác suất $(1 - \frac1n)^n$, gần $\frac1e$. Ở đây $K$ tăng theo $n$: điều kiện $1 - p + p \, e^{1/(p K^2)} \le 2$ cho $K^2 = n / \log(n + 1)$, và vế phải của @eq:rvd-norm lớn hơn $\sqrt n$.
:::

::: check chk:rvd-norm
1. Cho $X$ có phân phối đều trên $\{-1, 1\}^n$. Giá trị $\lvert X \rvert - \sqrt n$ là bao nhiêu, và định lý nói gì về giá trị này?
2. Bước nào của chứng minh không còn đúng nếu các tọa độ không độc lập?
3. Các tọa độ có $\mathbb{E}[X_i^2] = \sigma^2$ thay cho $1$. Khi đó cận là gì?
:::
