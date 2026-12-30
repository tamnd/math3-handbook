---
title: "Trò chơi trên hình vuông"
source: content/C21-game-theory/02-zero-sum-games/06-zsum-square.md
source_hash: "d5882f1d"
translator: agent
reviewed_by: ""
---

Bây giờ mỗi người chơi chọn một số trong $[0, 1]$. Khi đó một chiến lược hỗn hợp là một phân phối xác suất trên $[0, 1]$, và tập các phân phối không phải là một đơn hình trong một $\mathbb{R}^d$ nào đó. Vậy cả @thm:zsum-minimax lẫn @thm:zsum-sion đều không áp dụng trực tiếp được. Ta xấp xỉ trò chơi bằng các trò chơi ma trận trên các lưới ngày càng mịn.

::: definition def:zsum-game-on-the-square (Trò chơi trên hình vuông) {lean="none: không dự định nối với Lean"}
Một **trò chơi trên hình vuông** là một trò chơi tổng bằng không $([0, 1], [0, 1], u)$ với một hàm Borel bị chặn $u$. Trò chơi hỗn hợp của nó có các chiến lược là các phân phối $\mu$ và $\nu$ trên $[0, 1]$, và lợi ích
$$ U(\mu, \nu) = \int \!\! \int u(x, y) \, d\mu(x) \, d\nu(y) . $$
:::

Theo định lý Fubini (@thm:fub-fubini), thứ tự của hai tích phân không quan trọng. Viết $G_\mu(y) = \int u(x, y) \, d\mu(x)$ cho những gì $\mu$ nhận được trước chiến lược thuần $y$. Vì $U(\mu, \nu) = \int G_\mu \, d\nu$ là một trung bình của các giá trị của $G_\mu$, và phân phối dồn toàn bộ khối lượng tại $y$ là một phân phối, ta có
$$ \inf_\nu U(\mu, \nu) = \inf_{y \in [0, 1]} G_\mu(y) , $$ {#eq:zsum-square-reply}
như trong @eq:zsum-pure-reply. Điều tương tự đúng với người chơi 2, với $H_\nu(x) = \int u(x, y) \, d\nu(y)$ và $\sup_x H_\nu(x)$.

Với một hàm liên tục $u$, cho $\omega(h)$ là thay đổi lớn nhất $|u(x, y) - u(x', y')|$ với $|x - x'| \le h$ và $|y - y'| \le h$. Theo @thm:uniform-continuity-rn, $\omega(h) \to 0$ khi $h \to 0$. Trò chơi lưới $A_k$ là ma trận cỡ $(k + 1) \times (k + 1)$ của các giá trị $u(i/k, j/k)$, với $i, j = 0, \dots, k$.

::: theorem thm:zsum-square-minimax (Định lý minimax trên hình vuông) {lean="none: không dự định nối với Lean"}
Cho $u \colon [0, 1]^2 \to \mathbb{R}$ liên tục. Khi đó trò chơi hỗn hợp có một giá trị $v$, cả hai người chơi đều có phân phối tối ưu, và $|\mathrm{val}(A_k) - v| \le \omega(1/k)$ với mọi $k$.
:::

Chứng minh có bốn bước.

- Một chiến lược tối ưu của trò chơi lưới $A_k$ là một phân phối trên $k + 1$ điểm.
- Trong trò chơi trên hình vuông, nó bảo đảm $\mathrm{val}(A_k)$ sai khác không quá $\omega(1/k)$, vì mỗi $y$ ở gần một điểm lưới.
- Vậy giá trị dưới và giá trị trên sai khác nhau không quá $2 \omega(1/k)$, và số này dần tới $0$.
- Một giới hạn yếu của các phân phối trên lưới là một phân phối tối ưu.

::: proof
Đặt $v_k = \mathrm{val}(A_k)$, cho $p \in \Delta_{k + 1}$ là tối ưu cho người chơi 1 trong $A_k$, và cho $\mu_k$ đặt khối lượng $p_i$ tại $i/k$. Với $y \in [0, 1]$, chọn $j$ với $|y - j/k| \le 1/k$. Khi đó $|u(i/k, y) - u(i/k, j/k)| \le \omega(1/k)$, nên
$$ G_{\mu_k}(y) = \sum_i p_i \, u(i/k, y) \ge \sum_i p_i \, u(i/k, j/k) - \omega(1/k) \ge v_k - \omega(1/k) . $$
Theo @eq:zsum-square-reply, $\underline{v} \ge v_k - \omega(1/k)$. Tương tự, một chiến lược tối ưu của người chơi 2 trong $A_k$ cho $\overline{v} \le v_k + \omega(1/k)$. Cùng với @eq:zsum-lower-upper,
$$ v_k - \omega(1/k) \le \underline{v} \le \overline{v} \le v_k + \omega(1/k) . $$
Khi $k \to \infty$, khoảng cách này dần tới $0$, nên $\underline{v} = \overline{v} = v$, và $|v_k - v| \le \omega(1/k)$.

Mọi phân phối $\mu_k$ đều nằm trên $[0, 1]$, nên chúng là một [[tight-family|họ chặt]] các phân phối trên $\mathbb{R}$. Theo @prop:wconv-tight-real, một dãy con $\mu_{k_l}$ hội tụ yếu đến một phân phối $\mu$ trên $\mathbb{R}$. Hàm $\min(1, \operatorname{dist}(x, [0, 1]))$ bị chặn và liên tục, với tích phân $0$ theo mỗi $\mu_k$, nên tích phân của nó theo $\mu$ bằng $0$ theo @def:wconv-weak, và $\mu$ nằm trên $[0, 1]$. Với một $y$ cố định, hàm $x \mapsto u(\min(1, \max(0, x)), y)$ bị chặn và liên tục trên $\mathbb{R}$, nên
$$ G_\mu(y) = \lim_l G_{\mu_{k_l}}(y) \ge \lim_l \big( v_{k_l} - \omega(1/k_l) \big) = v . $$
Vậy $\mu$ là tối ưu cho người chơi 1 theo @eq:zsum-square-reply. Lập luận cho người chơi 2 cũng vậy.
:::

::: example ex:zsum-square-distance (Bình phương khoảng cách)
Cho $u(x, y) = (x - y)^2$: người chơi 2 muốn ở gần người chơi 1, và người chơi 1 muốn ở xa. Nếu người chơi 2 chơi $y = \frac12$, thì $u(x, \frac12) \le \frac14$ với mọi $x$. Nếu người chơi 1 chơi $0$ và $1$, mỗi số với xác suất $\frac12$, thì
$$ G_\mu(y) = \tfrac12 y^2 + \tfrac12 (1 - y)^2 = \tfrac14 + \left( y - \tfrac12 \right)^2 \ge \tfrac14 . $$
Vậy $v = \frac14$, như @fig:zsum-square cho thấy. Trong các chiến lược thuần, người chơi 2 vẫn được $\frac14$, nhưng người chơi 1 chỉ được $\max_x \min_y (x - y)^2 = 0$, vì $y = x$ là một phản ứng với mỗi $x$. Vậy người chơi 2 có một chiến lược tối ưu thuần, còn người chơi 1 phải trộn. Với $k$ chẵn, trò chơi lưới $A_k$ chứa ba điểm $0, \frac12, 1$, và giá trị của nó đúng bằng $\frac14$.
:::

::: figure fig:zsum-square {fig=c21-zsum-square width=0.7}
Trò chơi $(x - y)^2$ trước một chiến lược thuần $y$ của người chơi 2. Đường màu nhấn là $G_\mu(y) = \frac14 + (y - \frac12)^2$, phần mà hỗn hợp của $0$ và $1$ nhận được. Đường màu mực là $\max_x (x - y)^2$, phần tốt nhất mà người chơi 1 có thể nhận trước $y$. Cả hai đường chạm đường nét đứt $\frac14$ tại $y = \frac12$, nên $\frac14$ là giá trị.
:::

Khi không có tính compact, định lý có thể sai, ngay cả khi các tập chiến lược đếm được.

::: proposition prop:zsum-wald (Một trò chơi không có giá trị) {lean="none: không dự định nối với Lean"}
Cho cả hai người chơi chọn một số nguyên dương, và cho $u(i, j) = 1$ nếu $i > j$, $0$ nếu $i = j$, và $-1$ nếu $i < j$. Trong trò chơi hỗn hợp, trong đó các chiến lược là các vectơ xác suất $p$ và $q$ trên $\{ 1, 2, \dots \}$ và $U(p, q) = \sum_{i, j} p_i q_j u(i, j)$, giá trị dưới là $-1$ và giá trị trên là $1$.
:::

::: proof
Cho $p$ là một chiến lược của người chơi 1 và $\varepsilon > 0$. Chọn $n$ với $\sum_{i \ge n} p_i < \varepsilon$. Trước chiến lược thuần $n$, người chơi 1 chỉ thắng khi $i > n$ và thua với mọi $i < n$, nên
$$ U(p, e_n) \le \varepsilon - (1 - \varepsilon) = -1 + 2 \varepsilon . $$
Vậy $\inf_q U(p, q) = -1$ với mỗi $p$, và $\underline{v} = -1$. Vì $u(j, i) = -u(i, j)$, cùng lập luận đó với vai trò đổi chỗ cho $\sup_p U(p, q) = 1$ với mỗi $q$, và $\overline{v} = 1$.
:::

Ai nói ra số nguyên lớn hơn thì thắng, và trước một hỗn hợp đã biết, người chơi kia nói ra một số lớn đến mức hầu như chắc chắn thắng. Karlin và Peres đưa ra một trò chơi tương tự trên $[0, 1]$ với một lợi ích không liên tục và hai giá trị $-1$ và $1$ [@karlinperes2017, Exercise 2.e].

::: check chk:zsum-square
1. Trong @ex:zsum-square-distance, chiến lược thuần $x = 0$ có tối ưu cho người chơi 1 không?
2. Trong chứng minh của @prop:zsum-wald, sự kiện người chơi 1 có vô hạn chiến lược được dùng ở đâu?
:::
