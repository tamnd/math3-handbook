---
title: "Bên trong và bên ngoài"
source: content/G9-differential-topology/03-intersection-mod-2/05-mint-separation.md
source_hash: "dc25c252"
translator: agent
reviewed_by: ""
---

Một điểm có nằm bên trong một đường cong đóng không? Trong mặt phẳng, bạn đi dọc theo một tia ra vô cực và đếm các giao điểm. Phép đếm đó cũng dùng được cho một siêu mặt trong $\mathbb{R}^{n+1}$. Trong một đa tạp tổng quát, không có vô cực để đi tới, nhưng một vòng cắt siêu mặt đúng một lần sẽ cho câu trả lời.

## Số vòng quấn modulo 2

::: definition def:mint-winding-number (Số vòng quấn modulo 2) {lean="none: Mathlib không có bậc của ánh xạ trơn"}
Cho $X$ là một đa tạp compact có số chiều $n \geq 1$, không có biên, cho $f \colon X \to \mathbb{R}^{n+1}$ là một ánh xạ liên tục, và cho $\mathbf{y} \notin f(X)$. **Số vòng quấn modulo 2** của $f$ quanh $\mathbf{y}$ là
$$ W_2(f, \mathbf{y}) = \deg_2 u , \qquad u \colon X \to S^n , \quad u(x) = \frac{f(x) - \mathbf{y}}{|f(x) - \mathbf{y}|} . $$ {#eq:mint-winding}
:::

Với một siêu mặt compact được nhúng, đây là con số trong G4, @eq:stk-winding.

::: proposition prop:mint-winding (Ba cách đếm) {lean="none: Mathlib không có bậc của ánh xạ trơn"}
Cho $f$ và $\mathbf{y}$ như trong @def:mint-winding-number.

1. Số $W_2(f, \mathbf{y})$ là hằng khi $\mathbf{y}$ chạy trong một thành phần của $\mathbb{R}^{n+1} \setminus f(X)$. Trong thành phần không bị chặn, số này là $0$.
2. Cho $f$ trơn. Với hầu hết mọi $\mathbf{v} \in S^n$, tia $R = \{\mathbf{y} + s\mathbf{v} : s > 0\}$ hoành với $f$, và $W_2(f, \mathbf{y}) \equiv \# f^{-1}(R)$.
3. Cho $X = \partial W$ với $W$ compact, cho $F \colon W \to \mathbb{R}^{n+1}$ là một ánh xạ trơn với $F|_X = f$, và cho $\mathbf{y}$ là một giá trị chính quy của $F$. Khi đó $W_2(f, \mathbf{y}) \equiv \# F^{-1}(\mathbf{y})$.
:::

::: proof
1. Một đường đi gồm các điểm $\mathbf{y}$ trong phần bù cho một đồng luân của $u$. Nếu $|\mathbf{y}| > \max |f|$ thì $f(x) - \mathbf{y}$ có tích vô hướng âm với $\mathbf{y}$. Vậy $u$ không phải là toàn ánh, và nó có bậc $0$.

2. Theo định lý Sard, hầu hết mọi $\mathbf{v}$ là giá trị chính quy của $u$. Ta có $u(x) = \mathbf{v}$ khi và chỉ khi $f(x) \in R$. Đạo hàm của $\mathbf{z} \mapsto (\mathbf{z} - \mathbf{y})/|\mathbf{z} - \mathbf{y}|$ có hạt nhân $\mathbb{R}\mathbf{v}$ tại các điểm của $R$. Vậy $u$ chính quy tại $x$ khi và chỉ khi ảnh của $df_x$ và $\mathbb{R}\mathbf{v}$ sinh ra $\mathbb{R}^{n+1}$.

3. Tập $F^{-1}(\mathbf{y})$ hữu hạn và không gặp $X$. Với một quả cầu đóng nhỏ $D$ quanh $\mathbf{y}$, nghịch ảnh của nó gồm các tập rời nhau $D_1, \dots, D_k$ ở phần trong của $W$, mỗi tập ứng với một điểm, và hạn chế của $F$ trên mỗi $D_j$ là một vi phôi lên $D$. Gọi $W'$ là $W$ bỏ đi phần trong của các $D_j$. Trên $W'$, hướng $(F - \mathbf{y})/|F - \mathbf{y}|$ được xác định, nên hạn chế của nó trên $\partial W'$ có bậc $0$ theo @thm:mint-boundary. Biên này gồm $X$, với bậc $W_2(f, \mathbf{y})$, và $k$ mặt cầu $\partial D_j$. Trên mỗi mặt cầu, hướng này là một vi phôi lên $S^n$ và có bậc $1$. Vậy $W_2(f, \mathbf{y}) + k$ là số chẵn.
:::

Số vòng quấn thay đổi $1$ nếu điểm đi xuyên qua một lá trơn của $f(X)$ tại một chỗ mà $f$ là đơn ánh, vì một tia theo hướng di chuyển của điểm mất đi một giao điểm. Trong @fig:mint-winding, điều này cho một cách tô các miền bằng hai màu sao cho các miền có một cạnh chung có màu khác nhau.

::: figure fig:mint-winding {fig=g9-mint-winding width=0.7}
Một đường cong đóng có các điểm tự cắt. Số $W_2$ là $1$ trong các miền tô đậm và $0$ trong các miền khác. Tia từ $\mathbf{y}$ cắt đường cong ba lần, và $\mathbf{y}$ nằm trong một miền tô đậm. Tia từ $\mathbf{z}$ cắt đường cong hai lần.
:::

## Siêu mặt trong đa tạp đơn liên

::: theorem thm:mint-separation (Định lý tách cho siêu mặt) {lean="none: Mathlib không có định lý tách cho siêu mặt"}
Cho $N$ là một đa tạp đơn liên không có biên. Cho $S \subset N$ là một đa tạp con khác rỗng, liên thông, có đối chiều $1$, không có biên và là một tập con đóng của $N$. Khi đó:

1. $N \setminus S$ có đúng hai thành phần, và $S$ là biên của mỗi thành phần đó;
2. phân thớ pháp $\nu_S$ tầm thường, và $S$ định hướng được.
:::

Đây là **định lý tách cho siêu mặt**. Không gian $S$ không cần compact. Kế hoạch như sau: các bản đồ của $S$ cho thấy có nhiều nhất hai thành phần. Nếu chỉ có một thành phần thì một vòng có thể cắt $S$ đúng một lần, điều này mâu thuẫn với @lem:mint-constant.

::: proof
*Nhiều nhất là hai.* Theo @thm:sie-slice-chart, mỗi điểm $p \in S$ có một lân cận $U$ trong $N$ sao cho $U \setminus S$ gồm hai nửa liên thông. Mỗi điểm của $U \cap S$ nằm trong bao đóng của cả hai nửa. Cho $C$ là một thành phần của $N \setminus S$, và gọi $\overline{C}$ là bao đóng của nó trong $N$. Nếu $\overline{C} \cap S$ rỗng thì $C$ vừa mở vừa đóng trong không gian liên thông $N$, mâu thuẫn với $S \neq \emptyset$. Tập $\overline{C} \cap S$ đóng trong $S$. Nó cũng mở trong $S$: ở gần một điểm $p$ của tập này, $C$ chứa một nửa của $U$, nên $U \cap S \subset \overline{C}$. Vì $S$ liên thông, $S \subset \overline{C}$, và do đó $\overline{C} \setminus C = S$. Bây giờ cố định một $p \in S$. Mỗi thành phần chứa một trong hai nửa của lân cận $U$ của $p$, nên có nhiều nhất hai thành phần.

*Ít nhất là hai.* Giả sử $N \setminus S$ liên thông. Lấy một cung ngắn đi qua $p$, hoành với $S$ và chỉ gặp $S$ tại $p$. Nối hai đầu của cung bằng một đường đi trong $N \setminus S$. Ta được một vòng $f \colon S^1 \to N$ có một điểm trên $S$. Ở gần điểm này, $f$ trơn và hoành với $S$. Vậy $I_2(f, S) = 1$. Nhưng $N$ đơn liên, nên $f$ đồng luân với một ánh xạ hằng, và $I_2(f, S) = 0$ theo @lem:mint-constant. Đây là một mâu thuẫn.

*Phần 2.* Gọi $N_+$ là một trong hai thành phần. Theo phần 1, một nửa của mỗi $U$ nằm trong $N_+$, còn nửa kia thì không. Chọn một mêtric trên $N$, và gọi $\mathbf{n}(p)$ là vectơ pháp tuyến đơn vị của $S$ tại $p$ hướng vào $N_+$. Trong một bản đồ lát cắt, vectơ này phụ thuộc trơn vào $p$, nên nó là một lát cắt không có không điểm của phân thớ đường $\nu_S$. Đa tạp $N$ định hướng được, vì nó đơn liên (@prop:pdual-orientation-cover). Chọn một định hướng của $N$, và gọi một cơ sở của $T_pS$ là dương nếu $\mathbf{n}(p)$ cùng với cơ sở này tạo thành một cơ sở dương của $T_pN$. Điều này cho $S$ một định hướng.
:::

Mỗi điều kiện đều cần thiết. Một kinh tuyến không chia cắt mặt xuyến. Đoạn mở $(0, 1) \times \{0\}$ không đóng trong mặt phẳng, và phần bù của nó liên thông. Hai đường thẳng song song tạo thành một tập không liên thông và chia mặt phẳng thành ba phần.

@thm:stk-jordan-brouwer là trường hợp $S$ compact trong $\mathbb{R}^n$. Định lý cũng đúng cho các đường cong đơn đóng chỉ giả thiết là liên tục trong mặt phẳng, như Jordan đã phát biểu [@jordan1887], nhưng khi đó tính hoành không giúp được gì. Theo phần 2, một mặt compact liên thông không định hướng được thì không phải là đa tạp con của $\mathbb{R}^3$ hay $S^3$. Nói riêng, điều này đúng với $\mathbb{R}P^2$ và với chai Klein.

::: check chk:mint-separation
1. Một đường cong đóng trong mặt phẳng quấn hai vòng quanh $\mathbf{0}$, ví dụ $z \mapsto z^2$ trên $S^1$. Số $W_2$ tại $\mathbf{0}$ là bao nhiêu? Điểm $\mathbf{0}$ có nằm trong thành phần không bị chặn của phần bù không?
2. Có vòng nào trong $S^3$ cắt một mặt xuyến $T \subset S^3$ đúng một lần, và cắt một cách hoành, không?
3. Bước nào của chứng minh không còn đúng với một đường thẳng $L$ trong $\mathbb{R}P^2$?
:::
