---
title: "Trực giao theo cột"
source: content/A8-representations-of-finite-groups/04-character-tables/02-ctab-columns.md
source_hash: "54992695"
translator: agent
reviewed_by: ""
---

## Hệ thức trực giao thứ hai

Các hàng của bảng là trực chuẩn đối với tích trong của Chương 3, tích trong này gán cho mỗi lớp trọng số bằng cỡ của nó. Viết cụ thể với các lớp $C_1, \dots, C_r$ và $g_k \in C_k$, @thm:chor-orthogonality nói rằng
$$ \sum_{k=1}^{r} |C_k|\,\chi_i(g_k)\overline{\chi_j(g_k)} = |G|\,\delta_{ij} . $$
Các cột thỏa một hệ thức cùng loại mà không có trọng số nào, đó là **hệ thức trực giao cột**.

::: theorem thm:ctab-column-orthogonality (Trực giao theo cột) {lean="none: chứng minh cần việc các đặc trưng bất khả quy lập thành một cơ sở của không gian các hàm lớp, điều mà Mathlib chưa có, và được để lại cho một lượt sau"}
Cho $g, h \in G$. Khi đó
$$ \sum_{\chi \in \operatorname{Irr}(G)} \chi(g)\overline{\chi(h)} = \begin{cases} |C_G(g)| & \text{if } h \text{ is conjugate to } g, \\ 0 & \text{otherwise.} \end{cases} $$
:::

::: proof
Cho $X$ là bảng, cho $D$ là ma trận chéo với các hệ số $|C_1|, \dots, |C_r|$, và cho $X^*$ là chuyển vị liên hợp của $X$. Hệ thức theo hàng ở trên nói rằng $XDX^* = |G|I$. Vậy $X$ khả nghịch, và $|G|^{-1}DX^*$ là một nghịch đảo phải của $X$. Một nghịch đảo phải của một ma trận vuông cũng là một nghịch đảo trái, nên $DX^*X = |G|I$. Hệ số $(k, l)$ của đẳng thức này là
$$ |C_k|\sum_{i=1}^{r}\overline{\chi_i(g_k)}\chi_i(g_l) = |G|\,\delta_{kl} . $$
Theo @prop:act-class-size, $|G|/|C_k| = |C_G(g_k)|$. Lấy $g = g_l$ và $h = g_k$. Vì cả hai vế chỉ phụ thuộc vào lớp của $g$ và $h$, điều này chứng minh định lý.
:::

Chứng minh này có một dạng ngắn hơn. Cho $U$ là ma trận cỡ $r \times r$ với các hệ số
$$ U_{\chi C} = \chi(g_C)\sqrt{|C|/|G|} , $$
với một hàng cho mỗi $\chi \in \operatorname{Irr}(G)$ và một cột cho mỗi lớp $C$. Hệ thức theo hàng nói rằng $UU^* = I$, và hệ thức theo cột nói rằng $U^*U = I$. Với một ma trận vuông, mỗi đẳng thức này kéo theo đẳng thức kia. Vậy bảng có trọng số $U$ là một ma trận unita. @exr:ctab-column-proof cho một chứng minh thứ hai, qua cơ sở của các hàm lớp.

## Tâm hóa tử từ các cột

Lấy $h = g$. Khi đó định lý nói rằng tổng các bình phương $|\chi(g)|^2$ dọc theo cột của $g$ bằng $|C_G(g)|$. Vậy bảng cho cấp của mỗi tâm hóa tử, và cùng với nó là cỡ $|G|/|C_G(g)|$ của mỗi lớp. Cột đầu tiên cho $|C_G(1)| = |G| = \sum_\chi \chi(1)^2$, chính là công thức của @cor:chor-sum-squares. @fig:ctab-columns làm điều này cho $S_4$.

::: figure fig:ctab-columns {fig=a8-ctab-columns width=0.95}
Trực giao theo cột cho $S_4$. Tổng các bình phương dọc theo năm cột là $24, 4, 8, 3, 4$, và chúng bằng $24/|C|$, tức là cấp của các tâm hóa tử. Hai cột được nối bằng dấu ngoặc có tổng các tích bằng $0$. Bên phải, bảng có trọng số $U$ là unita.
:::

Cột của $(1\ 2)$ cho $1 + 1 + 0 + 1 + 1 = 4$. Tâm hóa tử của $(1\ 2)$ là $\{1, (1\ 2), (3\ 4), (1\ 2)(3\ 4)\}$, và lớp của nó có $24/4 = 6$ phần tử. Cột của $(1\ 2)(3\ 4)$ cho $1 + 1 + 4 + 1 + 1 = 8$, và tâm hóa tử của nó là một nhóm nhị diện cấp $8$. Cột của $(1\ 2\ 3)$ cho $3$, và tâm hóa tử là $\langle (1\ 2\ 3) \rangle$.

Các cột khác nhau thì trực giao. Với $(1\ 2)$ và $(1\ 2\ 3\ 4)$, tổng là $1 \cdot 1 + (-1)(-1) + 0 \cdot 0 + 1 \cdot (-1) + (-1) \cdot 1 = 0$. Có hai hệ quả đáng nêu ra.

- Các cột của các lớp khác nhau thì khác nhau, vì chúng trực giao và khác $0$. Vậy bảng phân biệt được các lớp.
- Cột của $g^{-1}$ là liên hợp phức của cột của $g$, theo @prop:chor-basic. Vậy $g$ liên hợp với $g^{-1}$ đúng khi cột của nó là thực.

Điểm thứ hai cho thấy mỗi phần tử của $S_4$ liên hợp với nghịch đảo của nó, điều mà ta đã thấy trực tiếp trong Mục 4.1. Trong $A_4$, cột của $(1\ 2\ 3)$ không thực, nên $(1\ 2\ 3)$ không liên hợp với $(1\ 3\ 2)$ trong $A_4$.

## Hoàn thành một bảng

Giả sử đã biết mọi hàng trừ một hàng. Gọi đặc trưng còn thiếu là $\psi$. Bậc của nó đến từ cột đầu tiên, vì $\psi(1)^2 = |G| - \sum_{\chi \ne \psi}\chi(1)^2$. Với $g \ne 1$, các cột của $1$ và $g$ trực giao, điều này cho
$$ \psi(g) = -\frac{1}{\psi(1)}\sum_{\chi \ne \psi}\chi(1)\chi(g) . $$
Đây là bước đã cho $\chi_2$ trong Mục 4.1. Khi thiếu từ hai hàng trở lên, các cột vẫn cho các giá trị $\sum \chi(g)\overline{\chi(h)}$ trên các hàng còn thiếu, và các giá trị này thường chỉ để lại một vài lựa chọn. @exr:ctab-s3-last-row yêu cầu tìm hàng cuối cùng của $S_3$ theo cách này.

Công thức không chứng minh rằng hàng còn thiếu là một đặc trưng. Nó chỉ nói rằng nếu các hàng khác là các đặc trưng bất khả quy và bảng có thêm một hàng nữa, thì hàng đó là $\psi$. Số hàng bằng số lớp, nên ta luôn biết có bao nhiêu hàng còn thiếu.

::: check chk:ctab-columns
1. Dùng cột của $(1\ 2\ 3\ 4)$ để tìm cấp của tâm hóa tử của nó trong $S_4$, và gọi tên tâm hóa tử đó.
2. Dùng cột đầu tiên, chứng minh rằng một nhóm hữu hạn là nhóm abel đúng khi mọi đặc trưng bất khả quy đều có bậc $1$.
3. Một nhóm cấp $8$ có năm lớp. Các bậc của các đặc trưng bất khả quy của nó là gì?
:::
