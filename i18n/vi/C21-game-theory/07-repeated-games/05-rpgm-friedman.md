---
title: "Các lời đe dọa Nash"
source: content/C21-game-theory/07-repeated-games/05-rpgm-friedman.md
source_hash: "9b36751d"
translator: agent
reviewed_by: ""
---

Chiến lược trừng phạt vĩnh viễn trừng phạt một sự phản bội bằng cân bằng giai đoạn $(D, D)$ mãi mãi. @lem:rpgm-stage-nash cho thấy một sự trừng phạt như vậy là đáng tin: không ai được lợi khi rời một cân bằng giai đoạn được chơi sau mọi lịch sử. Friedman đã dùng ý tưởng này để duy trì mọi lợi ích khả thi cho mỗi người chơi nhiều hơn một cân bằng giai đoạn nào đó cho. Fudenberg và Maskin phát biểu kết quả này thành Định lý C và ghi công nó cho Friedman [@fudenberg1986, p. 538].

::: theorem thm:rpgm-friedman (Định lý Friedman) {lean="none: không dự định nối với Lean"}
Cho $\alpha$ là một cân bằng Nash của mở rộng hỗn hợp của $G$, với vectơ lợi ích $e = u(\alpha)$. Cho $v \in V$ với $v_i > e_i$ với mỗi người chơi $i$. Khi đó có $\underline{\delta} < 1$ sao cho với mỗi $\delta \in [\underline{\delta}, 1)$, trò chơi lặp $G^\infty(\delta)$ với một thiết bị công khai phù hợp có một cân bằng hoàn hảo trò chơi con với vectơ lợi ích $v$. Có thể lấy
$$ \underline{\delta} = \max_{i \in N} \frac{\overline{u}_i - \underline{u}_i}{\overline{u}_i - \underline{u}_i + v_i - e_i} . $$ {#eq:rpgm-friedman-bound}
:::

::: proof
Kế hoạch là để một phép rút thăm công khai chọn một bộ thuần trong mỗi kỳ, để lợi ích kỳ vọng bằng $v$, và trừng phạt mọi sự đi lệch bằng cân bằng giai đoạn $\alpha$ mãi mãi. Khi đó @cor:rpgm-automaton đưa chứng minh về một bất đẳng thức cho mỗi người chơi.

*Phép rút thăm.* Tập $V$ là bao lồi của tập hữu hạn $\{ u(a) : a \in A \}$ trong $\mathbb{R}^n$. Theo định lý Carathéodory (@thm:cvxs-caratheodory), có các bộ thuần $a_1, \dots, a_K$ với $K \le n + 1$ và các trọng số $\lambda_k > 0$ với $\sum_k \lambda_k = 1$ và $v = \sum_k \lambda_k u(a_k)$. Lấy thiết bị $\Omega = \{ 1, \dots, K \}$ với $\pi(k) = \lambda_k$.

*Ôtômát.* Có hai trạng thái, $R$ và $P$, với $q^0 = R$. Trong $R$, các người chơi chơi $f(R, k) = a_k$ khi thiết bị cho $k$. Trong $P$, họ chơi $\alpha$, bất kể thiết bị cho gì. Từ $R$, ván chơi trở lại $R$ nếu bộ $a_k$ đã được chơi, và đi đến $P$ nếu một bộ khác bất kỳ đã được chơi. Trạng thái $P$ không bao giờ bị rời.

*Các giá trị.* Theo @eq:rpgm-state-values, $V_i(P) = (1 - \delta) u_i(\alpha) + \delta V_i(P)$, nên $V_i(P) = e_i$. Trên đường đi từ $R$, bộ $a_k$ xuất hiện với xác suất $\lambda_k$ và trạng thái vẫn là $R$, nên $V_i(R) = (1 - \delta) v_i + \delta V_i(R)$ và $V_i(R) = v_i$. Vậy lợi ích của bộ chiến lược là $v$.

*Phép thử trong* $P$. Trạng thái vẫn là $P$ sau mọi bộ, nên cả hai vế của phép thử của @cor:rpgm-automaton có cùng số hạng thứ hai $\delta e_i$. Phép thử đưa về $u_i(\alpha) \ge u_i(a_i', \alpha_{-i})$, điều này đúng vì $\alpha$ là một cân bằng Nash.

*Phép thử trong* $R$. Cho thiết bị cho $k$, và viết $a = a_k$. Nếu người chơi $i$ chơi $a_i' \ne a_i$, bộ hành động khác $a$, và trạng thái trở thành $P$. Vậy phép thử là
$$ (1 - \delta) u_i(a) + \delta v_i \ge (1 - \delta) u_i(a_i', a_{-i}) + \delta e_i . $$ {#eq:rpgm-friedman-test}
Vì $u_i(a_i', a_{-i}) - u_i(a) \le \overline{u}_i - \underline{u}_i$, phép thử đúng nếu $\delta (v_i - e_i) \ge (1 - \delta)(\overline{u}_i - \underline{u}_i)$. Điều này là $\delta \ge (\overline{u}_i - \underline{u}_i)/(\overline{u}_i - \underline{u}_i + v_i - e_i)$, và nó đúng với $\delta \ge \underline{\delta}$. Cận $\underline{\delta}$ nhỏ hơn $1$, vì $v_i - e_i > 0$.

Theo @cor:rpgm-automaton, bộ chiến lược là một cân bằng hoàn hảo trò chơi con.
:::

Thiết bị hoạt động trước khi các người chơi đi, và kết quả của nó được mọi người thấy. Vậy trong $R$, mỗi người chơi biết anh phải chơi bộ nào, và mọi sự đi lệch đều được thấy ngay. Trong $P$, một sự đi lệch khỏi hành động hỗn hợp $\alpha_i$ không thể được thấy, nhưng nó không cần được thấy: trạng thái $P$ không bao giờ bị rời, và $\alpha$ là một cân bằng giai đoạn.

::: example ex:rpgm-friedman-pd (Một lợi ích lệch về một phía trong thế lưỡng nan của người tù)
Trong thế lưỡng nan của người tù, lấy $e = (1, 1)$, lợi ích của $(D, D)$, và $v = (4, \frac32) = \frac12 (5, 0) + \frac12 (3, 3)$. Một đồng xu công khai công bằng chọn $(D, C)$ hoặc $(C, C)$. Ở đây $\overline{u}_i - \underline{u}_i = 5$, nên @eq:rpgm-friedman-bound cho $\frac58$ với người chơi 1 và $5/(5 + \frac12) = \frac{10}{11}$ với người chơi 2. Các phép thử chính xác @eq:rpgm-friedman-test là như sau.

- Tại $(D, C)$, người chơi 1 đã chơi hành động tốt nhất của mình. Người chơi 2 nhận $\frac32 \delta$, và $D$ cho anh $(1 - \delta) + \delta = 1$. Phép thử là $\delta \ge \frac23$.
- Tại $(C, C)$, người chơi 1 nhận $3(1 - \delta) + 4 \delta$, và $D$ cho anh $5(1 - \delta) + \delta$. Phép thử là $\delta \ge \frac25$.
- Tại $(C, C)$, người chơi 2 nhận $3(1 - \delta) + \frac32 \delta$, và $D$ cho anh $5(1 - \delta) + \delta$. Phép thử là $\delta \ge \frac45$.

Vậy bộ chiến lược là một cân bằng hoàn hảo trò chơi con khi và chỉ khi $\delta \ge \frac45$. Cận $\frac{10}{11}$ của định lý là an toàn nhưng không sắc. Người chơi 2 có biên nhỏ hơn $v_2 - e_2 = \frac12$, nên anh cần kiên nhẫn hơn.
:::

Trong thế lưỡng nan của người tù, cân bằng giai đoạn cho $e = w = (1, 1)$. Vậy @thm:rpgm-friedman đã cho mọi điểm của $V^{*}$, tập tô bóng của @fig:rpgm-opening. Điều tương tự đúng với trận chiến giới tính của @ex:rpgm-bos, với cân bằng hỗn hợp, mà với nó $e = w = (\frac23, \frac23)$. Tuy nhiên, trong nhiều trò chơi, mọi cân bằng giai đoạn đều cho một người chơi nào đó nhiều hơn lợi ích minmax của anh. Khi đó các lợi ích nằm giữa $w$ và $e$ cần các sự trừng phạt nặng hơn, và đó là đề tài của @sec:rpgm-fudenberg-maskin.

Khi không có thiết bị công khai, các người chơi vẫn có thể đạt $v = u(a)$ với một bộ thuần $a$, bằng cách chơi $a$ trong mọi kỳ (@exr:rpgm-friedman-pure). Với các điểm khác của $V$, Fudenberg và Maskin ghi nhận rằng các người chơi có thể lần lượt chơi các bộ thuần, với các tần suất đúng. Phương pháp này đưa các lợi ích về trong phạm vi $\varepsilon$ của $v$ với mỗi $\varepsilon > 0$ [@fudenberg1986, p. 537].

::: check chk:rpgm-friedman
1. Trong chứng minh của @thm:rpgm-friedman, tại sao trạng thái trừng phạt $P$ có thể chơi một cân bằng hỗn hợp, dù các người chơi chỉ thấy các hành động?
2. Với thế lưỡng nan của người tù và $v = (3, 3)$, @eq:rpgm-friedman-bound cho gì, và cận chính xác là gì?
:::
