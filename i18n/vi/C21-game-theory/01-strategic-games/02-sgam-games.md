---
title: "Trò chơi và chiến lược hỗn hợp"
source: content/C21-game-theory/01-strategic-games/02-sgam-games.md
source_hash: "1fb3df69"
translator: agent
reviewed_by: ""
---

Mục này cho các định nghĩa của chương: trò chơi dạng chiến lược, chiến lược hỗn hợp và lợi ích kỳ vọng.

## Trò chơi dạng chiến lược

::: definition def:sgam-strategic-game (Trò chơi dạng chiến lược) {lean="none: Mathlib không có trò chơi dạng chiến lược"}
Một **trò chơi dạng chiến lược** gồm một tập hữu hạn $N = \{1, \dots, n\}$ các người chơi và, với mỗi người chơi $i$, một tập khác rỗng $S_i$ các **chiến lược thuần** và một hàm lợi ích $u_i : S \to \mathbb{R}$, trong đó $S = S_1 \times \dots \times S_n$. Một phần tử $s = (s_1, \dots, s_n)$ của $S$ là một **bộ chiến lược**. Trò chơi là hữu hạn nếu mỗi $S_i$ hữu hạn.
:::

Các người chơi chọn cùng một lúc, và không người chơi nào thấy lựa chọn của người khác. Mỗi người chơi biết các tập $S_j$ và các hàm $u_j$ của mọi người chơi. Một trò chơi dạng chiến lược còn được gọi là một trò chơi dạng chuẩn tắc. Ba trò chơi của @sec:sgam-opening là hữu hạn, với $n = 2$ và hai chiến lược cho mỗi người chơi.

::: definition def:sgam-bimatrix-game (Trò chơi hai ma trận) {lean="none: Mathlib không có trò chơi hai ma trận"}
Một **trò chơi hai ma trận** là một trò chơi hữu hạn hai người với $S_1 = \{1, \dots, m\}$ và $S_2 = \{1, \dots, n\}$. Các lợi ích của nó được cho bởi hai ma trận thực $A$ và $B$ cỡ $m \times n$, với $u_1(i, j) = a_{ij}$ và $u_2(i, j) = b_{ij}$. Ta viết trò chơi là $(A, B)$.
:::

Trò chơi $(A, B)$ có tổng bằng không nếu $B = -A$: cái được của một người chơi là cái mất của người kia. Khi đó $(A, -A)$ là [[matrix-game]] của C4 với ma trận $P = A$. Trò khớp đồng xu có tổng bằng không; thế lưỡng nan của người tù và trận chiến giới tính thì không.

## Chiến lược hỗn hợp

Một [[matrix-game|chiến lược hỗn hợp]] của người chơi $i$ trong một trò chơi hữu hạn là một vectơ xác suất $\sigma_i \in \Delta(S_i)$: một hàm $\sigma_i : S_i \to [0, 1]$ với $\sum_{t \in S_i} \sigma_i(t) = 1$. Với $S_i = \{1, \dots, m\}$ đây là đơn hình $\Delta_m$ của @eq:cvxs-simplex. Chiến lược thuần $t$ là đỉnh $e_t$ của $\Delta(S_i)$, độ đo một điểm tại $t$. Một bộ chiến lược hỗn hợp là $\sigma = (\sigma_1, \dots, \sigma_n)$, và các người chơi ngẫu nhiên hóa một cách độc lập.

::: definition def:sgam-mixed-extension (Mở rộng hỗn hợp) {lean="none: không dự định nối với Lean"}
Cho $G$ là một trò chơi hữu hạn. **Mở rộng hỗn hợp** của $G$ là trò chơi với các tập chiến lược $\Delta(S_i)$ và các lợi ích
$$ u_i(\sigma) = \sum_{s \in S} \sigma_1(s_1) \cdots \sigma_n(s_n) \, u_i(s) . $$ {#eq:sgam-mixed-payoff}
:::

Vậy $u_i(\sigma)$ là [[expectation]] của $u_i(s)$ khi các tọa độ $s_j$ của $s$ được rút ra một cách độc lập, theo các phân phối $\sigma_j$. Ta dùng cùng chữ $u_i$, vì tại các độ đo một điểm @eq:sgam-mixed-payoff cho lại $u_i$ trên $S$. Trong một trò chơi hai ma trận, với $x \in \Delta_m$ và $y \in \Delta_n$,
$$ u_1(x, y) = x^{\mathsf T} A y , \qquad u_2(x, y) = x^{\mathsf T} B y . $$

::: proposition prop:sgam-multilinear (Lợi ích hỗn hợp) {lean="none: không dự định nối với Lean"}
Cho $G$ là một trò chơi hữu hạn, và cho $i$ và $j$ là các người chơi.

1. Với $\sigma_{-j}$ cố định, ánh xạ $\sigma_j \mapsto u_i(\sigma_j, \sigma_{-j})$ là afin trên $\Delta(S_j)$.
2. $u_i(\sigma) = \sum_{t \in S_i} \sigma_i(t) \, u_i(t, \sigma_{-i})$.
3. Hàm $u_i$ liên tục trên $\Delta(S_1) \times \dots \times \Delta(S_n)$.
4. Một chiến lược hỗn hợp $\sigma_i$ cực đại hóa $u_i(\cdot, \sigma_{-i})$ trên $\Delta(S_i)$ khi và chỉ khi mỗi $t$ với $\sigma_i(t) > 0$ cực đại hóa $u_i(\cdot, \sigma_{-i})$ trên $S_i$.
:::

::: proof
Nhóm các số hạng của @eq:sgam-mixed-payoff theo giá trị $t$ của $s_j$:
$$ u_i(\sigma) = \sum_{t \in S_j} \sigma_j(t) \sum_{s_{-j} \in S_{-j}} \prod_{k \ne j} \sigma_k(s_k) \, u_i(t, s_{-j}) = \sum_{t \in S_j} \sigma_j(t) \, u_i(t, \sigma_{-j}) , $$
vì tổng bên trong là @eq:sgam-mixed-payoff cho bộ chiến lược $(e_t, \sigma_{-j})$. Với $j = i$ đây là phần 2. Vế phải tuyến tính theo các số $\sigma_j(t)$, điều này cho phần 1. Hàm $u_i$ là một đa thức theo các tọa độ của $\sigma$, nên nó liên tục. Với phần 4, cho $M = \max_{t \in S_i} u_i(t, \sigma_{-i})$. Theo phần 2, $u_i(\sigma_i, \sigma_{-i})$ là một trung bình có trọng số của các số $u_i(t, \sigma_{-i})$, nên nó không quá $M$, với dấu bằng khi và chỉ khi mỗi $t$ với $\sigma_i(t) > 0$ có $u_i(t, \sigma_{-i}) = M$. Một chiến lược thuần đạt $M$, nên $M$ là giá trị lớn nhất trên $\Delta(S_i)$.
:::

::: example ex:sgam-bos-payoffs (Lợi ích hỗn hợp trong trận chiến giới tính)
Trong trận chiến giới tính, cho người chơi hàng chọn $O$ với xác suất $p$ và người chơi cột chọn $O$ với xác suất $q$. Khi đó
$$ u_1 = 2 p q + (1 - p)(1 - q) = p (3 q - 1) + 1 - q . $$
Với $q$ cố định, biểu thức này afin theo $p$, như phần 1 nói. Nếu $q > \frac13$ người chơi hàng được nhiều nhất với $p = 1$, nếu $q < \frac13$ thì với $p = 0$, và nếu $q = \frac13$ thì mọi $p$ đều cho $\frac23$, như phần 4 dự báo.
:::

## Lợi ích là độ thỏa dụng

Mở rộng hỗn hợp giả định rằng một người chơi so sánh các kết cục ngẫu nhiên bằng lợi ích kỳ vọng. Định lý von Neumann-Morgenstern cho biết khi nào có thể làm như vậy. Cho $Z$ là một tập hữu hạn các kết cục, và cho một người chơi có một ưu tiên $\succsim$ trên các xổ số $\Delta(Z)$, với phần ngặt $\succ$ và quan hệ bàng quan $\sim$.

::: proposition prop:sgam-expected-utility (Độ thỏa dụng kỳ vọng, chỉ phát biểu) {lean="none: chỉ phát biểu, không chứng minh"}
Cho $\succsim$ đầy đủ và bắc cầu trên $\Delta(Z)$, và giả sử có hai tiên đề. Tính độc lập: với $p, q, r \in \Delta(Z)$ và $0 < \alpha \le 1$, ta có $p \succsim q$ khi và chỉ khi $\alpha p + (1 - \alpha) r \succsim \alpha q + (1 - \alpha) r$. Tính liên tục: nếu $p \succ q \succ r$, thì có $\alpha, \beta \in (0, 1)$ với $\alpha p + (1 - \alpha) r \succ q \succ \beta p + (1 - \beta) r$. Khi đó có một hàm $v : Z \to \mathbb{R}$ với
$$ p \succsim q \iff \sum_{z \in Z} p(z) v(z) \ge \sum_{z \in Z} q(z) v(z) , $$
và $v$ là duy nhất, sai khác một ánh xạ $v \mapsto a v + b$ với $a > 0$.
:::

Ta phát biểu kết quả này mà không chứng minh. Định lý bắt nguồn từ [@vonneumannmorgenstern2007], và [@vonstengel2021, Section 5.8] chứng minh một dạng của nó. Các lợi ích của một trò chơi là các độ thỏa dụng thuộc loại này, và điều đó có hai hệ quả. Một ánh xạ $u_i \mapsto a u_i + b$ với $a > 0$ không làm thay đổi phép so sánh nào của người chơi $i$, nên nó không thay đổi gì trong trò chơi. Và lợi ích của hai người chơi không có đơn vị chung, nên một tổng $u_1 + u_2$ không có nghĩa gì đối với các người chơi. Ta chỉ cộng lợi ích của những người chơi khác nhau ở @sec:sgam-potential, nơi các chi phí là thời gian đi lại, và ở Chương 9.

::: check chk:sgam-games
1. Trong thế lưỡng nan của người tù, cho $x = (p, 1 - p)$ và $y = (q, 1 - q)$, với $C$ đứng trước. Tính $u_2(x, y)$.
2. Một trò chơi có ba người chơi với $2$, $3$ và $4$ chiến lược thuần. Nó có bao nhiêu bộ chiến lược thuần, và số chiều của tập các bộ chiến lược hỗn hợp là bao nhiêu?
3. Trong trận chiến giới tính, người chơi cột chơi $O$ với xác suất $\frac13$. Chứng minh rằng mọi chiến lược hỗn hợp của người chơi hàng đều là một phản ứng tốt nhất.
:::
