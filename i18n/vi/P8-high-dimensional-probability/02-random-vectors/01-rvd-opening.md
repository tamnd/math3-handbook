---
title: "Các điểm ở xa gốc tọa độ"
source: content/P8-high-dimensional-probability/02-random-vectors/01-rvd-opening.md
source_hash: "39e9d674"
translator: agent
reviewed_by: ""
---

Vì sao $\lvert g \rvert$ gần như hằng số khi $n$ lớn? Bình phương của độ dài là một tổng các số hạng độc lập,
$$ \lvert g \rvert^2 = g_1^2 + \cdots + g_n^2 , \qquad \mathbb{E} \lvert g \rvert^2 = n , \qquad \operatorname{Var} \lvert g \rvert^2 = n \operatorname{Var}(g_1^2) = n (3 - 1) = 2n . $$ {#eq:rvd-square-moments}
Một tổng như vậy sai khác với kỳ vọng của nó một lượng cỡ $\sqrt n$. Ở gần $n$, khi $\lvert g \rvert^2$ thay đổi một lượng $s$ thì $\lvert g \rvert$ thay đổi khoảng $s / (2 \sqrt n)$. Vậy một thay đổi cỡ $\sqrt n$ của bình phương trở thành một thay đổi cỡ $1$ của độ dài.

::: example ex:rvd-gaussian-length (Kỳ vọng và phương sai của độ dài)
Theo @prop:cvar-sphere-area và tọa độ cực (@thm:cvar-polar), $\lvert g \rvert$ có mật độ $p_n$ với
$$ p_n(r) = \frac{\sigma(S^{n-1})}{(2\pi)^{n/2}} \, r^{n-1} e^{-r^2/2} = \frac{r^{n-1} e^{-r^2/2}}{2^{n/2 - 1} \, \Gamma(n/2)} \qquad (r > 0) . $$ {#eq:rvd-length-density}
Tích phân của $r \, p_n(r)$ là một tích phân cùng loại với $n + 1$ thay cho $n$. Vậy
$$ \mathbb{E} \lvert g \rvert = \sqrt2 \; \frac{\Gamma\big(\frac{n+1}{2}\big)}{\Gamma\big(\frac n2\big)} , \qquad \operatorname{Var} \lvert g \rvert = n - \big( \mathbb{E} \lvert g \rvert \big)^2 . $$ {#eq:rvd-mean-length}

| $n$ | $\sqrt n$ | $\mathbb{E} \lvert g \rvert$ | $\operatorname{Var} \lvert g \rvert$ | độ lệch chuẩn |
| --- | --- | --- | --- | --- |
| $3$ | $1.732$ | $1.596$ | $0.4535$ | $0.673$ |
| $100$ | $10$ | $9.975$ | $0.4987$ | $0.706$ |
| $1000$ | $31.623$ | $31.615$ | $0.4999$ | $0.707$ |

Phương sai tiến tới $\frac12$ (@exr:rvd-variance-half). Trong mọi số chiều, phương sai nhỏ hơn $1$.
:::

Mật độ của $g$ lớn nhất tại gốc tọa độ, nhưng thể tích của lớp vỏ giữa các bán kính $r$ và $r + dr$ tăng như $r^{n-1}$. Tích của hai nhân tử trong @eq:rvd-length-density đạt giá trị lớn nhất tại $r = \sqrt{n - 1}$. Khi $n$ lớn, gần như toàn bộ thể tích của một hình cầu nằm gần biên của nó.

::: example ex:rvd-ball-shell (Thể tích của một hình cầu nằm gần biên)
Gọi $B$ là hình cầu đơn vị của $\mathbb{R}^n$. Hình cầu bán kính $1 - \frac1n$ có thể tích $(1 - \frac1n)^n \, m(B)$. Vậy lớp vỏ có bề dày $\frac1n$ ở sát biên chiếm phần $1 - (1 - \frac1n)^n$ của thể tích, và phần này tiến tới $1 - \frac1e = 0.632$. Với $n = 1000$, một lớp có bề dày $0.001$ chứa $63.2$ phần trăm của hình cầu.
:::

Để xét góc giữa hai vectơ Gauss độc lập $g$ và $h$, hãy cố định $h$. Tích $\langle g, h \rangle$ là một tổng các biến chuẩn độc lập, và tổng này có phương sai $\lvert h \rvert^2$, nên tích này có cỡ $\lvert h \rvert$. Côsin của góc là tích này chia cho $\lvert g \rvert \lvert h \rvert$, nên có cỡ $1/\sqrt n$. Với $n = 1000$, cỡ này là $0.032$, và góc bằng $90$ độ với độ lệch chuẩn $1.8$ độ. Mục tiếp theo thay phân phối chuẩn bằng một phân phối bất kỳ có các tọa độ dưới Gauss độc lập.

::: check chk:rvd-opening
1. Với bề dày $t$ nào thì lớp vỏ $1 - t < \lvert x \rvert \le 1$ chứa một nửa thể tích của hình cầu đơn vị trong số chiều $1000$?
2. Với $n = 2$, giá trị nào của $\lvert g \rvert$ có khả năng xảy ra nhất? Với một diện tích nhỏ cố định, chính $g$ có khả năng rơi vào vùng nào nhất?
:::
