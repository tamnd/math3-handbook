---
title: Định lý Chvátal-Erdős
source: content/D3-graph-theory/04-hamiltonicity/03-ham-chvatal-erdos.md
source_hash: "cc0527ef"
translator: agent
reviewed_by: ""
---

Các điều kiện cho tới giờ đều đếm bậc. Một đồ thị có thể có bậc nhỏ mà vẫn là đồ thị Hamilton vì một lý do cấu trúc: nó khó bị cắt, và nó không có một tập lớn các đỉnh tránh nhau. Chvátal và Erdős so sánh hai con số [@chvatal1972]. Độ liên thông $\kappa(G)$ của Chương 1 là kích thước nhỏ nhất của một tập tách. Số độc lập $\alpha(G)$ của D1 là kích thước lớn nhất của một [[independent-set|tập độc lập]].

::: theorem thm:ham-chvatal-erdos (Chvátal và Erdős) {lean="none: rests on Menger's theorem, which is not in Mathlib"}
Cho $G$ có $n \ge 3$ đỉnh. Nếu $\kappa(G) \ge \alpha(G)$, thì $G$ là đồ thị Hamilton.
:::

::: proof
Đặt $k = \kappa(G)$. Nếu $\alpha(G) = 1$, thì $G = K_n$, là đồ thị Hamilton. Vậy giả sử $\alpha(G) \ge 2$. Khi đó $k \ge 2$, và $G$ có một chu trình. Gọi $C$ là một chu trình dài nhất. Theo @prop:kcon-dirac-cycle, mọi $k$ đỉnh nằm trên một chu trình chung, nên $C$ có ít nhất $k$ đỉnh.

Giả sử có một đỉnh $x$ không nằm trên $C$. Theo bổ đề quạt (@lem:kcon-fan), có $k$ đường đi $P_1, \dots, P_k$ từ $x$ tới $V(C)$ chỉ có chung $x$ và chỉ gặp $C$ tại các đầu mút $u_1, \dots, u_k$ của chúng. Cố định một chiều đi quanh $C$, và gọi $u_i^+$ là đỉnh đứng sau $u_i$. Ta chỉ ra ba sự kiện. Mỗi sự kiện nói rằng nếu không thì sẽ có một chu trình dài hơn $C$.

1. Không $u_i^+$ nào là một đầu mút $u_j$. Nếu không, thay cạnh $u_i u_j$ của $C$ bằng đường đi $P_i$ đi ngược từ $u_i$ về $x$ rồi $P_j$ đi xuôi tới $u_j$. Chu trình mới còn chứa thêm $x$.
2. Không $u_i^+$ nào kề với $x$. Nếu không, thay cạnh $u_i u_i^+$ bằng $P_i$ đi ngược về $x$ và cạnh $x u_i^+$.
3. Không có hai đỉnh $u_i^+$ và $u_j^+$ nào kề nhau. Nếu không, lấy chu trình sau: từ $x$ dọc theo $P_i$ tới $u_i$, rồi đi ngược dọc theo $C$ từ $u_i$ tới $u_j^+$, cạnh $u_j^+ u_i^+$, đi xuôi dọc theo $C$ từ $u_i^+$ tới $u_j$, và trở về dọc theo $P_j$ tới $x$. Nó dùng mọi đỉnh của $C$ và cả $x$.

Các đỉnh $u_1^+, \dots, u_k^+$ phân biệt, vì các đầu mút $u_i$ phân biệt, và không đỉnh nào trong số chúng là $x$. Theo các sự kiện 2 và 3, tập $\{x, u_1^+, \dots, u_k^+\}$ là độc lập. Nó có $k + 1 > \alpha(G)$ đỉnh, mâu thuẫn. Vậy $C$ chứa mọi đỉnh.
:::

@fig:ham-chvatal-erdos cho thấy sự kiện thứ ba. Cạnh nét đứt sẽ cho phép một chu trình đi ra dọc theo một đường đi của quạt, đi quanh $C$ theo cả hai chiều, và trở về dọc theo một đường đi khác của quạt.

::: figure fig:ham-chvatal-erdos {fig=d3-ham-chvatal-erdos width=0.6}
Chứng minh của @thm:ham-chvatal-erdos với $k = 3$. Chu trình $C$ là đường tròn, và $x$ nằm ngoài nó. Ba đường đi của quạt nối $x$ với $u_1, u_2, u_3$, và các đỉnh rỗng là các đỉnh kế tiếp dọc theo $C$ theo chiều kim đồng hồ. Nếu có cạnh nét đứt, thì chu trình $x$, $u_1$, ngược dọc theo $C$ tới $u_2^+$, $u_1^+$, dọc theo $C$ tới $u_2$, $x$ sẽ dài hơn $C$.
:::

Định lý này là sắc. Đồ thị $K_{k,k+1}$ có $\kappa = k$ và $\alpha = k + 1$, và nó không là đồ thị Hamilton. Đồ thị Petersen có $\kappa = 3$ và $\alpha = 4$. Với $K_{k,k}$ cả hai số đều là $k$, và định lý cho một chu trình Hamilton. Điều kiện này hoàn toàn không xét tới bậc.

Phép nối với $K_1$ cho phiên bản cho đường đi.

::: corollary cor:ham-path-chvatal-erdos (Đường đi) {lean="none: rests on thm:ham-chvatal-erdos"}
Nếu $\kappa(G) \ge \alpha(G) - 1$, thì $G$ có đường đi Hamilton.
:::

::: proof
Nếu $G$ có một đỉnh, nó có đường đi Hamilton. Ngược lại đặt $G' = G \vee K_1$, với đỉnh mới $y$. Mọi tập tách của $G'$ đều chứa $y$, vì $y$ kề với mọi đỉnh khác, và nó tách $G$ sau khi bỏ $y$ đi. Vậy $\kappa(G') \ge \kappa(G) + 1$, và điều này cũng đúng khi $G'$ đầy đủ. Một tập độc lập của $G'$ có hai đỉnh trở lên không chứa $y$, nên $\alpha(G') = \alpha(G)$. Do đó $\kappa(G') \ge \alpha(G')$, và $G'$ có ít nhất ba đỉnh. Theo @thm:ham-chvatal-erdos, $G'$ là đồ thị Hamilton, và @prop:ham-traceable hoàn tất chứng minh.
:::

Bài kiểm thử của `examples/D3/hamilton` kiểm tra @thm:ham-chvatal-erdos trên các đồ thị ngẫu nhiên. Nó tính $\kappa$ bằng chương trình luồng của Chương 1 và $\alpha$ bằng một phép tìm kiếm, và nó tìm được hơn 200 đồ thị với $\kappa \ge \alpha$, tất cả đều là đồ thị Hamilton.

::: check chk:ham-chvatal-erdos
1. Hãy tính $\kappa$ và $\alpha$ cho chu trình $C_n$, bánh xe $W_n$ (một chu trình $C_n$ và một đỉnh nối với mọi đỉnh của nó) và khối lập phương $Q_3$. Định lý áp dụng được ở đâu?
2. Vì sao các đỉnh $u_i^+$ trong chứng minh khác $x$?
3. Đồ thị Petersen có một đường đi Hamilton. Phát biểu nào của mục này cho thấy điều đó?
:::
