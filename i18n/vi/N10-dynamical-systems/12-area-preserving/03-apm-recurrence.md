---
title: Sự hồi quy
source: content/N10-dynamical-systems/12-area-preserving/03-apm-recurrence.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Trong @fig:apm-area, đĩa của ô (a) quay quanh $(\pi, 0)$ và trở lại gần chỗ nó xuất phát, còn đĩa của ô (b) bị kéo dài dọc theo một đường cong qua $(0, 0)$. Trên mặt xuyến, cây kim của ô (b) cũng trở lại, vì nó giữ nguyên diện tích và mặt xuyến có diện tích hữu hạn. Poincaré đã biến điều này thành một định lý.

::: theorem thm:apm-recurrence (Định lý hồi quy Poincaré)
Cho $f \colon W \to \mathbb{R}^2$ bảo toàn diện tích, cho $D \subseteq W$ compact và đo được Jordan với $f(D) \subseteq D$, và cho $U \subseteq D$ compact và đo được Jordan với $v(U) > 0$.

1. Có $n$ với $1 \le n \le v(D)/v(U)$ và $\mathbf{x} \in U$ với $f^n(\mathbf{x}) \in U$.
2. Nếu $U$ có điểm trong, thì có $\mathbf{y} \in U$ với $f^n(\mathbf{y}) \in U$ với vô hạn giá trị $n$.
:::

::: proof
1. Cho $N$ là phần nguyên của $v(D)/v(U)$. Theo @thm:change-of-variables, các tập $U, f(U), \dots, f^N(U)$ là compact và đo được Jordan, và mỗi tập có diện tích $v(U)$. Chúng nằm trong $D$. Nếu chúng đôi một rời nhau, @prop:volume-additive sẽ cho $v(D) \ge (N + 1) v(U) > v(D)$. Vậy $f^i(U) \cap f^j(U)$ khác rỗng với $0 \le i < j \le N$ nào đó. Vì $f^i$ đơn ánh, $U \cap f^{j - i}(U)$ khác rỗng, và $n = j - i$ thỏa mãn.
2. Cho $B_0 \subseteq U$ là một đĩa đóng có bán kính dương. Giả sử đã tìm được một đĩa đóng $B_k$ có bán kính dương, với $k \ge 0$ nào đó. Cho $B'_k$ là đĩa đóng cùng tâm và bán kính bằng một nửa. Ánh xạ $g = f^{k+1}$ bảo toàn diện tích và biến $D$ vào $D$, nên phần 1 cho $g$ và $B'_k$ cho $\mathbf{x} \in B'_k$ và $n_k = (k + 1) j$, với $j \ge 1$, sao cho $f^{n_k}(\mathbf{x}) \in B'_k$. Cả hai điểm nằm bên trong $B_k$, nên theo tính liên tục có một đĩa đóng $B_{k+1}$ tâm $\mathbf{x}$ có bán kính dương với $B_{k+1} \subseteq B_k$ và $f^{n_k}(B_{k+1}) \subseteq B_k$. Các đĩa compact lồng nhau $B_k$ có một điểm chung $\mathbf{y}$. Với mọi $k$, $f^{n_k}(\mathbf{y}) \in B_k \subseteq U$, và $n_k \ge k + 1$, nên các thời điểm $n_k$ không bị chặn.
:::

Cùng chứng minh đó dùng được trên mặt xuyến $\mathbb{S} \times \mathbb{S}$ với $D$ là toàn bộ mặt xuyến, có diện tích $4\pi^2$. Vì vậy dưới $T_K$, mọi đĩa của mặt xuyến cắt một trong các ảnh của nó, bất kể $K$ là bao nhiêu, và một số điểm của nó trở lại nó hết lần này đến lần khác. Định lý không nói gì về việc điều đó mất bao lâu với một điểm riêng lẻ, và không nói gì về các điểm khác.

::: proposition prop:apm-no-attractor (Không có điểm hút)
Một ánh xạ bảo toàn diện tích $f \colon W \to \mathbb{R}^2$ không có điểm bất động hút (@def:orb-attracting-point).
:::

::: proof
Giả sử $\mathbf{p}$ là điểm hút, với một lân cận $U$ sao cho $f(U) \subseteq U$ và $f^n(\mathbf{x}) \to \mathbf{p}$ với mọi $\mathbf{x} \in U$. Cho $B \subseteq U$ là đĩa đóng bán kính $\rho > 0$ tâm $\mathbf{p}$. Mỗi $\mathbf{x} \in B$ có một $n_{\mathbf{x}} \ge 1$ với $f^{n_{\mathbf{x}}}(\mathbf{x})$ nằm trong đĩa mở bán kính $\rho/2$ tâm $\mathbf{p}$, và theo tính liên tục, mọi điểm gần $\mathbf{x}$ cũng vậy. Hữu hạn lân cận như vậy phủ $B$, nên có một $N$ sao cho mọi quỹ đạo xuất phát từ $B$ trở lại $B$ trong vòng $N$ bước.

Đặt $D = B \cup f(B) \cup \dots \cup f^N(B)$, một tập con compact đo được Jordan của $U$. Một quỹ đạo xuất phát từ $B$ ghé thăm $B$ tại các thời điểm $0 = t_0 < t_1 < \cdots$ với các khoảng cách nhiều nhất là $N$, nên mọi điểm của nó nằm trong $D$, và $f(D) \subseteq D$. Cho $E \subseteq B$ là đĩa đóng bán kính $\rho/4$ có tâm là một điểm cách $\mathbf{p}$ một khoảng $3\rho/4$. Theo phần 2 của @thm:apm-recurrence, có $\mathbf{y} \in E$ với $f^n(\mathbf{y}) \in E$ với vô hạn giá trị $n$. Nhưng $E$ đóng và không chứa $\mathbf{p}$, nên $f^n(\mathbf{y}) \not\to \mathbf{p}$.
:::

Cùng lập luận đó loại trừ các quỹ đạo tuần hoàn hút, bằng cách áp dụng nó cho $f^n$. Vì vậy chân dung pha của một ánh xạ bảo toàn diện tích không có điểm hút. Các quỹ đạo của nó hoặc ở lại trên các đường cong bất biến, như trong các vòng của @fig:apm-opening, hoặc lang thang rồi trở lại, như trong biển.

::: remark rem:apm-elliptic-stability (Tính ổn định của các điểm eliptic)
Một điểm bất động $\mathbf{p}$ là ổn định nếu mọi lân cận của $\mathbf{p}$ chứa một lân cận nhỏ hơn mà các điểm của nó ở lại mãi mãi trong lân cận thứ nhất. Gần một điểm eliptic, đạo hàm quay các điểm một góc $\beta$ của @prop:apm-trace, và các số hạng tuyến tính không nói gì thêm. Tính ổn định đúng nếu có các đường cong đóng bất biến nhỏ tùy ý bao quanh $\mathbf{p}$. Mỗi đường cong như vậy bao một đĩa mà $f$ biến lên chính nó, nên các quỹ đạo xuất phát bên trong ở lại bên trong. Moser đã chứng minh rằng các đường cong như vậy tồn tại nếu $f$ đủ trơn và $e^{i\beta}$ không phải là một căn của đơn vị bậc $3$ hay $4$ [@moser1973]. Ông cũng cần một hệ số của chuỗi Taylor của $f$, độ xoắn của nó, khác không. Định lý được chứng minh giống như @thm:apm-kam. Các vòng quanh $(\pi, 0)$ trong @fig:apm-opening là các đường cong như vậy.
:::

::: check chk:apm-recurrence
1. Với ánh xạ $(x, y) \mapsto (x/2, y/2)$ của đĩa đơn vị đóng và $U$ là hình vành khăn $\frac34 \le |\mathbf{x}| \le 1$, hãy chứng minh rằng kết luận của @thm:apm-recurrence không đúng. Giả thiết nào không thỏa mãn?
2. Giả thiết nào không thỏa mãn với phép tịnh tiến $(x, y) \mapsto (x + 1, y)$ của mặt phẳng?
3. Hãy chứng minh trực tiếp rằng một ánh xạ tuyến tính của mặt phẳng có định thức $1$ không có điểm bất động hút.
:::
