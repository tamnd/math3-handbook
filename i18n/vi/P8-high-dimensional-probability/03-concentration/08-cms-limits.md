---
title: "Khi nào không có sự tập trung"
source: content/P8-high-dimensional-probability/03-concentration/08-cms-limits.md
source_hash: "784bab71"
translator: agent
reviewed_by: ""
---

Các định lý cần ba điều: số chiều cao hoặc một hằng số Lipschitz nhỏ, một phân phối có đuôi nhẹ, và một hàm Lipschitz. Nếu thiếu một trong ba điều này, kết luận có thể sai.

::: example ex:cms-low-dimension (Số chiều thấp)
Trên mặt cầu $S^2$ trong $\mathbb{R}^3$, xét $f(\xi) = \xi_1$. Theo định lý Archimedes, $f(\theta)$ có phân phối đều trên $[-1, 1]$. Độ lệch chuẩn của nó là $\frac1{\sqrt3} = 0.58$. @thm:cms-sphere đúng ở đây, nhưng không cho thông tin gì. Với $n = 3$ và $c = \frac1{9\pi^2}$, cận $2e^{-cnt^2}$ lớn hơn $1$ với mọi $t \le 2$, và $2$ là đường kính của mặt cầu.
:::

::: example ex:cms-heavy (Phân phối có đuôi nặng)
Cho $X = (X_1, \ldots, X_n)$ có các tọa độ độc lập với $\mathbb{P}(X_i > t) = t^{-p}$ khi $t \ge 1$, trong đó $p > 2$. Phương sai hữu hạn. Hàm $f(x) = \max_i x_i$ là $1$-Lipschitz. Với $s > 0$ và $n$ đủ lớn để $sn^{1/p} \ge 1$,
$$ \mathbb{P}\big( \max_i X_i \le sn^{1/p} \big) = \Big( 1 - \frac{s^{-p}}n \Big)^n \to e^{-s^{-p}} \qquad (n \to \infty) . $$ {#eq:cms-heavy}
Giới hạn là một hàm liên tục và tăng của $s$. Vậy giá trị lớn nhất trải ra trên một khoảng có độ dài cỡ $n^{1/p}$, và không có cận nào cho các dao động của nó mà không phụ thuộc vào $n$. Với phân phối Gauss thì có một cận như vậy (@ex:cms-maximum).
:::

::: example ex:cms-not-lipschitz (Hàm không phải là hàm Lipschitz)
Hàm $f(x) = 1$ khi $x_1 > 0$ và $f(x) = 0$ khi $x_1 \le 0$ nhận mỗi giá trị với xác suất $\frac12$ đối với $\gamma^n$, dù $n$ là bao nhiêu.

Hàm $f(x) = \lvert x \rvert^2$ không phải là hàm Lipschitz trên $\mathbb{R}^n$, vì gradient $2x$ của nó không bị chặn. Phương sai của nó đối với $\gamma^n$ là $2n$, nên các dao động của nó tăng theo $n$. Gần mặt cầu $\lvert x \rvert = \sqrt n$, gradient có độ dài $2\sqrt n$, và điều này giải thích cỡ của các dao động. @exr:cms-average-lipschitz làm cho ý tưởng này chính xác.
:::

## Các chuẩn của một vectơ Gauss

Với $1 \le p < \infty$, đặt $\lVert x \rVert_p = (\sum \lvert x_i \rvert^p)^{1/p}$, và đặt $\lVert x \rVert_\infty = \max_i \lvert x_i \rvert$. Ta quy ước $\frac1p = 0$ khi $p = \infty$.

::: proposition prop:cms-lp (Các chuẩn của một vectơ Gauss) {lean="none: cần bất đẳng thức tập trung Gauss"}
Cho $1 \le p \le \infty$, và đặt $L_p = n^{1/p - 1/2}$ khi $p \le 2$ và $L_p = 1$ khi $p \ge 2$.

1. $L_p$ là hằng số Lipschitz nhỏ nhất của $\lVert \cdot \rVert_p$ trên $\mathbb{R}^n$. Vậy $\mathbb{P}\big( \big\lvert \lVert g \rVert_p - \mathbb{E} \lVert g \rVert_p \big\rvert \ge t \big) \le 2\exp\big( -\frac{2t^2}{\pi^2L_p^2} \big)$ với mọi $t \ge 0$.
2. Với $p < \infty$ và một biến $Z$ có phân phối $N(0, 1)$, $\sqrt{2/\pi} \, n^{1/p} \le \mathbb{E} \lVert g \rVert_p \le (\mathbb{E} \lvert Z \rvert^p)^{1/p} \, n^{1/p}$.
3. Với $p < \infty$ và $\varepsilon \ge 0$, đặt $q = \min(1, \frac2p)$. Khi đó
$$ \mathbb{P}\Big( \Big\lvert \frac{\lVert g \rVert_p}{\mathbb{E} \lVert g \rVert_p} - 1 \Big\rvert \ge \varepsilon \Big) \le 2 \exp\Big( -\frac{4\varepsilon^2n^q}{\pi^3} \Big) . $$ {#eq:cms-lp}
:::

::: proof
1. Theo bất đẳng thức tam giác, hằng số nhỏ nhất là giá trị lớn nhất của $\lVert x \rVert_p$ khi $\lvert x \rvert = 1$. Với $p \ge 2$, mọi tọa độ có $\lvert x_i \rvert \le 1$, nên $\sum \lvert x_i \rvert^p \le \sum x_i^2 = 1$ khi $p < \infty$, và $\lVert x \rVert_\infty \le 1$. Vectơ $e_1$ cho giá trị $1$. Với $p < 2$, bất đẳng thức Hölder (@thm:lsp-holder) với các số mũ $\frac2p$ và $\frac2{2-p}$ cho $\sum \lvert x_i \rvert^p \le n^{1 - p/2}$. Với vectơ $n^{-1/2}(1, \ldots, 1)$, dấu bằng xảy ra. Cận của đuôi là @thm:cms-gauss.

2. Hàm $u \mapsto u^{1/p}$ lõm trên $(0, \infty)$, nên bất đẳng thức Jensen cho $\mathbb{E} \lVert g \rVert_p \le (\mathbb{E} \sum \lvert g_i \rvert^p)^{1/p} = n^{1/p} (\mathbb{E} \lvert Z \rvert^p)^{1/p}$. Với cận dưới, ta dùng tính lồi của $u \mapsto u^p$ cho trung bình của $n$ số $\lvert g_i \rvert$. Tính lồi cho $\frac1n \sum \lvert g_i \rvert \le (\frac1n \sum \lvert g_i \rvert^p)^{1/p}$, và $\mathbb{E} \lvert g_i \rvert = \sqrt{2/\pi}$.

3. Đặt $t = \varepsilon \, \mathbb{E} \lVert g \rVert_p \ge \varepsilon \sqrt{2/\pi} \, n^{1/p}$ trong phần 1. Số mũ $\frac{2t^2}{\pi^2L_p^2}$ ít nhất là $\frac{4\varepsilon^2}{\pi^3} n^{2/p} L_p^{-2}$, và $n^{2/p}L_p^{-2}$ bằng $n$ khi $p \le 2$ và bằng $n^{2/p}$ khi $p \ge 2$.
:::

Với $p \le 2$, các dao động tương đối có cỡ $n^{-1/2}$, như với độ dài. Với $p > 2$, mệnh đề cho phép cỡ $n^{-1/p}$, lớn hơn. Với $p = \infty$, kỳ vọng của giá trị lớn nhất chỉ có cỡ $\sqrt{\log n}$, nên các dao động tương đối có cỡ không quá $1/\sqrt{\log n}$. @fig:cms-lp so sánh bốn chuẩn.

::: figure fig:cms-lp {fig=p8-cms-lp width=0.9}
Các chuẩn $\lVert g \rVert_p$ của các vectơ Gauss chuẩn tắc trong $\mathbb{R}^{1000}$ với $p = 1$, $2$, $4$ và $\infty$, chia cho kỳ vọng của chúng: các biểu đồ tần suất của $20000$ mẫu. Các độ lệch chuẩn tương đối là $0.024$, $0.022$, $0.026$ và $0.098$.
:::

Với $p$ cố định thỏa mãn $2 < p < \infty$, định lý không chặt. Áp dụng định lý giới hạn trung tâm cho $\sum \lvert g_i \rvert^p$, ta thấy các dao động tương đối trong trường hợp này cũng có cỡ $n^{-1/2}$. Hằng số Lipschitz $1$ đến từ hướng $e_1$, còn gradient tại một điểm điển hình nhỏ hơn nhiều.

::: check chk:cms-limits
1. Hàm $\lVert x \rVert_1/\sqrt n$ có phải là một hàm $1$-Lipschitz trên $\mathbb{R}^n$ không?
2. Cho $n = 10^6$. @eq:cms-lp cho cận nào với $p = 1$ và $\varepsilon = \frac1{100}$?
3. Cho $f$ là một hàm Lipschitz bị chặn. Trong @ex:cms-heavy, có cận nào cho các dao động của $f(X)$ mà không phụ thuộc vào $n$ không?
:::
