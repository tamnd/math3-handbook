---
title: Dán các không gian
source: content/G1-topology/03-subspaces-products-quotients/04-spq-gluing.md
source_hash: "d65dcf32"
translator: agent
reviewed_by: ""
---

Để dán hai không gian, trước hết ta đặt chúng cạnh nhau. Hợp rời $X \sqcup Y$ là hợp của một bản sao của $X$ và một bản sao của $Y$ không giao nhau. Nó có tôpô cuối của hai phép bao hàm, nên một tập $W$ là mở đúng khi $W \cap X$ mở trong $X$ và $W \cap Y$ mở trong $Y$. Cả hai bản sao đều mở trong $X \sqcup Y$, và một ánh xạ ra khỏi $X \sqcup Y$ là liên tục đúng khi các thu hẹp của nó lên $X$ và lên $Y$ liên tục. Sau đó ta dán bằng một thương.

::: definition def:spq-wedge (Tổng nêm)
Cho $X$ và $Y$ là các không gian với các điểm được chọn $x_0 \in X$ và $y_0 \in Y$. **Tổng nêm** $X \vee Y$ là thương của $X \sqcup Y$ dán $x_0$ với $y_0$ và không dán gì khác.
:::

::: lean def:spq-wedge
:::

Tổng nêm $S^1 \vee S^1$ là hình số tám của @fig:spq-wedge (a). Trong mặt phẳng, các đường tròn bán kính $1$ quanh $(-1, 0)$ và $(1, 0)$ chỉ gặp nhau tại gốc tọa độ, và hợp của chúng là một bản sao của $S^1 \vee S^1$. Ánh xạ từ $S^1 \sqcup S^1$ lên nó là liên tục và đóng, vì hợp rời của hai tập compact là compact. Một tổng nêm của $n$ đường tròn là một bó $n$ vòng tại một điểm. Phép dán tổng quát gắn một không gian vào một không gian khác dọc theo một ánh xạ.

::: definition def:spq-adjunction (Không gian dán)
Cho $X$ và $Y$ là các không gian, cho $A \subseteq X$ đóng, và cho $f \colon A \to Y$ liên tục. **Không gian dán** $X \cup_f Y$ là thương của $X \sqcup Y$ theo quan hệ tương đương nhỏ nhất trong đó $a \sim f(a)$ với mỗi $a \in A$.
:::

::: lean def:spq-adjunction
:::

Các lớp là các tập $\{ y \} \cup f^{-1}(y)$ với $y \in Y$, và các điểm đơn lẻ của $X \setminus A$. Hai trường hợp ta đã biết. Nếu $A = \{ x_0 \}$ và $f(x_0) = y_0$, không gian dán là tổng nêm $X \vee Y$. Nếu $Y$ chỉ có một điểm, nó là không gian co $X/A$. Vì $A$ đóng, ánh xạ từ $Y$ vào $X \cup_f Y$ là một phép nhúng, điều mà ta không chứng minh ở đây. Vậy $Y$ nằm bên trong không gian mới, và $X \setminus A$ được dán vào nó dọc theo mép. Chẳng hạn, gắn hình tròn $D^2$ vào đường tròn dọc theo ánh xạ $z \mapsto z^2$ trên biên của nó, viết theo số phức, cho mặt phẳng xạ ảnh của @sec:spq-quotients.

Thêm hai cách dán nữa cho những không gian mới từ một không gian $X$. Nón trên $X$ là
$$ C X = (X \times [0, 1]) / (X \times \{ 1 \}) , $$
nối mỗi điểm của $X$ với một điểm mới, đỉnh nón. Phép treo $S X$ là $X \times [-1, 1]$ với $X \times \{ 1 \}$ co về một điểm và $X \times \{ -1 \}$ co về một điểm khác. Nón trên đường tròn là một hình tròn, và phép treo của đường tròn là một mặt cầu (@exr:spq-cone-suspension).

::: figure fig:spq-wedge {fig=g1-spq-wedge width=0.95}
(a) Tổng nêm $S^1 \vee S^1$: hai đường tròn dán tại điểm $x_0$. (b) Nón trên một đường tròn: mỗi đường tròn $S^1 \times \{ t \}$ thu nhỏ khi $t$ tăng, và đường tròn trên cùng co về đỉnh nón.
:::

Phép dán có thể tạo ra những điểm mà ta không tách được. Lấy hai bản sao của đường thẳng, $X = \mathbb{R} \times \{ 1, 2 \}$, và dán $(x, 1)$ với $(x, 2)$ với mỗi $x \ne 0$. Thương $L$ là đường thẳng có hai gốc của @fig:spq-two-origins. Viết $q$ cho ánh xạ thương, và $0_1$ và $0_2$ cho các lớp của $(0, 1)$ và $(0, 2)$.

::: proposition prop:spq-two-origins (Đường thẳng có hai gốc)
Trong đường thẳng có hai gốc $L$, mỗi điểm có một lân cận mở đồng phôi với $\mathbb{R}$. Mỗi lân cận của $0_1$ giao mỗi lân cận của $0_2$, và dãy $q(1/n, 1)$ hội tụ về cả $0_1$ lẫn $0_2$.
:::

::: proof
Với một tập $U \subseteq X$, hợp của các lớp giao $U$ là $U \cup s(U')$, trong đó $s$ đổi chỗ $(x, 1)$ và $(x, 2)$, còn $U'$ là $U$ bỏ đi các điểm có $x = 0$. Nếu $U$ mở thì $U'$ và $s(U')$ mở, nên $q(U)$ mở, và $q$ là một ánh xạ mở. Ánh xạ $q$ là đơn ánh trên tập mở $\mathbb{R} \times \{ 1 \}$, nên nó gửi tập đó một cách đồng phôi lên tập mở $q(\mathbb{R} \times \{ 1 \})$, tập này chứa mọi điểm trừ $0_2$. Điều tương tự đúng cho bản sao thứ hai và $0_2$.

Một lân cận của $0_1$ chứa một tập $q((-\varepsilon, \varepsilon) \times \{ 1 \})$, và một lân cận của $0_2$ chứa một tập $q((-\delta, \delta) \times \{ 2 \})$. Cả hai chứa $q(x, 1) = q(x, 2)$ với $x \ne 0$ nhỏ. Cũng vì lý do đó, $q(1/n, 1)$ nằm trong mỗi tập như thế kể từ một $n$ nào đó.
:::

::: figure fig:spq-two-origins {fig=g1-spq-two-origins width=0.95}
(a) Hai đường thẳng, dán tại mọi điểm trừ $0$; các đường chấm nối các điểm được dán. (b) Thương là một đường thẳng có gốc bị nhân đôi. Các điểm $1/n$ tiến gần tới cả $0_1$ lẫn $0_2$.
:::

Vậy $L$ trông giống đường thẳng gần mỗi điểm, nhưng hai gốc của nó không có lân cận rời nhau, và một dãy trong nó có hai giới hạn. Điều này không thể xảy ra trong một không gian mêtric. Chương 5 đặt tên cho các không gian trong đó hai điểm luôn có lân cận rời nhau, và đường thẳng có hai gốc cho thấy một thương của một không gian như thế không nhất thiết là một không gian như thế.

::: check chk:spq-gluing
1. Tổng nêm $[0, 1] \vee [0, 1]$, với các điểm gốc $0$ và $0$, có đồng phôi với $[-1, 1]$ không? Với các điểm gốc $1$ và $0$ thì sao?
2. Mô tả nón trên một tập hai điểm với tôpô rời rạc.
3. Chứng tỏ rằng $\{ 0_1 \}$ đóng trong đường thẳng có hai gốc.
:::
