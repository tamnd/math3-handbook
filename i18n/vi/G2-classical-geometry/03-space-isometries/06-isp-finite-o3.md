---
title: Các nhóm hữu hạn gồm các phép đẳng cự
source: content/G2-classical-geometry/03-space-isometries/06-isp-finite-o3.md
source_hash: "606a4435"
translator: agent
reviewed_by: ""
---

Nhóm đối xứng đầy đủ của một khối lập phương có $48$ phần tử, gấp đôi $24$ phép quay, và nó chứa các phép phản xạ cùng phép đối xứng tâm $-I$. Trong mục này ta tìm mọi nhóm con hữu hạn của $O(3)$. Mỗi nhóm được dựng từ một hoặc hai nhóm quay của @thm:isp-finite-so3.

Một nhóm hữu hạn $G$ gồm các phép đẳng cự của không gian giữ cố định một điểm. Trọng tâm của một quỹ đạo $\{g(x) : g \in G\}$ được giữ cố định, vì mỗi $g$ hoán vị quỹ đạo và một phép đẳng cự là afin. Dời điểm này về $0$. Khi đó $G$ là một nhóm con của $O(3)$.

::: lemma lem:isp-index-two (Phần thuận)
Cho $G$ là một nhóm con của $O(3)$, và đặt $H = G \cap SO(3)$. Khi đó $H = G$, hoặc $H$ có chỉ số $2$ trong $G$.
:::

::: proof
Định thức là một đồng cấu $G \to \{1, -1\}$ với hạt nhân $H$. Ảnh của nó có một hoặc hai phần tử, nên $[G : H]$ bằng $1$ hoặc $2$.
:::

::: lean lem:isp-index-two
:::

Phép đối xứng tâm $-I$ giao hoán với mọi ma trận và có định thức $-1$. Nó quyết định cấu trúc của $G$.

::: theorem thm:isp-finite-o3 (Các nhóm con hữu hạn của O(3)) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $G$ là một nhóm con hữu hạn của $O(3)$ và $H = G \cap SO(3)$. Khi đó đúng một trong các điều sau xảy ra.

1. $G = H$, một nhóm con hữu hạn của $SO(3)$.
2. $-I$ thuộc $G$, và $G = H \cup (-H)$, đẳng cấu với $H \times \{\pm 1\}$.
3. $-I$ không thuộc $G$ và $G \ne H$. Khi đó $K = H \cup (-(G \setminus H))$ là một nhóm con hữu hạn của $SO(3)$ trong đó $H$ có chỉ số $2$, và $G = H \cup (-(K \setminus H))$.

Ngược lại, với mỗi nhóm hữu hạn $H$ trong $SO(3)$, và mỗi nhóm hữu hạn $K$ trong $SO(3)$ có một nhóm con $H$ chỉ số $2$, các tập trong 2 và 3 là các nhóm.
:::

::: proof
Cho $G \ne H$. Nếu $-I$ thuộc $G$, các phần tử nghịch của $G$ là $-h$ với $h$ thuộc $H$, vì $-g$ là thuận khi $g$ nghịch. Vậy $G = H \cup (-H)$. Ánh xạ $(h, \varepsilon) \mapsto \varepsilon h$ từ $H \times \{\pm 1\}$ là một đồng cấu, vì $-I$ giao hoán với mọi ma trận, và nó là một song ánh.

Nếu $-I$ không thuộc $G$, đặt $\pi(g) = (\det g)\, g$. Ánh xạ này là một đồng cấu $G \to SO(3)$, vì $\det(gh) = \det g \det h$ và các vô hướng giao hoán với các ma trận. Hạt nhân của nó gồm các $g$ với $(\det g) g = I$, tức là $g = I$, hoặc $g = -I$, mà phần tử này không thuộc $G$. Vậy $\pi$ là đơn ánh, và ảnh của nó là $K$. Khi đó $K \cong G$, và $H = \pi(H)$ có chỉ số $2$ trong $K$. Một phần tử nghịch $g$ thuộc $G$ là $-\pi(g)$ với $\pi(g)$ thuộc $K \setminus H$.

Với chiều ngược lại, $H \cup (-H)$ đóng với phép nhân, vì $-I$ giao hoán với mọi ma trận. Trong trường hợp 3, ánh xạ $k \mapsto k$ trên $H$ và $k \mapsto -k$ trên $K \setminus H$ là đồng cấu $k \mapsto \chi(k)\, k$, trong đó $\chi$ là đồng cấu $K \to K/H \cong \{\pm 1\}$. Ảnh của nó là $H \cup (-(K \setminus H))$, do đó là một nhóm.
:::

Ta viết $M(K, H)$ cho nhóm trong trường hợp 3, gọi là **nhóm hỗn hợp** của $H$ trong $K$. Các cặp $(K, H)$ với $H$ có chỉ số $2$ đến từ @thm:isp-finite-so3. Các nhóm $C_{2n}$, $D_n$ và $D_{2n}$ có các nhóm con chỉ số $2$ là $C_n$, $C_n$ và $D_n$. Nhóm bát diện $\mathcal{O} \cong S_4$ có $\mathcal{T} \cong A_4$. Các nhóm $\mathcal{T}$ và $\mathcal{I}$ không có nhóm con chỉ số $2$. Một nhóm con chỉ số $2$ trong $A_4$ sẽ có cấp $6$, và $A_4$ không có nhóm con như vậy. Nhóm $A_5$ là nhóm đơn. Vậy các nhóm con hữu hạn của $O(3)$ thuộc các loại sau, sai khác phép liên hợp.

| Kiểu | Các loại |
|---|---|
| các phép quay | $C_n$, $D_n$, $\mathcal{T}$, $\mathcal{O}$, $\mathcal{I}$ |
| có $-I$ | $C_n \times \{\pm I\}$, $D_n \times \{\pm I\}$, $\mathcal{T} \times \{\pm I\}$, $\mathcal{O} \times \{\pm I\}$, $\mathcal{I} \times \{\pm I\}$ |
| hỗn hợp | $M(C_{2n}, C_n)$, $M(D_n, C_n)$, $M(D_{2n}, D_n)$, $M(\mathcal{O}, \mathcal{T})$ |

Như vậy có $7$ họ với một tham số $n$ và thêm $7$ nhóm, với một số loại trùng nhau khi $n$ nhỏ. Các nhà hóa học và các nhà tinh thể học gọi các nhóm này là nhóm điểm. Trong một tinh thể chỉ có thể có $n = 1, 2, 3, 4, 6$, như Chương 4 cho thấy với mặt phẳng, và Hermann Weyl giải thích các nhóm này xuất hiện trong tinh thể như thế nào [@weyl1952].

::: example ex:isp-full-tetrahedral
Cho $\mathcal{T}_d$ là nhóm đối xứng đầy đủ của khối tứ diện đều có các đỉnh $v_1, \ldots, v_4$ của @thm:isp-tetrahedral. Khối tứ diện đều không được $-I$ biến thành chính nó, vì $-v_1 = (-1, -1, -1)$ không phải là một đỉnh. Phép phản xạ $\sigma$ qua mặt phẳng $x = y$ giữ cố định $v_1$ và $v_4$ và đổi chỗ $v_2$ và $v_3$, nên $\mathcal{T}_d \ne \mathcal{T}$ và $\mathcal{T}_d$ thuộc kiểu hỗn hợp. Trong tọa độ $\sigma(x, y, z) = (y, x, z)$, nên $-\sigma(x, y, z) = (-y, -x, -z)$. Đây là phép quay nửa vòng quanh đường thẳng đi qua $(1, -1, 0)$, một phần tử của $\mathcal{O} \setminus \mathcal{T}$. Do đó $K = \mathcal{O}$, và $\mathcal{T}_d = M(\mathcal{O}, \mathcal{T})$, với $24$ phần tử.

Nhóm $\mathcal{T}_d$ tác động lên bốn đỉnh, trung thành như trước. Các phép phản xạ qua sáu mặt phẳng đi qua một cạnh và trung điểm của cạnh đối diện cho sáu chuyển vị, và chúng sinh ra $S_4$. Vậy $\mathcal{T}_d \cong S_4$. Nhóm trừu tượng $S_4$ xuất hiện hai lần trong các nhóm điểm, là $\mathcal{O}$ và là $\mathcal{T}_d$, và hai nhóm này tác động lên không gian theo hai cách khác nhau. Trong $\mathcal{O}$ không có phần tử cấp $2$ nào giữ cố định một mặt phẳng, còn trong $\mathcal{T}_d$ có sáu phần tử như vậy.
:::

::: check chk:isp-finite-o3
1. Nhóm $\{I, -I\}$ thuộc loại nào?
2. Nhóm của một hình hộp có ba cạnh khác nhau chứa $-I$. Loại và cấp của nó là gì?
3. Vì sao $\mathcal{I} \times \{\pm I\}$ không đẳng cấu với $S_5$? (Gợi ý: tìm tâm của nó.)
:::
