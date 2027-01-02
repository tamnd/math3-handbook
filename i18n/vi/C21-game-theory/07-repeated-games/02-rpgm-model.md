---
title: "Trò chơi lặp"
source: content/C21-game-theory/07-repeated-games/02-rpgm-model.md
source_hash: "2ea71b43"
translator: agent
reviewed_by: ""
---

Cho $G = (N, (A_i)_{i \in N}, (u_i)_{i \in N})$ là một trò chơi dạng chiến lược hữu hạn (@def:sgam-strategic-game) với $N = \{ 1, \dots, n \}$. Trong chương này $G$ là *trò chơi giai đoạn*, và ta gọi các chiến lược của nó là các *hành động*, để từ "chiến lược" được dành cho trò chơi lặp. Ta viết $A = A_1 \times \dots \times A_n$ và $u = (u_1, \dots, u_n) \colon A \to \mathbb{R}^n$. Một hành động hỗn hợp của người chơi $i$ là một điểm $\alpha_i \in \Delta(A_i)$, và $u_i(\alpha)$ là lợi ích kỳ vọng của một bộ hỗn hợp $\alpha$ (@def:sgam-mixed-extension, @prop:sgam-multilinear). Ta viết $\overline{u}_i = \max_{a \in A} u_i(a)$ và $\underline{u}_i = \min_{a \in A} u_i(a)$.

## Mô hình

Đôi khi các người chơi có thể thấy một biến cố ngẫu nhiên chung trước khi hành động, chẳng hạn một lần tung đồng xu trước mọi người. Một *thiết bị công khai* là một tập hữu hạn $\Omega$ cùng với một vectơ xác suất $\pi$ trên nó, với $\pi(\omega) > 0$ với mỗi $\omega \in \Omega$.

::: definition def:rpgm-repeated-game (Trò chơi lặp) {lean="none: không dự định nối với Lean"}
Cho $G$ là một trò chơi giai đoạn hữu hạn, cho $\delta \in (0, 1)$, và cho $(\Omega, \pi)$ là một thiết bị công khai. **Trò chơi lặp** $G^\infty(\delta)$ được chơi trong các kỳ $t = 0, 1, 2, \dots$. Vào đầu kỳ $t$, một điểm $\omega_t \in \Omega$ được rút theo luật $\pi$, độc lập với mọi thứ trước đó, và mọi người chơi đều thấy nó. Sau đó các người chơi chọn các hành động $a_i^t \in A_i$ cùng một lúc, và vào cuối kỳ mọi người chơi đều thấy bộ $a^t$.

- Một *lịch sử có độ dài* $t$ là $h = (\omega_0, a^0, \dots, \omega_{t - 1}, a^{t - 1})$. $H^t$ là tập các lịch sử này, với $H^0 = \{ \varnothing \}$, và $H = \bigcup_{t \ge 0} H^t$. Ta viết $\ell(h)$ cho độ dài của $h$.
- Một *chiến lược* của người chơi $i$ là một ánh xạ $\sigma_i \colon H \times \Omega \to \Delta(A_i)$. Một bộ chiến lược là $\sigma = (\sigma_1, \dots, \sigma_n)$, và $\sigma(h, \omega)$ là tích của các hành động hỗn hợp $\sigma_i(h, \omega)$.
- *Lợi ích* của người chơi $i$ là lợi ích chuẩn hóa @eq:rpgm-normalized-payoff của các lợi ích giai đoạn kỳ vọng:
$$ U_i(\sigma) = (1 - \delta) \sum_{t = 0}^{\infty} \delta^t \, x_{t, i}(\sigma) , \qquad x_t(\sigma) = \mathbb{E}_\sigma \, u(a^t) . $$
:::

Nếu các người chơi dùng thiết bị, ta nói rằng trò chơi có **ngẫu nhiên hóa công khai**. Khi không có nó, $\Omega$ có một điểm, và ta bỏ $\omega$ khỏi ký hiệu.

Kỳ vọng là một tổng hữu hạn. Một bộ chiến lược $\sigma$ cho lịch sử $h \in H^t$ xác suất
$$ \mathbb{P}_\sigma(h) = \prod_{s < t} \pi(\omega_s) \, \sigma(h_s, \omega_s)(a^s) , $$ {#eq:rpgm-history-probability}
trong đó $h_s$ là phần của $h$ có độ dài $s$. Khi đó $x_t(\sigma) = \sum_{h \in H^t} \sum_{\omega} \sum_{a} \mathbb{P}_\sigma(h) \, \pi(\omega) \, \sigma(h, \omega)(a) \, u(a)$, và $\lvert x_{t, i}(\sigma) \rvert \le \max_a \lvert u_i(a) \rvert$, nên chuỗi của $U_i(\sigma)$ hội tụ. Luật của các lịch sử có độ dài $t$ chỉ phụ thuộc vào những gì $\sigma$ làm tại các lịch sử có độ dài nhỏ hơn $t$.

Trò chơi lặp là một trò chơi dạng mở rộng (@def:exgm-extensive-game) không bao giờ kết thúc. Nó có một nước đi may rủi vào đầu mỗi kỳ, và các nước đi của một kỳ là đồng thời: một người chơi đi không thấy các nước đi của những người khác trong cùng kỳ. Vào đầu kỳ $t$, mọi người chơi biết $h$ và sau đó biết $\omega_t$, nên thông tin của mỗi người chơi là công khai, và mỗi người chơi nhớ mọi điều anh đã biết trước đó. Vậy mọi người chơi đều có nhớ hoàn hảo, và các chiến lược ở trên là các chiến lược hành vi của @def:exgm-behavior-strategy. Đây là nghĩa của *giám sát hoàn hảo*: các hành động của mọi người chơi đều được thấy, và chỉ các hành động hỗn hợp tạo ra chúng là bị giấu.

## Các phần tiếp diễn và tính hoàn hảo trò chơi con

Với các lịch sử $h$ và $h'$, cho $hh'$ là $h$ theo sau bởi $h'$. *Phần tiếp diễn* của $\sigma$ tại $h$ là bộ chiến lược $\sigma|_h$ với $\sigma|_h(h', \omega) = \sigma(hh', \omega)$. Nó là những gì $\sigma$ chơi trong trò chơi bắt đầu sau $h$, và trò chơi này lại là $G^\infty(\delta)$.

::: definition def:rpgm-subgame-perfect (Cân bằng hoàn hảo trò chơi con của một trò chơi lặp) {lean="none: không dự định nối với Lean"}
Một bộ chiến lược $\sigma$ là một *cân bằng Nash* của $G^\infty(\delta)$ nếu $U_i(\sigma_i', \sigma_{-i}) \le U_i(\sigma)$ với mỗi người chơi $i$ và mỗi chiến lược $\sigma_i'$. Nó là một *cân bằng hoàn hảo trò chơi con* nếu $\sigma|_h$ là một cân bằng Nash với mỗi $h \in H$.
:::

Đây là @def:exgm-subgame-perfect cho các trò chơi con bắt đầu tại các lịch sử $h$. Một trò chơi con cũng bắt đầu sau $(h, \omega)$. Vì $\pi(\omega) > 0$, một phần được lợi ở đó sẽ là một phần được lợi tại $h$, nên các trò chơi con này không thêm điều kiện mới nào (xem @prop:rpgm-one-shot).

Lợi ích tách thành kỳ đầu tiên và phần còn lại. Các lịch sử có độ dài $t + 1$ là các dãy $(\omega, a) h'$ với $h' \in H^t$, và $\mathbb{P}_\sigma((\omega, a) h') = \pi(\omega) \, \sigma(\varnothing, \omega)(a) \, \mathbb{P}_{\sigma|_{(\omega, a)}}(h')$. Đưa điều này vào tổng với $t \ge 1$, và rút ra một thừa số $\delta$. Điều này cho
$$ U_i(\sigma) = \sum_{\omega} \pi(\omega) \sum_{a} \sigma(\varnothing, \omega)(a) \Bigl[ (1 - \delta) u_i(a) + \delta \, U_i\bigl( \sigma|_{(\omega, a)} \bigr) \Bigr] . $$ {#eq:rpgm-recursion}
Lặp lại cùng bước đó $k$ lần cho, với mỗi $k \ge 0$,
$$ U_i(\sigma) = (1 - \delta) \sum_{t < k} \delta^t x_{t, i}(\sigma) + \delta^k \sum_{h \in H^k} \mathbb{P}_\sigma(h) \, U_i(\sigma|_h) . $$ {#eq:rpgm-split}

## Các lợi ích minmax và các lợi ích khả thi

::: definition def:rpgm-minmax (Lợi ích minmax) {lean="none: không dự định nối với Lean"}
**Lợi ích minmax** của người chơi $i$ là
$$ w_i = \min_{\alpha_{-i}} \ \max_{a_i \in A_i} u_i(a_i, \alpha_{-i}) , $$
trong đó $\alpha_{-i}$ chạy trên các bộ $(\alpha_j)_{j \ne i}$ gồm các hành động hỗn hợp *độc lập* của những người khác. Vectơ $w = (w_1, \dots, w_n)$ là *điểm minmax*. Một bộ $m^i$ là một *bộ minmax chống lại* $i$ nếu $m^i_{-i}$ đạt cực tiểu và $m^i_i$ là một phản ứng tốt nhất với nó, để $u_i(m^i) = w_i$.
:::

Cực tiểu tồn tại. Ánh xạ $\alpha_{-i} \mapsto \max_{a_i} u_i(a_i, \alpha_{-i})$ là cực đại theo từng điểm của hữu hạn đa thức, nên nó liên tục. Tích của các đơn hình $\Delta(A_j)$ là [[compact-set|compact]]. Vì $u_i(\alpha_i, \alpha_{-i})$ tuyến tính theo $\alpha_i$, cực đại trên các hành động hỗn hợp $\alpha_i$ bằng cực đại trên các hành động thuần. Vậy $w_i$ là mức lợi ích thấp nhất mà những người khác có thể giữ người chơi $i$ xuống tới, nếu mỗi người trong họ tự rút hành động của mình. Với hai người chơi, $w_1$ là giá trị của trò chơi ma trận có ma trận với các phần tử $u_1(a_1, a_2)$, theo @thm:zsum-minimax, và $w_2$ cũng như vậy với $u_2$. Với ba người chơi trở lên, những người khác có thể giữ người chơi $i$ thấp hơn nếu họ có thể cùng nhau rút các hành động của mình một cách bí mật (@exr:rpgm-correlated-punishers). *Lợi ích minmax thuần* $\min_{a_{-i}} \max_{a_i} u_i(a_i, a_{-i})$ ít nhất bằng $w_i$.

::: definition def:rpgm-feasible (Các lợi ích khả thi và hợp lý cá nhân) {lean="none: không dự định nối với Lean"}
Tập các **lợi ích khả thi** là bao lồi $V = \operatorname{conv} \{ u(a) : a \in A \}$ (@def:cvxs-convex-hull). Một vectơ $v \in \mathbb{R}^n$ là một **lợi ích hợp lý cá nhân** nếu $v_i \ge w_i$ với mỗi $i$, và là hợp lý cá nhân *ngặt* nếu $v_i > w_i$ với mỗi $i$. Ta viết $V^{*} = \{ v \in V : v_i > w_i \text{ với mọi } i \}$.
:::

Lợi ích $u(\alpha)$ của một bộ hỗn hợp nằm trong $V$: nó là tổ hợp lồi của các $u(a)$ với các trọng số $\prod_j \alpha_j(a_j)$. Nhưng $V$ thường lớn hơn. Một thiết bị công khai thêm phần còn lại: một phép rút thăm rút bộ thuần $a_k$ với xác suất $\lambda_k$, được mọi người thấy, cho phép các người chơi cùng chơi $a_k$. Lợi ích kỳ vọng của nó là $\sum_k \lambda_k u(a_k)$, và mọi điểm của $V$ đều có dạng này.

::: example ex:rpgm-bos (Trận chiến giới tính)
Lấy trận chiến giới tính của @sec:sgam-opening, với các lợi ích $(2, 1)$ tại $(O, O)$, $(1, 2)$ tại $(F, F)$ và $(0, 0)$ trong các trường hợp còn lại. Nếu người chơi cột chơi $O$ với xác suất $q$, người chơi hàng nhận $2q$ từ $O$ và $1 - q$ từ $F$. Số lớn hơn trong hai số đó nhỏ nhất khi $2q = 1 - q$, tại $q = \frac13$, nên $w_1 = \frac23$. Tương tự, nếu người chơi hàng chơi $O$ với xác suất $p$, người chơi cột nhận $p$ từ $O$ và $2(1 - p)$ từ $F$, và $w_2 = \frac23$ tại $p = \frac23$. Các lợi ích minmax thuần bằng $1$: chống lại một hành động thuần, một người chơi luôn có thể gặp người kia.

Cân bằng hỗn hợp $(p, q) = (\frac23, \frac13)$ cho người chơi hàng $2 \cdot \frac29 + \frac13 \cdot \frac23 = \frac23$, và cũng cho người chơi cột $\frac23$. Vậy tại cân bằng này mỗi người chơi nhận đúng lợi ích minmax của mình.

$V$ là tam giác có các đỉnh $(0, 0)$, $(2, 1)$ và $(1, 2)$, với các cạnh nằm trên các đường thẳng $y = x/2$, $y = 2x$ và $x + y = 3$. Phần hợp lý cá nhân là ngũ giác có các đỉnh $(\frac23, \frac23)$, $(\frac43, \frac23)$, $(2, 1)$, $(1, 2)$ và $(\frac23, \frac43)$ (@fig:rpgm-feasible). Điểm $(\frac32, \frac32)$ nằm trong nó. Nó là lợi ích của một đồng xu công khai công bằng chọn $(O, O)$ hoặc $(F, F)$. Nó không là lợi ích $u(\alpha)$ của bộ hỗn hợp nào: $u_1(\alpha) = u_2(\alpha)$ buộc $\alpha_1(O) + \alpha_2(O) = 1$, và khi đó $u_1(\alpha) + u_2(\alpha) = 6 \alpha_1(O) (1 - \alpha_1(O)) \le \frac32$.
:::

::: figure fig:rpgm-feasible {fig=c21-rpgm-feasible width=0.55}
Trận chiến giới tính. Các lợi ích khả thi lập thành tam giác có các đỉnh $(0, 0)$, $(2, 1)$ và $(1, 2)$. Các đường nét đứt nằm tại các lợi ích minmax $w_1 = w_2 = \frac23$, và ngũ giác tô bóng chứa các lợi ích hợp lý cá nhân. Điểm $(\frac23, \frac23)$ là cân bằng hỗn hợp.
:::

::: example ex:rpgm-pd-sets (Thế lưỡng nan của người tù)
Trong thế lưỡng nan của người tù, $D$ cho ít nhất $1$ chống lại mỗi hành động, và $D$ của người kia giữ một người chơi ở mức $1$, nên $w = (1, 1)$. $V$ là tứ giác có các đỉnh $(1, 1)$, $(5, 0)$, $(3, 3)$ và $(0, 5)$. Các cạnh của nó nằm trên các đường thẳng $x + 4y = 5$, $3x + 2y = 15$, $2x + 3y = 15$ và $4x + y = 5$. Phần hợp lý cá nhân là tứ giác có các đỉnh $(1, 1)$, $(\frac{13}{3}, 1)$, $(3, 3)$ và $(1, \frac{13}{3})$ của @fig:rpgm-opening.
:::

## Hai giới hạn

::: proposition prop:rpgm-minmax-bound (Cận minmax) {lean="none: không dự định nối với Lean"}
Cho $\sigma$ là một bộ chiến lược của $G^\infty(\delta)$, có hoặc không có ngẫu nhiên hóa công khai.

1. Vectơ lợi ích $U(\sigma)$ nằm trong $V$.
2. Nếu $\sigma$ là một cân bằng Nash, thì $U_i(\sigma) \ge w_i$ với mỗi người chơi $i$.
:::

::: proof
Kế hoạch là viết $U(\sigma)$ thành một giới hạn của các tổ hợp lồi của các điểm của $V$, và cho người chơi $i$ một chiến lược thu được ít nhất $w_i$ trong mỗi kỳ.

Phần 1. Vectơ $x_t(\sigma) = \sum_{a} \mathbb{P}_\sigma(a^t = a) \, u(a)$ là một tổ hợp lồi của các $u(a)$, nên nó nằm trong $V$. Tập $V$ lồi. Nó cũng compact, vì nó là ảnh của đơn hình $\Delta(A)$ qua ánh xạ liên tục $\lambda \mapsto \sum_a \lambda_a u(a)$. Với $T \ge 1$, điểm
$$ y_T = \frac{1 - \delta}{1 - \delta^T} \sum_{t < T} \delta^t x_t(\sigma) $$
là một tổ hợp lồi của $x_0(\sigma), \dots, x_{T - 1}(\sigma)$, nên $y_T \in V$. Khi $T \to \infty$, $1 - \delta^T \to 1$ và các tổng riêng hội tụ, nên $y_T \to U(\sigma)$. Vì $V$ đóng, $U(\sigma) \in V$.

Phần 2. Cho $\tau_i$ là chiến lược mà tại mỗi $(h, \omega)$ chơi một phản ứng tốt nhất thuần với bộ $\sigma_{-i}(h, \omega) = (\sigma_j(h, \omega))_{j \ne i}$. Dưới $(\tau_i, \sigma_{-i})$, khi biết rằng $(h, \omega)$ được đi đến, những người khác rút các hành động của mình một cách độc lập theo các luật $\sigma_j(h, \omega)$. Các luật này chỉ phụ thuộc vào $(h, \omega)$, mà mọi người chơi đều thấy. Vậy, khi biết $(h, \omega)$, người chơi $i$ kỳ vọng
$$ \max_{a_i \in A_i} u_i\bigl( a_i, \sigma_{-i}(h, \omega) \bigr) \ge w_i , $$
theo @def:rpgm-minmax. Lấy trung bình trên các lịch sử có độ dài $t$: $x_{t, i}(\tau_i, \sigma_{-i}) \ge w_i$ với mọi $t$. Vậy $U_i(\tau_i, \sigma_{-i}) \ge (1 - \delta) \sum_t \delta^t w_i = w_i$. Vì $\sigma$ là một cân bằng Nash, $U_i(\sigma) \ge U_i(\tau_i, \sigma_{-i}) \ge w_i$.
:::

Chứng minh của phần 2 dùng điều là những người khác rút các hành động của mình một cách độc lập, khi biết những gì mọi người chơi thấy. Đây là lý do cực tiểu trong minmax của @def:rpgm-minmax lấy trên các hành động hỗn hợp độc lập. Vậy các lợi ích của các cân bằng Nash, và của các cân bằng hoàn hảo trò chơi con, nằm trong tập các lợi ích khả thi và hợp lý cá nhân. Phần còn lại của chương hỏi chúng lấp đầy bao nhiêu phần của tập này.

::: check chk:rpgm-model
1. Tính lợi ích của bộ chiến lược chơi $(C, C)$ trong các kỳ chẵn và $(D, D)$ trong các kỳ lẻ của thế lưỡng nan của người tù, và kiểm tra rằng nó nằm trong $V$.
2. Trong trận chiến giới tính, $(1, 1)$ có hợp lý cá nhân không? Nó có là lợi ích của một bộ hỗn hợp nào đó không?
:::
