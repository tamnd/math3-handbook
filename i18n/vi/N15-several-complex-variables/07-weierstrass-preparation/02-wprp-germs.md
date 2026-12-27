---
title: "Mầm và các tọa độ tốt"
source: content/N15-several-complex-variables/07-weierstrass-preparation/02-wprp-germs.md
source_hash: "8ad3221e"
translator: agent
reviewed_by: ""
---

Hàm $u$ ở mục trước chỉ chỉnh hình ở gần $0$, và gần đến mức nào thì phụ thuộc vào $f$. Ta không muốn nêu tên một đa đĩa mới cho mỗi hàm. Vậy ta làm việc với các mầm: hai hàm là cùng một mầm nếu chúng bằng nhau ở gần điểm đang xét.

::: definition def:wprp-germ (Vành các mầm) {lean="none: vành các mầm hàm giải tích không phải là một đối tượng có tên trong thư viện"}
Cho $a \in \mathbb{C}^n$. Xét mọi cặp $(U, f)$ gồm một tập mở $U \ni a$ và một hàm $f \in \mathcal{O}(U)$. Hai cặp $(U, f)$ và $(V, g)$ xác định cùng một [[germ|mầm]] tại $a$ nếu $f = g$ trên một lân cận của $a$ trong $U \cap V$. Các mầm tại $a$ tạo thành một vành $\mathcal{O}_{n, a}$ với tổng và tích của các hàm. Đó là **vành các mầm hàm chỉnh hình** tại $a$. Ta viết $\mathcal{O}_n$ cho $\mathcal{O}_{n, 0}$, và $\mathcal{O}_0 = \mathbb{C}$.
:::

Một mầm $f$ có giá trị $f(a)$ tại điểm $a$, nhưng không có giá trị tại điểm nào khác. Ta dùng cùng một chữ cho một hàm và cho mầm của hàm đó, và viết $f_a$ cho mầm của $f$ tại $a$ ở những chỗ có cả hai. Ánh xạ $z \mapsto z - a$ đồng nhất $\mathcal{O}_{n, a}$ với $\mathcal{O}_n$, nên ta chỉ nghiên cứu $\mathcal{O}_n$. Một mầm thuộc $\mathcal{O}_{n - 1}$ là một hàm của $z'$. Đó cũng là một mầm thuộc $\mathcal{O}_n$ không phụ thuộc vào $z_n$. Theo cách này, $\mathcal{O}_{n - 1} \subseteq \mathcal{O}_n$.

::: proposition prop:wprp-ring (Các tính chất đầu tiên của vành các mầm) {lean="none: dựa trên def:wprp-germ"}
1. Mỗi mầm được xác định bởi chuỗi Taylor của nó tại $0$. Nhờ đó $\mathcal{O}_n$ là vành $\mathbb{C}\{z_1, \dots, z_n\}$ gồm mọi chuỗi lũy thừa $\sum c_\nu z^\nu$ hội tụ trong một đa đĩa nào đó có tâm $0$.
2. Một mầm $f$ là một phần tử khả nghịch của $\mathcal{O}_n$ khi và chỉ khi $f(0) \ne 0$.
3. Vành $\mathcal{O}_n$ là một [[local-ring|vành địa phương]]. Iđêan tối đại $\mathfrak{m}_n = \{f : f(0) = 0\}$ của vành này sinh bởi $z_1, \dots, z_n$. Lũy thừa $\mathfrak{m}_n^k$ gồm các chuỗi không có số hạng bậc nhỏ hơn $k$.
4. Vành $\mathcal{O}_n$ là một miền nguyên.
:::

::: proof
1. Theo @thm:hsev-taylor, một hàm chỉnh hình ở gần $0$ là tổng của chuỗi Taylor của hàm đó trong một đa đĩa. Vậy chuỗi này xác định mầm. Theo @lem:hsev-termwise, tổng của một chuỗi lũy thừa hội tụ là một hàm chỉnh hình.
2. Nếu $fg = 1$, thì $f(0)g(0) = 1$. Nếu $f(0) \ne 0$, thì $f$ không có không điểm ở gần $0$, và $1/f$ chỉnh hình ở gần $0$.
3. Theo phần 2, các mầm không khả nghịch tạo thành iđêan $\mathfrak{m}_n$. Vậy $\mathfrak{m}_n$ chứa mỗi iđêan khác $\mathcal{O}_n$. Giả sử $f = \sum c_\nu z^\nu$ chỉ có các số hạng bậc $\ge k$, với $k \ge 1$. Ta gán mỗi số mũ $\nu$ có $c_\nu \ne 0$ cho một số mũ $\mu \le \nu$ với $|\mu| = k$. Cách gán này tách $f$ thành hữu hạn tổng $z^\mu g_\mu$. Chuỗi $g_\mu$ hội tụ tại mỗi điểm ở gần $0$ không có tọa độ nào bằng $0$ mà tại đó $f$ hội tụ tuyệt đối, nên $g_\mu$ hội tụ trong một đa đĩa. Do đó $f \in \mathfrak{m}_n^k$, và với $k = 1$, các đơn thức $z^\mu$ chính là các tọa độ. Theo chiều ngược lại, một tích của $k$ mầm có giá trị $0$ tại $0$ không có số hạng bậc nhỏ hơn $k$.
4. Tính chất này suy ra từ @eq:wprp-order dưới đây.
:::

Cho $f \ne 0$ là một mầm. Gom các số hạng cùng bậc: $f = \sum_{m \ge 0} f_m$, trong đó $f_m$ là một đa thức thuần nhất bậc $m$. *Cấp* $\operatorname{ord} f$ là số $m$ nhỏ nhất có $f_m \ne 0$, và $f_m$ này là *phần đầu* của $f$. Ta đặt $\operatorname{ord} 0 = \infty$. Nếu $f$ và $g$ có các phần đầu $p$ và $q$, thì tích $pq$ khác $0$, vì các đa thức tạo thành một miền nguyên. Tích này là phần bậc thấp nhất của $fg$. Vậy

$$ \operatorname{ord}(fg) = \operatorname{ord} f + \operatorname{ord} g . $$ {#eq:wprp-order}

Nói riêng, tích của hai mầm khác $0$ là một mầm khác $0$.

## Chính quy theo một biến

Ta muốn xem một mầm như một hàm của biến cuối cùng $z_n$, với $z'$ là tham số. Với $z' = 0$, hàm này không được đồng nhất bằng $0$.

::: definition def:wprp-regular (Chính quy cấp $k$) {lean="none: dựa trên def:wprp-germ"}
Một mầm $f \in \mathcal{O}_n$ là một **mầm chính quy theo một biến**, ở đây là theo $z_n$, và có cấp $k$ theo $z_n$, nếu hàm $z_n \mapsto f(0, z_n)$ có một không điểm cấp đúng bằng $k$ tại $0$. Giá trị $k = 0$ có nghĩa là $f(0) \ne 0$, nên khi đó $f$ là một phần tử khả nghịch.
:::

Mầm của $e^w - 1 - w + z$ chính quy cấp 2 theo $w$, và chính quy cấp 1 theo $z$. Cấp của nó với tư cách một mầm là 1. Cấp theo $z_n$ không bao giờ nhỏ hơn $\operatorname{ord} f$, vì $f(0, z_n)$ chứa một số hạng $z_n^k$. Nếu $f = gh$, thì $f(0, z_n) = g(0, z_n)h(0, z_n)$. Vậy $f$ chính quy theo $z_n$ khi và chỉ khi $g$ và $h$ đều chính quy theo $z_n$, và các cấp cộng lại với nhau.

Mầm $zw$ không chính quy theo $w$, cũng không chính quy theo $z$, vì nó bằng $0$ trên cả hai trục. Đặt $z = z^* + w$ với một tọa độ mới $z^*$. Khi đó $zw = z^*w + w^2$, và mầm này chính quy cấp 2 theo $w$. Trục $w$ mới $z^* = 0$ là đường thẳng cũ $z = w$, và trên đường thẳng này $zw$ không đồng nhất bằng $0$. @fig:wprp-regular minh họa cách chọn này.

::: figure fig:wprp-regular {fig=n15-wprp-regular width=1.0}
Bên trái: tập không điểm của $zw$ chứa phương của trục $w$. Phương $v$ chỉ gặp tập này tại $0$. Bên phải: đường cong $z = w^2$ và hai phương tại $0$. Đường cong có cấp 1. Theo phương $v$, hàm có một không điểm cấp 1, và theo phương của tiếp tuyến, hàm có một không điểm cấp 2.
:::

::: lemma lem:wprp-regular (Một phép đổi tọa độ cho hữu hạn mầm) {lean="none: dựa trên def:wprp-regular"}
Cho $f_1, \dots, f_m \in \mathcal{O}_n$ là các mầm khác $0$, với các phần đầu $p_1, \dots, p_m$. Đặt $p = p_1 \cdots p_m$, một đa thức thuần nhất khác $0$.

1. Cho $L$ là một ánh xạ tuyến tính khả nghịch của $\mathbb{C}^n$ và đặt $v = L(0, \dots, 0, 1)$. Nếu $p(v) \ne 0$, thì mỗi mầm $f_j \circ L$ chính quy theo $z_n$ với cấp $\operatorname{ord} f_j$.
2. Đa thức $p(b, 1)$ theo $b \in \mathbb{C}^{n - 1}$ khác $0$. Với mỗi $b$ có $p(b, 1) \ne 0$, ánh xạ $L_b(z', z_n) = (z' + z_nb, z_n)$ có tính chất trong phần 1. Trong mỗi lân cận của $0$ đều có những $b$ như vậy.
:::

::: proof
1. Hàm $z_n \mapsto f_j(L(0, z_n)) = f_j(z_nv)$ có khai triển $\sum_m (f_j)_m(v) \, z_n^m$ theo các phần thuần nhất $(f_j)_m$ của $f_j$. Các số hạng có $m < \operatorname{ord} f_j$ bằng $0$. Hệ số ứng với $m = \operatorname{ord} f_j$ là $p_j(v)$, và hệ số này khác $0$ vì $p(v) \ne 0$.
2. Một đa thức thuần nhất bậc $d$ thỏa mãn $p(z', z_n) = z_n^d \, p(z'/z_n, 1)$ với $z_n \ne 0$. Nếu $p(b, 1)$ bằng $0$ với mọi $b$, thì $p$ bằng $0$ tại mọi điểm có $z_n \ne 0$, và do tính liên tục, bằng $0$ khắp nơi. Ở đây $L_b(0, 1) = (b, 1)$. Tập không điểm của một đa thức khác $0$ không chứa tập mở khác rỗng nào, theo @thm:hsev-identity. Vậy có thể chọn $b$ nhỏ tùy ý.
:::

Ánh xạ $f \mapsto f \circ L$ là một tự đẳng cấu của vành $\mathcal{O}_n$, với ánh xạ ngược $f \mapsto f \circ L^{-1}$. Vậy một khẳng định về vành này đúng sau một phép đổi tọa độ tuyến tính thì cũng đúng trước phép đổi đó.

::: check chk:wprp-germs
1. Trong các mầm $z$, $w^3 + zw$, $z + w$, $e^{zw}$ thuộc $\mathcal{O}_2$, những mầm nào chính quy theo $w$, và với cấp nào?
2. Cho $f = z^2 - w^2$. Với những $b$ nào thì $f \circ L_b$ chính quy cấp 2 theo $w$?
:::
