---
title: "Các trò chơi lõm"
source: content/C21-game-theory/03-nash-fixed-points/07-nfix-concave.md
source_hash: "d08178a1"
translator: agent
reviewed_by: ""
---

Trong một trò chơi hữu hạn, một người chơi trộn các chiến lược, và lợi ích hỗn hợp tuyến tính theo hỗn hợp của chính cô. Trong nhiều trò chơi, các chiến lược ngay từ đầu đã là các số hay các vectơ, như sản lượng, giá cả hay vị trí, và không cần trộn. Định lý Kakutani cho một cân bằng trong các chiến lược thuần khi mỗi lợi ích có một đỉnh theo chiến lược của chính người chơi, theo nghĩa của @def:zsum-semicontinuous.

Một trò chơi với các người chơi $1, \dots, n$ là một **trò chơi lõm** nếu nó có ba tính chất sau:

- mỗi tập chiến lược $S_i$ là một tập con lồi compact khác rỗng của một $\mathbb{R}^{d_i}$ nào đó;
- mỗi lợi ích $u_i$ liên tục trên $S = S_1 \times \dots \times S_n$;
- với mỗi $i$ và mỗi $s_{-i}$, hàm $u_i(\cdot, s_{-i})$ tựa lõm trên $S_i$.

Một hàm lõm $u_i(\cdot, s_{-i})$ thì tựa lõm, điều này giải thích cái tên. Một bộ chiến lược $s \in S$ là một cân bằng thuần nếu $u_i(s) \ge u_i(t, s_{-i})$ với mỗi $i$ và mỗi $t \in S_i$.

::: theorem thm:nfix-concave-games (Sự tồn tại cho các trò chơi lõm) {lean="none: Mathlib không có định lý điểm bất động Kakutani"}
Mọi trò chơi lõm đều có một cân bằng thuần.
:::

::: proof
Cố định một người chơi $i$, và cho $S_{-i}$ là tích của các tập $S_j$ với $j \ne i$. Áp dụng @prop:nfix-maximum với $\Theta = S_{-i}$, với ánh xạ đa trị hằng $C(s_{-i}) = S_i$ và với $f = u_i$. Mệnh đề đó cho thấy ánh xạ đa trị
$$ B_i(s_{-i}) = \{ t \in S_i : u_i(t, s_{-i}) = m_i(s_{-i}) \} , \qquad m_i(s_{-i}) = \max_{t' \in S_i} u_i(t', s_{-i}) , $$
nửa liên tục trên theo Berge với các giá trị compact khác rỗng. Theo @prop:nfix-closed-graph, nó có đồ thị đóng. Giá trị của nó là tập $\{ t \in S_i : u_i(t, s_{-i}) \ge m_i(s_{-i}) \}$, tập này lồi vì $u_i(\cdot, s_{-i})$ tựa lõm.

Đặt $B(s) = B_1(s_{-1}) \times \dots \times B_n(s_{-n})$. Tập $S$ là một tập con lồi compact khác rỗng của $\mathbb{R}^{d_1 + \dots + d_n}$, và $B \colon S \rightrightarrows S$ có các giá trị lồi khác rỗng và có đồ thị đóng. Theo @thm:nfix-kakutani, có một $s \in B(s)$. Khi đó mỗi $s_i$ làm cực đại $u_i(\cdot, s_{-i})$, nên $s$ là một cân bằng thuần.
:::

Mở rộng hỗn hợp của một trò chơi hữu hạn là một trò chơi lõm: $\Delta(S_i)$ compact và lồi, và $u_i$ liên tục và afin theo $\sigma_i$ theo @prop:sgam-multilinear. Vậy @thm:nfix-concave-games chứa @thm:nfix-nash. Giả thiết về hình dạng của $u_i$ là cần. Trên hình vuông $[0, 1]^2$, các lợi ích $u_1(x, y) = -(x - y)^2$ và $u_2(x, y) = (x - y)^2$ liên tục, và người chơi thứ nhất muốn chọn giống, còn người chơi thứ hai muốn chọn khác. Với $0 < x < 1$, hàm $u_2(x, \cdot)$ lồi và không tựa lõm, và trò chơi không có cân bằng thuần (@exr:nfix-continuum).

::: example ex:nfix-cournot-capacity (Cạnh tranh Cournot với giới hạn công suất)
Lấy [[cournot-competition|cạnh tranh Cournot]] của @prop:sgam-cournot với hai hãng, nhưng cho hãng $i$ chọn $q_i \in [0, K_i]$, trong đó $K_i > 0$ là công suất của hãng. Các tập $[0, K_i]$ compact, và lợi nhuận $u_i(q) = q_i (P(Q) - c)$ liên tục. Cố định $Q_{-i}$, đặt $D = a - c - b Q_{-i}$ và $r = (a - b Q_{-i}) / b$. Với $q_i \le r$, lợi nhuận là $q_i (D - b q_i)$, và với $q_i \ge r$, giá bằng $0$ và lợi nhuận là $-c q_i$. Lợi nhuận tăng đến $\max(0, D/(2b))$ rồi giảm, nên mỗi tập $\{ u_i \ge \alpha \}$ là một khoảng, và $u_i$ tựa lõm theo $q_i$. Nó không lõm nếu $0 < r < K_i$: tại $q_i = r$, hệ số góc nhảy từ $D - 2 b r = -c - b r$ lên $-c$. Vậy trò chơi là lõm theo nghĩa ở trên, và @thm:nfix-concave-games cho một cân bằng thuần.

Vì lợi nhuận đơn đỉnh, phản ứng tốt nhất là phản ứng không ràng buộc của @prop:sgam-cournot, cắt tại công suất: $\min(K_i, \max(0, D/(2b)))$. Cho $a = 10$, $b = 1$, $c = 1$, $K_1 = 2$ và $K_2 = 10$. Khi đó $q_1 = \min(2, \max(0, (9 - q_2)/2))$ và $q_2 = \min(10, \max(0, (9 - q_1)/2))$. Bộ chiến lược $q = (2, \frac72)$ thỏa cả hai phương trình: $(9 - \frac72)/2 = \frac{11}{4} > 2$. Nó là cân bằng duy nhất. Mọi cân bằng có $q_2 = (9 - q_1)/2 \le \frac92$, và khi đó $(9 - q_2)/2 \ge \frac94 > 2$, nên $q_1 = 2$ và $q_2 = \frac72$. Giá là $10 - \frac{11}{2} = \frac92$. Khi không có giới hạn công suất, mỗi hãng sản xuất $3$ với giá $4$, nên công suất nhỏ của hãng 1 làm giá tăng, và hãng 2 bán được nhiều hơn.
:::

## Các chiến lược hỗn hợp trên các tập vô hạn

Một trò chơi với các tập chiến lược compact và các lợi ích liên tục không nhất thiết là lõm. Khi đó một người chơi có thể trộn, và một chiến lược hỗn hợp là một độ đo xác suất trên $S_i$. Sự tồn tại của một cân bằng trong các chiến lược hỗn hợp như vậy cần một định lý điểm bất động trong một không gian các độ đo, không gian này có số chiều vô hạn. Fan đã chứng minh định lý Kakutani trong các không gian lồi địa phương [@fan1952], và bài báo của Glicksberg cùng năm áp dụng một định lý như vậy cho các điểm cân bằng Nash, như tên bài báo nói [@glicksberg1952]. Ta phát biểu kết quả và không chứng minh.

::: proposition prop:nfix-glicksberg (Các cân bằng của các trò chơi liên tục, chỉ phát biểu) {lean="none: chỉ phát biểu"}
Cho mỗi $S_i$ là một tập con compact khác rỗng của $\mathbb{R}^{d_i}$, và cho mỗi $u_i$ liên tục trên $S$. Khi đó trò chơi có một cân bằng Nash trong đó mỗi người chơi dùng một độ đo xác suất Borel trên $S_i$, và các lợi ích là các kỳ vọng của $u_i$ theo độ đo tích.
:::

Trò chơi trên hình vuông ở trên có một cân bằng như vậy: người chơi thứ nhất chọn $x = \frac12$, và người chơi thứ hai chọn $y = 0$ và $y = 1$, mỗi giá trị với xác suất $\frac12$ (@exr:nfix-continuum).

::: check chk:nfix-concave
1. $u(t) = t^3$ có tựa lõm trên $[-1, 1]$ không? Có lõm không?
2. Trong @ex:nfix-cournot-capacity, tìm cân bằng khi $K_1 = K_2 = 2$.
:::
