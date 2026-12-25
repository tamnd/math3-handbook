---
title: "Các phép dìm"
source: content/G9-differential-topology/11-immersions-h-principle/07-hpri-immersions.md
source_hash: "e8a1f193"
translator: agent
reviewed_by: ""
---

Bây giờ định lý cho các quan hệ dồi dào cho ta phân loại các phép dìm vào một đa tạp có số chiều lớn hơn. Với mặt cầu trong không gian, phần còn lại là một phép tính trong $SO(3)$.

## Quan hệ của các phép dìm

::: proposition prop:hpri-immersions-ample (Quan hệ của các phép dìm là dồi dào) {lean="none: Mathlib không có quan hệ dưới dạng tập các jet; dự án Lean về phép lộn mặt cầu chứng minh điều này ở ngoài Mathlib"}
Nếu $m < n$ thì quan hệ $\mathcal{R}_{\mathrm{imm}} \subseteq J^1(M, N)$ của các phép dìm là mở và dồi dào.
:::

::: proof
Một ánh xạ tuyến tính là đơn ánh khi và chỉ khi một trong các định thức con cỡ $m \times m$ của ma trận của nó khác $0$. Vậy $\mathcal{R}_{\mathrm{imm}}$ là mở. Cho $L$, $H$ và $v$ như trong @def:hpri-ample. Nếu $L$ không đơn ánh trên $H$ thì lát cắt là rỗng. Giả sử $L$ đơn ánh trên $H$. Khi đó $W = L(H)$ là một không gian con của $T_yN$ có số chiều $m - 1 \leq n - 2$. Ánh xạ $L'$ là đơn ánh khi và chỉ khi $L'(v) \notin W$. Vậy lát cắt là $T_yN \setminus W$.

*Lát cắt liên thông.* Không gian thương $T_yN / W$ có số chiều ít nhất là $2$, nên nó vẫn liên thông khi bỏ đi điểm $0$. Cho $w_0, w_1 \notin W$. Nối các lớp của hai vectơ này bằng một đường đi trong $(T_yN / W) \setminus \{0\}$, và nâng đường đi đó lên bằng một ánh xạ tuyến tính $T_yN / W \to T_yN$ là nghịch đảo phải của phép chiếu. Hai đầu của đường đi đã nâng khác $w_0$ và $w_1$ bởi các vectơ của $W$. Các đoạn thẳng song song với $W$ nối hai đầu đó với $w_0$ và $w_1$, ở ngoài $W$.

*Bao lồi của lát cắt là $T_yN$.* Một điểm $w \notin W$ thuộc lát cắt. Với $w \in W$, lấy một vectơ $z \notin W$. Khi đó $w \pm z \notin W$, và $w = \frac{1}{2}(w + z) + \frac{1}{2}(w - z)$.
:::

Với $m = n$, không gian $W$ có đối chiều $1$, và lát cắt gồm hai nửa không gian. Với $T^2 \to \mathbb{R}^2$ hoặc với một đường cong đóng trong đường thẳng, định lý buộc phải sai. Mặt xuyến và đường tròn khả song, nên có các phép dìm hình thức. Nhưng một đa tạp đóng có số chiều $n \geq 1$ không có phép dìm nào vào $\mathbb{R}^n$: ảnh sẽ vừa mở vừa compact.

::: theorem thm:hpri-smale-hirsch (Định lý Smale-Hirsch) {lean="none: Mathlib có phép dìm, nhưng không có phép dìm hình thức và không có đồng luân chính quy"}
Cho $M$ và $N$ là các đa tạp không có biên, compact hoặc không, với $m < n$.

1. Mỗi phép dìm hình thức $(f, A)$ từ $M$ vào $N$ nối được với vi phân của một phép dìm $g \colon M \to N$ bằng một đồng luân gồm các phép dìm hình thức. Có thể chọn ánh xạ $g$ gần $f$ tùy ý theo khoảng cách.
2. Hai phép dìm $f_0, f_1 \colon M \to N$ đồng luân chính quy với nhau khi và chỉ khi các phép dìm hình thức $(f_0, df_0)$ và $(f_1, df_1)$ đồng luân với nhau. Ở đây chỉ cần chúng đồng luân qua các đồng cấu phân thớ đơn ánh liên tục.
:::

Vậy $f \mapsto df$ là một song ánh từ tập các lớp phép dìm sai khác đồng luân chính quy đến tập các lớp phép dìm hình thức sai khác đồng luân. Đây là **định lý Smale-Hirsch**. Định lý này thay một bài toán về các điều kiện vi phân phi tuyến bằng một bài toán của lý thuyết đồng luân.

::: proof
Theo @thm:msrd-whitney, ta có thể xem $N$ là một đa tạp con của một $\mathbb{R}^K$ nào đó và là một tập con đóng. Phần 1 là @thm:hpri-ample cho quan hệ $\mathcal{R}_{\mathrm{imm}}$, trong đó $P$ là một điểm và $C = \varnothing$.

2. Một đồng luân chính quy $f_t$ cho đồng luân $(f_t, df_t)$. Ngược lại, cho trước một đồng luân gồm các phép dìm hình thức từ $(f_0, df_0)$ đến $(f_1, df_1)$. Theo @lem:hpri-smoothing, ta có thể lấy nó trơn. Với hàm bậc thang trơn $h$, ta làm cho nó là hằng khi $t \leq 1/3$ và khi $t \geq 2/3$, rồi ta mở rộng nó đến mọi $t \in \mathbb{R}$. Đây là một họ $F_t$ các nghiệm hình thức với đa tạp tham số $P = \mathbb{R}$. Họ này là holonomic khi $t < 1/3$ và khi $t > 2/3$. Áp dụng @thm:hpri-ample với tập đóng $C = \bigl( (-\infty, 1/4] \cup [3/4, \infty) \bigr) \times M$. Ở cuối đồng luân, mọi phần tử của họ mới đều là holonomic, nên chúng là vi phân của các phép dìm $g_t$, và $g_t(x)$ trơn theo $(t, x)$. Vì ở gần $C$ không có gì thay đổi, ta có $g_0 = f_0$ và $g_1 = f_1$. Vậy $g_t$ là một đồng luân chính quy từ $f_0$ đến $f_1$.
:::

Chứng minh dùng chính họ này làm nơi tạo nếp gợn, và tham số $t$ là một trong các tọa độ của các vòng. Ta không cần định lý nào về các phép phân thớ. Cùng chứng minh đó với các không gian tham số khác cho một kết quả mạnh hơn: ánh xạ $f \mapsto df$ từ không gian các phép dìm đến không gian các phép dìm hình thức là một tương đương đồng luân yếu [@eliashberg2002]. Ở đây ta chỉ phát biểu điều này.

## Các mặt cầu trong không gian

::: corollary cor:hpri-smale-sphere (Smale) {lean="none: Mathlib không có đồng luân chính quy; dự án Lean về phép lộn mặt cầu chứng minh phép lộn này ở ngoài Mathlib"}
Mọi phép dìm $S^2 \to \mathbb{R}^3$ đều đồng luân chính quy với nhau.
:::

::: proof
*Kế hoạch.* Ta chứng tỏ rằng mọi phép dìm hình thức từ $S^2$ vào $\mathbb{R}^3$ đồng luân với nhau. Khi thêm vectơ pháp tuyến, chúng trở thành các ánh xạ $S^2 \to SO(3)$. Một ánh xạ như thế nâng được lên $S^3$, và ở đó nó đồng luân với một ánh xạ hằng.

*Từ các phép dìm đến các ma trận.* Một phép dìm hình thức là một ánh xạ $f \colon S^2 \to \mathbb{R}^3$ cùng với các ánh xạ tuyến tính đơn ánh $A_x \colon T_xS^2 \to \mathbb{R}^3$. Đồng luân $((1 - t) f, A)$ đưa $f$ về $\mathbf{0}$, nên chỉ có $A$ là quan trọng. Cho $(u, v)$ là một cơ sở trực chuẩn dương của $T_xS^2$. Mở rộng $A_x$ thành một ánh xạ tuyến tính $B_x \colon \mathbb{R}^3 \to \mathbb{R}^3$ với
$$ B_x(x) = A_x(u) \times A_x(v) . $$
Định nghĩa này không phụ thuộc vào cách chọn cơ sở. Các ảnh của $x, u, v$ thỏa mãn $\det(A_x(u) \times A_x(v), A_x(u), A_x(v)) = |A_x(u) \times A_x(v)|^2 > 0$. Vậy $B$ là một ánh xạ liên tục từ $S^2$ đến nhóm $GL_3^+$ các ma trận có định thức dương. Nếu $B$ và $B'$ đồng luân trong $GL_3^+$ thì các hạn chế của các ánh xạ $B_{x,t}$ lên $T_xS^2$ là một đồng luân gồm các đồng cấu phân thớ đơn ánh từ $A$ đến $A'$.

*Từ các ma trận đến các phép quay.* Viết $B_x = R_x T_x$ với $R_x \in SO(3)$ và một ma trận tam giác trên $T_x$ có đường chéo dương. Phép trực giao hóa Gram-Schmidt cho $R_x$ và $T_x$, và hai ma trận này phụ thuộc liên tục vào $x$. Các ma trận $R_x \bigl( (1 - t) T_x + t I \bigr)$ luôn nằm trong $GL_3^+$ và nối $B$ với ánh xạ $R \colon S^2 \to SO(3)$.

*Từ các phép quay đến $S^3$.* Theo @thm:lgp-su2-so3, ánh xạ $\rho \colon S^3 \to SO(3)$ là phép chia thương theo $\{1, -1\}$ và là một vi phôi địa phương. Vậy nó là một [[covering-map|ánh xạ phủ]] hai lá. Mặt cầu $S^2$ là [[simply-connected-space|đơn liên]] (@prop:fgrp-sphere). Theo @cor:covr-simply-connected-lift, có một ánh xạ liên tục $\tilde{R} \colon S^2 \to S^3$ với $\rho \circ \tilde{R} = R$. Theo @exr:trnv-sphere-null, ánh xạ $\tilde{R}$ đồng luân với một ánh xạ hằng: một ánh xạ trơn ở gần $\tilde{R}$ không đi qua một điểm nào đó, và $S^3$ bỏ đi điểm này thì co được về một điểm. Vậy $R$ đồng luân với một ánh xạ hằng. Nhóm $SO(3)$ là ảnh của không gian liên thông $S^3$, nên hai ánh xạ hằng bất kỳ đến nhóm này đồng luân với nhau.

Vậy mọi phép dìm hình thức từ $S^2$ vào $\mathbb{R}^3$ đồng luân với nhau qua các phép dìm hình thức liên tục. Theo @thm:hpri-smale-hirsch, mọi phép dìm đều đồng luân chính quy với nhau.
:::

Trong ngôn ngữ của các nhóm đồng luân bậc cao, mà chương này không cần, bước cuối cùng nói rằng $\pi_2(SO(3)) = 0$. Với đường tròn thì không có lập luận như thế: nhóm $\pi_1(S^1) = \mathbb{Z}$ là nhóm của các chỉ số quay.

::: theorem thm:hpri-eversion (Phép lộn mặt cầu) {lean="none: Mathlib không có định lý này; dự án Lean về phép lộn mặt cầu chứng minh nó ở ngoài Mathlib"}
Có một đồng luân chính quy từ phép bao hàm $\iota \colon S^2 \to \mathbb{R}^3$ đến ánh xạ $-\iota \colon x \mapsto -x$.
:::

Một đồng luân chính quy như thế được gọi là một **phép lộn mặt cầu**. Theo @sec:hpri-opening, nó lộn mặt trong của mặt cầu ra ngoài.

::: proof
Đây là một trường hợp của @cor:hpri-smale-sphere. Nhưng đồng luân hình thức có một công thức, và khi dùng công thức này ta không cần các ánh xạ đến $SO(3)$. Với $x \in S^2$ và $v \in T_xS^2$, đặt
$$ f_t(x) = (1 - 2t) x, \qquad A_{t,x}(v) = \cos(\pi t) \, v + \sin(\pi t) \, x \times v . $$ {#eq:hpri-formal-eversion}
Ánh xạ $A_{t,x}$ là phép quay mặt phẳng $T_xS^2$ một góc $\pi t$ quanh trục $x$. Vậy nó là đơn ánh. Ta có $A_{0,x}(v) = v = d\iota_x(v)$ và $A_{1,x}(v) = -v = d(-\iota)_x(v)$. Vậy $(f_t, A_t)$ là một đồng luân gồm các phép dìm hình thức từ $(\iota, d\iota)$ đến $(-\iota, d(-\iota))$. Theo phần 2 của @thm:hpri-smale-hirsch, các phép dìm $\iota$ và $-\iota$ đồng luân chính quy với nhau.
:::

Công thức cho thấy số chiều $2$ được dùng ở chỗ nào. Mặt phẳng tiếp xúc của $S^2$ có một phép quay từ $1$ đến $-1$ phụ thuộc liên tục vào $x$. Với đường tròn trong mặt phẳng, đường thẳng tiếp tuyến chỉ có hai hướng, và không có đường đi nào gồm các phép quay của đường thẳng này dẫn từ $1$ đến $-1$. Ta có thể quay trong mặt phẳng, nhưng khi đó góc $\pi t$ là như nhau với mọi $x$. Phép quay này đưa vòng tiếp tuyến của đường tròn đến vòng đối của nó, và vòng đối này lại có chỉ số quay $1$. Đường tròn với chiều ngược lại thì có chỉ số quay $-1$.

Một hình vẽ trong số chiều $2$ cũng che giấu độ lớn của các mặt mà chứng minh tạo ra. Chứng minh của @thm:hpri-ample thêm sóng lên trên sóng trong mỗi bản đồ, mỗi lần với một $N$ lớn. Không ai nhận ra được một mặt cầu trong các mặt đó. @sec:hpri-computing đưa ra một phép lộn có thể vẽ được.

::: pitfall pit:hpri-antipodal (Lộn mặt trong ra ngoài phụ thuộc vào số chiều)
Trên $S^2$, ánh xạ $x \mapsto -x$ đưa mặt màu đỏ vào trong. Trên $S^1$ và trên mỗi $S^n$ với $n$ lẻ thì không: ở đó $-I$ có định thức $1$ trên $\mathbb{R}^{n+1}$, và các phép quay nối nó với ánh xạ đồng nhất. Trong các số chiều này, mặt cầu được lộn mặt trong ra ngoài là ảnh gương $x \mapsto r(x)$ với một phép phản xạ $r$ của $\mathbb{R}^{n + 1}$ qua một siêu phẳng. Với $S^2$, các ánh xạ $-\iota$ và $r \circ \iota$ sai khác nhau một phép quay.
:::

::: check chk:hpri-immersions
1. Có bao nhiêu lớp phép dìm $S^1 \to \mathbb{R}^3$ sai khác đồng luân chính quy? Phải so sánh những phép dìm hình thức nào?
2. Trong chứng minh phần 2 của @thm:hpri-smale-hirsch, tại sao $C$ không phải là tập các điểm có $t \leq 1/3$ hoặc $t \geq 2/3$?
3. Hãy tính $A_{1/2, x}$ của @eq:hpri-formal-eversion tại cực bắc dưới dạng một ma trận trong cơ sở $(1, 0, 0), (0, 1, 0)$.
:::
