---
title: "Định lý Brouwer"
source: content/C21-game-theory/03-nash-fixed-points/03-nfix-brouwer.md
source_hash: "f6b277e2"
translator: agent
reviewed_by: ""
---

Bổ đề Sperner là một phát biểu về các lưới hữu hạn. Một phép lấy giới hạn biến nó thành một phát biểu về các [[continuous-function|ánh xạ liên tục]]: định lý điểm bất động của Brouwer.

::: theorem thm:nfix-brouwer (Định lý điểm bất động Brouwer) {lean="none: Mathlib không có định lý điểm bất động Brouwer"}
Cho $K \subseteq \mathbb{R}^d$ là một [[convex-set|tập lồi]] [[compact-set|compact]] khác rỗng, và cho $f \colon K \to K$ liên tục. Khi đó $f$ có một [[fixed-point|điểm bất động]]: có một $x \in K$ với $f(x) = x$.
:::

Kế hoạch của chứng minh:

- trước hết cho $K = \Delta_{n + 1}$, và gán cho mỗi $v \in V_k$ một chỉ số $i$ với $v_i > 0$ và $f_i(v / k) \le v_i / k$;
- bổ đề Sperner cho một ô đủ nhãn với mỗi $k$, và các điểm của ô đó cách nhau không quá $1 / k$;
- một dãy con của các ô này hội tụ về một điểm $x$ với $f_i(x) \le x_i$ với mọi $i$, và các tổng buộc $f(x) = x$;
- với một $K$ tổng quát, đặt $K$ trong một đơn hình lớn $S$, và áp dụng trường hợp đầu cho $f \circ P_K$ trên $S$.

::: proof
Bước 1: $K = \Delta_{n + 1} \subseteq \mathbb{R}^{n + 1}$. Viết $f = (f_0, \dots, f_n)$. Cho $x \in \Delta_{n + 1}$. Nếu $f_i(x) > x_i$ với mọi $i$ có $x_i > 0$, thì
$$ 1 = \sum_{i} f_i(x) \ge \sum_{x_i > 0} f_i(x) > \sum_{x_i > 0} x_i = 1 , $$
điều này sai. Vậy với mọi $x \in \Delta_{n + 1}$ có một $i$ với $x_i > 0$ và $f_i(x) \le x_i$. Với $k \ge 1$ và $v \in V_k$, cho $\lambda_k(v)$ là $i$ nhỏ nhất như vậy với $x = v / k$. Khi đó $\lambda_k(v) \in \operatorname{supp} v$, nên $\lambda_k$ là một phép gán nhãn Sperner.

Theo @thm:nfix-sperner, có một ô đủ nhãn đối với $\lambda_k$. Gọi các điểm của nó là $u^{k, 0}, \dots, u^{k, n}$, với $\lambda_k(u^{k, i}) = i$, và đặt $x^{k, i} = u^{k, i} / k$. Khi đó
$$ f_i(x^{k, i}) \le x^{k, i}_i \quad (i = 0, \dots, n) , \qquad | x^{k, i}_j - x^{k, 0}_j | \le \frac{1}{k} \quad (i, j = 0, \dots, n) , $$
trong đó sự kiện thứ hai là @eq:nfix-near chia cho $k$. Tập $\Delta_{n + 1}$ đóng và bị chặn. Theo @thm:bolzano-weierstrass-rn, có $k_1 < k_2 < \dots$ với $x^{k_m, 0} \to x$, và $x \in \Delta_{n + 1}$ vì tập này đóng. Theo sự kiện thứ hai, $x^{k_m, i} \to x$ với mỗi $i$. Vì $f_i$ liên tục, sự kiện thứ nhất cho $f_i(x) \le x_i$ với mỗi $i$. Cả $f(x)$ và $x$ đều nằm trong $\Delta_{n + 1}$, nên $\sum_i (x_i - f_i(x)) = 1 - 1 = 0$. Một tổng các số $\ge 0$ bằng $0$ chỉ khi mỗi số bằng $0$. Vậy $f(x) = x$.

Bước 2: một đơn hình ở vị trí bất kỳ. Cho $S \subseteq \mathbb{R}^d$, và cho $h \colon \Delta_{d + 1} \to S$ là một song ánh sao cho $h$ và $h^{-1}$ liên tục. Nếu $g \colon S \to S$ liên tục, thì $h^{-1} \circ g \circ h$ ánh xạ $\Delta_{d + 1}$ một cách liên tục vào chính nó. Bước 1 cho một điểm bất động $x$, và khi đó $g(h(x)) = h(x)$. Ta dùng điều này với $a > 0$, $M = d a$ và
$$ S = \{ y \in \mathbb{R}^d : y_j \ge -M \text{ với } j = 1, \dots, d , \ y_1 + \dots + y_d \le M \} , \qquad h(x)_j = -M + (d + 1) M x_j . $$
Ở đây $x = (x_0, \dots, x_d)$. Khi đó $h(x)_j \ge -M$, và $\sum_j h(x)_j = -d M + (d + 1) M (1 - x_0) \le M$. Ánh xạ ngược là $x_j = (y_j + M) / ((d + 1) M)$ với $j \ge 1$ và $x_0 = (M - \sum_j y_j) / ((d + 1) M) \ge 0$. Cả hai ánh xạ đều afin, nên chúng liên tục.

Bước 3: trường hợp tổng quát. Tập $K$ bị chặn, nên $K \subseteq [-a, a]^d$ với một $a > 0$ nào đó. Khi đó mỗi $y \in K$ có $y_j \ge -a \ge -M$ và $\sum_j y_j \le d a = M$, nên $K \subseteq S$. Tập $K$ đóng, lồi và khác rỗng. Vậy phép chiếu $P_K$ tồn tại theo @thm:cvxs-projection, và nó liên tục theo @prop:cvxs-nonexpansive. Ánh xạ $g = f \circ P_K$ liên tục từ $S$ vào $K \subseteq S$. Theo Bước 2, nó có một điểm bất động $y$. Khi đó $y = f(P_K y) \in K$, nên $P_K y = y$ và $f(y) = g(y) = y$. @fig:nfix-projection vẽ bước này.
:::

::: figure fig:nfix-projection {fig=c21-nfix-projection width=0.6}
Bước 3 của chứng minh với $d = 2$. Tập $K$ nằm trong tam giác $S$. Một điểm $y$ của $S$ đi trước hết đến điểm gần nhất $P_K y$ của nó trong $K$, rồi đến $f(P_K y)$ trong $K$. Một điểm bất động của $f \circ P_K$ nằm trong $K$, nơi $P_K$ không thay đổi gì.
:::

::: remark rem:nfix-ball (Hình cầu)
Hình cầu đơn vị đóng là compact và lồi. Vậy @thm:nfix-brouwer chứng minh @thm:cmap-brouwer, định lý mà N3 phát biểu cho hình cầu. Cả hai giả thiết về $K$ đều cần: hình tròn mở và đường tròn có các ánh xạ liên tục vào chính chúng mà không có điểm bất động (@exr:nfix-disc-circle).
:::

## Một phép gán nhãn mà ta tính được

Lấy $n = 2$ và ánh xạ $f(x_0, x_1, x_2) = (x_1, x_2, x_0)$ của $\Delta_3$, ánh xạ này quay tam giác một phần ba vòng. Điểm bất động duy nhất của nó là tâm $(1/3, 1/3, 1/3)$. Quy tắc của Bước 1 trở thành: $\lambda(v)$ là $i$ nhỏ nhất với $v_i > 0$ và $v_{i + 1} \le v_i$, trong đó $v_3$ nghĩa là $v_0$. Trên $V_3$, quy tắc này cho

| $v$ | $(3,0,0)$ | $(2,1,0)$ | $(1,2,0)$ | $(0,3,0)$ | $(2,0,1)$ | $(1,1,1)$ | $(0,2,1)$ | $(1,0,2)$ | $(0,1,2)$ | $(0,0,3)$ |
|---|---|---|---|---|---|---|---|---|---|---|
| $\lambda(v)$ | $0$ | $0$ | $1$ | $1$ | $0$ | $0$ | $1$ | $0$ | $2$ | $2$ |

Ví dụ, với $v = (1, 2, 0)$: chỉ số $0$ không thỏa, vì $v_1 = 2 > 1$, và chỉ số $1$ thỏa, vì $v_2 = 0 \le 2$. Trong chín ô Kuhn, có một ô đủ nhãn. Đó là ô $\{ (0, 1, 2), (0, 2, 1), (1, 1, 1) \}$, với các nhãn $2$, $1$ và $0$, và nó chứa tâm. Trên cạnh $v_2 = 0$, các nhãn là $0, 0, 1, 1$, nên cạnh này có đúng một cửa, giữa $(2, 1, 0)$ và $(1, 2, 0)$. Phép đi qua các cửa của @sec:nfix-sperner bắt đầu tại đó. Nó đi qua ô có điểm thứ ba $(1, 1, 1)$, rồi qua ô có điểm thứ ba $(0, 2, 1)$, và đến ô đủ nhãn. Với $k$ lớn hơn, các ô đủ nhãn đến gần tâm hơn, đúng như Bước 1 nói là chúng phải như vậy.

::: check chk:nfix-brouwer
1. Tìm một ánh xạ liên tục từ $[0, 1)$ vào chính nó mà không có điểm bất động. Giả thiết nào của @thm:nfix-brouwer không thỏa?
2. Trong Bước 1, vì sao $f_i(x) \le x_i$ với mọi $i$ không cho $f(x) = x$ khi $f$ ánh xạ vào một tập lớn hơn $\Delta_{n + 1}$?
:::
