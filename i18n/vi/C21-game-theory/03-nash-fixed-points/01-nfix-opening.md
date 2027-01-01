---
title: "Một điểm bất động trong mọi trò chơi"
source: content/C21-game-theory/03-nash-fixed-points/01-nfix-opening.md
source_hash: "e7b76699"
translator: agent
reviewed_by: ""
---

Chương 1 đã phát biểu định lý Nash: mọi trò chơi hữu hạn đều có một cân bằng trong các chiến lược hỗn hợp (@thm:sgam-nash). Chương này chứng minh định lý đó. Chứng minh không giải phương trình nào. Nó dựng một ánh xạ liên tục từ tập các bộ chiến lược hỗn hợp vào chính nó, và chỉ ra rằng các điểm bất động của ánh xạ này đúng là các cân bằng. Sau đó, một định lý về mọi ánh xạ liên tục làm nốt phần còn lại.

Cho $G$ là một trò chơi hữu hạn với các người chơi $N = \{ 1, \dots, n \}$ và các chiến lược thuần $S_i$ (@def:sgam-strategic-game). Ta viết
$$ \Sigma = \Delta(S_1) \times \dots \times \Delta(S_n) $$
cho tập các bộ chiến lược hỗn hợp, với các lợi ích $u_i(\sigma)$ của @eq:sgam-mixed-payoff. Với một bộ chiến lược $\sigma$, một người chơi $i$ và một chiến lược thuần $t \in S_i$, số
$$ g_{i t}(\sigma) = \max \bigl( 0 , \ u_i(t, \sigma_{-i}) - u_i(\sigma) \bigr) $$ {#eq:nfix-gain}
là phần lợi của người chơi $i$ nếu cô đổi từ $\sigma_i$ sang $t$ trong khi những người khác giữ $\sigma_{-i}$, hoặc là $0$ nếu không có lợi.

::: definition def:nfix-nash-map (Ánh xạ Nash) {lean="none: không dự định nối với Lean"}
**Ánh xạ Nash** của $G$ là ánh xạ $\varphi \colon \Sigma \to \Sigma$ với
$$ \varphi(\sigma)_i(t) = \frac{\sigma_i(t) + g_{i t}(\sigma)}{1 + \sum_{t' \in S_i} g_{i t'}(\sigma)} \qquad (i \in N , \ t \in S_i) . $$ {#eq:nfix-nash-map}
:::

Mỗi người chơi chuyển trọng số sang các chiến lược thuần tốt hơn hỗn hợp hiện tại của mình, tỉ lệ với phần lợi. Các số $\varphi(\sigma)_i(t)$ không âm, và với mỗi $i$ tổng của chúng bằng $1$, nên $\varphi(\sigma)_i$ lại là một chiến lược hỗn hợp. Nếu $\sigma$ là một cân bằng, thì mọi phần lợi đều bằng $0$ và $\varphi(\sigma) = \sigma$. @sec:nfix-nash chứng minh chiều ngược lại: mọi điểm bất động của $\varphi$ đều là một cân bằng.

## Trò khớp đồng xu

Trong trò khớp đồng xu (@sec:sgam-opening), cho người chơi hàng đưa ra mặt ngửa với xác suất $p$, và người chơi cột với xác suất $q$. Khi đó $u_1(H, q) = 2 q - 1$, $u_1(T, q) = 1 - 2 q$ và $u_1 = (2 p - 1)(2 q - 1)$. Vậy
$$ g_{1 H} = 2 (1 - p) \max(0, 2 q - 1) , \qquad g_{1 T} = 2 p \max(0, 1 - 2 q) . $$
Với $q > \frac12$, chỉ $g_{1 H}$ dương, và xác suất mới của mặt ngửa là
$$ p' = \frac{p + 2 (1 - p)(2 q - 1)}{1 + 2 (1 - p)(2 q - 1)} , $$
số này lớn hơn $p$ trừ khi $p = 1$. Với $q < \frac12$, giá trị mới $p' = p / (1 + 2 p (1 - 2 q))$ nhỏ hơn $p$ trừ khi $p = 0$. Người chơi cột thắng khi hai đồng xu khác nhau, nên với cô vai trò của mặt ngửa và mặt sấp đổi chỗ: $q$ tăng khi $p < \frac12$ và giảm khi $p > \frac12$, trừ khi $q$ đã ở đầu mút.

Vậy $p' = p$ chỉ khi $q = \frac12$, hoặc $q > \frac12$ và $p = 1$, hoặc $q < \frac12$ và $p = 0$. Tương tự, $q' = q$ chỉ khi $p = \frac12$, hoặc $p < \frac12$ và $q = 1$, hoặc $p > \frac12$ và $q = 0$. Nếu $q = \frac12$, danh sách thứ hai buộc $p = \frac12$. Nếu $q > \frac12$ và $p = 1$, danh sách thứ hai đòi $q = 0$, điều này sai; trường hợp $q < \frac12$ và $p = 0$ cũng không xảy ra theo cùng cách đó. Vậy điểm bất động duy nhất là $(\frac12, \frac12)$, cân bằng của trò khớp đồng xu. @fig:nfix-opening vẽ ánh xạ này.

## Câu hỏi

Các mũi tên quay quanh điểm bất động và không chỉ vào nó. Vậy dãy lặp $\sigma, \varphi(\sigma), \varphi(\varphi(\sigma)), \dots$ không nhất thiết hội tụ, và ta không thể tìm điểm bất động bằng phép lặp. Còn lại hai câu hỏi. Mọi ánh xạ liên tục từ một đơn hình, hay từ một tích các đơn hình, vào chính nó có một điểm bất động không? Và một chương trình có tìm được một điểm bất động, hay một điểm gần một điểm bất động, không? Bổ đề Sperner, một phát biểu về các nhãn trên một lưới, trả lời cả hai câu hỏi. @sec:nfix-sperner chứng minh bổ đề, @sec:nfix-brouwer suy ra định lý điểm bất động Brouwer từ bổ đề, và @sec:nfix-nash chứng minh định lý Nash. @sec:nfix-complexity biến chứng minh thành một phép tìm kiếm.

::: check chk:nfix-opening
1. Chứng minh rằng $\sum_{t \in S_i} \varphi(\sigma)_i(t) = 1$.
2. Trong trò khớp đồng xu, tính $\varphi(\sigma)$ tại $p = q = 1$.
:::
