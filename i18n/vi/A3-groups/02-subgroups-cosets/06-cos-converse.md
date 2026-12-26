---
title: Mệnh đề đảo sai
source: content/A3-groups/02-subgroups-cosets/06-cos-converse.md
source_hash: "958aaea6"
translator: agent
reviewed_by: ""
---

Định lý Lagrange nói rằng cấp của một nhóm con chia hết cấp của nhóm. Có phải mọi ước của $|G|$ đều là cấp của một nhóm con? Với các nhóm cyclic thì đúng, theo @thm:cos-cyclic-subgroups. Trong mục này ta tìm một nhóm cấp 12 không có nhóm con cấp 6. Nhóm đó là tập các phép quay của một tứ diện đều.

## Các phép quay của một tứ diện

Đánh số các đỉnh của một tứ diện đều là 1, 2, 3, 4. Một phép quay biến tứ diện thành chính nó sẽ hoán vị các đỉnh. Hoán vị đó xác định phép quay, vì một ánh xạ của không gian giữ nguyên khoảng cách được xác định bởi ảnh của bốn điểm không cùng nằm trên một mặt phẳng, như @lem:grp-three-points cho thấy với ba điểm trong mặt phẳng. Có ba loại phép quay như vậy.

1. Phần tử đơn vị $e$.
2. Các phép quay một góc $120$ và $240$ độ quanh trục đi qua một đỉnh và tâm của mặt đối diện. Mỗi phép giữ cố định đỉnh đó và xoay vòng ba đỉnh còn lại. Có bốn trục và hai phép quay quanh mỗi trục, nên có tám phép quay, tám 3-chu trình của $S_4$, chẳng hạn $(1\ 2\ 3)$ và $(1\ 3\ 2)$.
3. Các phép quay nửa vòng quanh trục đi qua trung điểm của hai cạnh đối diện. Phép quay nửa vòng quanh đường thẳng đi qua trung điểm của các cạnh $12$ và $34$ đổi chỗ $1$ với $2$ và $3$ với $4$. Có ba cặp cạnh đối diện, nên có ba phép quay nửa vòng: $(1\ 2)(3\ 4)$, $(1\ 3)(2\ 4)$ và $(1\ 4)(2\ 3)$.

Vậy có 12 phép quay, và không có phép quay nào khác. Một phép quay $\rho$ của tứ diện đưa đỉnh $1$ tới một đỉnh $v$ nào đó. Có một phép quay $\sigma$ trong danh sách đưa $v$ trở về $1$. Khi đó $\sigma\rho$ giữ cố định đỉnh $1$ và tâm, nên nó là một phép quay quanh trục đi qua hai điểm này, và nó xoay ba đỉnh còn lại giữa chúng với nhau một góc $0$, $120$ hoặc $240$ độ. Vậy $\sigma\rho$ nằm trong danh sách, và $\rho = \sigma^{-1}(\sigma\rho)$ cũng vậy, vì tích và nghịch đảo của các phép quay của tứ diện lại là các phép quay của nó.

Ta viết $A_4$ cho nhóm gồm 12 hoán vị này. Chương 6 gặp lại nó dưới tên nhóm thay phiên, nhóm các hoán vị chẵn của bốn điểm. Gói `subgroups` dựng nó dưới dạng $\langle (1\ 2\ 3), (1\ 2)(3\ 4) \rangle$ và tìm ra cùng 12 phần tử đó.

## Không có nhóm con cấp 6

Cấp của các phần tử của $A_4$ là 1, 3 (tám phần tử) và 2 (ba phần tử). Một nhóm con cấp 6 sẽ có chỉ số 2. Các nhóm con có chỉ số 2 có một tính chất đặc biệt.

::: lemma lem:cos-index-two-squares (Các bình phương nằm trong một nhóm con có chỉ số 2)
Nếu $[G : H] = 2$ thì $g^2 \in H$ với mọi $g$ thuộc $G$.
:::

::: proof
Nếu $g \in H$ thì $g^2 \in H$. Cho $g \notin H$. Hai lớp kề trái là $H$ và $gH$, và $gH$ là tập các phần tử nằm ngoài $H$. Giả sử $g^2 \notin H$. Khi đó $g^2 \in gH$, nên $g^2 = gh$ với một $h$ nào đó thuộc $H$, và giản ước $g$ cho $g = h \in H$, mâu thuẫn. Vậy $g^2 \in H$.
:::

::: lean lem:cos-index-two-squares
:::

::: proposition prop:cos-a4-no-six ($A_4$ không có nhóm con cấp 6)
Nhóm $A_4$ cấp 12 không có nhóm con cấp 6.
:::

::: proof
Cho $H$ là một nhóm con cấp 6. Theo @thm:cos-lagrange chỉ số của nó là $12/6 = 2$. Cho $c$ là một trong tám 3-chu trình. Vì $c^3 = e$, ta có $c = c^4 = (c^2)^2$, là một bình phương, nên $c \in H$ theo @lem:cos-index-two-squares. Khi đó $H$ chứa cả tám 3-chu trình, nhiều hơn 6 phần tử của nó. Vậy không có $H$ như vậy.
:::

@exr:cos-a4-second-proof cho một chứng minh thứ hai, dựa vào cấp của các phần tử. @alg:cos-all-subgroups liệt kê các nhóm con của $A_4$. Nhóm này có một nhóm con cấp 1, ba nhóm con cấp 2, bốn nhóm con cấp 3, một nhóm con cấp 4 và chính $A_4$, nhưng không có nhóm con cấp 6. Các ước của 12 thực sự là cấp của nhóm con bao gồm mọi lũy thừa nguyên tố 2, 4 và 3 chia hết 12. Chương 5 chứng minh rằng điều này luôn xảy ra: một nhóm có cấp chia hết cho $p^k$, với $p$ là một số nguyên tố, có một nhóm con cấp $p^k$.

## Quy tắc tháp

Các chỉ số nhân với nhau dọc theo một dãy các nhóm con.

::: proposition prop:cos-index-tower (Quy tắc tháp)
Cho $K \le H \le G$, với $[G : H]$ và $[H : K]$ hữu hạn. Khi đó $[G : K] = [G : H] \cdot [H : K]$.
:::

::: proof
Cho $g_1, \dots, g_m$ là các đại diện của các lớp kề trái của $H$ trong $G$, và $h_1, \dots, h_n$ là các đại diện của các lớp kề trái của $K$ trong $H$. Ta chứng minh rằng $mn$ phần tử $g_i h_j$ là các đại diện của các lớp kề trái của $K$ trong $G$, mỗi lớp kề đúng một lần.

Mọi lớp kề đều đạt được. Cho $x \in G$. Khi đó $x \in g_i H$ với một $i$ nào đó, nên $x = g_i h$ với $h \in H$. Đến lượt nó, $h \in h_j K$ với một $j$ nào đó, nên $x \in g_i h_j K$.

Không lớp kề nào đạt được hai lần. Cho $g_i h_j K = g_{i'} h_{j'} K$. Khi đó $g_i h_j = g_{i'} h_{j'} k$ với một $k$ nào đó thuộc $K$. Vế phải nằm trong $g_{i'} H$ và vế trái nằm trong $g_i H$, vì $h_j$ và $h_{j'} k$ nằm trong $H$. Vậy $g_i H = g_{i'} H$ và $i = i'$. Giản ước $g_i$ cho $h_j = h_{j'} k$, nên $h_j K = h_{j'} K$ và $j = j'$.
:::

::: lean prop:cos-index-tower
:::

Với $G$ hữu hạn, quy tắc này cũng suy ra từ định lý Lagrange: $|G|/|K| = (|G|/|H|)(|H|/|K|)$. Chứng minh ở trên không cần $G$ hữu hạn. Chẳng hạn $[\mathbb{Z} : 12\mathbb{Z}] = [\mathbb{Z} : 4\mathbb{Z}] \cdot [4\mathbb{Z} : 12\mathbb{Z}] = 4 \cdot 3$.

::: check chk:cos-converse
1. Những phép quay nào trong 12 phép quay của tứ diện giữ cố định đỉnh 4? Chúng là những hoán vị nào của $\{1, 2, 3\}$?
2. $D_4$ có một nhóm con với mỗi cấp chia hết 8 không?
3. Hãy tìm $[\mathbb{Z} : 6\mathbb{Z}]$, $[6\mathbb{Z} : 30\mathbb{Z}]$ và $[\mathbb{Z} : 30\mathbb{Z}]$.
:::
