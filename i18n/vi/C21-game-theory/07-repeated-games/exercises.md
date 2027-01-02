---
title: "Bài tập"
source: content/C21-game-theory/07-repeated-games/exercises.md
source_hash: "fa19bf00"
translator: agent
reviewed_by: ""
---

::: exercise exr:rpgm-grim-general {level=1}
Một thế lưỡng nan của người tù có các lợi ích $u(C, C) = (R, R)$, $u(C, D) = (S, T)$, $u(D, C) = (T, S)$ và $u(D, D) = (P, P)$, với $T > R > P > S$. Chứng minh rằng chiến lược trừng phạt vĩnh viễn là một cân bằng hoàn hảo trò chơi con của $G^\infty(\delta)$ khi và chỉ khi $\delta \ge (T - R)/(T - P)$. Tìm cận này với các lợi ích $(4, 4)$, $(0, 10)$, $(10, 0)$ và $(2, 2)$.
:::

::: exercise exr:rpgm-minmax-examples {level=1}
Tìm các lợi ích minmax $w_1$ và $w_2$ và các lợi ích minmax thuần trong hai trò chơi sau.

1. Trò khớp đồng xu, với các lợi ích $(1, -1)$ trên đường chéo và $(-1, 1)$ ngoài đường chéo.
2. Trò chơi con gà, với các hành động $C$ và $D$ và các lợi ích $u(C, C) = (6, 6)$, $u(C, D) = (2, 7)$, $u(D, C) = (7, 2)$ và $u(D, D) = (0, 0)$.
:::

::: exercise exr:rpgm-chicken-feasible {level=1}
Với trò chơi con gà của @exr:rpgm-minmax-examples, vẽ tập khả thi $V$ và tìm các đỉnh của nó. Chứng minh rằng các lợi ích khả thi và hợp lý cá nhân lập thành tứ giác có các đỉnh $(2, 2)$, $(7, 2)$, $(6, 6)$ và $(2, 7)$. Trò chơi giai đoạn có một cân bằng hỗn hợp với vectơ lợi ích $e = (\frac{14}{3}, \frac{14}{3})$. @thm:rpgm-friedman cho phần nào của $V^{*}$ với $e$ này?
:::

::: exercise exr:rpgm-finite-pd {level=1}
Chứng minh rằng mọi cân bằng Nash của thế lưỡng nan của người tù lặp hữu hạn lần $G^T$ đều chơi $(D, D)$ tại mỗi lịch sử mà nó đi đến với xác suất dương. Gợi ý: lấy kỳ cuối cùng trong đó một lịch sử được đi đến nào đó có xác suất dương cho $C$, và cho người chơi có thể chơi $C$ ở đó chơi $D$ tại lịch sử đó và tại mọi lịch sử sau đó.
:::

::: exercise exr:rpgm-tft-never {level=2}
Lấy thế lưỡng nan của người tù với các lợi ích $(4, 4)$, $(0, 10)$, $(10, 0)$ và $(2, 2)$ của @exr:rpgm-grim-general.

1. Cho người chơi 2 dùng chiến lược ăn miếng trả miếng. Người chơi 1 chơi $D$ trong các kỳ chẵn và $C$ trong các kỳ lẻ. Chứng minh rằng người chơi 1 nhận $10/(1 + \delta)$.
2. Suy ra rằng chiến lược ăn miếng trả miếng chống lại chiến lược ăn miếng trả miếng không là cân bằng Nash với $\delta$ nào cả, dù chiến lược trừng phạt vĩnh viễn là một cân bằng hoàn hảo trò chơi con với $\delta \ge \frac34$.
3. Trong ký hiệu của @exr:rpgm-grim-general, chứng minh rằng điều tương tự đúng mỗi khi $T + S > 2 R$.
:::

::: exercise exr:rpgm-correlated-punishers {level=2}
Ba người chơi chơi một trò chơi trong đó mỗi người chơi 1 và 2 chọn $a$ hoặc $b$ và luôn nhận $0$. Người chơi 3 chọn $L$ hoặc $R$. Cô nhận $1$ với $L$ trừ khi cả người chơi 1 và người chơi 2 đều chọn $b$, và nhận $1$ với $R$ trừ khi cả hai đều chọn $a$; trong các trường hợp còn lại cô nhận $0$.

1. Chứng minh rằng $w_3 = \frac34$.
2. Giả sử người chơi 1 và 2 bí mật tung một đồng xu, cả hai chơi $a$ khi ra mặt ngửa và cả hai chơi $b$ khi ra mặt sấp. Chứng minh rằng người chơi 3 nhận nhiều nhất $\frac12$.
3. Bước nào của chứng minh của @prop:rpgm-minmax-bound sai nếu người chơi 1 và 2 có thể thấy một biến cố ngẫu nhiên mà người chơi 3 không thể thấy?
:::

::: exercise exr:rpgm-two-equilibria {level=2}
Trong trò chơi giai đoạn dưới đây, mỗi người chơi chọn $C$, $D$ hoặc $R$. Các lợi ích là $u(C, C) = (3, 3)$, $u(C, D) = (0, 4)$, $u(D, C) = (4, 0)$ và $u(D, D) = (2, 2)$. Nếu đúng một người chơi chọn $R$, cả hai nhận $-1$, và $u(R, R) = (0, 0)$.

1. Chứng minh rằng $(D, D)$ và $(R, R)$ là các cân bằng Nash của trò chơi giai đoạn và $(C, C)$ thì không.
2. Trong $G^T$ với $T \ge 2$, cho cả hai người chơi chơi $C$ trong các kỳ $t < T - 1$ và $D$ trong kỳ $T - 1$, chừng nào chỉ $(C, C)$ đã được chơi. Sau mọi bộ khác, cả hai chơi $R$ mãi mãi. Chứng minh rằng đây là một cân bằng hoàn hảo trò chơi con của $G^T$ khi và chỉ khi $\delta \ge \frac12$.
:::

::: exercise exr:rpgm-friedman-pure {level=2}
Cho thiết bị công khai có một điểm, nên không có ngẫu nhiên hóa công khai. Cho $\alpha$ là một cân bằng Nash của mở rộng hỗn hợp của $G$ với $e = u(\alpha)$, và cho $a$ là một bộ thuần với $u_i(a) > e_i$ với mỗi $i$. Đặt $d_i = \max_{a_i'} u_i(a_i', a_{-i})$. Bộ chiến lược chơi $a$ cho đến khi một bộ khác $a$ xuất hiện, và chơi $\alpha$ sau đó. Chứng minh rằng nó là một cân bằng hoàn hảo trò chơi con khi và chỉ khi
$$ \delta \ge \max_{i \in N} \frac{d_i - u_i(a)}{d_i - e_i} . $$
:::

::: exercise exr:rpgm-limit-pd {level=2}
Trong thế lưỡng nan của người tù, cho $E(\delta)$ là tập các vectơ lợi ích của các cân bằng hoàn hảo trò chơi con của $G^\infty(\delta)$, trên mọi thiết bị công khai. Cho $Q$ là tứ giác có các đỉnh $(1, 1)$, $(\frac{13}{3}, 1)$, $(3, 3)$ và $(1, \frac{13}{3})$.

1. Chứng minh rằng $Q$ là tập các lợi ích khả thi và hợp lý cá nhân, và $E(\delta) \subset Q$ với mỗi $\delta$.
2. Chứng minh rằng $v \in E(\delta)$ nếu $v \in V^{*}$ và $\delta \ge 5/(4 + \min(v_1, v_2))$.
3. Suy ra rằng mỗi điểm của $Q$ là một giới hạn của các điểm $v(\delta) \in E(\delta)$ khi $\delta \to 1$.
:::

::: exercise exr:rpgm-l-period {level=2}
Trong thế lưỡng nan của người tù, các người chơi chơi $(C, C)$ cho đến khi một bộ khác $(C, C)$ xuất hiện. Khi đó họ chơi $(D, D)$ trong $L \ge 1$ kỳ rồi trở lại $(C, C)$. Một bộ khác $(D, D)$ trong một kỳ trừng phạt làm $L$ kỳ đó bắt đầu lại.

1. Viết ôtômát, với các trạng thái $R, P_1, \dots, P_L$, và tính các giá trị của các trạng thái.
2. Chứng minh rằng bộ chiến lược là một cân bằng hoàn hảo trò chơi con khi và chỉ khi $\delta^{L + 1} - 2 \delta + 1 \le 0$.
3. Chứng minh rằng $L = 1$ không dùng được với $\delta$ nào cả, $L = 2$ dùng được khi và chỉ khi $\delta \ge (\sqrt5 - 1)/2$, và cận dần tới $\frac12$ khi $L \to \infty$.
:::

::: exercise exr:rpgm-cav-compute {level=2 compute=true}
Gói `examples/C21/repeated` viết trò chơi $\Gamma_n(p)$ của @def:rpgm-incomplete thành một trò chơi dạng mở rộng và giải nó bằng dạng dãy của gói `examples/C21/extensive`. Dùng nó để tính $v_n(p)$ với $n = 1, 2, 3, 4$ và $p = 0, \frac18, \dots, 1$ trong các ví dụ *Giấu* và *Tiết lộ một phần* của @ex:rpgm-cav-examples. So sánh các số với $u$ và $\operatorname{cav} u$, và kiểm tra các cận của @thm:rpgm-cav-u.
:::

::: exercise exr:rpgm-lean-grim {level=2 lean=true}
Trong thế lưỡng nan của người tù, chiến lược trừng phạt vĩnh viễn cho một người chơi tổng $3/(1 - \delta)$ không có thừa số $1 - \delta$. Một sự đi lệch trong kỳ $0$ cho $5 + \delta/(1 - \delta)$. Chứng minh trong Lean 4 với Mathlib rằng với $0 \le \delta < 1$, số thứ nhất ít nhất bằng số thứ hai khi và chỉ khi $\delta \ge \frac12$.
:::

::: exercise exr:rpgm-fm-example {level=3 source=fudenberg1986}
Ba người chơi, mỗi người chọn $1$ hoặc $2$. Nếu cả ba chọn cùng một hành động, mỗi người nhận $1$; nếu không, mỗi người nhận $0$.

1. Chứng minh rằng $w = (0, 0, 0)$ và $V$ là đoạn thẳng từ $(0, 0, 0)$ đến $(1, 1, 1)$.
2. Cho mỗi người chơi $i$ dùng hành động hỗn hợp chơi $1$ với xác suất $p_i$. Chứng minh rằng một người chơi nào đó có một hành động cho anh ít nhất $\frac14$.
3. Cố định $\delta$ và một thiết bị công khai, và cho $\beta$ là cận dưới đúng của các lợi ích của người chơi 1 trên các cân bằng hoàn hảo trò chơi con của $G^\infty(\delta)$. Chứng minh rằng $\beta \ge (1 - \delta) \frac14 + \delta \beta$, nên $\beta \ge \frac14$. Vậy không cân bằng hoàn hảo trò chơi con nào cho ít hơn $\frac14$, và kết luận của phần 2 của @thm:rpgm-fudenberg-maskin sai với trò chơi này, trò chơi có $V$ không có điểm trong nào.
:::

::: exercise exr:rpgm-self-generating-pd {level=2}
Trong thế lưỡng nan của người tù với $\delta = \frac34$, cho $L$ và $L'$ là các đoạn thẳng của @ex:rpgm-self-generation-pd, và cho $W = L \cup L' \cup \{ (1, 1) \}$.

1. Cho $(x, y) \in L$. Nếu $y \le \frac94$, dùng $(D, C)$ và lời hứa $(\frac{4x - 5}{3}, \frac{4y}{3})$. Nếu $y > \frac94$, dùng $(C, C)$ và lời hứa $(\frac{4x}{3} - 1, \frac{4y}{3} - 1)$. Sau mọi bộ khác, hứa $(1, 1)$. Chứng minh rằng các cặp này chấp nhận được đối với $W$ và $W$ là tự sinh.
2. Suy ra rằng $W \subset \mathcal{E}(\frac34)$.
3. Cho $Q$ là tứ giác của @exr:rpgm-limit-pd. Chứng minh rằng với mỗi $v \in Q$ có một thiết bị công khai mà với nó $G^\infty(\frac34)$ có một cân bằng hoàn hảo trò chơi con với lợi ích $v$. Vậy, trên mọi thiết bị công khai, các cân bằng hoàn hảo trò chơi con của $G^\infty(\frac34)$ cho đúng các điểm của $Q$.
:::

::: exercise exr:rpgm-concave-u {level=2}
Trong bối cảnh của @sec:rpgm-cav-u, giả sử $u$ lõm.

1. Chứng minh rằng chiến lược không tiết lộ chơi một chiến lược tối ưu $x(p)$ của $D(p)$ trong mọi kỳ bảo đảm $u(p)$, và không chiến lược nào của người chơi 1 bảo đảm nhiều hơn $u(p) + (C/\sqrt{n}) \sum_k \sqrt{p^k (1 - p^k)}$.
2. Trong ví dụ *Giấu* của @ex:rpgm-cav-examples, chứng minh rằng $v_1(p) = \min(p, 1 - p)$.
3. Trong cùng ví dụ đó, người chơi 1 chơi hàng trên trong trạng thái 1 và hàng dưới trong trạng thái 2 trong mọi kỳ. Chứng minh rằng người chơi 2 có thể giữ anh ở mức $\min(p, 1 - p)/n$. Với những $n$ và $p$ nào thì số này nhỏ hơn $u(p)$?
:::

::: exercise exr:rpgm-order-root-n {level=4 source=zamir1992}
Cho $K = \{ 1, 2 \}$, $p = \frac12$ và
$$ G^1 = \begin{pmatrix} 3 & -1 \\ -3 & 1 \end{pmatrix} , \qquad G^2 = \begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix} . $$

1. Chứng minh rằng $u(p) = 0$ với mọi $p$, nên $\operatorname{cav} u = 0$.
2. Cố định $n$ và đặt $\varepsilon = 1/(20 \sqrt{n})$. Trong mọi kỳ, người chơi 1 chơi hàng trên với xác suất $\frac12 + \varepsilon$ trong trạng thái 1 và $\frac12 - \varepsilon$ trong trạng thái 2, độc lập với quá khứ. Cho $q_t$ là niềm tin của người chơi 2 vào trạng thái 1 trước kỳ $t$. Chứng minh rằng, khi biết lịch sử, khoản trả kỳ vọng trong kỳ $t$ ít nhất bằng $\varepsilon (1 - 10 \lvert q_t - \frac12 \rvert)$.
3. Chứng minh rằng $\lvert q_{t + 1} - q_t \rvert \le \varepsilon/(1 - 2 \varepsilon)$, và suy ra $\mathbb{E} \lvert q_t - \frac12 \rvert \le \sqrt{n} \, \varepsilon/(1 - 2 \varepsilon)$.
4. Kết luận rằng $v_n(\frac12) \ge 1/(45 \sqrt{n})$. Vậy bậc $1/\sqrt{n}$ trong @thm:rpgm-cav-u không thể cải thiện được.
:::

## Cùng trao đổi

1. Chiến lược trừng phạt vĩnh viễn không bao giờ tha thứ, còn chiến lược ăn miếng trả miếng tha thứ ngay. Bạn sẽ dùng quy tắc nào với một đồng nghiệp, và tại sao hệ số chiết khấu lại quan trọng?
2. Định lý dân gian nói rằng hầu như mọi kết cục đều có thể là một cân bằng. Đây là tin tốt hay tin xấu cho một lý thuyết cần dự đoán điều con người làm?
3. Trong ví dụ *Giấu*, người chơi có thông tin làm tốt nhất trong một trò chơi dài bằng cách hành động như thể anh không biết gì. Ở đâu con người giấu điều họ biết theo cách này?
