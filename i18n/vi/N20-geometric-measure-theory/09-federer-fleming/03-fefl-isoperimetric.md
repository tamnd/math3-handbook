---
title: "Lấp một chu trình"
source: content/N20-geometric-measure-theory/09-federer-fleming/03-fefl-isoperimetric.md
source_hash: "33c66848"
translator: agent
reviewed_by: ""
---

Ta rút ra hai hệ quả từ định lý biến dạng. Cả hai đều dùng một nhận xét đơn giản: một số nguyên có giá trị tuyệt đối nhỏ hơn $1$ thì bằng $0$.

## Bất đẳng thức đẳng chu

Một dòng $T$ với $\partial T = 0$ là một *chu trình*, và một dòng $R$ với $\partial R = T$ là một *phần lấp* của $T$. Nón của @cor:curr-integral-cone là một phần lấp, nhưng nó có thể lớn. Lấy hai đường tròn bán kính $0.3$ nằm trong hai mặt phẳng song song cách nhau một khoảng $4$, như trong @fig:fefl-isoperimetric. Nón có đỉnh ở chính giữa hai đường tròn có diện tích $3.81$, và diện tích này tăng theo khoảng cách. Hai hình tròn có tổng diện tích $0.57$.

::: figure fig:fefl-isoperimetric {fig=n20-fefl-isoperimetric width=0.95}
Một chu trình gồm hai đường tròn nhỏ ở xa nhau, và hai phần lấp. (a) Nón trên cả hai đường tròn. Diện tích của nó tăng theo khoảng cách. (b) Hai hình tròn. Diện tích của chúng chỉ phụ thuộc vào độ dài của hai đường tròn.
:::

::: theorem thm:fefl-isoperimetric (Bất đẳng thức đẳng chu cho dòng nguyên) {lean="none: Mathlib has no currents"}
Cho $2 \le m \le n$. Tồn tại một hằng số $c = c(n, m)$ có tính chất sau. Mỗi dòng nguyên $T$ có số chiều $m - 1$ trên $\mathbb{R}^n$ với giá compact và $\partial T = 0$ có một phần lấp $R$ là dòng nguyên có giá compact và
$$ \mathbf{M}(R)^{(m-1)/m} \le c \, \mathbf{M}(T) . $$ {#eq:fefl-isoperimetric}
:::

::: proof
Với $T = 0$, lấy $R = 0$. Cho $T \ne 0$, và gọi $c$ là hằng số của @thm:fefl-deformation với số chiều $m - 1$, vốn nằm giữa $1$ và $n - 1$. Chọn $\varepsilon$ với $\varepsilon^{m-1} = 2c \, \mathbf{M}(T)$, và viết $T = P + \partial R + S$. Vì $\partial T = 0$, ta có $\mathbf{M}(S) = 0$. Các số $p_F$ là nguyên, và mỗi mặt có độ đo $\varepsilon^{m-1}$. Do đó $\mathbf{M}(P)$ là một bội nguyên của $\varepsilon^{m-1}$. Nhưng $\mathbf{M}(P) \le c \, \mathbf{M}(T) = \frac12 \varepsilon^{m-1}$. Vậy $P = 0$ và $T = \partial R$, với
$$ \mathbf{M}(R) \le c \, \varepsilon \, \mathbf{M}(T) = c \, (2c)^{1/(m-1)} \, \mathbf{M}(T)^{m/(m-1)} . $$
Lấy lũy thừa $\frac{m-1}{m}$ của cả hai vế.
:::

Với $m = n$, phần lấp là $[\![\mathbb{R}^n]\!] \llcorner u$ với hàm $u$ của @thm:curr-codim-one, và với $u = \mathbf{1}_E$ đây là bất đẳng thức cho chu vi trong @cor:fper-isoperimetric.

Hai trường hợp bị loại ra vì những lý do chính đáng. Với $m = 1$, chu trình $[\![q]\!] - [\![p]\!]$ có khối lượng $2$ với mọi $p \ne q$. Hãy cắt một phần lấp theo tọa độ dọc theo đường thẳng qua $p$ và $q$. Các lát cắt đó cho thấy khối lượng của phần lấp ít nhất là $|p - q|$. Vì vậy không có cận nào theo $\mathbf{M}(T)$.

Với số bội thực, bất đẳng thức cũng sai. Cho $S_r$ là một đường tròn bán kính $r$ trong mặt phẳng và $T = \delta [\![S_r]\!]$. Phần lấp duy nhất trong mặt phẳng là $\delta [\![D_r]\!]$, với $\mathbf{M}(R)^{1/2} = \sqrt{\pi \delta} \, r$, còn $\mathbf{M}(T) = 2 \pi \delta r$. Thương của hai số này tăng không bị chặn khi $\delta \to 0$. Trong chứng minh, khi đó một $P$ nhỏ không nhất thiết bằng $0$.

## Hội tụ yếu là hội tụ phẳng

Với một hình cầu đóng $B \subset \mathbb{R}^n$ và $K > 0$, gọi $\mathcal{I}_m(B, K)$ là tập các dòng nguyên $T$ có số chiều $m$ với $\operatorname{supp} T \subset B$ và $\mathbf{M}(T) + \mathbf{M}(\partial T) \le K$. Với $m = 0$, số hạng thứ hai là $0$. Chuẩn phẳng nguyên $\mathbf{F}_{\mathbb{Z}}$ là chuẩn của @def:curr-flat-norm.

::: theorem thm:fefl-totally-bounded (Hữu hạn dòng là đủ) {lean="none: Mathlib has no currents"}
Cho $0 \le m \le n$. Với mỗi $\delta > 0$ có hữu hạn dòng nguyên $P_1, \dots, P_N$ sao cho với mọi $T \in \mathcal{I}_m(B, K)$ có một $i$ với $\mathbf{F}_{\mathbb{Z}}(T - P_i) \le \delta$.
:::

::: proof
Theo @thm:fefl-deformation, và theo các nhận xét sau nó cho $m = n$ và $m = 0$, ta có $T = P + \partial R + S$ với các dòng nguyên. Do đó $\mathbf{F}_{\mathbb{Z}}(T - P) \le \mathbf{M}(R) + \mathbf{M}(S) \le c \, \varepsilon K$. Chọn $\varepsilon \le 1$ đủ nhỏ để số này không quá $\delta$. Xích $P = \sum_F p_F [\![F]\!]$ chỉ dùng các mặt cắt hình cầu có bán kính bằng bán kính của $B$ cộng $2 \sqrt n$. Có hữu hạn mặt như vậy. Vì $\sum_F |p_F| \, \varepsilon^m = \mathbf{M}(P) \le cK$, mỗi số nguyên $p_F$ chỉ có hữu hạn giá trị. Vậy có hữu hạn $P$.
:::

Chứng minh cần các số nguyên. Một bội $s [\![F]\!]$ của một mặt với $0 \le s \le 1$ đã nhận vô hạn giá trị. Với số bội thực vẫn có một $\delta$-lưới hữu hạn, vì $p_F$ nằm trong một khoảng bị chặn.

::: corollary cor:fefl-weak-flat (Hội tụ yếu và hội tụ phẳng là một) {lean="none: Mathlib has no currents"}
Cho $T_j \in \mathcal{I}_m(B, K)$, và cho $T$ là một dòng nguyên có giá trong $B$. Nếu $T_j \to T$ theo nghĩa yếu thì $\mathbf{F}_{\mathbb{Z}}(T_j - T) \to 0$.
:::

::: proof
Chỉ cần tìm một dãy con với $\mathbf{F}_{\mathbb{Z}}(T_j - T) \to 0$, vì ta có thể áp dụng điều này cho mọi dãy con của $(T_j)$. Với mỗi $\delta$, một trong hữu hạn hình cầu bán kính $\delta$ quanh các $P_i$ chứa vô hạn $T_j$. Lấy $\delta = 2^{-k}$ với $k = 1, 2, \dots$ và một dãy đường chéo. Vì vậy ta có thể giả sử $\mathbf{F}_{\mathbb{Z}}(T_{j+1} - T_j) < 2^{2-j}$. Khi đó
$$ T_{j+1} - T_j = A_j + \partial B_j , \qquad \sum_j \big( \mathbf{M}(A_j) + \mathbf{M}(B_j) \big) < \infty $$ {#eq:fefl-telescope}
với $A_j$ và $B_j$ là các dòng nguyên. Ánh xạ điểm gần nhất $\mathbb{R}^n \to B$ có hằng số Lipschitz $1$ và giữ yên các điểm của $B$. Ảnh qua nó không làm thay đổi $T_j$ và không làm tăng khối lượng. Vì vậy ta có thể giả sử $A_j$ và $B_j$ có giá trong $B$.

Cố định $k$ và đặt $A = \sum_{j \ge k} A_j$ và $Q = \sum_{j \ge k} B_j$. Các tổng này hội tụ theo khối lượng, nên $A$ và $Q$ là khả trường. Tổng của @eq:fefl-telescope theo $j \ge k$ hội tụ yếu, và nó cho $T - T_k = A + \partial Q$. Khi đó $\partial A = \partial T - \partial T_k$ và $\partial Q = T - T_k - A$ là khả trường, nên $A$ và $Q$ là các dòng nguyên. Do đó $\mathbf{F}_{\mathbb{Z}}(T - T_k) \le \sum_{j \ge k} (\mathbf{M}(A_j) + \mathbf{M}(B_j)) \to 0$ khi $k \to \infty$.
:::

Chiều ngược lại đúng mà không cần cận nào, theo @eq:curr-flat-bound. Vậy trên tập $\mathcal{I}_m(B, K)$, hội tụ yếu là hội tụ theo một khoảng cách. Giới hạn yếu của các dòng nguyên có luôn là dòng nguyên không? Hệ quả trên giả thiết điều đó. Ba mục tiếp theo chứng minh nó.

::: check chk:fefl-isoperimetric
1. Cho $T$ là một đường tròn bán kính $r$ trong $\mathbb{R}^3$. Tính $\frac{\mathbf{M}(R)^{1/2}}{\mathbf{M}(T)}$ với hình tròn phẳng $R$. Nó có phụ thuộc vào $r$ không?
2. Chứng minh của @thm:fefl-isoperimetric dùng $\partial T = 0$ ở đâu?
3. Cho $T_j$ là đường tròn đơn vị, dời đi theo vectơ $j e_1$. Có dãy con nào hội tụ yếu không? Có một $\delta$-lưới như trong @thm:fefl-totally-bounded cho các dòng này không?
:::
