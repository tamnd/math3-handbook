---
title: "Tóm tắt"
source: content/C21-game-theory/04-computing-equilibria/summary.md
source_hash: "b7819157"
translator: agent
reviewed_by: ""
---

- Trong một trò chơi hai ma trận không suy biến, không chiến lược hỗn hợp nào có $k$ chiến lược thuần trong giá của nó lại có nhiều hơn $k$ phản ứng tốt nhất thuần (@def:lmkh-nondegenerate). Khi đó hai giá của một cân bằng có cùng cỡ, và mỗi cặp giá mang nhiều nhất một cân bằng, cân bằng mà hai hệ tuyến tính tìm ra (@prop:lmkh-supports, @alg:lmkh-support-enumeration).
- Với các lợi ích dương, các đa diện phản ứng tốt nhất $P$ và $Q$ mang các nhãn: một điểm có nhãn của mỗi chiến lược thuần mà nó không dùng và nhãn của mỗi phản ứng tốt nhất thuần của người chơi kia. Các cân bằng là các cặp đủ nhãn khác $(0, 0)$, được co giãn để có tổng bằng $1$ (@def:lmkh-labels, @prop:lmkh-labels).
- Trong một trò chơi không suy biến, $P$ và $Q$ là các đa diện lồi đơn: một đỉnh của $P$ có đúng $m$ nhãn, và việc bỏ một nhãn dẫn dọc theo một cạnh đến một đỉnh có một nhãn mới (@lem:lmkh-simple).
- Thuật toán Lemke-Howson bỏ một nhãn $k$ tại $(0, 0)$, rồi ở mỗi bước nó bỏ nhãn xuất hiện hai lần, cho đến khi cặp là đủ nhãn (@alg:lmkh-lemke-howson). Trong đồ thị $G_k$, cặp $(0, 0)$ và các cân bằng có bậc $1$ và mọi nút khác có bậc $2$, nên đường đi kết thúc tại một cân bằng (@thm:lmkh-lemke-howson). Các đường đi khác ghép các cân bằng còn lại thành cặp, nên số cân bằng là lẻ (@prop:lmkh-odd).
- Có những trò chơi $d \times d$ có một cân bằng duy nhất mà trong đó mọi đường đi Lemke-Howson có độ dài mũ theo $d$, ít nhất là một hằng số nhân với $\varphi^{3d/4}$ (@thm:lmkh-savani-von-stengel).
- END-OF-LINE đòi tìm điểm cuối của một đường, hoặc một điểm đầu khác $0^n$, trong một đồ thị bậc nhiều nhất $2$ cho bởi hai mạch (@def:lmkh-end-of-line). Bài toán luôn có một nghiệm (@prop:lmkh-end-of-line-total). PPAD là lớp các bài toán tìm kiếm quy dẫn về nó (@def:lmkh-ppad), và bài toán tìm một cân bằng Nash của một trò chơi hai ma trận là PPAD-đầy đủ (@thm:lmkh-ppad-complete).
- Một ε-cân bằng Nash chặn lượng được lợi của mỗi người chơi bởi $\varepsilon$ (@def:lmkh-epsilon-equilibrium). Một $\frac12$-cân bằng chỉ cần hai hàng và một cột (@prop:lmkh-half). Các mẫu nhỏ của một cân bằng chính xác cho một ε-cân bằng có các giá cỡ $O(\log n / \varepsilon^2)$, nên một phép tìm kiếm trên mọi giá như vậy cần thời gian $n^{O(\log n / \varepsilon^2)}$ (@thm:lmkh-lmm). Dưới một giả thuyết thời gian mũ cho PPAD, thời gian $n^{O(\log n)}$ với một $\varepsilon$ cố định không thể được cải thiện nhiều (@prop:lmkh-eth-lower).
- Các cân bằng của các trò chơi tổng bằng không và các cân bằng tương quan là nghiệm của các quy hoạch tuyến tính, và vì vậy chúng dễ tìm. Bài toán tìm một cân bằng thuần của một trò chơi tắc nghẽn là PLS-đầy đủ, các câu hỏi về mọi cân bằng là NP-khó, và một trò chơi ba người chơi có thể chỉ có các cân bằng vô tỉ (@sec:lmkh-classes).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $P$ | đa diện phản ứng tốt nhất của người chơi hàng, các điểm $x \ge 0$ với $B^{\mathsf T} x \le 1$ | @sec:lmkh-polytopes |
| $Q$ | đa diện phản ứng tốt nhất của người chơi cột, các điểm $y \ge 0$ với $A y \le 1$ | @sec:lmkh-polytopes |
| $L(x)$ | tập các nhãn của một điểm của $P$ hoặc $Q$ | @sec:lmkh-polytopes |
| $G_k$ | đồ thị của các cặp đỉnh có mọi nhãn, có thể trừ $k$ | @sec:lmkh-algorithm |
| $f_t$ | các số Fibonacci với $f_0 = 1$, $f_1 = 2$ | @sec:lmkh-long-paths |
| $N(d, k)$ | độ dài của đường đi với nhãn bị bỏ $k$ | @sec:lmkh-long-paths |
| $\varphi$ | tỉ số vàng | @sec:lmkh-long-paths |
| $\operatorname{succ}$, $\operatorname{pred}$ | mạch kế tiếp và mạch đứng trước | @sec:lmkh-ppad |
| $0^n$ | xâu gồm $n$ số 0 | @sec:lmkh-ppad |
| $\varepsilon$ | cận của độ hối tiếc của mỗi người chơi trong một $\varepsilon$-cân bằng Nash | @sec:lmkh-approximate |
