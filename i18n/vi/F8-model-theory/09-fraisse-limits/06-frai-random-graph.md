---
title: "Đồ thị ngẫu nhiên"
source: content/F8-model-theory/09-fraisse-limits/06-frai-random-graph.md
source_hash: "561f4f57"
translator: agent
reviewed_by: ""
---

Ta trở lại đồ thị của Mục 9.1 với các công cụ của Mục 9.3 và Mục 9.5. Tính chất (*) trở thành một danh sách các câu bậc nhất, và các định lý của chương cho ta đồ thị ngẫu nhiên cùng một lúc với mọi tính chất của nó.

## Tính chất mở rộng

::: definition def:frai-extension-property (Tính chất mở rộng của một đồ thị)
Cho $k, l \geq 0$. Ta gọi câu sau là **tiên đề mở rộng** cho $k$ và $l$:
$$ \forall u_1 \cdots \forall u_k \, \forall v_1 \cdots \forall v_l \, \Big( \bigwedge \text{khác nhau} \to \exists z \, \big( \bigwedge_{i} (z \neq u_i \wedge E(z, u_i)) \wedge \bigwedge_{j} (z \neq v_j \wedge \neg E(z, v_j)) \big) \Big) , $$
trong đó “khác nhau” thay cho các công thức $w \neq w'$ với hai biến khác nhau $w, w'$ bất kỳ trong số các $u_i$ và $v_j$. Một đồ thị có *tính chất mở rộng* nếu nó thỏa mãn các tiên đề mở rộng cho mọi $k$ và $l$. Nói cách khác, với hai tập đỉnh hữu hạn rời nhau $U$ và $V$ bất kỳ, có một đỉnh $z \notin U \cup V$ được nối với mỗi đỉnh của $U$ và không được nối với đỉnh nào của $V$.
:::

@fig:frai-extension cho thấy một trường hợp. Đỉnh $z$ bắt buộc phải nằm ngoài $U \cup V$. Với một đỉnh của $U$, điều này suy ra từ phần còn lại, vì một đỉnh không được nối với chính nó; nhưng nếu không có yêu cầu này, một đỉnh của $V$ có thể làm nhân chứng cho chính nó. Chứng minh của @prop:frai-pieces cần một nhân chứng nằm ngoài các tập ấy.

::: figure fig:frai-extension {fig=f8-frai-extension width=0.7}
Một tập $U$ gồm ba đỉnh, một tập $V$ gồm hai đỉnh, và một đỉnh $z$ mà tiên đề mở rộng cho $k = 3$ và $l = 2$ đưa ra. Đỉnh $z$ được nối với mỗi đỉnh của $U$ và không được nối với đỉnh nào của $V$. Hình vẽ bỏ qua các cạnh bên trong $U \cup V$, vì chúng không có vai trò gì.
:::

Ta gọi đồ thị đếm được có tính chất mở rộng là **đồ thị ngẫu nhiên** $\mathfrak{R}$. Định lý tiếp theo chỉ ra rằng đồ thị này tồn tại và là duy nhất, sai khác một đẳng cấu.

::: theorem thm:frai-random-graph (Đồ thị ngẫu nhiên)

1. Có một đồ thị đếm được có tính chất mở rộng, và hai đồ thị như thế bất kỳ thì đẳng cấu với nhau.
2. Một đồ thị đếm được có tính chất mở rộng khi và chỉ khi nó là giới hạn Fraïssé của lớp các đồ thị hữu hạn. Vậy $\mathfrak{R}$ siêu thuần nhất.
3. Mỗi đồ thị đếm được đẳng cấu với một đồ thị con cảm sinh của $\mathfrak{R}$.
4. Các tiên đề của đồ thị và các tiên đề mở rộng tạo thành một lý thuyết đầy đủ. Lý thuyết này khử được lượng từ, và các mô hình đếm được của nó là các bản sao của $\mathfrak{R}$.

:::

::: proof
Cho $\mathcal{K}$ là lớp các đồ thị hữu hạn; đó là một lớp Fraïssé, theo @ex:frai-graphs.

Cho $\mathfrak{G}$ là một đồ thị có tính chất mở rộng. Khi đó $\mathfrak{G}$ có tính chất mở rộng đối với $\mathcal{K}$ theo nghĩa của Mục 9.3. Thật vậy, cho $\mathfrak{A} \subseteq \mathfrak{B}$ là các đồ thị hữu hạn và $f \colon \mathfrak{A} \to \mathfrak{G}$ là một phép nhúng. Ta thêm lần lượt từng đỉnh của $B \setminus A$. Với một đỉnh mới $b$, cho $U$ là tập ảnh của các điểm kề của $b$ trong số các đỉnh đã có ảnh, và cho $V$ là tập ảnh của các đỉnh khác trong số đó. Một nhân chứng $z \notin U \cup V$ là một đỉnh mới có các cạnh cần thiết, và ta cho $b$ chuyển thành $z$. Khi áp dụng cho một đồ thị con có một đỉnh, điều này cũng cho thấy rằng mỗi đồ thị hữu hạn nhúng được vào $\mathfrak{G}$, vì $\mathfrak{G}$ có một đỉnh theo tiên đề với $k = l = 0$. Vậy $\operatorname{Age}(\mathfrak{G}) = \mathcal{K}$.

Ngược lại, cho $\mathfrak{M}$ là giới hạn của $\mathcal{K}$, và cho $U$ và $V$ là hai tập hữu hạn rời nhau gồm các đỉnh của nó. Cho $\mathfrak{A}$ là đồ thị con cảm sinh trên $U \cup V$, và cho $\mathfrak{B}$ là $\mathfrak{A}$ thêm một đỉnh mới chỉ được nối với các đỉnh của $U$. Áp dụng tính chất mở rộng cho $\mathfrak{A} \subseteq \mathfrak{B}$, ta được một phép nhúng của $\mathfrak{B}$ trên $\mathfrak{A}$. Ảnh của đỉnh mới là một nhân chứng, và ảnh này không thuộc $U \cup V$, vì một phép nhúng là đơn ánh. Nếu $U \cup V$ rỗng, thì đỉnh nào cũng là một nhân chứng.

Bây giờ phần 2 suy ra từ phần 3 của @lem:frai-extension-homogeneous và @thm:frai-fraisse, còn phần 1 suy ra từ phần 2. Phần 3 là phần 2 của @lem:frai-extension-homogeneous, vì tuổi của mỗi đồ thị là một lớp con của $\mathcal{K}$. Về phần 4, lý thuyết của các đồ thị có tính chất mở rộng tương đương với $T_{\mathcal{K}}$ của Mục 9.5. Cả hai nói rằng các cấu trúc con là các đồ thị và rằng mỗi đồ thị hữu hạn mở rộng được thêm một đỉnh theo mỗi cách có thể. Vậy phần 4 là @thm:frai-theory.
:::

## Đồ thị chữ số

::: proposition prop:frai-digits (Đồ thị chữ số là đồ thị ngẫu nhiên)
Cho các đỉnh là các số tự nhiên, và với $i < j$, nối $i$ với $j$ nếu chữ số nhị phân của $j$ ở vị trí $2^i$ là $1$. Đồ thị này có tính chất mở rộng, nên nó đẳng cấu với $\mathfrak{R}$.
:::

::: proof
Cho $U$ và $V$ là hai tập hữu hạn rời nhau. Chọn $m$ lớn hơn mỗi phần tử của $U \cup V$, và đặt $z = 2^m + \sum_{u \in U} 2^u$. Mỗi $w \in U \cup V$ thỏa mãn $w < m < 2^m \leq z$, nên $z \notin U \cup V$, và $w$ được nối với $z$ khi và chỉ khi chữ số của $z$ ở vị trí $2^w$ là $1$. Các chữ số nhị phân của $z$ là $1$ ở các vị trí $2^m$ và $2^u$ với $u \in U$, và là $0$ ở các vị trí khác. Vậy $z$ được nối với mỗi $u \in U$ và không được nối với $v \in V$ nào, vì $v \notin U$ và $v \neq m$.
:::

## Chia đồ thị ngẫu nhiên

::: proposition prop:frai-pieces (Một phần cũng là toàn thể)
Giả sử tập đỉnh của $\mathfrak{R}$ được chia thành hữu hạn phần rời nhau. Khi đó đồ thị con cảm sinh trên một trong các phần ấy đẳng cấu với $\mathfrak{R}$.
:::

::: proof
Trước hết xét trường hợp có hai phần $P_1$ và $P_2$. Nếu một phần rỗng, thì phần kia là cả $\mathfrak{R}$. Trong trường hợp còn lại, một phần có đồ thị con cảm sinh thỏa mãn tính chất mở rộng là một bản sao của $\mathfrak{R}$, theo @thm:frai-random-graph. Vậy giả sử cả hai đồ thị con cảm sinh đều không có tính chất ấy; ta sẽ suy ra mâu thuẫn. Có các tập hữu hạn rời nhau $U_1, V_1 \subseteq P_1$ không có nhân chứng trong $P_1 \setminus (U_1 \cup V_1)$, và có các tập hữu hạn rời nhau $U_2, V_2 \subseteq P_2$ không có nhân chứng trong $P_2 \setminus (U_2 \cup V_2)$. Các tập $U = U_1 \cup U_2$ và $V = V_1 \cup V_2$ rời nhau, nên $\mathfrak{R}$ có một nhân chứng $z \notin U \cup V$. Nếu $z \in P_1$, thì $z \notin U_1 \cup V_1$ và $z$ là một nhân chứng cho $U_1$ và $V_1$ trong $P_1$, mâu thuẫn. Nếu $z \in P_2$, điều tương tự đúng với $U_2$ và $V_2$.

Với $r > 2$ phần, ta chia thành $P_1$ và hợp của các phần khác. Nếu $P_1$ không phải là một bản sao của $\mathfrak{R}$, thì hợp của các phần khác là một bản sao như thế, và hợp này được chia thành $r - 1$ phần. Phép quy nạp theo $r$ kết thúc chứng minh.
:::

Chứng minh này chỉ dùng tính chất mở rộng, chứ không dùng cách chọn các phần. Phần bù của $\mathfrak{R}$ đẳng cấu với $\mathfrak{R}$: khi đổi các cạnh và các cặp không kề cho nhau, tính chất mở rộng cho $U$ và $V$ trở thành tính chất mở rộng cho $V$ và $U$.

::: check chk:frai-random-graph

1. Quy tắc của @prop:frai-digits cho đỉnh nào khi $U = \{2\}$ và $V = \{0, 1\}$?
2. Đồ thị có tập đỉnh $\mathbb{N}$ trong đó mọi cặp đỉnh được nối với nhau có tính chất mở rộng cho $k = 0$ và $l = 1$ không?
3. Trong đồ thị chữ số, cho $P_1$ là tập các số chẵn và $P_2$ là tập các số lẻ. Khi đó @prop:frai-pieces chọn phần nào, hay cả hai phần đều có thể là bản sao của $\mathfrak{R}$?

:::
