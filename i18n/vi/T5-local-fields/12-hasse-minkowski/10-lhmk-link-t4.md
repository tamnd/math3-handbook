---
title: "Liên kết: đường cong giống một"
source: content/T5-local-fields/12-hasse-minkowski/10-lhmk-link-t4.md
source_hash: "94f9d5e7"
translator: agent
reviewed_by: ""
---

Mục này nhìn trước sang T4, Đường cong elliptic. Không mục nào sau đây của cuốn sách phụ thuộc vào nó.

## Đường cong giống một {#sec:lhmk-t4-link link=T4}

Đường cong của Lind và Reichardt thuộc về chủ đề của T4. Trong mặt phẳng với các tọa độ $x$ và $y$, nó là
$$ C : \quad 2y^2 = x^4 - 17 . $$
Mô hình xạ ảnh trơn của nó là một [[genus-one-curve|đường cong giống một]]. T4 nói rằng một họ phương trình thỏa mãn [[hasse-principle|nguyên lý Hasse]] nếu việc có điểm tại mọi chỗ kéo theo việc có điểm hữu tỉ. Với các đường cônic, điều này đúng, như T4 cho thấy bằng định lý Legendre. Chương này chứng tỏ điều đó cho các mặt bậc hai có số chiều bất kỳ. Đường cong $C$ cho thấy điều đó sai với các đường cong giống một.

T4 gặp những đường cong như vậy khi tính các điểm hữu tỉ của một đường cong elliptic. Có một cách trực tiếp để thấy đường cong elliptic ứng với $C$.

::: proposition prop:lhmk-covering (Một ánh xạ đến một đường cong elliptic) {lean="none: Mathlib có đường cong elliptic, nhưng không có ánh xạ từ đường cong này đến đường cong elliptic"}
Gọi $E$ là đường cong elliptic $Y^2 = X^3 - 68X$. Các công thức $X = 2x^2$, $Y = 4xy$ xác định một ánh xạ từ $C$ đến $E$. Cho $K$ là một trường đặc số $0$, và cho $(X, Y) \in E(K)$ với $X \neq 0$. Điểm này là ảnh của một điểm của $C(K)$ khi và chỉ khi $X$ là hai lần một bình phương trong $K$.
:::

::: proof
Trên $C$, ta có
$$ (4xy)^2 = 8x^2 \cdot 2y^2 = 8x^2(x^4 - 17) = (2x^2)^3 - 68 \cdot 2x^2 , $$
nên ảnh nằm trên $E$. Nếu $X = 2x^2$ với $x \in K^\times$, ta đặt $y = \frac Y{4x}$. Cũng phép tính ấy, đọc theo chiều ngược lại, cho $2y^2 = x^4 - 17$.
:::

Vậy @thm:lhmk-lind-reichardt là một khẳng định về $E$. Đường cong $E$ không có điểm hữu tỉ nào với $X = 2x^2$ và $x \neq 0$. Nhưng trên $\mathbb{R}$ và trên mỗi $\mathbb{Q}_p$, lớp của $2$ không gây khó khăn gì. Phép xuống thang của T4 liệt kê các lớp bình phương mà $X$ có thể nhận. Các phép thử địa phương không loại được lớp của $2$, và dù vậy không có điểm nào thuộc lớp này.

T4 đặt tên cho hai phía. Các lớp vượt qua mọi phép thử địa phương lập thành một [[selmer-group|nhóm Selmer]]. Các lớp của các điểm hữu tỉ lập thành một nhóm con của nó. Nhóm thương là một phần của [[tate-shafarevich-group|nhóm Tate-Shafarevich]]. Các phần tử khác $0$ của nó ứng với các đường cong như $C$, có điểm tại mỗi chỗ nhưng không có điểm hữu tỉ (@sec:tdsc-selmer). Với một đường cônic, nhóm có ý nghĩa tương ứng là tầm thường, và đó là định lý của chương này cho hạng $3$. Với các đường cong elliptic, nhóm này có thể lớn. Nhóm này có luôn hữu hạn hay không là một câu hỏi mở nổi tiếng.

Đường cong bậc ba của Selmer trong @eq:lhmk-selmer là ví dụ thứ hai của T4 (@prop:tdsc-selmer-cubic). Trong cả hai trường hợp, ta có thể kiểm tra các điều kiện địa phương trong hữu hạn bước, như trong @alg:lhmk-decide. Điều còn thiếu là một định lý cho biết khi nào các điều kiện ấy là đủ.
