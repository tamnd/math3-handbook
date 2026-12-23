---
title: Các nhóm hữu hạn gồm các phép quay
source: content/G2-classical-geometry/03-space-isometries/05-isp-finite-subgroups.md
source_hash: "6f311827"
translator: agent
reviewed_by: ""
---

Các nhóm $\mathcal{T}$, $\mathcal{O}$ và $\mathcal{I}$ là các nhóm hữu hạn gồm các phép quay của không gian. Có thêm hai loại dễ tìm. Các phép quay một góc bằng các bội của $2\pi/n$ quanh một trục tạo thành một nhóm cyclic $C_n$ cấp $n$. Thêm vào $n$ phép quay nửa vòng quanh các đường thẳng nằm trong mặt phẳng vuông góc với trục và hợp với một đường thẳng cố định các góc $k\pi/n$. Kết quả là nhóm quay $D_n$ của một $n$-giác đều trong mặt phẳng đó, một nhóm nhị diện cấp $2n$. Trong mục này ta chứng minh rằng không có nhóm hữu hạn nào khác gồm các phép quay. Felix Klein tìm ra danh sách này và dùng nó để nghiên cứu phương trình bậc năm [@klein1884].

Chứng minh đếm các điểm mà các phép quay giữ cố định trên mặt cầu đơn vị $S^2$.

::: definition def:isp-pole (Cực)
Cho $G$ là một nhóm con hữu hạn của $SO(3)$. Một **cực** của $G$ là một vectơ đơn vị $p$ với $gp = p$ cho một $g \ne I$ nào đó thuộc $G$.
:::

::: lean def:isp-pole
:::

Theo @thm:isp-euler, mỗi $g \ne I$ thuộc $G$ có đúng hai cực, là hai vectơ đơn vị trên trục của nó. Với một cực $p$, nhóm con ổn định $G_p$ gồm các phép quay thuộc $G$ quanh trục đi qua $p$, cùng với $I$. Nó tác động trung thành lên mặt phẳng $p^\perp$ bằng các phép quay, nên nó là nhóm cyclic theo @thm:ipl-leonardo. Đặt $n_p = |G_p| \ge 2$. Một phép quay $g$ thuộc $G$ biến cực thành cực: nếu $hp = p$ thì $(ghg^{-1})(gp) = gp$. Vậy $G$ tác động lên tập các cực, và $n_p$ như nhau với các cực trong cùng một quỹ đạo.

::: proposition prop:isp-pole-counting (Phương trình cực) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $G \ne \{I\}$ là một nhóm con hữu hạn cấp $N$ của $SO(3)$, và giả sử các cực của nó tạo thành $k$ quỹ đạo, với cấp của các nhóm con ổn định là $n_1, \ldots, n_k$. Khi đó
$$2 \Bigl( 1 - \frac{1}{N} \Bigr) = \sum_{i = 1}^{k} \Bigl( 1 - \frac{1}{n_i} \Bigr).$$
:::

::: proof
Đếm các cặp $(g, p)$ với $g \ne I$ thuộc $G$ và $p$ là một cực của $g$. Mỗi phần tử trong $N - 1$ phần tử $g \ne I$ có hai cực, nên có $2(N - 1)$ cặp. Mỗi cực $p$ là cực của $n_p - 1$ phần tử của $G_p$ khác $I$. Theo @thm:act-orbit-stabilizer quỹ đạo của một cực với nhóm con ổn định cấp $n_i$ có $N / n_i$ cực. Vậy
$$2(N - 1) = \sum_{i = 1}^{k} \frac{N}{n_i} (n_i - 1).$$
Chia cho $N$.
:::

## Giải phương trình cực

Vế trái của phương trình ít nhất là $1$, vì $N \ge 2$, và nhỏ hơn $2$. Mỗi số hạng ở vế phải ít nhất là $1/2$ và nhỏ hơn $1$. Vậy $k = 2$ hoặc $k = 3$.

Nếu $k = 2$, phương trình là $2/N = 1/n_1 + 1/n_2$. Vì $n_i \le N$, điều này buộc $n_1 = n_2 = N$. Mỗi quỹ đạo trong hai quỹ đạo là một cực, và toàn bộ $G$ giữ cố định nó.

Nếu $k = 3$, sắp xếp cấp của các nhóm con ổn định thành $n_1 \le n_2 \le n_3$. Phương trình trở thành
$$\frac{1}{n_1} + \frac{1}{n_2} + \frac{1}{n_3} = 1 + \frac{2}{N} > 1.$$
Nếu $n_1 \ge 3$, vế trái nhiều nhất là $1$. Vậy $n_1 = 2$ và $1/n_2 + 1/n_3 > 1/2$. Nếu $n_2 = 2$ thì $n_3$ có thể là mỗi $n \ge 2$ và $N = 2n$. Nếu $n_2 = 3$ thì $n_3$ là $3$, $4$ hoặc $5$, với $N = 12$, $24$ hoặc $60$. Nếu $n_2 \ge 4$ thì $1/n_2 + 1/n_3 \le 1/2$.

| $(n_1, n_2, n_3)$ | $N$ | cỡ các quỹ đạo | nhóm |
|---|---|---|---|
| $(2, 2, n)$ | $2n$ | $n$, $n$, $2$ | $D_n$ |
| $(2, 3, 3)$ | $12$ | $6$, $4$, $4$ | $\mathcal{T}$ |
| $(2, 3, 4)$ | $24$ | $12$, $8$, $6$ | $\mathcal{O}$ |
| $(2, 3, 5)$ | $60$ | $30$, $20$, $12$ | $\mathcal{I}$ |

Với $\mathcal{I}$, ba quỹ đạo là $30$ điểm phía trên trung điểm các cạnh của khối hai mươi mặt đều, $20$ điểm phía trên tâm các mặt, và $12$ đỉnh. @fig:isp-poles cho thấy chúng.

::: figure fig:isp-poles {fig=g2-isp-poles width=0.6}
$62$ cực của nhóm hai mươi mặt trên mặt cầu đơn vị, cùng với khối hai mươi mặt đều vẽ trên mặt cầu. $12$ chấm lớn là cực của các phép quay cấp $5$, $20$ chấm vừa là cực của các phép quay cấp $3$, và $30$ chấm nhỏ là cực của các phép quay cấp $2$.
:::

## Phân loại

::: theorem thm:isp-finite-so3 (Các nhóm con hữu hạn của SO(3)) {lean="none: chứng minh cần phương trình cực, mà thư viện này chưa phát biểu"}
Một nhóm con hữu hạn $G$ của $SO(3)$ là một nhóm cyclic $C_n$ gồm các phép quay quanh một trục hoặc một nhóm nhị diện $D_n$ cấp $2n$. Nếu không, nó là nhóm quay của một khối tứ diện đều, một khối bát diện đều hoặc một khối hai mươi mặt đều có tâm $0$.
:::

::: proof
Nếu $G = \{I\}$ thì nó là $C_1$. Nếu không, ta đi qua các hàng của phương trình cực.

Hai quỹ đạo. Toàn bộ $G$ giữ cố định một cực $p$, nên $G = G_p$, và $G_p$ là một nhóm cyclic gồm các phép quay quanh một trục.

$(2, 2, n)$. Cho $p$ thuộc quỹ đạo cỡ $2$, với $n_p = n$. Khi đó $G_p$ có chỉ số $2$, nên nó chuẩn tắc trong $G$ (@prop:hom-index-two). Gọi $q$ là cực còn lại của quỹ đạo, nên $q = gp$ với một $g$ nào đó. Khi đó $G_q = gG_pg^{-1} = G_p$. Một phép quay $r \ne I$ thuộc $G_p$ giữ cố định $q$, và $q \ne p$, nên $q = -p$. Mỗi phần tử $g$ của $G \setminus G_p$ biến $p$ thành $-p$. Thành phần của $p$ dọc theo trục của $g$ không đổi, nên $p$ vuông góc với trục, và khi đó góc của $g$ là $\pi$. Vậy $g$ là một phép quay nửa vòng quanh một đường thẳng nằm trong $p^\perp$. Hạn chế lên mặt phẳng $p^\perp$, các phần tử của $G_p$ tác động như $n$ phép quay và các phép quay nửa vòng này tác động như $n$ phép phản xạ qua các đường thẳng. Chỉ $I$ giữ cố định mọi điểm của $p^\perp$, nên phép hạn chế này là đơn ánh. Theo @thm:ipl-leonardo ảnh là một nhóm nhị diện cấp $2n$, và các gương của nó là các gương của một $n$-giác đều. Vậy $G = D_n$.

$(2, 3, 3)$. Cho $\Omega$ là một quỹ đạo gồm $4$ cực, $p$ thuộc $\Omega$, và $r$ là một phép quay cấp $3$ quanh $p$. Khi đó $r$ chỉ giữ cố định $\pm p$ trên mặt cầu. Nếu $-p$ thuộc $\Omega$ thì $r$ sẽ hoán vị $2$ điểm còn lại của $\Omega$ mà không có điểm bất động, điều mà một hoán vị cấp $3$ không làm được. Vậy $r$ hoán vị vòng quanh $3$ điểm của $\Omega \setminus \{p\}$, và chúng cách đều $p$. Điều này đúng với mỗi $p$ thuộc $\Omega$, nên cả sáu khoảng cách trong $\Omega$ bằng nhau, và $\Omega$ là tập các đỉnh của một khối tứ diện đều. $G$ biến $\Omega$ thành chính nó, nên nó là một nhóm con của nhóm quay của khối tứ diện đều. Cả hai có cấp $12$, nên chúng bằng nhau.

$(2, 3, 4)$. Cho $\Omega$ là quỹ đạo gồm $6$ cực, $p$ thuộc $\Omega$ và $r$ là một phép quay cấp $4$ quanh $p$. Phép quay nửa vòng $r^2$ chỉ giữ cố định $\pm p$, nên mỗi điểm của $\Omega$ khác $\pm p$ có $4$ ảnh qua các lũy thừa của $r$. Vì $6 = 1 + 1 + 4$, điểm $-p$ thuộc $\Omega$, và $4$ điểm còn lại tạo thành một chu trình của $r$. Chúng cách đều $p$ và cách đều $-p$, nên chúng nằm trong mặt phẳng $p^\perp$, tại các đỉnh của một hình vuông. Do đó $\Omega$ là tập các đỉnh của một khối bát diện đều, và như trên $G$ là nhóm quay của nó.

$(2, 3, 5)$. Cho $\Omega$ là quỹ đạo gồm $12$ cực. Cùng phương pháp cho thấy $\Omega$ là tập các đỉnh của một khối hai mươi mặt đều, và $G$ là nhóm quay của nó. @exr:isp-pole-icosahedron yêu cầu các chi tiết.
:::

Hai khối tứ diện đều có tâm $0$ và các đỉnh trên mặt cầu đơn vị sai khác nhau một ma trận $g$ thuộc $O(3)$. Nếu $\det g = -1$, thay $g$ bằng $g\sigma$, trong đó $\sigma$ là một phép phản xạ biến khối tứ diện đều thứ nhất thành chính nó. Điều tương tự đúng với khối bát diện đều và khối hai mươi mặt đều. Vậy mỗi nhóm con hữu hạn của $SO(3)$ liên hợp trong $SO(3)$ với $C_n$, $D_n$, $\mathcal{T}$, $\mathcal{O}$ hoặc $\mathcal{I}$. Các nhóm $D_2$, $\mathcal{T}$, $\mathcal{O}$ và $\mathcal{I}$ là nhóm quay của một hình hộp chữ nhật có ba cạnh khác nhau, của khối tứ diện đều, khối lập phương và khối hai mươi mặt đều.

::: check chk:isp-finite-subgroups
1. Kiểm tra phương trình cực cho $\mathcal{T}$, với $N = 12$ và $(n_1, n_2, n_3) = (2, 3, 3)$.
2. Nhóm bát diện có bao nhiêu cực?
3. Nhóm $D_1$ là nhóm nào?
:::
