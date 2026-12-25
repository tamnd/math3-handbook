---
title: "Bảng của S4"
source: content/A8-representations-of-finite-groups/04-character-tables/01-ctab-opening.md
source_hash: "afd0724e"
translator: agent
reviewed_by: ""
---

## Bảng của một nhóm

Cho $G$ là một nhóm hữu hạn với các lớp liên hợp $C_1, \dots, C_r$, và chọn $g_i \in C_i$. Theo @thm:chor-basis, $G$ có đúng $r$ đặc trưng bất khả quy $\chi_1, \dots, \chi_r$. Một đặc trưng không đổi trên mỗi lớp, nên các giá trị của nó tại $g_1, \dots, g_r$ chứa toàn bộ thông tin về nó.

::: definition def:ctab-table (Bảng đặc trưng)
**Bảng đặc trưng** của $G$ là ma trận $X$ cỡ $r \times r$ với các hệ số $X_{ij} = \chi_i(g_j)$. Các hàng của nó là các đặc trưng bất khả quy và các cột của nó là các lớp. Ta lấy $\chi_1 = 1$ và $C_1 = \{1\}$, nên hàng đầu tiên toàn là $1$ và cột đầu tiên chứa các bậc. Cỡ các lớp được viết phía trên hoặc phía dưới các cột.
:::

::: lean def:ctab-table
:::

Bảng phụ thuộc vào thứ tự của các hàng và của các cột, và không phụ thuộc vào gì khác. Mỗi hàng là một hàm trên các lớp, và việc chọn $g_i$ trong $C_i$ không làm thay đổi nó. Hai bảng được xem là như nhau khi một hoán vị các hàng và một hoán vị các cột biến bảng này thành bảng kia, và hoán vị các cột giữ nguyên cỡ các lớp.

## Các lớp của S4

Hai hoán vị liên hợp trong $S_n$ đúng khi chúng có cùng kiểu chu trình (@thm:alt-conjugacy). Vậy $S_4$ có năm lớp, mỗi lớp ứng với một phân hoạch của $4$. @prop:alt-class-size cho cỡ của chúng.

| kiểu chu trình | $1^4$ | $2\,1^2$ | $2^2$ | $3\,1$ | $4$ |
|---|---|---|---|---|---|
| phần tử | $1$ | $(1\ 2)$ | $(1\ 2)(3\ 4)$ | $(1\ 2\ 3)$ | $(1\ 2\ 3\ 4)$ |
| cỡ của lớp | $1$ | $6$ | $3$ | $8$ | $6$ |

Tổng các cỡ là $24$. Vậy $S_4$ có năm đặc trưng bất khả quy, và theo @cor:chor-sum-squares, tổng bình phương các bậc của chúng bằng $24$.

## Bảng theo từng hàng

Ta tìm các hàng mà không cần một danh sách các biểu diễn, từ ba nguồn: các đặc trưng mà ta viết ra được, phép thử $\langle \chi, \chi \rangle = 1$ của @thm:chor-irreducibility, và đặc trưng chính quy.

Hai hàng đầu tiên là các đặc trưng tuyến tính $1$ và $\operatorname{sgn}$. Với hàng thứ ba, gọi $\pi$ là hàm đếm số điểm bất động của một hoán vị trên $\{1, 2, 3, 4\}$. Trên năm lớp, $\pi$ nhận các giá trị $4, 2, 0, 1, 0$. Khi đó $\chi_3 = \pi - 1$ nhận các giá trị $3, 1, -1, 0, -1$, và
$$ \langle \chi_3, \chi_3 \rangle = \frac{1}{24}\left(9 + 6 \cdot 1 + 3 \cdot 1 + 8 \cdot 0 + 6 \cdot 1\right) = 1 . $$
Vậy $\chi_3$ là bất khả quy. Tích $\chi_3' = \operatorname{sgn} \cdot \chi_3$ là đặc trưng của tích tensor với biểu diễn dấu, theo @prop:chor-constructions. Nó nhận các giá trị $3, -1, -1, 0, 1$. Chuẩn của nó bằng $1$ theo cùng tổng ấy, và nó khác $\chi_3$, nên nó là một đặc trưng bất khả quy thứ tư.

Các bậc đến giờ là $1, 1, 3, 3$, và $1 + 1 + 9 + 9 = 20$. Đặc trưng thứ năm $\chi_2$ có bậc $d$ với $d^2 = 24 - 20 = 4$, nên $d = 2$. Để tìm các giá trị của nó, ta dùng đặc trưng chính quy. Theo @cor:chor-regular, $\sum_\chi \chi(1)\chi(g) = 0$ với mọi $g \ne 1$. Giải theo số hạng còn thiếu, đẳng thức này thành
$$ \chi_2(g) = -\tfrac{1}{2}\left(1 + \operatorname{sgn}(g) + 3\chi_3(g) + 3\chi_3'(g)\right) \qquad (g \ne 1) . $$
Tại $(1\ 2)$ công thức này cho $-\frac{1}{2}(1 - 1 + 3 - 3) = 0$. Tại $(1\ 2)(3\ 4)$ nó cho $-\frac{1}{2}(1 + 1 - 3 - 3) = 2$. Tại $(1\ 2\ 3)$ nó cho $-\frac{1}{2}(1 + 1) = -1$, và tại $(1\ 2\ 3\ 4)$ nó cho $-\frac{1}{2}(1 - 1 - 3 + 3) = 0$. Vậy $\chi_2$ nhận các giá trị $2, 0, 2, -1, 0$.

| | $1$ | $(1\ 2)$ | $(1\ 2)(3\ 4)$ | $(1\ 2\ 3)$ | $(1\ 2\ 3\ 4)$ |
|---|---|---|---|---|---|
| cỡ | $1$ | $6$ | $3$ | $8$ | $6$ |
| $1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $\operatorname{sgn}$ | $1$ | $-1$ | $1$ | $1$ | $-1$ |
| $\chi_2$ | $2$ | $0$ | $2$ | $-1$ | $0$ |
| $\chi_3$ | $3$ | $1$ | $-1$ | $0$ | $-1$ |
| $\chi_3'$ | $3$ | $-1$ | $-1$ | $0$ | $1$ |

Đây là bảng của Chương 3, Mục 4. Ở đó $\chi_2$ đến từ mặt phẳng của tam giác và ánh xạ $S_4 \to S_3$, còn ở đây nó đến từ các hàng khác. Hình lập phương của @fig:ctab-opening cho hàng $\chi_3'$. Một phép quay nửa vòng quanh một trục qua mặt có vết $-1$, một phép quay một phần tư vòng có vết $1$, và một phép quay một phần ba vòng quanh một đường chéo có vết $0$.

## Điều ta muốn đọc

Mọi hệ số đều là số thực. Mỗi hoán vị liên hợp với nghịch đảo của nó, vì cả hai có cùng kiểu chu trình, nên $\chi(g) = \chi(g^{-1}) = \overline{\chi(g)}$ theo @prop:chor-basic. Các hệ số thực không nhất thiết là số nguyên. Mỗi phần tử của $A_5$ cũng liên hợp với nghịch đảo của nó, và bảng của $A_5$ trong Mục 4.5 có hệ số $(1 + \sqrt{5})/2$. Bảng của $A_4$ trong Mục 4.4 có các hệ số không phải là số thực.

Phần còn lại của chương này hỏi bảng còn cho biết gì nữa. Các hàng đã cho biết các bậc, và do đó cho cấp $24 = \sum \chi(1)^2$. Mục 4.2 đọc cỡ các lớp từ các cột. Mục 4.3 đọc các nhóm con chuẩn tắc $1 \subset V_4 \subset A_4 \subset S_4$ từ các hàng.

::: check chk:ctab-opening
1. Tính $\langle \chi_2, \chi_3 \rangle$ từ bảng.
2. Chứng minh rằng $\operatorname{sgn} \cdot \chi_2 = \chi_2$.
3. Những hàng nào nhận giá trị $\chi(1)$ tại $(1\ 2)(3\ 4)$?
:::
