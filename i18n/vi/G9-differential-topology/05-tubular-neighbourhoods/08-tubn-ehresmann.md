---
title: "Phân thớ"
source: content/G9-differential-topology/05-tubular-neighbourhoods/08-tubn-ehresmann.md
source_hash: "8469b2e3"
translator: agent
reviewed_by: ""
---

Một phép ngập trông giống như một phép chiếu ở gần mỗi điểm của đa tạp nguồn. Nó có phải là một phép chiếu ở gần mỗi điểm của đa tạp đích không? Câu hỏi này đòi hỏi một cấu trúc tích ở gần cả một thớ, và một thớ có thể rất lớn. Các thớ compact cũng chưa đủ, vì ở gần đó đa tạp nguồn có thể thiếu một mảnh. Tính riêng là điều kiện đúng.

## Các phép ngập riêng

Nhắc lại rằng $p \colon E \to B$ là một [[proper-map|ánh xạ riêng]] nếu nghịch ảnh của mỗi tập compact là compact. Một ánh xạ riêng vào một đa tạp là ánh xạ đóng: nếu $p(x_j) \to b$ thì các $x_j$ nằm trong nghịch ảnh của một tập compact, nên một dãy con hội tụ đến một điểm thuộc nghịch ảnh của $b$.

::: theorem thm:tubn-ehresmann (Định lý phân thớ Ehresmann) {lean="none: Mathlib có các phân thớ, và không có định lý nào về các phép ngập riêng"}
Cho $B$ là một đa tạp liên thông không có biên, và cho $E \neq \emptyset$ là một đa tạp có biên hoặc không có biên. Cho $p \colon E \to B$ là một phép ngập trơn và riêng mà hạn chế trên $\partial E$ cũng là một phép ngập.

1. Mỗi $b \in B$ có một lân cận $U$ và một vi phôi $\Psi \colon p^{-1}(b) \times U \to p^{-1}(U)$ với $p(\Psi(x, u)) = u$.
2. Ánh xạ $p$ là toàn ánh. Các thớ của nó là các đa tạp compact, với biên $p^{-1}(b) \cap \partial E$, và tất cả đều vi phôi với nhau.
:::

Đây là **định lý phân thớ Ehresmann**. Phần 1 nói rằng $p$ là một phân thớ trơn.

::: proof
*Các thớ.* Đặt $F = p^{-1}(b)$. Tập này compact, và vì $p$ và $p|_{\partial E}$ là các phép ngập, nó là một đa tạp có biên $F \cap \partial E$, theo @thm:trnv-preimage-boundary cho điểm $\{b\}$.

*Nâng các trường tọa độ.* Cho $O$ là một lân cận của $b$ mà một bản đồ đồng nhất với $\mathbb{R}^m$, với $b = \mathbf{0}$. Cho $\partial_1, \dots, \partial_m$ là các trường tọa độ. Ta tìm các trường trơn $V_1, \dots, V_m$ trên $p^{-1}(O)$ với
$$ dp(V_i) = \partial_i , \qquad V_i \text{ tiếp xúc với } \partial E \text{ tại các điểm của } \partial E . $$ {#eq:tubn-lift}
Ở gần một điểm trong $x$ của $E$ có các tọa độ mà trong đó $p$ là một phép chiếu, và ta lấy các trường tọa độ. Ở gần một điểm $x \in \partial E$, hãy dùng một bản đồ vào một nửa không gian với tọa độ cuối $s \geq 0$. Hạn chế $p|_{\partial E}$ là một phép ngập, nên có các trường $W_i$ trên $\partial E$ ở gần $x$ với $dp(W_i) = \partial_i$. Hãy mở rộng chúng sao cho chúng là hằng theo $s$. Khi đó $dp(W_i) = \sum_j A_{ij} \partial_j$ với một ma trận trơn $A$ là ma trận đơn vị khi $s = 0$. Vậy $A$ khả nghịch ở gần $x$, và các trường $\sum_j (A^{-1})_{ij} W_j$ thỏa mãn @eq:tubn-lift. Bây giờ hãy cộng các nghiệm địa phương bằng một phân hoạch đơn vị. Một tổ hợp lồi của các nghiệm của @eq:tubn-lift là một nghiệm.

*Các dòng.* Đặt $Q = (-1, 1)^m$, và cho $\chi \colon \mathbb{R}^m \to [0, 1]$ là một hàm trơn có giá compact với $\chi = 1$ trên $Q$. Trường $(\chi \circ p) V_i$, được mở rộng bằng không ra $E$, bằng không ở ngoài tập $p^{-1}(\operatorname{supp} \chi)$, và tập này compact, vì $p$ là ánh xạ riêng. Theo @lem:tubn-time-flow, trường này có một dòng $\theta^i$ xác định với mọi thời gian. Với $x \in p^{-1}(Q)$, điểm $p(\theta^i_s(x))$ di chuyển theo hướng $\partial_i$ với tốc độ $1$ chừng nào nó còn ở trong $Q$. Định nghĩa
$$ \Psi(x, u) = \theta^m_{u_m} \circ \dots \circ \theta^1_{u_1}(x) \qquad \text{với } x \in F, \ u \in Q . $$ {#eq:tubn-trivialization}
Điểm có ảnh $\mathbf{0}$ di chuyển đến một điểm có ảnh $(u_1, 0, \dots, 0)$, rồi đến một điểm có ảnh $(u_1, u_2, 0, \dots, 0)$, và cứ thế tiếp tục. Vậy $p(\Psi(x, u)) = u$. Ánh xạ $\Psi$ trơn, và
$$ y \mapsto \bigl( \theta^1_{-u_1} \circ \dots \circ \theta^m_{-u_m}(y), \ u \bigr) , \qquad u = p(y) , $$ {#eq:tubn-trivialization-inverse}
là một ánh xạ ngược trơn trên $p^{-1}(Q)$. Điều này chứng minh phần 1.

*Phần 2.* Ảnh $p(E)$ mở vì $p$ là một phép ngập, đóng vì $p$ là ánh xạ riêng, và khác rỗng. Vậy $p(E) = B$. Theo phần 1, tập các $b'$ có thớ vi phôi với $F$ là mở, và phần bù của tập này cũng mở. Vì $B$ liên thông, tập này là $B$.
:::

Với một $E$ compact không có biên, chỉ còn lại một điều kiện: mỗi phép ngập vào một đa tạp liên thông là một phân thớ. Nếu $\dim E = \dim B$ thì các thớ là các tập hữu hạn, và $p$ là một phép phủ hữu hạn lá.

::: example ex:tubn-hopf-bundle (Trở lại ánh xạ Hopf)
Ánh xạ Hopf $S^3 \to S^2$ là một phép ngập (@prop:sie-hopf-map), và $S^3$ compact. Vậy nó là một phân thớ với thớ $S^1$, không cần tính toán gì. Nó không phải là một tích, vì $S^3$ đơn liên còn $S^2 \times S^1$ thì không.
:::

## Những gì có thể sai

::: example ex:tubn-not-proper (Khi thiếu tính riêng)
Cho $E = \mathbb{R}^2 \setminus \{(0, 0)\}$ và $p(x, y) = x$. Đây là một phép ngập lên $\mathbb{R}$. Thớ trên $0$ là hợp của hai nửa đường thẳng, còn mỗi thớ khác là một đường thẳng. Vậy các thớ không phải đều vi phôi với nhau, và $p$ không phải là một phân thớ ở gần $0$. Trong chứng minh, trường nâng của $\partial_1$ là $\partial/\partial x$, và đường dòng của trường này từ $(-1, 0)$ kết thúc tại lỗ thủng sau thời gian $1$. Không có hàm cắt nào của $x$ ngăn được điều này, vì $p^{-1}([-1, 1])$ không compact.
:::

::: example ex:tubn-annulus-projection (Điều kiện trên biên)
Cho $E$ là hình vành khăn $1 \leq x^2 + y^2 \leq 4$ trong mặt phẳng, và $p(x, y) = x$, trên khoảng $B = (-2, 2)$. Ánh xạ $p \colon p^{-1}(B) \to B$ là một phép ngập riêng. Khi $|x| < 1$, thớ có hai thành phần, và khi $1 < |x| < 2$, thớ có một thành phần. Hạn chế của $p$ trên đường tròn trong không phải là phép ngập tại $(1, 0)$ và $(-1, 0)$, và thớ thay đổi đúng tại đó. Trên $(-1, 1)$ và trên $(1, 2)$, định lý áp dụng được.
:::

::: pitfall pit:tubn-critical (Các điểm tới hạn)
Định lý cần một phép ngập tại mỗi điểm của $E$. Ánh xạ $z \mapsto z^2$ từ $S^1$ đến $S^1$ là một phép phủ. Ánh xạ $z \mapsto z^2$ của mặt cầu Riemann là ánh xạ riêng và toàn ánh, nhưng nó có các điểm tới hạn $0$ và $\infty$, nơi thớ gồm một điểm chứ không phải hai điểm. Hãy bỏ đi các giá trị tới hạn và nghịch ảnh của chúng, khi đó ánh xạ trở thành một phân thớ.
:::

Một ánh xạ $f \colon M \to \mathbb{R}$ trên một đa tạp đóng luôn có các điểm tới hạn, nên nó không bao giờ là một phân thớ. Nhưng giữa hai giá trị tới hạn kề nhau thì định lý đúng: trên một khoảng mở gồm các giá trị chính quy, $f$ là một phân thớ. Nó thậm chí là một tích, vì dòng của trường đã nâng chạy trên cả khoảng này. Chương 6 bắt đầu từ sự kiện này và nghiên cứu điều gì xảy ra tại các giá trị tới hạn.

::: check chk:tubn-ehresmann
1. Bước nào của chứng minh không còn đúng với một phép ngập riêng nếu ta không giả sử rằng $p|_{\partial E}$ là một phép ngập?
2. Có phép ngập nào từ $S^2$ đến $S^1$ không? Hãy dùng một phép nâng lên $\mathbb{R}$.
3. Cho $p \colon E \to B$ là một phép ngập riêng với $B$ liên thông và $\dim E = \dim B$, và giả sử một thớ có đúng một điểm. Hãy chứng tỏ rằng $p$ là một vi phôi.
:::
