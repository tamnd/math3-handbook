---
title: "Phiếm hàm Ent"
source: content/P8-high-dimensional-probability/05-entropy-method/03-lsi-entropy.md
source_hash: "afa79f68"
translator: agent
reviewed_by: ""
---

Phương sai của $Y$ là kỳ vọng của $Y^2$ trừ đi bình phương của kỳ vọng. Đại lượng kiểm soát $\mathbb{E} e^{\lambda Z}$ có cùng dạng, với hàm lồi $y \log y$ thay cho $y^2$.

::: definition def:lsi-entropy (Entropy của một biến ngẫu nhiên)
Cho $Y \ge 0$ là một biến ngẫu nhiên khả tích. **Phiếm hàm entropy** của $Y$ là
$$ \operatorname{Ent}(Y) = \mathbb{E}[Y \log Y] - \mathbb{E}Y \, \log \mathbb{E}Y . $$ {#eq:lsi-entropy}
:::

Vì $y \log y \ge -\frac1e$, kỳ vọng thứ nhất tồn tại, và có thể bằng $+\infty$. Từ $\log x \le x - 1$ ta có $y \log \frac ym \ge y - m$ với $y \ge 0$ và $m > 0$. Nếu $\mathbb{E}Y = 0$ thì $Y = 0$ với xác suất $1$, và $\operatorname{Ent}(Y) = 0$. Nếu $m = \mathbb{E}Y > 0$ thì lấy kỳ vọng hai vế của bất đẳng thức trên với $y = Y$, ta được $\operatorname{Ent}(Y) \ge 0$. Đẳng thức chỉ xảy ra khi $Y$ là hằng số với xác suất $1$. Khi nhân $Y$ với một số, entropy thay đổi như kỳ vọng: $\operatorname{Ent}(cY) = c \operatorname{Ent}(Y)$ với $c \ge 0$. @fig:lsi-entropy cho thấy entropy của một biến có hai giá trị.

::: figure fig:lsi-entropy {fig=p8-lsi-entropy width=0.72 panels=1}
Đường cong $y \log y$ và dây cung nối hai điểm của nó tại $y = 0.2$ và $y = 2$. Nếu $Y$ nhận mỗi giá trị trong hai giá trị này với xác suất $\frac12$ thì $\operatorname{Ent}(Y)$ là khoảng hở theo phương thẳng đứng tại kỳ vọng $1.1$ (đoạn đậm). Entropy này là $0.427$.
:::

Phương sai của $Z$ là cận trên đúng của $2\mathbb{E}[ZT] - \mathbb{E}T^2$ theo các biến $T$ có $\mathbb{E}T = 0$. Entropy cũng có một công thức đối ngẫu, và công thức này tuyến tính theo $Y$.

::: theorem thm:lsi-entropy-dual (Công thức đối ngẫu của entropy) {lean="none: không có trong Mathlib ở dạng này"}
Cho $Y \ge 0$ khả tích. Khi đó
$$ \operatorname{Ent}(Y) = \sup \big\{ \mathbb{E}[YT] : T \text{ là biến ngẫu nhiên bị chặn với } \mathbb{E}e^T = 1 \big\} , $$ {#eq:lsi-entropy-dual}
và chỉ cần xét các hàm $T$ của $Y$.
:::

::: proof
Nếu $\mathbb{E}Y = 0$ thì hai vế đều bằng $0$. Giả sử $m = \mathbb{E}Y > 0$. Với $y > 0$ và $s \in \mathbb{R}$, thay $x = m e^s / y$ vào $\log x \le x - 1$ rồi nhân với $y$. Ta được
$$ ys \le y \log \frac ym - y + m e^s , $$
và bất đẳng thức này cũng đúng với $y = 0$. Thay $y = Y$, $s = T$ rồi lấy kỳ vọng. Khi đó $\mathbb{E}[YT] \le \operatorname{Ent}(Y) - m + m\,\mathbb{E}e^T = \operatorname{Ent}(Y)$.

Đẳng thức sẽ xảy ra với $T = \log \frac Ym$, nhưng biến này không bị chặn. Vì vậy cho $T_k$ là $\log \frac Ym$, được thay bằng $k$ ở nơi nó lớn hơn $k$ và bằng $-k$ ở nơi nó nhỏ hơn $-k$. Khi đó $e^{T_k} \le \frac Ym + 1$, và $\mathbb{E} e^{T_k} \to \mathbb{E} \frac Ym = 1$ theo định lý hội tụ bị trội. Phần của $Y T_k$ trên $\{Y < m\}$ có giá trị trong $[-\frac me, 0]$ và hội tụ đến $Y \log \frac Ym$. Phần trên $\{ Y \ge m \}$ tăng dần đến $Y \log \frac Ym$. Vậy $\mathbb{E}[YT_k] \to \operatorname{Ent}(Y)$, kể cả khi giới hạn là $\infty$. Các biến $T_k - \log \mathbb{E}e^{T_k}$ thỏa mãn điều kiện trong @eq:lsi-entropy-dual, và kỳ vọng của tích của chúng với $Y$ có cùng giới hạn.
:::

Ký hiệu $\operatorname{Ent}^{(i)}(Y)$ chỉ entropy của $Y$ lấy theo riêng $X_i$, với các tọa độ khác cố định.

::: theorem thm:lsi-tensorization (Entropy của một hàm của các biến độc lập) {lean="none: không có trong Mathlib"}
Cho $Y = f(X) \ge 0$ khả tích. Khi đó
$$ \operatorname{Ent}(Y) \le \sum_{i=1}^n \mathbb{E} \operatorname{Ent}^{(i)}(Y) . $$ {#eq:lsi-tensorization}
:::

::: proof
Cho $T$ là một hàm bị chặn của $X$ với $\mathbb{E}e^T = 1$. Dùng các kỳ vọng $\mathbb{E}_k$ theo $X_{k+1}, \ldots, X_n$, ta đặt
$$ T_k = \log \frac{\mathbb{E}_k e^T}{\mathbb{E}_{k-1} e^T} \qquad (k = 1, \ldots, n) . $$
Các biến này bị chặn, và $T_1 + \cdots + T_n = \log e^T - \log \mathbb{E}e^T = T$. Theo định lý Fubini, $\mathbb{E}^{(k)} \mathbb{E}_k e^T = \mathbb{E}_{k-1} e^T$. Mẫu số không chứa $X_k$, nên $\mathbb{E}^{(k)} e^{T_k} = 1$. Bây giờ áp dụng @thm:lsi-entropy-dual cho biến $X_k$, với các tọa độ khác cố định. Ta được $\mathbb{E}^{(k)}[Y T_k] \le \operatorname{Ent}^{(k)}(Y)$. Do đó
$$ \mathbb{E}[YT] = \sum_{k=1}^n \mathbb{E} \, \mathbb{E}^{(k)} [Y T_k] \le \sum_{k=1}^n \mathbb{E} \operatorname{Ent}^{(k)}(Y) . $$
Cận trên đúng theo $T$ là $\operatorname{Ent}(Y)$.
:::

Vậy một bất đẳng thức cho entropy trên mỗi nhân tử $S_i$ cho một bất đẳng thức trên tích, và số chiều chỉ xuất hiện qua số lượng các số hạng. Với các biến rời rạc, @eq:lsi-tensorization bao hàm bất đẳng thức $H(X) \le \sum H(X_i)$ của lý thuyết thông tin (@exr:lsi-subadditivity).

::: check chk:lsi-entropy
1. Hãy tính $\operatorname{Ent}(e^{\lambda g_1})$ với một biến chuẩn tắc $g_1$.
2. Cận trên đúng trong @eq:lsi-entropy-dual đạt được tại $T$ nào, nếu $a \le Y \le b$ với $0 < a \le b$?
:::
