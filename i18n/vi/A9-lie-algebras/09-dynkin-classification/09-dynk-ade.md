---
title: "Các sơ đồ A, D và E ở những nơi khác"
source: content/A9-lie-algebras/09-dynkin-classification/09-dynk-ade.md
source_hash: "09b1fb65"
translator: agent
reviewed_by: ""
---


Các sơ đồ chỉ có cạnh đơn là $A_n$, $D_n$, $E_6$, $E_7$ và $E_8$. Chúng xuất hiện trong nhiều phép phân loại khác, vốn bắt đầu mà không có đại số Lie nào. Mục này cho thấy một trong số đó, rồi thu lại các sơ đồ khác từ những sơ đồ này.

## Quiver

Một quiver là một đồ thị có hướng, và một biểu diễn của nó đặt một không gian vectơ tại mỗi đỉnh và một ánh xạ tuyến tính trên mỗi mũi tên (@def:lmod-quiver-representation). Các biểu diễn là các môđun trên đại số đường đi (@prop:lmod-quiver-modules). Vậy chúng có tổng trực tiếp, và một biểu diễn khác không là không phân tích được nếu nó không là tổng trực tiếp của hai biểu diễn khác không. Ta lấy các không gian hữu hạn chiều trên một trường đóng đại số $k$. Vectơ số chiều $d$ của một biểu diễn có số chiều của không gian tại đỉnh $i$ ở vị trí $i$.

::: proposition prop:dynk-gabriel (Định lý Gabriel, không chứng minh) {lean="none: Mathlib has no quiver representations of finite type, and the book gives no proof"}
Cho $\Omega$ là một quiver hữu hạn liên thông. Nó chỉ có hữu hạn biểu diễn không phân tích được, sai khác đẳng cấu, khi và chỉ khi đồ thị của nó, bỏ đi các hướng, là một trong $A_n$, $D_n$, $E_6$, $E_7$ và $E_8$. Trong trường hợp này, vectơ số chiều cho một song ánh từ các lớp đẳng cấu của các biểu diễn không phân tích được đến các nghiệm dương, viết thành các vectơ hệ số theo các nghiệm đơn.
:::

Chứng minh nằm trong [@gabriel1972]. Số các lớp không phụ thuộc vào hướng của các mũi tên, vì các nghiệm dương không phụ thuộc vào chúng.

::: example ex:dynk-quiver-a3 (Quiver kiểu $A_3$)
Lấy quiver $1 \to 2 \to 3$. Theo mệnh đề có sáu biểu diễn không phân tích được, mỗi nghiệm dương của $A_3$ một biểu diễn. Chúng có không gian $k$ tại một số đỉnh liên tiếp, ánh xạ đồng nhất giữa các đỉnh ấy và $0$ ở những nơi khác.

| Nghiệm dương | Vectơ số chiều | Biểu diễn |
| --- | --- | --- |
| $\alpha_1$ | $(1, 0, 0)$ | $k \to 0 \to 0$ |
| $\alpha_2$ | $(0, 1, 0)$ | $0 \to k \to 0$ |
| $\alpha_3$ | $(0, 0, 1)$ | $0 \to 0 \to k$ |
| $\alpha_1 + \alpha_2$ | $(1, 1, 0)$ | $k \to k \to 0$ |
| $\alpha_2 + \alpha_3$ | $(0, 1, 1)$ | $0 \to k \to k$ |
| $\alpha_1 + \alpha_2 + \alpha_3$ | $(1, 1, 1)$ | $k \to k \to k$ |

Vậy hai ánh xạ tuyến tính $V_1 \to V_2 \to V_3$ được mô tả, sai khác đẳng cấu, bằng sáu số, là các bội của những biểu diễn này. @exr:dynk-gabriel chứng minh trường hợp này.
:::

Vì sao các sơ đồ lại xuất hiện? Với một vectơ số chiều $d$ đặt
$$ q(d) = \sum_i d_i^2 - \sum_{i \to j} d_id_j . $$ {#eq:dynk-quiver-form}
Tổng thứ nhất là số chiều của nhóm mọi phép đổi cơ sở. Tổng thứ hai là số chiều của không gian mọi biểu diễn có vectơ số chiều $d$. Một vô hướng chung trong mọi không gian không thay đổi gì. Vậy chỉ có thể có hữu hạn lớp nếu $q(d) \geq 1$ với mọi $d \neq 0$ có các tọa độ $\geq 0$. Nhưng $q(d) = \tfrac12(\beta, \beta)$ với $\beta = \sum d_i\alpha_i$, nếu mọi $\alpha_i$ có bình phương độ dài $2$ và đồ thị cho các tích trong. Vậy điều kiện đặt lên quiver là điều kiện của Mục 9.4 đặt lên một tập vectơ: các độ dài phải dương. Với các nghiệm dương $q(d) = 1$.

## Phép gập

Có thể thu được các sơ đồ có mũi tên từ các sơ đồ không có mũi tên. Một số sơ đồ kiểu A, D và E có một phép đối xứng, tức là một hoán vị $\sigma$ của các đỉnh giữ nguyên các cạnh. Ta lấy trung bình cộng của mỗi quỹ đạo các nghiệm đơn.

::: example ex:dynk-fold-d4 (Từ $D_4$ đến $G_2$)
Sơ đồ $D_4$ có đỉnh $2$ ở giữa, và $\sigma$ hoán vị vòng quanh các đỉnh $1, 3, 4$. Đặt
$$ \beta_1 = \tfrac13(\alpha_1 + \alpha_3 + \alpha_4), \qquad \beta_2 = \alpha_2 . $$
Ba nghiệm trong $\beta_1$ trực giao với nhau, nên $(\beta_1, \beta_1) = \tfrac19 \cdot 6 = \tfrac23$. Ngoài ra $(\beta_2, \beta_2) = 2$ và $(\beta_1, \beta_2) = \tfrac13 \cdot (-3) = -1$. Vậy $\langle\beta_1, \beta_2\rangle = -1$ và $\langle\beta_2, \beta_1\rangle = -2 : \tfrac23 = -3$. Đây là ma trận Cartan của $G_2$ với $\beta_1$ ngắn.
:::

Cùng phép tính ấy áp dụng được khi $\sigma$ có cấp $2$ và không có cạnh nào nối hai đỉnh của cùng một quỹ đạo. Một đỉnh mà $\sigma$ cố định cho một nghiệm dài với bình phương độ dài $2$. Một quỹ đạo có hai đỉnh cho một nghiệm ngắn với bình phương độ dài $1$. Một nghiệm dài và một nghiệm ngắn được nối với nhau có tích trong $-1$, và hai nghiệm ngắn được nối có tích trong $-\tfrac12$.

| Sơ đồ | Các quỹ đạo | Kết quả |
| --- | --- | --- |
| $A_{2n-1}$, $n \geq 2$ | $\{i, 2n - i\}$ với $i < n$, và $\{n\}$ | $C_n$ |
| $D_{n+1}$, $n \geq 3$ | $\{i\}$ với $i < n$, và $\{n, n + 1\}$ | $B_n$ |
| $E_6$ | $\{2\}, \{4\}, \{3, 5\}, \{1, 6\}$ | $F_4$ |
| $D_4$ | $\{2\}, \{1, 3, 4\}$ | $G_2$ |

Trong $E_6$ các quỹ đạo tạo thành xích $\{2\}, \{4\}, \{3, 5\}, \{1, 6\}$ với hai nghiệm dài và hai nghiệm ngắn, nên nó là xích $1, 2, 3, 4$ của $F_4$ (@fig:dynk-folding). Trong $A_{2n-1}$ nghiệm dài duy nhất là nghiệm cuối cùng, như trong $C_n$. Trong $D_{n+1}$ nghiệm ngắn duy nhất là nghiệm cuối cùng, như trong $B_n$. Vậy các kiểu A, D và E chứa toàn bộ phép phân loại: bốn kiểu còn lại là ảnh của chúng qua các phép đối xứng.

::: figure fig:dynk-folding {fig=a9-dynk-folding width=0.95}
Gập theo một phép đối xứng: $E_6$ cho $F_4$ (trái) và $D_4$ cho $G_2$ (phải). Các đỉnh của một quỹ đạo nằm trên cùng một đường thẳng đứng và có cùng màu. Các số của những sơ đồ bên dưới là các số của $F_4$ và $G_2$.
:::

::: check chk:dynk-ade
1. Một quiver có đồ thị $D_4$ có bao nhiêu biểu diễn không phân tích được, sai khác đẳng cấu?
2. Tính $q(d)$ cho quiver có một đỉnh ở giữa, bốn mũi tên từ các đỉnh khác đến nó, và $d = (2; 1, 1, 1, 1)$. Kết quả nói gì về số các lớp?
3. Gập $A_3$ theo phép đối xứng của nó, và tìm ma trận Cartan của hai trung bình cộng.
:::
