---
title: "Bình phương của một điều kiện xích"
source: content/F9-forcing/07-chain-conditions/06-pcar-knaster.md
source_hash: "059c8625"
translator: agent
reviewed_by: ""
---

Tích của hai poset đóng là đóng. Tích của hai poset có ccc có nhất thiết cũng có ccc không? Một phản xích trong $\mathbb{P} \times \mathbb{Q}$ là một tập các cặp, trong đó hai cặp bất kỳ không tương thích ở vị trí thứ nhất *hoặc* ở vị trí thứ hai. Vậy các thành phần thứ nhất không nhất thiết tạo thành một phản xích, và các thành phần thứ hai cũng vậy. Trước hết ta xem xét một tính chất mạnh hơn, tính chất này an toàn, và sau đó xem xét một tích không có ccc.

::: definition def:pcar-knaster (Tính chất Knaster)
Một poset forcing $\mathbb{P}$ có **tính chất Knaster** nếu mỗi tập con không đếm được của $\mathbb{P}$ có một tập con không đếm được gồm các phần tử đôi một tương thích.
:::

Tính chất này cho ta ccc: một phản xích không đếm được không có hai phần tử nào tương thích. Định nghĩa cũng dùng được cho các họ. Cho $(p_i)_{i \in I}$ là một họ với $I$ không đếm được. Nếu một điều kiện xuất hiện với không đếm được $i$, thì các $i$ này là đủ. Nếu không, thì tập $\{p_i : i \in I\}$ không đếm được, và ta chọn một $i$ cho mỗi phần tử của một tập con không đếm được gồm các phần tử đôi một tương thích. Vậy có một tập không đếm được $K \subseteq I$ sao cho hai điều kiện $p_i, p_j$ bất kỳ với $i, j \in K$ là tương thích.

::: proposition prop:pcar-knaster (Tích và tính chất Knaster)
Cho $\mathbb{P}$ và $\mathbb{Q}$ là các poset forcing, và cho $\mathbb{P}$ có tính chất Knaster.

1. Nếu $\mathbb{Q}$ có ccc, thì $\mathbb{P} \times \mathbb{Q}$ có ccc.
2. Nếu $\mathbb{Q}$ có tính chất Knaster, thì $\mathbb{P} \times \mathbb{Q}$ cũng có tính chất này. Vậy các tích hữu hạn của các poset có tính chất Knaster cũng có tính chất này.
3. Với mọi tập $I$ và mọi tập đếm được $J \ne \emptyset$, poset $\operatorname{Fn}(I, J)$ có tính chất Knaster.
:::

::: proof
Cho $((p_i, q_i))_{i < \omega_1}$ là một họ các điều kiện của tích. Lấy một tập không đếm được $K \subseteq \omega_1$ sao cho các $p_i$ với $i \in K$ đôi một tương thích.

*Phần 1.* Giả sử các cặp $(p_i, q_i)$ đôi một không tương thích. Với $i \ne j$ trong $K$, hai điều kiện $p_i$ và $p_j$ tương thích, nên $q_i \perp q_j$. Khi đó $\{q_i : i \in K\}$ là một phản xích không đếm được trong $\mathbb{Q}$. Đây là một mâu thuẫn.

*Phần 2.* Lấy một tập không đếm được $K' \subseteq K$ sao cho các $q_i$ với $i \in K'$ đôi một tương thích. Khi đó các cặp $(p_i, q_i)$ với $i \in K'$ đôi một tương thích. Trường hợp tổng quát suy ra bằng quy nạp theo số nhân tử.

*Phần 3.* Cho $X$ là một tập không đếm được các điều kiện. Theo @lem:cnch-delta-system, có một tập không đếm được $X' \subseteq X$ có các miền xác định tạo thành một hệ Δ với một lõi hữu hạn $R$. Chỉ có đếm được hàm từ $R$ vào $J$. Vậy có một $s: R \to J$ sao cho tập các $p \in X'$ với $p \restriction R = s$ là không đếm được. Hai điều kiện bất kỳ trong số này là tương thích. Đây là điều mà @rem:cnch-pairwise-compatible nói.
:::

Vậy các poset của Cohen là an toàn: tích của $\operatorname{Fn}(I, 2)$ với một poset có ccc bất kỳ cũng có ccc.

## Một cây dưới dạng một poset

Bây giờ ta muốn có một poset có ccc mà không có tính chất Knaster. Một cây Suslin là một ứng viên tốt, vì nó có chiều cao $\omega_1$ và không có phản xích không đếm được. Cho $T$ là một cây Suslin chuẩn tắc (@def:gchl-normal-tree). Ta lật ngược nó: $\mathbb{P}_T$ là tập $T$ với $s \le t$ khi và chỉ khi $t \le_T s$. Vậy một đỉnh là một điều kiện mạnh hơn nếu nó nằm cao hơn trong cây. Gốc là phần tử lớn nhất.

Hai đỉnh $s$ và $t$ tương thích trong $\mathbb{P}_T$ khi và chỉ khi chúng so sánh được trong $T$. Nếu $s \le_T t$, thì $t$ là một mở rộng chung. Ngược lại, nếu $r$ nằm trên cả hai, thì $s$ và $t$ thuộc tập các đỉnh nằm dưới hoặc bằng $r$, và tập này được sắp thứ tự tốt. Vậy từ “phản xích” có cùng một nghĩa trong cây và trong poset.

::: proposition prop:pcar-suslin-square (Một cây Suslin và bình phương của nó)
Cho $T$ là một cây Suslin chuẩn tắc.

1. Poset $\mathbb{P}_T$ không có nguyên tử và có ccc, và nó không có tính chất Knaster.
2. Poset $\mathbb{P}_T \times \mathbb{P}_T$ không có ccc.
3. Cho $T \in M$ là một cây Suslin chuẩn tắc trong $M$, và cho $G$ là một bộ lọc generic trên $\mathbb{P}_T$ đối với $M$. Khi đó $\omega_1^{M[G]} = \omega_1^M$, và $G$ là một nhánh không đếm được của $T$. Vậy $T$ không là một cây Suslin trong $M[G]$.
:::

::: proof
*Phần 2.* Mỗi $t \in T$ có hai đỉnh kế tiếp trực tiếp khác nhau $t_0$ và $t_1$. Chúng nằm trên cùng một tầng, nên chúng không so sánh được. Ta chỉ ra rằng các cặp $(t_0, t_1)$ với $t \in T$ đôi một không tương thích, như trong @fig:pcar-suslin-square. Cho $t \ne u$, và giả sử $(t_0, t_1)$ và $(u_0, u_1)$ tương thích. Khi đó $t_0$ và $u_0$ so sánh được, và $t_1$ và $u_1$ so sánh được.

*Trường hợp 1: $t$ và $u$ không so sánh được.* Một trong hai đỉnh $t_0, u_0$ nằm trên hoặc bằng đỉnh kia. Đỉnh đó nằm trên cả $t$ và $u$. Vậy $t$ và $u$ so sánh được, và ta có một mâu thuẫn.

*Trường hợp 2: $t <_T u$.* Hai đỉnh $t_0$ và $t_1$ không so sánh được, nên $u$ không thể nằm trên hoặc bằng cả hai. Cho $i \in \{0, 1\}$ sao cho $t_i \not\le_T u$. Hai đỉnh $t_i$ và $u_i$ so sánh được, và đỉnh lớn hơn, là $r$, nằm trên hoặc bằng $t_i$, và nằm trên $u$. Vậy $t_i$ và $u$ so sánh được, và do đó $u <_T t_i$. Khi đó $t <_T u <_T t_i$. Nhưng $t_i$ là một đỉnh kế tiếp trực tiếp của $t$, và ta có một mâu thuẫn. Trường hợp $u <_T t$ cũng như vậy, sau khi đổi hai tên cho nhau.

Vậy các cặp này khác nhau và tạo thành một phản xích. Có $\aleph_1$ cặp như vậy, vì $T$ không đếm được.

*Phần 1.* Hai đỉnh kế tiếp trực tiếp cho thấy rằng $\mathbb{P}_T$ không có nguyên tử. Một phản xích của $\mathbb{P}_T$ là một phản xích của $T$, nên nó đếm được. Nếu $\mathbb{P}_T$ có tính chất Knaster, thì bình phương của nó sẽ có ccc theo @prop:pcar-knaster.

*Phần 3.* Theo phần 1 và @thm:cnch-ccc-cardinals, $\omega_1$ được bảo toàn. Hai phần tử bất kỳ của bộ lọc $G$ là tương thích, nên chúng so sánh được trong $T$. Với $\alpha < \omega_1$, tập các đỉnh có độ cao ít nhất là $\alpha$ là trù mật, vì $T$ chuẩn tắc. Vậy $G$ chứa một đỉnh có độ cao ít nhất là $\alpha$. Bộ lọc này chứa mọi đỉnh nằm dưới đỉnh đó, nên $G$ gặp mỗi tầng. Do đó $G$ là một xích không đếm được gặp mỗi tầng.
:::

::: figure fig:pcar-suslin-square {fig=f9-pcar-suslin-square width=0.9}
Một phần của một cây chuẩn tắc, với gốc ở dưới cùng. Bên trái: một đỉnh $t$, một đỉnh cao hơn $u$, và các cặp đỉnh kế tiếp trực tiếp của chúng. Đỉnh $u$ không nằm trên $t_1$, nên $t_1$ và $u_1$ không so sánh được. Bên phải: đường đậm là một nhánh, như một bộ lọc generic cho ta. Tại mỗi đỉnh của nhánh, một đỉnh kế tiếp nằm ngoài nhánh được đánh dấu, và các đỉnh được đánh dấu tạo thành một phản xích.
:::

::: example ex:pcar-suslin-tree (Một cây, một nhánh, một phản xích)
Có một cách thứ hai để thấy phần 2. Cưỡng bức với bản sao thứ nhất của $\mathbb{P}_T$, ta được một nhánh $G$, như ở bên phải của @fig:pcar-suslin-square. Với mỗi $t \in G$, lấy một đỉnh kế tiếp trực tiếp $t'$ của $t$ không thuộc $G$. Các đỉnh $t'$ với $t \in G$ đôi một không so sánh được: nếu $t$ và $u$ thuộc $G$ và $t <_T u$, thì đỉnh kế tiếp trực tiếp của $t$ ở dưới $u'$ là một đỉnh của $G$, nên đỉnh này không phải là $t'$. Do đó $t'$ không nằm dưới $u'$. Đỉnh $u'$ cũng không nằm dưới $t'$, vì nó ở cao hơn. Vậy trong $M[G]$, poset $\mathbb{P}_T$ có một phản xích không đếm được. Tính chất ccc đúng trong $M$, và sai trong $M[G]$.

Theo @thm:pcar-product, cưỡng bức với bình phương nghĩa là ta cưỡng bức với $\mathbb{P}_T$ trên $M$, rồi với $\mathbb{P}_T$ trên $M[G]$. Bước thứ hai không còn là forcing có ccc nữa. Lý do tổng quát là: một điều kiện xích phụ thuộc vào mô hình.
:::

Nếu $\Diamond$ đúng, thì có một cây Suslin (@thm:gchl-suslin-tree), và do đó cũng có một cây Suslin chuẩn tắc (@lem:gchl-normal-tree). Vậy có hai poset có ccc mà tích của chúng không có ccc. Nói riêng, trong $\mathbf{L}$ có một tích như vậy. Nếu ZFC phi mâu thuẫn, thì ZFC không chứng minh được rằng tích của các poset có ccc luôn có ccc. ZFC cũng không chứng minh được phủ định của khẳng định này. Mục 9.4 chỉ ra rằng khi có tiên đề Martin cho $\aleph_1$, mỗi poset có ccc đều có tính chất Knaster. Trong một mô hình như vậy, mỗi tích của hai poset có ccc đều có ccc, và không có cây Suslin nào.

::: check chk:pcar-knaster
1. Chỉ ra rằng mỗi poset đếm được có tính chất Knaster.
2. Trong Trường hợp 2 của chứng minh, cho $u = t_0$. Chứng minh lấy $i$ nào, và hai cặp $(t_0, t_1)$ và $(u_0, u_1)$ không tương thích ở vị trí nào?
3. Poset $\mathbb{P}_T \times \operatorname{Fn}(\omega, 2)$ có ccc không?
4. Trong $M[G]$ của phần 3, $\omega_2$ có giống như trong $M$ không?
:::
