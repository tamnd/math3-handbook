---
title: Phân hoạch đơn vị
source: content/G1-topology/07-urysohn-tietze/04-ury-partitions.md
source_hash: "52da4f96"
translator: agent
reviewed_by: ""
---

Nhiều cách dựng dễ trên một tập mở nhỏ nhưng khó trên toàn không gian. Một phân hoạch đơn vị dán các mảnh địa phương lại: nó viết hàm hằng $1$ thành một tổng các hàm, mỗi hàm bằng không bên ngoài một tập của một phủ cho trước.

::: definition def:ury-support (Giá)
**Giá** của một hàm $f \colon X \to \mathbb{R}$ là tập đóng
$$ \operatorname{supp} f = \overline{\{ x \in X : f(x) \ne 0 \}} . $$
:::

::: lean def:ury-support
:::

Giá là một bao đóng, nên nó có thể lớn hơn tập nơi $f \ne 0$. Với $f(x) = x$ trên $\mathbb{R}$, giá là $\mathbb{R}$, dù $f(0) = 0$. Một hàm bằng không trên tập mở $X \setminus \operatorname{supp} f$.

::: definition def:ury-partition-of-unity (Phân hoạch đơn vị)
Một **phân hoạch đơn vị** trên một không gian $X$ là một họ hữu hạn các hàm liên tục $\varphi_1, \dots, \varphi_n \colon X \to [0, 1]$ với
$$ \varphi_1(x) + \dots + \varphi_n(x) = 1 \qquad \text{với mọi } x \in X . $$
Nó phụ thuộc một phủ mở $U_1, \dots, U_n$ của $X$ khi $\operatorname{supp} \varphi_i \subseteq U_i$ với mỗi $i$.
:::

::: lean def:ury-partition-of-unity
:::

Các họ vô hạn cũng được dùng. Chúng cần một điều kiện hữu hạn địa phương, và Chương 10 sẽ gặp chúng. Ở đây ta chỉ xét các phủ hữu hạn. Bước đầu tiên là co một phủ.

::: lemma lem:ury-shrinking (Bổ đề co phủ)
Cho $U_1, \dots, U_n$ là một phủ mở của một không gian chuẩn tắc $X$. Khi đó có một phủ mở $V_1, \dots, V_n$ của $X$ với $\overline{V_i} \subseteq U_i$ với mỗi $i$.
:::

::: proof
Ta thay các tập từng cái một. Giả sử $V_1, \dots, V_{k-1}$ đã được chọn, với $\overline{V_i} \subseteq U_i$, sao cho các tập $V_1, \dots, V_{k-1}, U_k, \dots, U_n$ phủ $X$. Tập
$$ C = X \setminus (V_1 \cup \dots \cup V_{k-1} \cup U_{k+1} \cup \dots \cup U_n) $$
đóng, và $C \subseteq U_k$ vì các tập trên phủ $X$. Theo phần 2 của @prop:sax-regular-nbhd có một tập mở $V_k$ với $C \subseteq V_k \subseteq \overline{V_k} \subseteq U_k$. Khi đó $V_1, \dots, V_k, U_{k+1}, \dots, U_n$ phủ $X$: một điểm nằm ngoài các tập khác thì thuộc $C$, nên nó thuộc $V_k$. Sau $n$ bước ta có phủ $V_1, \dots, V_n$.
:::

::: lean lem:ury-shrinking
:::

::: theorem thm:ury-partition (Sự tồn tại của phân hoạch đơn vị)
Cho $U_1, \dots, U_n$ là một phủ mở của một không gian chuẩn tắc $X$. Khi đó có một phân hoạch đơn vị trên $X$ phụ thuộc phủ này.
:::

::: proof
Áp dụng @lem:ury-shrinking hai lần: ta được các phủ mở $(V_i)$ và $(W_i)$ với $\overline{W_i} \subseteq V_i$ và $\overline{V_i} \subseteq U_i$. Các tập đóng $\overline{W_i}$ và $X \setminus V_i$ rời nhau, nên @thm:ury-urysohn cho một hàm liên tục $\psi_i \colon X \to [0, 1]$ với $\psi_i = 1$ trên $\overline{W_i}$ và $\psi_i = 0$ trên $X \setminus V_i$. Khi đó $\{ \psi_i \ne 0 \} \subseteq V_i$, nên $\operatorname{supp} \psi_i \subseteq \overline{V_i} \subseteq U_i$. Mỗi điểm nằm trong một $W_i$ nào đó, nên $\psi = \psi_1 + \dots + \psi_n \ge 1$ trên $X$. Các hàm $\varphi_i = \psi_i / \psi$ liên tục, nhận giá trị trong $[0, 1]$ và có tổng bằng $1$, và $\varphi_i$ có cùng giá với $\psi_i$.
:::

::: lean thm:ury-partition
:::

Chứng minh dùng ba phủ lồng nhau: các hàm $\psi_i$ bằng $1$ trên $\overline{W_i}$, triệt tiêu bên ngoài $V_i$, và giá của chúng nằm trong $U_i$. @fig:ury-partition cho thấy các hàm cho một phủ của một khoảng.

::: figure fig:ury-partition {fig=g1-ury-partition width=0.95}
Một phân hoạch đơn vị trên $[0, 4]$ cho phủ bởi bốn khoảng mở $U_i$, vẽ dưới trục. (a) Các hàm $\psi_i$, mỗi hàm có giá nằm trong $U_i$. (b) Các thương $\varphi_i = \psi_i / (\psi_1 + \dots + \psi_4)$, có tổng bằng $1$ tại mỗi điểm.
:::

## Đa tạp

Ứng dụng chính của phân hoạch đơn vị là trên các đa tạp, các không gian trông giống $\mathbb{R}^n$ gần mỗi điểm.

::: definition def:ury-manifold (Đa tạp tôpô)
Một **đa tạp tôpô** số chiều $n$ là một không gian Hausdorff đếm được thứ hai $X$ trong đó mỗi điểm có một lân cận mở $U$ với một phép đồng phôi $h \colon U \to h(U)$ lên một tập mở của $\mathbb{R}^n$. Cặp $(U, h)$ là một bản đồ.
:::

::: lean def:ury-manifold
:::

Một tập mở của $\mathbb{R}^n$ là một đa tạp với một bản đồ. Mặt cầu $S^n$ là một đa tạp số chiều $n$: hai phép chiếu nổi, từ cực bắc và từ cực nam, là các bản đồ phủ nó. Mặt xuyến là một đa tạp số chiều $2$. Hai điều kiện kia không tự động đúng. Đường thẳng có hai gốc, tức thương của hai bản sao của $\mathbb{R}$ dán tại các điểm $x \ne 0$, có bản đồ gần mỗi điểm nhưng không Hausdorff. Một tập không đếm được với tôpô rời rạc có các bản đồ số chiều $0$ nhưng không đếm được thứ hai.

Một đa tạp được định nghĩa bởi các bản đồ, và nó không nhất thiết nằm trong một $\mathbb{R}^N$ nào. Với một đa tạp compact, một phân hoạch đơn vị cho nó một chỗ trong một $\mathbb{R}^N$ nào đó.

::: theorem thm:ury-manifold-embedding (Đa tạp compact trong không gian Euclid)
Cho $X$ là một đa tạp compact số chiều $n$. Khi đó có một phép nhúng $X$ vào $\mathbb{R}^N$ với một $N$ nào đó.
:::

Đây là ánh xạ; @exr:ury-manifold-proof yêu cầu các chi tiết. Hữu hạn bản đồ $(U_1, h_1), \dots, (U_k, h_k)$ phủ $X$. Không gian $X$ chuẩn tắc theo @thm:sax-compact-normal, nên @thm:ury-partition cho một phân hoạch đơn vị $(\varphi_i)$ phụ thuộc $(U_i)$. Hàm $\varphi_i h_i$, đặt bằng $0$ bên ngoài $U_i$, liên tục trên $X$, và
$$ F = (\varphi_1, \dots, \varphi_k, \varphi_1 h_1, \dots, \varphi_k h_k) \colon X \to \mathbb{R}^{k(n+1)} $$
là phép nhúng. Tại mỗi điểm có một $\varphi_i$ dương, và tại đó bản đồ $h_i$ có thể đọc ra từ $F$. @fig:ury-circle-chart cho thấy ánh xạ này cho đường tròn với hai bản đồ.

::: figure fig:ury-circle-chart {fig=g1-ury-circle-chart width=0.95}
Đường tròn với hai bản đồ. (a) Các cung $U_1$ và $U_2$, mỗi cung đồng phôi với một khoảng mở. (b) Phân hoạch đơn vị $\varphi_1$, $\varphi_2$ như các hàm của góc $t$. (c) Ảnh của đường tròn qua $(\varphi_1 h_1, \varphi_2 h_2, \varphi_1)$ trong $\mathbb{R}^3$. Vì $\varphi_2 = 1 - \varphi_1$, ở đây ba trong bốn tọa độ của $F$ là đủ. Ảnh là một đường cong đóng không tự cắt.
:::

::: check chk:ury-partitions
1. Hãy cho giá của hàm bằng $\sin x$ trên $[0, \pi]$ và bằng $0$ ở mọi nơi khác trên $\mathbb{R}$.
2. Trong chứng minh của @thm:ury-partition, vì sao $\psi \ge 1$ tại mỗi điểm?
3. Vì sao đường thẳng có hai gốc đồng phôi địa phương với $\mathbb{R}$?
:::
