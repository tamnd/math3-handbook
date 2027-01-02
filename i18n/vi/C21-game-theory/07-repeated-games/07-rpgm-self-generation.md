---
title: "Sự tự sinh"
source: content/C21-game-theory/07-repeated-games/07-rpgm-self-generation.md
source_hash: "061ba53e"
translator: agent
reviewed_by: ""
---

Định lý dân gian mô tả các lợi ích cân bằng trong giới hạn $\delta \to 1$. Với một hệ số chiết khấu cố định, ta cần một công cụ khác. Công cụ này tách một lợi ích cân bằng thành lợi ích của kỳ đầu tiên và một *lời hứa* về các lợi ích tiếp diễn, như trong @eq:rpgm-recursion. Các lời hứa lại là các lợi ích cân bằng. Vậy tập các lợi ích cân bằng là một điểm bất động của một ánh xạ đơn giản trên các tập. Trong mục này ta xét các chiến lược thuần và không có thiết bị công khai. Cho $\mathcal{E}(\delta)$ là tập các vectơ lợi ích của các cân bằng hoàn hảo trò chơi con của $G^\infty(\delta)$ trong các chiến lược thuần.

::: definition def:rpgm-enforceable (Các lợi ích cưỡng chế được, các tập tự sinh) {lean="none: không dự định nối với Lean"}
Cố định $\delta \in (0, 1)$ và một tập $W \subset \mathbb{R}^n$. Một cặp $(a, \gamma)$ gồm một bộ $a \in A$ và một ánh xạ $\gamma \colon A \to W$ là *chấp nhận được đối với* $W$ nếu
$$ (1 - \delta) u_i(a) + \delta \gamma_i(a) \ge (1 - \delta) u_i(a_i', a_{-i}) + \delta \gamma_i(a_i', a_{-i}) $$ {#eq:rpgm-admissible}
với mỗi người chơi $i$ và mỗi $a_i' \in A_i$. Giá trị của nó là $(1 - \delta) u(a) + \delta \gamma(a)$. Một vectơ $x$ là **cưỡng chế được** đối với $W$ nếu nó là giá trị của một cặp chấp nhận được. Ta viết $B(W)$ cho tập các vectơ này. Tập $W$ là **tự sinh** nếu $W \subset B(W)$.
:::

Đọc $\gamma(a')$ là lợi ích tiếp diễn mà các người chơi được hứa sau bộ $a'$. Tính chấp nhận được nói rằng không ai được lợi bởi một sự đi lệch một bước khỏi $a$ trong kỳ đầu tiên. Ánh xạ $B$ là đơn điệu: nếu $W \subset W'$, thì $B(W) \subset B(W')$, vì một cặp chấp nhận được đối với $W$ thì chấp nhận được đối với $W'$.

::: theorem thm:rpgm-self-generation (Sự tự sinh) {lean="none: không dự định nối với Lean"}
Cố định $\delta \in (0, 1)$.

1. Nếu $W$ là một tập tự sinh bị chặn, thì $B(W) \subset \mathcal{E}(\delta)$.
2. $\mathcal{E}(\delta) = B(\mathcal{E}(\delta))$.

Vậy $\mathcal{E}(\delta)$ là tập tự sinh bị chặn lớn nhất: nó bị chặn và tự sinh, và nó chứa mọi tập tự sinh bị chặn.
:::

::: proof
Kế hoạch là xây dựng một ôtômát có các trạng thái là các điểm của $W$, và kiểm tra nó bằng @cor:rpgm-automaton. Với phần 2, ta đọc cặp chấp nhận được từ một cân bằng.

*Phần 1, bước thứ nhất:* $W \subset \mathcal{E}(\delta)$. Với mỗi $x \in W$, chọn một cặp chấp nhận được $(a^x, \gamma^x)$ đối với $W$ có giá trị $x$. Lấy ôtômát với $Q = W$, hàm ra $f(x) = a^x$ và hàm chuyển $\phi(x, a') = \gamma^x(a')$. Ánh xạ đồng nhất $x \mapsto x$ của $W$ bị chặn, vì $W$ bị chặn. Nó là nghiệm của @eq:rpgm-state-values, mà ở đây được viết là $x = (1 - \delta) u(a^x) + \delta \, \gamma^x(a^x)$. Theo tính duy nhất của nghiệm bị chặn, lợi ích của ôtômát khi bắt đầu trong $x$ là $V(x) = x$. Phép thử của @cor:rpgm-automaton trong trạng thái $x$ đối với $a_i'$ là
$$ (1 - \delta) u_i(a^x) + \delta \gamma^x_i(a^x) \ge (1 - \delta) u_i(a_i', a^x_{-i}) + \delta \gamma^x_i(a_i', a^x_{-i}) , $$
tức là @eq:rpgm-admissible. Vậy ôtômát bắt đầu trong $x$ là một cân bằng hoàn hảo trò chơi con thuần với lợi ích $x$.

*Phần 1, bước thứ hai:* $B(\mathcal{E}(\delta)) \subset \mathcal{E}(\delta)$. Cho $(a, \gamma)$ chấp nhận được đối với $\mathcal{E}(\delta)$, với giá trị $x$. Với mỗi $a' \in A$, chọn một cân bằng hoàn hảo trò chơi con thuần $\sigma^{a'}$ với lợi ích $\gamma(a')$. Cho $\sigma$ chơi $a$ trong kỳ $0$, và sau bộ đầu tiên $a'$ cho nó theo $\sigma^{a'}$. Các phần tiếp diễn của nó sau kỳ $0$ là các phần tiếp diễn của các $\sigma^{a'}$, nên phép thử @eq:rpgm-one-shot đúng tại mọi lịch sử trừ $\varnothing$. Tại $\varnothing$, phép thử là @eq:rpgm-admissible. Theo @prop:rpgm-one-shot, $\sigma$ là một cân bằng hoàn hảo trò chơi con, và lợi ích của nó là $x$ theo @eq:rpgm-recursion. Cùng với bước thứ nhất và tính đơn điệu của $B$, $B(W) \subset B(\mathcal{E}(\delta)) \subset \mathcal{E}(\delta)$.

*Phần 2.* Cho $x = U(\sigma)$ với một cân bằng hoàn hảo trò chơi con thuần $\sigma$. Đặt $a = \sigma(\varnothing)$ và $\gamma(a') = U(\sigma|_{(a')})$. Mỗi phần tiếp diễn $\sigma|_{(a')}$ là một cân bằng hoàn hảo trò chơi con thuần, vì các phần tiếp diễn của nó là các phần tiếp diễn của $\sigma$. Vậy $\gamma$ ánh xạ $A$ vào $\mathcal{E}(\delta)$. Theo @eq:rpgm-recursion, $x = (1 - \delta) u(a) + \delta \gamma(a)$. Phép thử @eq:rpgm-one-shot tại $\varnothing$ là @eq:rpgm-admissible, nên $(a, \gamma)$ chấp nhận được, và $x \in B(\mathcal{E}(\delta))$. Cùng với bước thứ hai của phần 1, $\mathcal{E}(\delta) = B(\mathcal{E}(\delta))$.

Cuối cùng, $\mathcal{E}(\delta) \subset V$ theo @prop:rpgm-minmax-bound, nên nó bị chặn, và phần 2 cho thấy nó tự sinh. Phần 1 cho thấy nó chứa mọi tập tự sinh bị chặn.
:::

Tập $\mathcal{E}(\delta)$ có thể rỗng. Trong trò khớp đồng xu, $w = (0, 0)$ và các lợi ích có tổng bằng $0$, nên theo @prop:rpgm-minmax-bound mọi cân bằng hoàn hảo trò chơi con và mỗi phần tiếp diễn của nó đều trả $(0, 0)$. Trong một bộ thuần, một người chơi thua trong kỳ $0$ và nhận $-(1 - \delta) + \delta \cdot 0$. Bằng cách đổi hành động của mình, anh sẽ nhận $(1 - \delta) + \delta \cdot 0$. Vậy không có cân bằng hoàn hảo trò chơi con thuần nào. Tính bị chặn trong phần 1 là cần thiết. Nó cho phép tính lợi ích của ôtômát từ các lời hứa. Khi không có nó, tập $W = \{ (x, x) : x \ge 1 \}$ sẽ là tự sinh trong thế lưỡng nan của người tù, nhờ các lời hứa tăng không ngừng, dù các điểm của nó với $x > 3$ không khả thi.

::: example ex:rpgm-self-generation-pd (Trừng phạt vĩnh viễn bằng sự tự sinh)
Trong thế lưỡng nan của người tù, cho $W = \{ (3, 3), (1, 1) \}$. Điểm $(1, 1)$ là giá trị của $(a, \gamma)$ với $a = (D, D)$ và $\gamma \equiv (1, 1)$, cặp này chấp nhận được vì $(D, D)$ là một cân bằng giai đoạn. Điểm $(3, 3)$ là giá trị của $a = (C, C)$ với $\gamma(C, C) = (3, 3)$ và $\gamma(a') = (1, 1)$ với $a' \ne (C, C)$. Cặp này chấp nhận được nếu $3 \ge (1 - \delta) 5 + \delta$, tức là $\delta \ge \frac12$. Vậy với $\delta \ge \frac12$, tập $W$ là tự sinh, và $(3, 3) \in \mathcal{E}(\delta)$. Ôtômát của chứng minh là chiến lược trừng phạt vĩnh viễn.

Các tập lớn hơn cho nhiều hơn. Với $\delta = \frac34$, cho $L$ là đoạn thẳng của đường thẳng $3x + 2y = 15$ nằm giữa $(\frac{13}{3}, 1)$ và $(3, 3)$, và cho $L'$ là ảnh đối xứng của nó. Một điểm $(x, y) \in L$ với $y \le \frac94$ là giá trị của $(D, C)$ với lời hứa $(x', y') = (\frac{4x - 5}{3}, \frac{4y}{3})$, điểm này lại nằm trên $L$ (@fig:rpgm-self-generation). @exr:rpgm-self-generating-pd cho thấy $L \cup L' \cup \{ (1, 1) \}$ là tự sinh, nên nó nằm trong $\mathcal{E}(\frac34)$.
:::

::: figure fig:rpgm-self-generation {fig=c21-rpgm-self-generation width=0.55}
Sự tự sinh trong thế lưỡng nan của người tù với $\delta = \frac34$. Điểm $x = (4, \frac32)$ trên đoạn thẳng $L$ là giá trị $\frac14 u(D, C) + \frac34 \gamma$ với $u(D, C) = (5, 0)$ và lời hứa $\gamma = (\frac{11}{3}, 2)$, điểm này lại nằm trên $L$. Hai đoạn thẳng đậm và điểm $(1, 1)$ lập thành một tập tự sinh. Tứ giác tô bóng chứa các lợi ích khả thi và hợp lý cá nhân.
:::

Abreu, Pearce và Stacchetti đưa ra các ý tưởng này cho các trò chơi trong đó các người chơi chỉ thấy một tín hiệu công khai về các hành động. Họ định nghĩa ánh xạ $B$ cho bối cảnh đó và chứng minh hai kết quả. Một tập tự sinh bị chặn $W$ có $B(W) \subset V$, trong đó $V$ bây giờ là tập các lợi ích cân bằng của họ (Định lý 1 của họ), và $V = B(V)$ (Định lý 2 của họ). Gộp lại, các kết quả này nói rằng $V$ là điểm bất động bị chặn lớn nhất của $B$ [@abreu1990, pp. 1047 to 1049]. Kandori mô tả tập các lợi ích cân bằng theo cùng cách, là tập bị chặn lớn nhất $W$ với $W \subset B(W)$ [@kandori2008, p. 10]. Với các trò chơi như vậy, Fudenberg, Levine và Maskin đã chứng minh một định lý dân gian. Điều kiện chính của nó đòi hỏi các bộ hành động mà tại đó, với hai người chơi bất kỳ, không sự đi lệch nào của người này và không sự đi lệch nào của người kia cho cùng một luật của kết quả công khai [@fudenberg1994].

::: check chk:rpgm-self-generation
1. Chứng minh rằng $\{ (1, 1) \}$ là một tập tự sinh của thế lưỡng nan của người tù với mọi $\delta$. Chứng minh xây dựng ôtômát nào từ nó?
2. Với những $\delta$ nào thì $(3, 3)$ nằm trong $B(\{ (3, 3), (1, 1) \})$, với lời hứa $(1, 1)$ sau mọi bộ khác $(C, C)$?
:::
